"""probe.py <agenticseal clone> <owlery clone> [--since T] [--until T] [--out <dir>]:
why each review round stands, and what its `should` fixes cost.

#2064's first comment sorted the review rounds of this repository and of
Owlery since `v0.60.0` by what each round read, and #2068 asks that the sort
be run again after the release. This script is that sort. It reads git only.

The corpus is each `agentory/threads/<item>/trail/rounds/round-<N>.md` whose
first commit on any ref falls on or after `--since` and on or before
`--until`, by default `v0.60.0`'s commit time and 2026-12-21T09:00:00+09:00. A
record's first commit is the commit of earliest committer time that adds,
modifies or renames into its path, and the version read is the commit of
latest committer time on or before `--until`. Every record of a sorted
round's work item whose first commit is on or before `--until` is read, those
before `--since` among them, and only the corpus is sorted. The records are
read through `skills/code-review/scripts/chain_check.py#round_of`, which reads
them through `lib/fields.py`, the chains through
`lib/finding_chain.py#chains` and a merge through
`lib/merge_resolution.py#read`, all of the tree this file stands in.

Each round takes the first of these classes it meets, in this order:
`first`, `branch again`, `merge`, `must fix`, `should fix`, `no fix`. A round
whose own record the reader refuses, or one a test of that order cannot read,
is `unread`, with its reason in `note`. `past_stop` reads `yes` where a
finding of a round of a lower number ends a chain of
`lib/finding_chain.py#THIRD` findings or more. The probe writes `rounds.tsv`
and `findings.tsv` in `--out`, which defaults to its own directory. It prints,
for each repository, the count of each class, the share of the rounds after a
work item's first that are `should fix`, and the findings that carry a
`regression:` line, in all and for each work item, and each `unread` round
with its reason.

Exit 2 where a clone cannot be read as a git repository or a bound is no
ISO 8601 time; 0 otherwise. An `unread` round changes no exit code.
"""

import argparse
import collections
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "lib"))
import sibling  # noqa: E402

GITCMD = sibling.load("lib/gitcmd.py")
ROUTING = sibling.load("lib/routing.py")
FIELDS = sibling.load("lib/fields.py")
CHAINS = sibling.load("lib/finding_chain.py")
MERGES = sibling.load("lib/merge_resolution.py")
CHECK = sibling.load("skills/code-review/scripts/chain_check.py")
OPTIN = sibling.load("lib/optin.py")

# The v0.60.0 tag's commit time, and the bound the reading stops at, by default.
SINCE = "2026-12-15T05:49:24+09:00"
UNTIL = "2026-12-21T09:00:00+09:00"
REPOS = ("agenticseal", "owlery")
# The directory every work item's records stand under, and the place of a
# round record in it.
THREADS = f"{OPTIN.HOME}/threads"
RECORD = re.compile(
    re.escape(THREADS) + r"/(?P<item>[^/]+)/trail/rounds/(?P<name>round-[^/]+\.md)"
)
ROUND_CLASSES = (
    "first",
    "branch again",
    "merge",
    "must fix",
    "should fix",
    "no fix",
    "unread",
)
ROUND_HEADER = ("repo", "item", "round", "class", "past_stop", "note")
FINDING_HEADER = (
    "repo",
    "item",
    "round",
    "finding",
    "severity",
    "kind",
    "relation",
    "recurs",
    "verdict",
    "records_only",
    "read_by",
)
FIXES = re.compile(r"[0-9a-f]{7,40}, fixes ([0-9a-f]{7,40})\.\.([0-9a-f]{7,40})")


class Unreadable(Exception):
    """A clone the probe cannot read as a git repository."""


def _git(repo, *args):
    """`(stdout, why)`: git's stdout and None, or None and the first line
    git wrote to stderr (or the exit code) where it exited non-zero."""
    done = GITCMD.git(repo, *args)
    if done.returncode:
        first = (done.stderr or "").strip().split("\n", 1)[0].strip()
        return None, first or f"git exited {done.returncode}"
    return done.stdout, None


def _item_key(item):
    """Sort key of a work item's directory name: the number it opens with,
    then the whole name."""
    found = re.match(r"[0-9]+", item)
    return (int(found.group(0)) if found else -1, item)


def _plain(text):
    """TEXT on one line, with no tab: a cell of a `.tsv` file."""
    return " ".join(str(text).split())


class Record:
    """One round record of one work item, read at its version."""

    def __init__(self, number, path, first, version):
        self.number = number
        self.path = path
        self.first = first
        self.version = version
        self.round = None
        self.parsed = None
        self.why = None
        self.lines = None
        self.meta = {}


def histories(repo):
    """`{(item, number): [(time, order, commit)]}` for each round record of
    the repository: each commit on any ref that adds, modifies or renames
    into its path, with the commit's committer time and its place in git's
    own listing, newest first."""
    out, why = _git(
        repo,
        "log",
        "--all",
        "--full-history",
        "--no-renames",
        "--diff-filter=AMR",
        "--format=@@%H %ct",
        "--name-only",
        "--",
        "*trail/rounds/round-*.md",
    )
    if out is None:
        raise Unreadable(why)
    found = collections.defaultdict(list)
    commit, when, order = None, None, 0
    for line in out.splitlines():
        if line.startswith("@@"):
            sha, stamp = line[2:].split()
            commit = sha
            when = dt.datetime.fromtimestamp(int(stamp), dt.UTC)
            order += 1
            continue
        match = RECORD.fullmatch(line.strip())
        if not match or commit is None:
            continue
        number = ROUTING.round_number(match["name"])
        if number is None:
            continue
        found[(match["item"], number)].append((when, order, commit))
    return found


def records_of(history, lower, upper):
    """`{item: {number: Record}}` of each record whose first commit is on or
    before `upper`, with `corpus` the `(item, number)` keys whose first
    commit is also on or after `lower`."""
    items = collections.defaultdict(dict)
    corpus = set()
    for (item, number), commits in history.items():
        first = min(commits, key=lambda one: (one[0], -one[1]))
        if first[0] > upper:
            continue
        version = max(
            (one for one in commits if one[0] <= upper),
            key=lambda one: (one[0], -one[1]),
        )
        path = f"{THREADS}/{item}/trail/rounds/round-{number}.md"
        items[item][number] = Record(number, path, first, version)
        if first[0] >= lower:
            corpus.add((item, number))
    return items, corpus


def read_record(repo, item, record):
    """Fill RECORD from its version in REPO: the reader's `Round`, its
    parsed blocks and its refusals, or `why` the reader refuses it."""
    text, why = _git(repo, "show", f"{record.version[2]}:{record.path}")
    if text is None:
        record.why = f"git cannot show the record: {why}"
        return
    read, errors = CHECK.round_of(text, record.path, record.number)
    parsed = CHECK.round_read(text, record.path)
    if errors:
        _path, line, said = errors[0]
        record.why = f"the record reader refuses it at line {line}: {said}"
        return
    record.round = read
    record.parsed = parsed
    record.lines = CHECK.SHARED_READER.readable(text)
    record.meta = _finding_meta(record)


def _finding_meta(record):
    """`{finding number: (severity word, kind)}` from the finding blocks of
    the record's sections."""
    meta = {}
    for k, (first, _stop) in enumerate(record.parsed.spans):
        number = CHECK.finding_number(record.lines[first].strip())
        for block in record.parsed.inside[k]:
            if block.kind is FIELDS.FINDING_BLOCK:
                severity = block.fields[FIELDS.SEVERITY].value.strip()
                kind = block.fields.get(FIELDS.KIND)
                meta[number] = (
                    severity.split(" ", 1)[0],
                    kind.value.strip() if kind else "",
                )
    return meta


def _fixed(record):
    """The findings of RECORD closed `fixed`."""
    return [f for f in record.round.findings if f.verdict[0] == CHECK.FIXED]


def _merge_owed(repo, item, record):
    """`(owed, why)` for the range of a `fixes <a>..<b>` round: whether it
    holds a merge commit whose resolution names a path outside the work
    item's directory, or does not run; `why` where the range cannot be
    read."""
    found = FIXES.fullmatch(record.parsed.round.fields[FIELDS.TARGET].value.strip())
    if not found:
        return (
            False,
            f"its target line reads as no fix range: {record.parsed.round.fields[FIELDS.TARGET].value}",
        )
    low, high = found.groups()
    out, why = _git(repo, "rev-list", "--merges", f"{low}..{high}")
    if out is None:
        return False, f"its range does not resolve: {why}"
    inside = f"{THREADS}/{item}/"
    for merge in out.split():
        reading = MERGES.read(repo, merge)
        if reading.why is not None:
            return True, None
        if any(not path.startswith(inside) for path in reading.paths):
            return True, None
    return False, None


def sort_round(repo, item, record, records):
    """`(class, note)` for one round of the corpus."""
    if record.why:
        return "unread", record.why
    lower = [number for number in records if number < record.number]
    if not lower:
        return "first", ""
    target = record.parsed.round.fields[FIELDS.TARGET].value
    if ", fixes " not in target:
        return "branch again", ""
    owed, why = _merge_owed(repo, item, record)
    if why:
        return "unread", why
    if owed:
        return "merge", ""
    below = records.get(record.number - 1)
    if below is None:
        return "unread", f"the item holds no record numbered {record.number - 1}"
    if below.why:
        return "unread", f"round-{below.number} is unread: {below.why}"
    fixed = _fixed(below)
    words = []
    for finding in fixed:
        word = below.meta[finding.number][0]
        if word not in ("must", "should"):
            return (
                "unread",
                f"round-{below.number}#{finding.number} closed `fixed` has "
                f"the severity word `{word}`",
            )
        words.append(word)
    if "must" in words:
        return "must fix", ""
    if words:
        return "should fix", ""
    return "no fix", ""


def stops(records):
    """The rounds of the item that hold a finding ending a chain of
    `THIRD` findings or more, from the records the reader read."""
    rounds = [
        records[number].round
        for number in sorted(records)
        if records[number].round is not None
    ]
    ended = CHAINS.chains(rounds)
    return {key[0] for key, chain in ended.items() if len(chain) >= CHAINS.THIRD}


def sort(repo, name, lower, upper):
    """`(rounds, findings, unread)` of one repository: the rows of `rounds.tsv` and
    of `findings.tsv`."""
    items, corpus = records_of(histories(repo), lower, upper)
    wanted = sorted({item for item, _number in corpus}, key=_item_key)
    rounds, findings = [], []
    for item in wanted:
        records = items[item]
        for number in sorted(records):
            read_record(repo, item, records[number])
        stopped = stops(records)
        for number in sorted(records):
            if (item, number) not in corpus:
                continue
            record = records[number]
            kind, note = sort_round(repo, item, record, records)
            past = "yes" if any(n < number for n in stopped) else "no"
            rounds.append((name, item, str(number), kind, past, _plain(note)))
            if record.round is None:
                continue
            inside = f"{THREADS}/{item}"
            for finding in sorted(record.round.findings, key=lambda f: f.number):
                severity, kind_line = record.meta[finding.number]
                if finding.regression is not None:
                    relation = "regression"
                elif finding.reopens is not None:
                    relation = "reopens"
                else:
                    relation = "none"
                only = all(
                    path == inside or path.startswith(inside + "/")
                    for path in finding.located
                )
                read_by = f"round-{number + 1}" if number + 1 in records else "none"
                findings.append(
                    [
                        name,
                        item,
                        str(number),
                        str(finding.number),
                        severity,
                        kind_line,
                        relation,
                        "yes" if finding.recurs is not None else "no",
                        finding.verdict[0],
                        "yes" if only else "no",
                        read_by,
                    ]
                )
    return rounds, findings


def _order(row):
    return (REPOS.index(row[0]), _item_key(row[1]), int(row[2]))


def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write("\t".join(header) + "\n")
        for row in rows:
            handle.write("\t".join(row) + "\n")


def counts(name, rounds, findings):
    """The lines the probe prints for one repository."""
    mine = [r for r in rounds if r[0] == name]
    out = [f"### {name}\n"]
    out.append(
        f"Rounds sorted: {len(mine)}, over {len({r[1] for r in mine})} work items."
    )
    by = collections.Counter(r[3] for r in mine)
    out.append(
        "By class: " + ", ".join(f"{word} {by[word]}" for word in ROUND_CLASSES) + "."
    )
    after = [r for r in mine if r[3] != "first"]
    only = sum(1 for r in after if r[3] == "should fix")
    share = f"{100 * only / len(after):.0f} %" if after else "none"
    out.append(
        f"Rounds after a work item's first: {len(after)}, of which `should fix` "
        f"{only} ({share})."
    )
    out.append(
        f"Past a chain's third finding: {sum(1 for r in mine if r[4] == 'yes')}."
    )
    held = [f for f in findings if f[0] == name]
    regressions = [f for f in held if f[6] == "regression"]
    items = {r[1] for r in mine}
    out.append(
        f"Findings read: {len(held)}. "
        f"`regression:` lines: {len(regressions)} over {len(items)} work items"
        + (f", {len(regressions) / len(items):.2f} each." if items else ".")
    )
    per = collections.Counter(f[1] for f in regressions)
    for item in sorted(per, key=_item_key):
        out.append(f"- {item}: {per[item]}")
    return out


def moment(text):
    """TEXT as a time with a zone, or a refusal of the argument."""
    try:
        when = dt.datetime.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"`{text}` is no ISO 8601 time") from None
    if when.tzinfo is None:
        raise argparse.ArgumentTypeError(f"`{text}` names no zone")
    return when


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="probe.py",
        description="Why each review round stands, and what its should fixes cost.",
    )
    parser.add_argument("agenticseal", help="a clone of AgenticSeal")
    parser.add_argument("owlery", help="a clone of Owlery")
    parser.add_argument(
        "--since", type=moment, default=moment(SINCE), help=f"default {SINCE}"
    )
    parser.add_argument(
        "--until", type=moment, default=moment(UNTIL), help=f"default {UNTIL}"
    )
    parser.add_argument(
        "--out", default=HERE, help="where rounds.tsv and findings.tsv go"
    )
    args = parser.parse_args(argv)
    clones = dict(zip(REPOS, (args.agenticseal, args.owlery), strict=True))
    for name, clone in clones.items():
        out, why = _git(clone, "rev-parse", "--git-dir")
        if out is None:
            print(f"cannot read `{clone}` as a git repository ({name}): {why}")
            return 2
    rounds, findings = [], []
    try:
        for name in REPOS:
            r, f = sort(clones[name], name, args.since, args.until)
            rounds += r
            findings += f
    except Unreadable as problem:
        print(f"cannot read a clone: {problem}")
        return 2
    rounds.sort(key=_order)
    findings.sort(key=lambda f: (*_order(f), int(f[3])))
    os.makedirs(args.out, exist_ok=True)
    write(os.path.join(args.out, "rounds.tsv"), ROUND_HEADER, [list(r) for r in rounds])
    write(os.path.join(args.out, "findings.tsv"), FINDING_HEADER, findings)
    print(
        f"# Why each review round stands, {args.since.isoformat()} to {args.until.isoformat()}\n"
    )
    for name in REPOS:
        print("\n".join(counts(name, rounds, findings)) + "\n")
    unread = [r for r in rounds if r[3] == "unread"]
    print("## Unread rounds\n")
    if not unread:
        print("None.")
    for r in unread:
        print(f"- {r[0]} {r[1]} round-{r[2]}: {r[5]}")
    return 0


if __name__ == "__main__":
    for name, errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        stream = getattr(sys, name, None)
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors=errors)
    sys.exit(main())
