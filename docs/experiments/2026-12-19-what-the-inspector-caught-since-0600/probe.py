#!/usr/bin/env python3
"""Reproduce the counts of the #2033 reading from git.

1. Every distinct verdict block of a work item's inspection.md whose first
   appearance in the repository's history (all refs) is on or after the
   v0.60.0 tag's commit time, 2026-12-15T05:49:24+09:00.
2. Each withheld/undecided reason joined to its hand sort in kinds.tsv
   (key: repo, item, target sha, reason number); a reason with no sort, or a
   sort with no reason, is printed and makes the exit 1.

Run as `python3 probe.py <AgenticSeal clone> <Owlery clone>`. Writes
verdicts.tsv beside this file. Reads git only (git log / git show).
"""

import collections
import csv
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPOS = {"agenticseal": None, "owlery": None}
BOUND = dt.datetime.fromisoformat("2026-12-15T05:49:24+09:00")
PATH_RE = re.compile(r"(?:^|/)threads/([^/]+)/inspection\.md$")
NUM_RE = re.compile(r"(?:^|[\s;.,])\((\d+)\)\s")


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", repo, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout


def versions(repo):
    """(commit, commit time, path) for every version of a thread's inspection.md."""
    out = git(
        repo,
        "log",
        "--all",
        "--diff-filter=AMR",
        "--format=@@%H %cI",
        "--name-only",
        "--",
        "*inspection.md",
    )
    commit = when = None
    for line in out.splitlines():
        if line.startswith("@@"):
            commit, iso = line[2:].split()
            when = dt.datetime.fromisoformat(iso)
        elif line.strip() and PATH_RE.search(line.strip()):
            yield commit, when, line.strip()


def blocks(text):
    """Each fenced iadd/aicd block's (target, verdict lines)."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if re.match(r"^```(iadd|aicd)\s*$", lines[i]):
            j = i + 1
            body = []
            while j < len(lines) and not lines[j].startswith("```"):
                body.append(lines[j])
                j += 1
            target = next((b.split()[1] for b in body if b.startswith("target:")), "")
            verdicts = [
                b[len("Verdict:") :].strip() for b in body if b.startswith("Verdict:")
            ]
            for v in verdicts:
                yield target, v
            i = j + 1
        else:
            i += 1


def split_reasons(word_rest):
    """Split a withheld/undecided line into numbered reasons (1), (2), ... in order."""
    if not word_rest.lstrip().startswith("(1)"):
        return [word_rest.strip()]
    marks = [(m.start(1) - 1, int(m.group(1))) for m in NUM_RE.finditer(word_rest)]
    seq, want = [], 1
    for pos, n in marks:
        if n == want:
            seq.append(pos)
            want += 1
    if len(seq) < 2:
        return [word_rest.strip()]
    parts = [
        word_rest[a:b] for a, b in zip(seq, [*seq[1:], len(word_rest)], strict=True)
    ]
    return [re.sub(r"^\(\d+\)\s*", "", p).strip().rstrip(";").strip() for p in parts]


def collect():
    rows = []
    for repo, path in REPOS.items():
        seen = {}
        for commit, when, p in versions(path):
            item = PATH_RE.search(p).group(1)
            try:
                text = git(path, "show", f"{commit}:{p}")
            except subprocess.CalledProcessError:
                continue
            for target, v in blocks(text):
                key = (item, target[:9], v)
                if key not in seen or when < seen[key][1]:
                    seen[key] = (commit, when, target)
        for (item, _t9, v), (commit, when, target) in seen.items():
            if when < BOUND:
                continue
            word = v.split()[0] if v else ""
            rest = v[len(word) :].strip()
            if word in ("withheld", "undecided"):
                rest = re.sub(r"^(reason|question):\s*", "", rest)
                reasons = split_reasons(rest)
            else:
                reasons = []
            rows.append(
                dict(
                    repo=repo,
                    item=item,
                    vid=hashlib.sha1(v.encode()).hexdigest()[:8],
                    commit=commit[:10],
                    date=when.isoformat(),
                    verdict=word,
                    target=target[:10],
                    reasons=reasons,
                )
            )
    rows.sort(key=lambda r: (r["repo"], r["date"], r["item"]))
    return rows


def main():
    clones = [a for a in sys.argv[1:3] if not a.startswith("--")]
    if len(clones) != 2:
        print("usage: python3 probe.py <AgenticSeal clone> <Owlery clone> [--from ISO]")
        return 2
    REPOS["agenticseal"], REPOS["owlery"] = clones
    rows = collect()
    if (
        "--from" in sys.argv
    ):  # restrict to verdicts first committed at or after this time
        since = dt.datetime.fromisoformat(sys.argv[sys.argv.index("--from") + 1])
        rows = [r for r in rows if dt.datetime.fromisoformat(r["date"]) >= since]
        print(
            f"(restricted to verdicts first committed at or after {since.isoformat()}; verdicts.tsv not written)"
        )
    out = os.devnull if "--from" in sys.argv else os.path.join(HERE, "verdicts.tsv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(
            [
                "repo",
                "item",
                "vid",
                "commit",
                "date",
                "verdict",
                "target",
                "n_reasons",
                "reasons",
            ]
        )
        for r in rows:
            w.writerow(
                [
                    r["repo"],
                    r["item"],
                    r["vid"],
                    r["commit"],
                    r["date"],
                    r["verdict"],
                    r["target"],
                    len(r["reasons"]),
                    " || ".join(f"({i}) {x}" for i, x in enumerate(r["reasons"], 1)),
                ]
            )

    print("== Count 1: distinct verdicts since v0.60.0 ==")
    by = collections.Counter((r["repo"], r["verdict"]) for r in rows)
    items = collections.defaultdict(set)
    items_w = collections.defaultdict(set)
    for r in rows:
        items[r["repo"]].add(r["item"])
        if r["verdict"] in ("withheld", "undecided"):
            items_w[r["repo"]].add(r["item"])
    for repo in REPOS:
        tot = sum(v for (rp, _), v in by.items() if rp == repo)
        print(
            f"{repo}: work items {len(items[repo])}, verdicts {tot}, "
            f"cleared {by[(repo, 'cleared')]}, withheld {by[(repo, 'withheld')]}, "
            f"undecided {by[(repo, 'undecided')]}, items with withheld/undecided "
            f"{len(items_w[repo])}, reasons "
            f"{sum(len(r['reasons']) for r in rows if r['repo'] == repo)}"
        )
    other = [k for k in by if k[1] not in ("cleared", "withheld", "undecided")]
    if other:
        print("unparsed verdict words:", other)

    kinds_path = os.path.join(HERE, "kinds.tsv")
    if not os.path.exists(kinds_path):
        print("no kinds.tsv: count 2 not run")
        return 0
    # kinds.tsv: one row per ground of a reason; a numbered reason that holds
    # several grounds (sentences opening "Also", or "(1)...(2)" inside one
    # numbered reason) has one row per ground, sub = 1, 2, ...
    grounds = collections.defaultdict(list)
    with open(kinds_path, encoding="utf-8") as f:
        for rec in csv.DictReader(f, delimiter="\t"):
            grounds[(rec["repo"], rec["item"], rec["vid"], int(rec["n"]))].append(rec)
    need = {}
    for r in rows:
        for i, _ in enumerate(r["reasons"], 1):
            need[(r["repo"], r["item"].split("-")[0], r["vid"], i)] = r
    missing = [k for k in need if k not in grounds]
    extra = [] if "--from" in sys.argv else [k for k in grounds if k not in need]
    for k in missing:
        print("UNSORTED", k)
    for k in extra:
        print("SORT WITH NO REASON", k)
    for k, recs in grounds.items():
        for rec in recs:
            if rec["kind"] not in ("a", "b", "c"):
                print("BAD KIND", k, rec["kind"])
    print("== Count 2a: grounds by kind (each ground sorted once) ==")
    c = collections.Counter()
    sub = collections.Counter()
    for k in need:
        for rec in grounds.get(k, []):
            c[(k[0], rec["kind"])] += 1
            if rec["kind"] == "a":
                sub[(k[0], rec["subtype"])] += 1
    for repo in [*REPOS, "both"]:

        def n(kind, repo=repo):
            return (
                c[("agenticseal", kind)] + c[("owlery", kind)]
                if repo == "both"
                else c[(repo, kind)]
            )

        print(
            repo,
            {kd: n(kd) for kd in ("a", "b", "c")},
            "total",
            sum(n(kd) for kd in "abc"),
        )
    print("(a) by what the defect stood in:", dict(sub))
    print("== Count 2b: numbered reasons by the kind of their first ground ==")
    c1 = collections.Counter(
        (k[0], grounds[k][0]["kind"]) for k in need if k in grounds
    )
    for repo in REPOS:
        print(repo, {kd: c1[(repo, kd)] for kd in ("a", "b", "c")})
    print("== Count 2c: withheld verdicts by the kinds their grounds hold ==")
    blk = collections.Counter()
    for r in rows:
        ks = set()
        for i in range(1, len(r["reasons"]) + 1):
            for rec in grounds.get(
                (r["repo"], r["item"].split("-")[0], r["vid"], i), []
            ):
                ks.add(rec["kind"])
        if r["reasons"]:
            blk[(r["repo"], "+".join(sorted(ks)) or "?")] += 1
    for (repo, ks), n_ in sorted(blk.items()):
        print(" ", repo, ks, n_)
    print(
        "== notes: grounds outside (a) whose withhold was followed by a change outside the records =="
    )
    for k in need:
        for rec in grounds.get(k, []):
            if rec.get("note"):
                print(
                    " ",
                    k[0],
                    k[1],
                    k[2],
                    f"#{k[3]}.{rec['sub']}",
                    rec["kind"],
                    "-",
                    rec["note"],
                )
    return 1 if (missing or extra) else 0


# exempt from entry_point: a measurement a person runs once by hand, printing ASCII counts
if __name__ == "__main__":
    sys.exit(main())
