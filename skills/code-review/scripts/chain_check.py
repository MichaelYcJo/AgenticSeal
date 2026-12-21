#!/usr/bin/env python3
"""chain-check — at the pull request, the records the declared parties owe
are in the tree and agree with HEAD.

Run by CI on every pull request (`.github/workflows/hygiene.yml`). It judges
the `agentory/threads/<id>/routing.md` naming the pull request's branch and every
one its own commits add or change. One that reached the branch inside another
pull request's squash was judged at that pull request and is named, not
judged (`carried_by`). The arms:

  file length   on every pull request, a declaration or none: the `File
                length` key of `agentory/config.json`, at the root
                `lib/optin.py#home_at` resolves, read by
                `lib/file_length.py` over HEAD's tree against the merge
                base, which holds every judgment of it; each counted file
                past the key's `limit` that its `exceptions` do not name is
                refused at its own path, a key that will not read is
                refused at the config, and each counted file the change
                grew past the key's `guide` and what the reader names as
                not read are notices (`file_lengths`), each printed where
                `Order:` below places it; no root, as a check in CI finds
                where the root is local, reads no key
  trailer       on every pull request, a declaration or none: each
                `IADD-Routing` or `AICD-Routing` trailer of the pull
                request's own commits names a work item a judged
                declaration names, or reads
                `no work item`, which is printed (`routing_trailers`); a
                commit with no such trailer is not judged
  declaration   the file parses as a routing declaration; one the pull
                request removed is accepted where its work item's directory
                stood at the merge base and is gone whole, which reads as a
                settle (`retired`), and none is judged where the tree the
                check reads has no top-level entry at the root's name,
                `lib/optin.py#HOME`, which the pull request moving the root
                to local mode leaves; that tree is HEAD, and the working tree
                under `--worktree`
  frame         `Planning | framer`: `frame/design.md` and `frame/plan.md`
                are committed, `frame/design.md` ends with the framer's mark,
                and every `Reframed` line under it names the framer
  rule changes  the `## Rule changes` section parses with
                `rule_changes.parse`, the one reader `settle` groups by, in
                the `frame/design.md` of each judged work item under either
                `Planning` answer, and, on a pull request that declares at
                least one work item, in every work item `frame/design.md` its
                own commits add or change (`edited_work_items`); a design with
                no such section, and a work item with no design, pass, and a
                heading near `## Rule changes` outside the section is another
                section; in a section that parses, each `check:` line inside
                an `add` or `change` `to` is read by
                `skills/settle/scripts/rules.py`, the reader `agentic rules
                --check` uses, and a line it refuses is refused at its line in
                the design (`check_lines_in`); a `from` is read for no check
                line; and against each operation, the
                string constants of the tracked tests under `tests/` and the
                rule documents are read from the working tree, to name its
                test pins and copies (`pins_and_copies_in`)
  records       `Review | through the review chain`: `trail/rounds/` holds at least
                one `round-N.md`; each reads whole through
                `lib/fields.py`, its blocks placed by its `## Findings`
                section and finding headings (`round_read`), and every
                finding has a close block; a `fixed` commit is on the branch
                and touches a path its finding's or its close's `location:`
                line names; every `fixed` or `rejected` finding
                is named by the next record's `confirms:`, `reopens:` or
                `regression:` lines, and no `rejected` one stands in the
                last record; a `fixed` one stands there where its own
                `location:` names a place in the work item's own records
                (`located_in_records`) and its commit touched them alone
                (`records_only`), or where the commits after the last
                record's `target:` are small by count by
                `lib/small_change.py`, the `Small change` key's reader, and
                the newest verdict block of `inspection.md` names it on a
                `confirms:` line, the inspector being its reader; until
                that line stands the finding is named in the words of
                `CONFIRMATION_OWED`, and a `confirms:` line naming no
                `fixed` finding of the last record is refused at its line;
                the last record's `target:` commit is HEAD, or every commit
                after it touches only the work item's own directory, or the
                commits after it are small by count (`records`), and no merge
                commit after it that HEAD holds and the base does not
                changed in its resolution a path outside the work item's
                own directory, or cannot be read, as `lib/merge_resolution.py`
                reads one (`merge_owing`); a git command of that reading that
                exits non-zero is refused as not read, naming git's line
                (`follows`, `FAILED`); and under
                `--worktree` alone, a chain of findings joined by `reopens:`
                or `recurs:` lines that reaches its third finding is a
                notice at the record and heading of each finding that ends
                such a chain (`lib/finding_chain.py#notices`), which
                refuses nothing and which the orchestrator reads before a
                round's fix pass (`skills/code-review/orchestration.md`
                *Orchestrator: the run ends with a verifying round*)
  original      where git carries `agentory/parity.json` at HEAD and the pull
                request changes a path outside the document roots
                `lib/gate.py#touches_code` reads: the config's `Baseline
                commit` key names a SHA (`lib/config.py#baseline_commit`),
                and one `original:` line naming it stands in the round block
                of every round record under `Review | through the review
                chain`, and in
                the newest verdict block of `inspection.md` under `Review |
                straight to the PR` (`originals_of`, `inspection_original`)
  broad gate    the last run block of `trail/gate.md`, the newest run, read
                through `lib/fields.py`, is HEAD, or every commit after
                it touches only the work item's own directory; a record with
                no run block, or with a line the reader refuses, fails, and
                so does a git command of that reading that exits non-zero.
                Where `agentory/config.json` declares `Broad gate check`
                (`lib/broad_gate_check.py`), the arm opens no `trail/gate.md`
                and refuses none, whatever it holds, and prints one notice
                naming the key and the check, under `--inspecting` too: the
                check runs the broad gate on the pull request's head beside
                this one, so this check cannot read its result, and
                `agentic pr-wait` and `agentic pr-merge` read it. A key that
                will not read is refused at `agentory/config.json`
  inspection     the last verdict block of `inspection.md`, the newest run of
                the inspector, read through `lib/fields.py`, names HEAD,
                or every commit after it touches only the closing records
                and every merge commit after it changed only those in its
                resolution, as `lib/merge_resolution.py` reads one
                (`follows_inspection`), and its `Verdict:` reads `cleared`;
                an inspection with no verdict block, or with a line the
                reader refuses, fails, and a merge whose resolution cannot
                be read is refused as one that changed another path, and a
                git command of that reading that exits non-zero as not
                cleared
  body          where the event payload holds `pull_request.body`, that
                body is what `agentic pr-body` composes at HEAD for the one
                judged work item that is not retired: its first part, the
                `pr.<lang>.md` and `pr.md` the two language keys ask for,
                the heading, the inspection mark where the `Pull request inspection mark`
                key and the inspection, read against `--baseline` as the
                inspection arm reads it, give one, the records' copy, a
                link to each file git carries under the work item's
                `screenshots/` at HEAD, and, where the work item holds a
                round record, the drawing of its ended steps, compared through
                `pr_body.py#compared`, the function `agentic
                pr-body --check` calls; each differing line is refused on
                the work item's directory naming the body's line, and for a
                screenshot's link the file by its path, and for a line of
                the drawing that it is a line `agentic path` draws, and a
                record that function refuses at its line, or by its path
                for a line of the drawing's list, the root's
                `config.json` lacking a language key among them; a payload with no
                body, `--worktree`, and a pull request carrying more than
                one judged work item holding `pr.md`, or several none of
                which holds one, name the body as not read (`body`)

A ready pull request fails on any of them. A draft, or a run that observed no
pull request, prints the same lines and exits 0. A run under `--inspecting`
reads no pull request's state and judges as at a ready pull request, but for
the arms *Usage* names.
`docs/checks/the-pull-request-check.md` *What the check reads at the pull request* states the rules these arms hold,
and `docs/forms/the-round-record.md` *The round record* and
`docs/forms/the-inspection.md` *The inspection* the records they read.

In a round record, `inspection.md` and `trail/gate.md` a field stands in an
`aicd` block, every line of which parses or is refused at its line, and a
line outside every block is prose to every arm. A fence like the block's and
not it, and a file under `trail/rounds/` that is no `round-N.md`, are not
read; the check names each (`blocks_of`, `unread`) and decides nothing on
it. What such a fence meant is the judgment of the agent that reads the
record. The same holds for each line `rule_changes.parse` names in a design
the rule-changes arm reads, a heading near `## Rule changes` among them
(`rule_changes_read`), for each line of an `add` or `change` `to` that
`rules.py` names as opening like a check line and not being one
(`check_lines_in`), and for what the pin and copy reading could not read:
a listing git could not make, a test file under `tests/` it could not
open, decode or parse, a rule document it could not open or decode, and
the section a `remove` with no `from` takes out where neither the working
tree nor the merge base with the base branch holds its document and its
heading once. A design's operation that takes a
test's string constant of four words or more out of the policy root, and
an `add` or `change` `to` that shares a run of 15 words with another rule
document as the design's `add`, `change` and `remove` operations all leave
it, read as
`tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads one, are
named as notices at their lines in the design and refuse nothing
(`pins_and_copies_in`): whether a named pin or copy is a finding is the
proofer's judgment at review.

Usage:
  chain_check.py --baseline <ref> [--root DIR] [--worktree] [--inspecting]

`--worktree` reads the records from the working tree instead of HEAD, for a
check before the commit; CI never passes it. `--inspecting` is the broad gate's
own run, in the preflight and in the broad run, before it writes
`trail/gate.md` and the inspector `inspection.md`. Those two arms, the
inspection's `original:` line, the records arm's inspector's confirmation
owed and its refusal of a `confirms:` line, and the body arm, whose
inspection mark stands on that inspection, print and do not fail. The run
asks neither the event payload nor `gh` for the pull request's state, and
judges every other arm as at a ready pull request.

Order: the lines print in the order `agentic gate` quotes them, its quote of
a failing chain arm being the first lines of stdout followed by stderr
(`gate_check.py#Check.first_lines`): the line naming how the run was judged
and, under `--worktree`, the line saying so; every refusal, the file-length
arm's first and then the other arms' in the order they run; where the run
ends with exit 2, its reason, on stderr; and last every notice the run
prints, on stdout where it ends with 0 or 1 and on stderr after the reason
where it ends with 2 or an arm raises, in the order the arms produced them
with the file-length arm's last, the records arm's notice of a chain that
reached its third finding among them under `--worktree` and in the order of
the rounds; an arm that raises ends the run with exit 1,
its traceback printed on stderr as the reason. No notice stands before a
refusal or a reason, so the quote holds what failed the arm whatever number
of notices the run prints.

Exit: 0 nothing to refuse · 1 a refusal, each named `path:line  why` (a
GitHub annotation in CI) · 2 the check could not run, a reader that will not
load among the causes, and a git command that could not start or did not
finish within `lib/gitcmd.py#TIMEOUT`, named in one line on stderr. A `gh`
that did not answer where no event payload exists reads as a pull request
whose state is unknown. A line or a file the check did not read is printed
`path:line  not read: <why>`, a notice annotation in CI and never an error,
and changes no exit code.
"""

import argparse
import collections
import fnmatch
import json
import os
import posixpath
import re
import sys
import traceback

if __name__ == "__main__":
    # Before the readers load below: a refusal printed at import must not
    # meet a console's code page.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")
# The modules this check reads, each as `lib/sibling.py#load` names it.
# `lib/lines.py` is the reader of a record's lines, and
# `skills/settle/scripts/rule_changes.py` the one reader of a design's
# `## Rule changes`.
READER = "lib/lines.py"
ROUTING = "lib/routing.py"
FIELDS_READER = "lib/fields.py"
RULE_CHANGES_READER = "skills/settle/scripts/rule_changes.py"
# `lib/file_length.py`, the one reader of the `File length` key and of the
# line counts of the files it names, which the file-length arm prints.
FILE_LENGTH_READER = "lib/file_length.py"
# `lib/broad_gate_check.py`, the one reader of the `Broad gate check` key,
# which the broad gate arm asks before it asks for a gate record.
BROAD_GATE_CHECK_READER = "lib/broad_gate_check.py"
# `lib/small_change.py`, the one reader of the `Small change` key and of the
# count of the commits after the last round record, which the records arm
# judges a last pass by.
SMALL_CHANGE_READER = "lib/small_change.py"
# `lib/finding_chain.py`, the one reader of the chain of findings the
# `reopens:` and `recurs:` lines of a work item's records join, whose notice
# the records arm prints under `--worktree` (`records`).
FINDING_CHAIN_READER = "lib/finding_chain.py"
# `lib/merge_resolution.py`, the one reading of what a merge commit's
# resolution changed, which the inspection's readers take for each merge
# after the inspection's commit (`follows_inspection`).
MERGE_RESOLUTION_READER = "lib/merge_resolution.py"
# `skills/settle/scripts/rules.py`, the one reader of a `check:` line, which
# `agentic rules --check` runs over the rule files. A user's CI clones the plugin
# whole, so it stands here there too (`templates/setup/hygiene.yml`).
CHECK_LINES_READER = "skills/settle/scripts/rules.py"

# A round record's fields stand in `aicd` blocks, and `lib/fields.py`
# is the one spelling of their grammar. What this file holds is where
# a block stands, which turns on headings that module does not read: the one
# `## Findings` section, and a finding's `### <n>. <symptom>` heading in it,
# whose number names the finding across rounds.
FINDINGS_HEADING = "## Findings"
FINDING_LEVEL = 3
FINDING_HEADING = re.compile(r"### (?P<number>[1-9][0-9]*)\. .+")
ROUND_TEMPLATE = "templates/records/sdd-round.md"
# One finding as `round_read` reads it: the line of its close's `verdict:`,
# or of its heading where it has no close, its heading and the heading's
# number, the verdict, the paths of its finding's and its close's
# `location:`, its `regression:` reference and its `reopens:` reference,
# each with that line's number, where it has one, the line of its heading,
# the paths of its finding's `location:` alone, and its `recurs:` reference
# with that line's number, where it has one. `paths` is where the
# defect shows and where the fix went, which the pull-request check reads;
# `located` is where the defect shows, which a count of findings by place
# reads (`.github/scripts/finding_counts.py`), and which the records arm
# reads for whether the inspector is a last `fixed`'s reader
# (`located_in_records`). `recurs` names an earlier finding and no close,
# which `channel` reads.
Finding = collections.namedtuple(
    "Finding",
    "line heading number verdict paths regression regression_line reopens "
    "reopens_line heading_line located recurs recurs_line",
)
# One record as `channel` reads it: its path and number, its findings, the
# numbers of every `### <n>. ` heading it holds, its `confirms:` references,
# and the commit its round block's `target:` names.
Round = collections.namedtuple("Round", "path number findings held confirms target")
# One record as `round_read` reads it: its findings, its errors, its round
# block, the numbers of its finding headings, its `confirms:` references,
# its `## Findings` section and each finding's span in it, the blocks
# outside every finding, and the blocks of each finding's span by index.
Parsed = collections.namedtuple(
    "Parsed", "findings errors round held confirms section spans outside inside"
)
# The verdict words the check decides on: a finding with no close block is
# `open`, which fails a ready pull request; `fixed` and `rejected` owe the
# next round a reference, `deferred` owes nothing. What follows each is the
# close block's `verdict:` shape's.
OPEN = "open"
FIXED = "fixed"
REJECTED = "rejected"
DEFERRED = "deferred"
DASH = chr(0x2014)
ISSUE_RE = re.compile(r"#(\d+)")

MARK_RE = re.compile(r"^Framed\s+(.+?)\s+by\s+(.+?),\s+before the build\.$")
# Of the mark and each `Reframed` line the frame arm compares who alone with
# `Planning`, and reads neither the date nor the round.
REFRAME_RE = re.compile(r"^Reframed\s+(.+?)\s+by\s+(.+?),\s+after round\s+(.+?)\.$")

VERIFYING_ROUND = "a verifying round is owed"
CONFIRMATION_OWED = "the inspector's confirmation is owed"
INSPECTING = "--inspecting"
UNSEEN_SAYS = (
    "the pull request's state is unknown, and it is not judged as a ready "
    "pull request; CI judges it from GitHub's payload"
)
GH_DRAFT = ("pr", "view", "--json", "isDraft")
NO_PAYLOAD = "no pull-request event payload"
REGULAR = ("100644", "100755")
# A squash merge on GitHub: the server commits it, and the subject ends with
# the number of the pull request it carried, as `lib/closing.py#MERGED_PR`
# reads it (`carried_by`).
SQUASH_COMMITTER = "noreply@github.com"
CARRIED_SAYS = (
    "judged at its own pull request: {sha} `{subject}` squashed it onto this branch"
)


def section_end(lines, start):
    """The index of the line that ends the section opened at `start`: the
    first heading of its level or shallower, else `len(lines)`."""
    level = SHARED_READER.heading_level(lines[start]) or 1
    for i in range(start + 1, len(lines)):
        found = SHARED_READER.heading_level(lines[i])
        if found is not None and found <= level:
            return i
    return len(lines)


# `lib/sibling.py` loads every other module this check reads. Where it is
# absent, the refusal is its own sentence about itself, spelt here because
# the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

# Loaded once, here, and read through this name by every function of this
# check that reads a record's lines, and by `pr_body.py`, which reads lines
# itself. An absent file is `lib/sibling.py#load`'s sentence and exit 2. As a
# command, a reader that raises while it loads ends the run at exit 2
# naming the error; imported, the error is raised and the importer decides
# what a check that cannot read a record means to it.
try:
    SHARED_READER = sibling.load(READER)
    # `lib/blocks.py`, the one split of a text into GFM lines.
    BLOCKS = sibling.load("lib/blocks.py")
    # `lib/fields.py`, the one reader of a record's `aicd` blocks.
    FIELDS = sibling.load(FIELDS_READER)
    # `lib/broad_gate_check.py`, the one reader of the `Broad gate check` key.
    BROAD_CHECK = sibling.load(BROAD_GATE_CHECK_READER)
    # `lib/gitcmd.py`, which starts every git and `gh` command this check
    # runs and spells a path as git does.
    GITCMD = sibling.load("lib/gitcmd.py")
    # `lib/optin.py`, which finds the repository and its `agentory/` root.
    OPTIN = sibling.load("lib/optin.py")
    # `lib/console.py`, whose `annotate` prints a line about a file.
    CONSOLE = sibling.load("lib/console.py")
    # `lib/closing.py`, whose `MERGED_PR` reads the pull request a squash
    # subject names.
    CLOSING = sibling.load("lib/closing.py")
except (OSError, SyntaxError, ImportError) as _exc:
    if __name__ != "__main__":
        raise
    print(f"chain-check: the shared reader would not load ({_exc})", file=sys.stderr)
    raise SystemExit(2) from None

# The closing records, by their paths under the work item's directory,
# `lib/optin.py`'s `GATE`, `INSPECTION` and `PR`, and each file directly in that
# directory matching `PR_TRANSLATED`: the orchestrator's run writes the gate's
# record, the inspector the inspection, and the orchestrator the body's first
# part after the verdict, as a report no party clears. They are the only files
# that may follow the commit the inspection names, since the inspector audited
# everything else on the branch.
CLOSING_RECORDS = (OPTIN.GATE, OPTIN.INSPECTION, OPTIN.PR)
CLOSING_PATTERN = OPTIN.PR_TRANSLATED
INSPECTING_SAYS = (
    f"{INSPECTING}: `{OPTIN.GATE}` is the file this run writes and "
    f"`{OPTIN.INSPECTION}` the one the inspector writes after it, so their arms "
    "print and do not fail"
)
# The first line of an `--inspecting` run, printed in place of the state line:
# the broad gate's run precedes the ready pull request CI judges, so it is
# judged as one, and neither the payload nor `gh` is asked for the state.
INSPECTING_JUDGED_SAYS = (
    f"`{INSPECTING}`: the broad gate's own run, judged as a ready pull request "
    "whatever the pull request's state, which it does not read"
)

# What the check prints of a file it did not read. `main` prints it as a
# notice, `path:line  not read: <why>` and a notice annotation in CI, and it
# changes no exit code; a fence like an `aicd` block and not one is named in
# `lib/fields.py`'s words (`blocks_of`).
UNREAD_FILE = (
    "not read: `{name}` is no `round-N.md`, so the check read nothing of it "
    "and judged the work item on the records it did read"
)
# What the records arm refuses of where a round record's blocks stand. A
# refusal in a finding is led by its heading.
NO_ROUND_BLOCK = (
    "no round block: since #1198 a round record's fields stand in `aicd` "
    "blocks, its `target:` line in the round block outside every finding, as "
    f"`{ROUND_TEMPLATE}` shows; a record written before then is rewritten "
    "into blocks with its verdicts unchanged"
)
SECOND_ROUND = "a second round block: a round record holds one, outside every finding"
NO_FINDINGS = (
    f"no `{FINDINGS_HEADING}` section: a round record holds one, with a "
    "`### <n>. <symptom>` section in it for each finding"
)
TWO_FINDINGS = f"a second `{FINDINGS_HEADING}` section; a round record holds one"
NO_NUMBER = (
    "no number: a finding's heading reads `### <n>. <symptom>`, and a later "
    "round names it by that `n`"
)
SECOND_NUMBER = (
    "a second finding numbered {number}: a later round's `round-<N>#{number}` "
    "would name both"
)
NO_FINDING_BLOCK = (
    "no finding block: under its heading a finding holds one `aicd` block "
    f"opening with `severity:`, as `{ROUND_TEMPLATE}` shows"
)
SECOND_BLOCK = "a second {kind} block: a finding holds one"
INSIDE = "a {kind} block inside a finding: it stands outside every finding"
OUTSIDE = (
    "a {kind} block outside every finding: it stands in its finding's "
    f"`### <n>. <symptom>` section of `{FINDINGS_HEADING}`"
)
OPEN_SAYS = (
    "no close block, so the finding is open: the fix pass appends one after "
    "its paste-ready fix, opening with `verdict:` and reading "
    "`fixed <commit>`, `rejected` or `deferred <home>`"
)


def git(root, *args):
    """`git -C root <args>`'s stdout, or None where git exited non-zero.
    `lib/gitcmd.py#Unrun` where git did not answer, which `main` reads."""
    r = GITCMD.git(root, *args)
    return r.stdout if r.returncode == 0 else None


# Set once by `main`: read the records from the working tree, not HEAD.
WORKTREE = False


NO_BLOB = re.compile(r"^0+$")


def changed(root, base):
    """`(paths, moved)` this pull request adds, changes or deletes, or None.

    Every path the diff `base...HEAD` names, read with `--no-renames`: the
    check reads declarations, not file identity, so a deleted declaration
    is never paired away with a similar added one. `moved` is both names of
    every exact move — a deleted file whose bytes an added file of the same
    name carries — which is what moving the records root does to every
    declaration at once. Under `WORKTREE` the diff is against the working
    tree and untracked files count as added."""
    if WORKTREE:
        fork = git(root, "merge-base", base, "HEAD")
        if fork is None:
            return None
        out = git(
            root, "diff", "--raw", "-z", "--no-renames", "--no-abbrev", fork.strip()
        )
        untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z")
        if out is None or untracked is None:
            return None
        out += "".join(f":0 0 0 0 A\0{p}\0" for p in untracked.split("\0") if p)
    else:
        out = git(
            root, "diff", "--raw", "-z", "--no-renames", "--no-abbrev", f"{base}...HEAD"
        )
    if out is None:
        return None
    fields = out.split("\0")
    paths, deleted, added = [], {}, []
    for i in range(0, len(fields) - 1, 2):
        meta = fields[i].split()
        if len(meta) < 5:
            continue
        path = fields[i + 1]
        paths.append(path)
        if meta[4] == "D":
            deleted.setdefault(os.path.basename(path), {})[meta[2]] = path
        elif meta[4] == "A":
            added.append((path, meta[3]))
    moved = set()
    for path, blob in added:
        same_name = deleted.get(os.path.basename(path))
        if not same_name:
            continue
        if NO_BLOB.match(blob):
            hashed = git(root, "hash-object", "--", path)
            blob = hashed.strip() if hashed else blob
        if blob in same_name:
            moved.update((path, same_name[blob]))
    return paths, moved


def changed_routing(paths, moved, work_items):
    """The routing declarations among `paths` that were not only moved."""
    name = sibling.load(ROUTING).FILENAME
    return sorted(
        p
        for p in paths
        if p.startswith(f"{work_items}/")
        and os.path.basename(p) == name
        and p not in moved
    )


def carried_by(root, base, rel):
    """`(commit, subject)` of the squash that carried `rel` onto this branch
    for another pull request, or None where this pull request's own commits
    changed it.

    A declaration is judged at the pull request that carries it. Where every
    commit after `base` touching `rel` is a squash merge GitHub committed —
    committer `noreply@github.com`, subject ending `(#N)` — the declaration
    reached this branch inside that pull request, which judged it; the newest
    such commit is returned. Any other commit, an uncommitted change under
    `WORKTREE`, no commit at all, or a git that exits non-zero leaves it
    this pull request's."""
    if WORKTREE:
        dirty = git(root, "status", "--porcelain", "--", rel)
        if dirty is None or dirty.strip():
            return None
    out = git(
        root,
        "log",
        "--no-merges",
        "-z",
        "--format=%H%x1f%ce%x1f%s",
        f"{base}..HEAD",
        "--",
        rel,
    )
    commits = [e.split("\x1f") for e in (out or "").split("\0") if e.strip()]
    if not commits:
        return None
    for entry in commits:
        if (
            len(entry) != 3
            or entry[1].strip().lower() != SQUASH_COMMITTER
            or not CLOSING.MERGED_PR.search(entry[2].strip())
        ):
            return None
    return commits[0][0].strip(), commits[0][2].strip()


def tracked_files(root, where):
    """The regular files git carries directly in `where` at HEAD, by name."""
    out = git(root, "ls-tree", "-z", "HEAD", "--", f"{where}/")
    if out is None:
        return []
    names = []
    for entry in out.split("\0"):
        if not entry:
            continue
        meta, _, path = entry.partition("\t")
        parts = meta.split()
        if len(parts) >= 3 and parts[0] in REGULAR:
            names.append(os.path.basename(path))
    return names


def worktree_files(root, where):
    """The regular files directly in `where` on disk, symbolic links excluded."""
    base = os.path.join(root, *where.split("/"))
    try:
        names = os.listdir(base)
    except OSError:
        return []
    return [
        n
        for n in names
        if os.path.isfile(os.path.join(base, n))
        and not os.path.islink(os.path.join(base, n))
    ]


def read_record(root, rel):
    """The file as git carries it at HEAD, or on disk under `WORKTREE`; None
    where there is none."""
    if WORKTREE:
        try:
            with open(
                os.path.join(root, *rel.split("/")), encoding="utf-8", errors="replace"
            ) as f:
                return f.read()
        except OSError:
            return None
    return git(root, "show", f"HEAD:{rel}")


def rounds_listed(routing, root, item):
    """`(the round records, the other files)` directly under
    `<item>/trail/rounds/`, as git carries them: the records are the names
    `routing.round_number` reads, lowest round first, and the others every
    other name, sorted."""
    where = f"{item}/{routing.ROUNDS_DIR}"
    listed = worktree_files(root, where) if WORKTREE else tracked_files(root, where)
    found, others = [], []
    for name in listed:
        number = routing.round_number(name)
        if number is None:
            others.append(f"{where}/{name}")
        else:
            found.append((number, f"{where}/{name}"))
    return [rel for _, rel in sorted(found)], sorted(others)


def round_records(routing, root, item):
    """`<item>/trail/rounds/round-N.md` git carries, lowest round first."""
    return rounds_listed(routing, root, item)[0]


def unread(routing, root, item, chained):
    """[(path, line, why)] for what the check did not read of a work item:
    under `chained`, each file under `trail/rounds/` that is no
    `round-N.md` (`UNREAD_FILE`) and each fence of a round record like a
    `aicd` block and not one (`blocks_of`). `main` prints them as notices;
    such a fence of `inspection.md` or `trail/gate.md` is named by
    `inspection` and `broad_gate`."""
    found = []
    if chained:
        records, others = rounds_listed(routing, root, item)
        found += [
            (rel, 0, UNREAD_FILE.format(name=rel.rsplit("/", 1)[-1])) for rel in others
        ]
        for rel in records:
            blocks_of(rel, read_record(root, rel) or "", FIELDS.ROUND_RECORD, found)
    return found


def event_payload_present():
    """True where `GITHUB_EVENT_PATH` names a file."""
    path = os.environ.get("GITHUB_EVENT_PATH")
    return bool(path) and os.path.exists(path)


def pull_request_state(root=None):
    """(`draft` | `ready` | `unknown`, where that was read from).

    The event payload GitHub writes is the answer wherever it exists; with
    none, `gh pr view` is asked in `root`. A payload that cannot answer is
    `unknown`, which `main` judges as ready, so a harness fault is never the
    quiet way past the check."""
    path = os.environ.get("GITHUB_EVENT_PATH")
    if not path or not os.path.exists(path):
        if root is None:
            return "unknown", NO_PAYLOAD
        return pull_request_from_gh(root)
    try:
        with open(path, encoding="utf-8") as f:
            event = json.load(f)
    except (OSError, ValueError) as exc:
        return "unknown", f"the event payload would not read ({exc})"
    pr = event.get("pull_request")
    if not isinstance(pr, dict) or "draft" not in pr:
        return "unknown", "the event payload names no pull request"
    if not isinstance(pr["draft"], bool):
        return "unknown", (
            f"the event payload's `draft` is {type(pr['draft']).__name__}, "
            "not a boolean"
        )
    return ("draft" if pr["draft"] else "ready"), path


def pull_request_body():
    """`(text, where)`: the pull request's body from the event payload
    GitHub writes, the file `pull_request_state` reads the draft state from,
    and that file's path; or `(None, why)`, a clause saying why there is no
    body to read. GitHub sends `null` for an empty body, which reads as
    `""`."""
    path = os.environ.get("GITHUB_EVENT_PATH")
    if not path or not os.path.exists(path):
        return None, f"there is {NO_PAYLOAD}"
    try:
        with open(path, encoding="utf-8") as f:
            event = json.load(f)
    except (OSError, ValueError) as exc:
        return None, f"the event payload would not read ({exc})"
    pr = event.get("pull_request") if isinstance(event, dict) else None
    if not isinstance(pr, dict) or "body" not in pr:
        return None, "the event payload holds no `pull_request.body`"
    text = pr["body"]
    if text is None:
        return "", path
    if not isinstance(text, str):
        return None, f"the event payload's `body` is {type(text).__name__}, not text"
    return text, path


def pull_request_from_gh(root):
    """(`draft` | `ready` | `unknown`, where) from `gh pr view --json isDraft`.
    A `gh` that did not answer, `lib/gitcmd.py#Unrun`, is `unknown` with
    the runner's line."""
    try:
        r = GITCMD.gh(*GH_DRAFT, root=root)
    except GITCMD.Unrun as unrun:
        return "unknown", f"{NO_PAYLOAD}, and {unrun.line}"
    if r.returncode != 0:
        said = (r.stderr or r.stdout or "").strip().partition("\n")[0].strip()
        return "unknown", (
            f"{NO_PAYLOAD}, and `gh pr view` exited {r.returncode}"
            + (f": {said}" if said else "")
        )
    try:
        answer = json.loads(r.stdout)
    except ValueError:
        answer = None
    draft = answer.get("isDraft") if isinstance(answer, dict) else None
    if not isinstance(draft, bool):
        return "unknown", (
            f"{NO_PAYLOAD}, and `gh pr view` did not say whether the pull "
            "request is a draft"
        )
    return ("draft" if draft else "ready"), "`gh pr view --json isDraft`"


def reference(found):
    """`(round, finding or None)` from a reference's match."""
    number = found["finding"]
    return int(found["round"]), int(number) if number else None


def issue_of(home):
    """N where a deferral's home is exactly `#N`, else None."""
    found = ISSUE_RE.fullmatch(home or "")
    return int(found.group(1)) if found else None


def location_paths(value):
    """The paths one `location:` value names, in order: each backticked
    item to its first `:`, which the value's shape keeps out of a path. The
    value is one `lib/fields.py` already matched whole."""
    return [item.strip("`").split(":")[0] for item in value.split(", ")]


def sections_of(lines, heading):
    """The index of every heading of already-`readable` lines that reads
    HEADING."""
    return [i for i, said in SHARED_READER.headings(lines) if said.strip() == heading]


def finding_spans(lines):
    """`((start, end), [(first, stop)], error)` for the one `## Findings`
    section of already-`readable` lines: where it stands, and each `### `
    section in it, from its heading to the next. `error` is the refusal for
    a record with no such section or with two, and the spans are then
    empty."""
    starts = sections_of(lines, FINDINGS_HEADING)
    if not starts:
        return None, [], (0, NO_FINDINGS)
    if len(starts) > 1:
        return None, [], (starts[1] + 1, TWO_FINDINGS)
    start = starts[0]
    end = section_end(lines, start)
    heads = [
        i
        for i in range(start + 1, end)
        if SHARED_READER.heading_level(lines[i]) == FINDING_LEVEL
    ]
    return (start, end), list(zip(heads, [*heads[1:], end])), None


def finding_number(heading):
    """The `n` of a finding heading that reads `### <n>. <symptom>`, or
    None."""
    found = FINDING_HEADING.fullmatch(heading)
    return int(found["number"]) if found else None


# The refusals `lib/fields.py` makes of a line outside every block. A
# refusal of a block's line leaves the finding holding it unread, and these
# do not; the last two hide every block below their line.
HIDING = (FIELDS.UNCLOSED, FIELDS.UNSURE)
NOT_A_BLOCK_LINE = (FIELDS.COMMENT_LINE, *HIDING)


def round_read(text, rel):
    """`Parsed` for one round record: its `aicd` blocks read through
    `lib/fields.py`, placed by its headings, read once.

    Every line that module refuses is an error at its line, led by the
    finding's heading where it stands in one. The one `## Findings` section
    is split at its `### ` headings: a heading that is not `### <n>.
    <symptom>`, or whose number an earlier heading carries, is refused at the
    heading, and `finding_of` reads the rest. A round or confirmation block
    inside a finding, and a finding or close block outside every finding,
    are refused at their opener, and so is a second round block. A record
    with no round block, where nothing else was refused, is refused with
    `NO_ROUND_BLOCK` alone and read no further: it is a record of an older
    shape, or one written past the template. A finding with an error is not
    in the list, nor one holding a block line the reader refused or a block
    out of its place. Below a fence that never closes, or one the walk could
    not place, no block is read: a finding reaching it is read for the
    blocks above it, and what it lacks is not refused again."""
    lines = SHARED_READER.readable(text or "")
    read = FIELDS.read(text or "", FIELDS.ROUND_RECORD)
    section, spans, error = finding_spans(lines)
    held = {finding_number(lines[first].strip()) for first, _stop in spans}
    held.discard(None)

    def span_of(line):
        """The index of the span holding 1-based LINE, or None."""
        return next(
            (k for k, (first, stop) in enumerate(spans) if first < line - 1 < stop),
            None,
        )

    def led(k, why):
        return f"{lines[spans[k][0]].strip()} {DASH} {why}"

    errors, spoilt = [], set()
    for line, why in read.refusals:
        k = span_of(line)
        if k is not None and why not in NOT_A_BLOCK_LINE:
            spoilt.add(k)
            why = led(k, why)
        errors.append((rel, line, why))
    # Below a fence that never closes, which a renderer runs to the end of
    # the file, or one the walk could not place, no block is read.
    blind = min((line for line, why in read.refusals if why in HIDING), default=None)
    outside, inside, rounds, confirms = [], {k: [] for k in range(len(spans))}, [], []
    for block in read.blocks:
        if blind is not None and block.line > blind:
            continue
        k = span_of(block.line)
        in_finding = block.kind in (FIELDS.FINDING_BLOCK, FIELDS.CLOSE_BLOCK)
        if k is None and in_finding:
            errors.append((rel, block.line, OUTSIDE.format(kind=block.kind.name)))
        elif k is not None and not in_finding:
            spoilt.add(k)
            said = INSIDE.format(kind=block.kind.name)
            errors.append((rel, block.line, led(k, said)))
        elif k is not None:
            inside[k].append(block)
        else:
            outside.append(block)
            if block.kind is FIELDS.ROUND_BLOCK:
                rounds.append(block)
            else:
                said = block.fields[FIELDS.CONFIRMS]
                confirms.append((said.line, reference(said.match)))
    if not rounds and not errors:
        return Parsed(
            [],
            [(rel, 0, NO_ROUND_BLOCK)],
            None,
            held,
            [],
            section,
            spans,
            outside,
            inside,
        )
    errors += [(rel, extra.line, SECOND_ROUND) for extra in rounds[1:]]
    if error:
        errors.append((rel, *error))
    found, numbers = [], set()
    for k, (first, stop) in enumerate(spans):
        heading = lines[first].strip()
        number = finding_number(heading)
        if number is None or number in numbers:
            said = NO_NUMBER if number is None else SECOND_NUMBER.format(number=number)
            errors.append((rel, first + 1, led(k, said)))
            continue
        numbers.add(number)
        if k in spoilt:
            continue
        finding, said = finding_of(rel, heading, number, first, inside[k])
        if blind is None or blind > stop:
            errors.extend(said)
        if finding is not None:
            found.append(finding)
    errors.sort(key=lambda error: error[1])
    round_block = rounds[0] if rounds else None
    return Parsed(
        found, errors, round_block, held, confirms, section, spans, outside, inside
    )


def finding_of(rel, heading, number, first, blocks):
    """`(Finding or None, errors)` for the finding numbered NUMBER whose
    HEADING stands at index FIRST, from BLOCKS, its section's finding and
    close blocks in order: a section with no finding block is refused at
    the heading, and a second finding or close block at its opener. The
    verdict is its close block's, `(OPEN, None)` where it has none, its
    `located` is its finding block's `location:` paths in the order written,
    and its `paths` are those followed by its close block's."""
    finds = [b for b in blocks if b.kind is FIELDS.FINDING_BLOCK]
    closes = [b for b in blocks if b.kind is FIELDS.CLOSE_BLOCK]
    lead = f"{heading} {DASH} "
    errors = [
        (rel, b.line, lead + SECOND_BLOCK.format(kind=b.kind.name))
        for b in (*finds[1:], *closes[1:])
    ]
    if not finds:
        errors.append((rel, first + 1, lead + NO_FINDING_BLOCK))
    if errors:
        return None, sorted(errors, key=lambda error: error[1])
    said = finds[0].fields
    located = location_paths(said[FIELDS.LOCATION].value)
    paths = list(located)
    if closes:
        closed = closes[0].fields
        verdict = closed[FIELDS.VERDICT]
        word = verdict.value.split(" ", 1)[0]
        kind = (word, verdict.match["commit"] or verdict.match["home"])
        line = verdict.line
        if FIELDS.LOCATION in closed:
            paths += location_paths(closed[FIELDS.LOCATION].value)
    else:
        kind, line = (OPEN, None), first + 1
    regression, reopens = said.get(FIELDS.REGRESSION), said.get(FIELDS.REOPENS)
    recurs = said.get(FIELDS.RECURS)
    return (
        Finding(
            line,
            heading,
            number,
            kind,
            paths,
            reference(regression.match) if regression else None,
            regression.line if regression else None,
            reference(reopens.match) if reopens else None,
            reopens.line if reopens else None,
            first + 1,
            located,
            reference(recurs.match) if recurs else None,
            recurs.line if recurs else None,
        ),
        [],
    )


def record_findings(text, rel):
    """`(findings, errors)` of one round record through `round_read`: the
    one reader the arm, the panel and the release mark read a record
    through, so a comment line, a fence that hides blocks, or a record
    naming no commit it reviewed, fails closed for each of them."""
    parsed = round_read(text, rel)
    return parsed.findings, parsed.errors


def round_of(text, rel, number):
    """`(Round, errors)` for one record through `round_read`: its findings,
    the number of every `### <n>. ` heading of its `## Findings`, read or
    refused, so a reference to a refused finding still names one it holds,
    its `confirms:` references, and its round block's commit. A record
    whose round block was refused, or holds none, has no target."""
    parsed = round_read(text, rel)
    block = parsed.round
    target = block.fields[FIELDS.TARGET].match["commit"] if block else None
    read = Round(rel, number, parsed.findings, parsed.held, parsed.confirms, target)
    return read, parsed.errors


def channel(rounds, read_at_head=lambda finding: False, count=""):
    """[(path, line, problem)] for what one round owes the next, over an
    item's records in number order.

    Every reference a record writes — a `confirms:` line, a `reopens:` line,
    a `regression:` line, a `recurs:` line — names an earlier record of the
    item and, where it names a finding, one that record holds; the first
    record writes none. Every finding of a record at `fixed <commit>` or
    `rejected` is named by the next record's `confirms:`, `reopens:` or
    `regression:` lines, or refused at its own heading: a `recurs:` line
    says where a new defect stands, and names no close. A `rejected` finding
    of the last record, and
    a `fixed` one `read_at_head` does not pass, is refused as owing a
    verifying round, since nothing after it read the fix or the rejection,
    the refusal of a `fixed` one ending with COUNT where it is given.
    `records` passes it a `fixed` finding whose own `location:` names a
    place in the work item's own records and whose commit touched them
    alone, and each `fixed` one where the commits after the last record
    are small by count, which the inspector reads at HEAD, and hands it as
    COUNT why those commits are not small. A `deferred` finding owes
    nothing."""
    problems = []
    by_number = {r.number: r for r in rounds}
    for k, here in enumerate(rounds):
        answers = (
            [*here.confirms]
            + [(f.regression_line, f.regression) for f in here.findings if f.regression]
            + [(f.reopens_line, f.reopens) for f in here.findings if f.reopens]
        )
        recurs = [(f.recurs_line, f.recurs) for f in here.findings if f.recurs]
        for line, (n, m) in sorted(answers + recurs):
            said = f"round-{n}" + (f"#{m}" if m else "")
            if k == 0:
                why = (
                    f"names `{said}` in the first record: there is no earlier "
                    f"round to name, so it holds no `{FIELDS.CONFIRMS}`, "
                    f"`{FIELDS.REOPENS}`, `{FIELDS.REGRESSION}` or "
                    f"`{FIELDS.RECURS}` line, and what it confirms is prose"
                )
            elif n >= here.number or n not in by_number:
                why = (
                    f"names `{said}`, which is not an earlier record of this work item"
                )
            elif m is not None and m not in by_number[n].held:
                why = f"names `{said}`, and round-{n}.md holds no finding {m}"
            else:
                continue
            problems.append((here.path, line, why))
        if k == 0:
            continue
        before = rounds[k - 1]
        named = {(n, m) for _line, (n, m) in answers if m is not None}
        for f in before.findings:
            owed = f.verdict[0] in (FIXED, REJECTED)
            if owed and (before.number, f.number) not in named:
                problems.append(
                    (
                        before.path,
                        f.heading_line,
                        f"{f.heading} {DASH} reads `{FIELDS.VERDICT} "
                        f"{' '.join(x for x in f.verdict if x)}`, and the next "
                        f"record, {here.path}, names it on no `{FIELDS.CONFIRMS}`, "
                        f"`{FIELDS.REOPENS}` or `{FIELDS.REGRESSION}` line: one of "
                        f"them reads `round-{before.number}#{f.number}`",
                    )
                )
    if rounds:
        last = rounds[-1]
        for f in last.findings:
            if f.verdict[0] == REJECTED or (
                f.verdict[0] == FIXED and not read_at_head(f)
            ):
                why = f"; {count}" if count and f.verdict[0] == FIXED else ""
                problems.append(
                    (
                        last.path,
                        f.line,
                        f"{f.heading} {DASH} reads `{FIELDS.VERDICT} "
                        f"{' '.join(x for x in f.verdict if x)}` in the last "
                        f"record, and no round after it read it: "
                        f"{VERIFYING_ROUND}{why}",
                    )
                )
    return problems


# The kind of `follows`'s answer for a git command of the reading that
# exited non-zero with an exit that is no answer. It names no commit after
# the asked one, so it is no member of `LATER`.
FAILED = "failed"


def exit_of(root, *args):
    """`(done, line)`: the `subprocess.CompletedProcess` of `git -C root
    <args>`, and `lib/gitcmd.py#Exited`'s line for it where its exit is
    non-zero, which names the command, `exited <code>` and git's first line
    on stderr, else None. `lib/gitcmd.py#Unrun` where git did not answer,
    which `main` reads."""
    done = GITCMD.git(root, *args)
    if done.returncode == 0:
        return done, None
    return done, GITCMD.Exited(["git", *args], done.returncode, done.stderr).line


def asked(root, *args):
    """`(stdout, None)` where `git -C root <args>` exits 0, else `(None,
    line)`, `exit_of`'s line."""
    done, line = exit_of(root, *args)
    return (done.stdout if line is None else None), line


DIFF_TREE = ("diff-tree", "--no-commit-id", "--name-only", "-r", "--root", "-z")


def touched_by(root, commit):
    """`(paths, None)` the `commit` changed, the root commit's included, or
    `(None, line)` where `diff-tree` exited non-zero, as `asked` words it."""
    out, line = asked(root, *DIFF_TREE, commit)
    if out is None:
        return None, line
    return [path for path in out.split("\0") if path], None


def touched(root, commit):
    """The paths `commit` changed, the root commit's included, or None
    where git cannot say."""
    return touched_by(root, commit)[0]


def under(path, located):
    """True where `path` is `located` or lies under it."""
    stem = located.rstrip("/")
    return path == stem or path.startswith(f"{stem}/")


def located_in_records(item, f):
    """True where one or more paths of `f.located`, its finding block's
    `location:`, lie under `item/`, the work item's own records; a path its
    close block's `location:` names is not read. A finding whose own block
    names no record is read by a round whatever its fix touched."""
    return any(under(q, item) for q in f.located)


def records_only(root, item, commit):
    """True where `commit` changed at least one path and every path it
    changed lies under `item/`, the work item's own records; False where it
    changed a path outside them, nothing, or git cannot say."""
    changed = touched(root, commit)
    return bool(changed) and all(under(p, item) for p in changed)


def named_in(item, path, only, pattern):
    """True where `path` is one of the files `only` names under `item/`, or a
    file directly in `item/` whose name matches `pattern`, which `fnmatch`
    would otherwise let reach below it."""
    if path in {f"{item}/{name}" for name in only}:
        return True
    name = path[len(item) + 1 :]
    return bool(pattern) and "/" not in name and fnmatch.fnmatchcase(name, pattern)


def follows(root, sha, base, item, only=None, merges=False, pattern=None):
    """None where `sha` is HEAD or every commit after it on the branch
    touches only `item/` — only the files of `item/` named in `only`, or
    directly in `item/` matching `pattern`, where `only` is given — and,
    where `merges` is true, every merge commit after it changed in its
    resolution only those files; else why not.

    `("unseen", sha, "")` for a commit this repository cannot resolve,
    `("off", sha, "")` for one HEAD does not descend from, and for the first
    commit after it, oldest first, that does not hold: `("after", commit,
    path)` for one touching `path` outside what may follow, `("merged",
    merge, path)` for a merge whose resolution changed `path` outside it,
    and `("unread", merge, why)` for a merge whose resolution
    `lib/merge_resolution.py#read` cannot read, saying why. A git command of
    the reading that exits non-zero, other than `rev-parse --verify --quiet`
    and `merge-base --is-ancestor` at exit 1, which answer `unseen` and `off`,
    gives `(FAILED, commit, line)`: the commit asked about, or the one
    `diff-tree` could not read, and `exit_of`'s line. Whether a commit follows
    is not read there, and `None` says only that none does. The base's own
    commits are not the branch's. Without `merges` a merge commit is left
    out, as `git rev-list --no-merges` lists the commits; with it, a merge is
    read by what its resolution changed and not by what it brings."""
    done, line = exit_of(root, "rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}")
    if done.returncode == 1:
        return ("unseen", sha, "")
    if line:
        return (FAILED, sha, line)
    full = done.stdout.strip()
    done, line = exit_of(root, "merge-base", "--is-ancestor", full, "HEAD")
    if done.returncode == 1:
        return ("off", sha, "")
    if line:
        return (FAILED, sha, line)
    kept = "--parents" if merges else "--no-merges"
    listing = ("rev-list", "--reverse", kept, "HEAD", f"^{full}", f"^{base}")
    out, line = asked(root, *listing)
    if out is None:
        return (FAILED, sha, line)
    if merges:
        listed = [line.split() for line in out.split("\n") if line.strip()]
        later_commits = [(shas[0], len(shas) > 2) for shas in listed]
    else:
        later_commits = [(later, False) for later in out.split()]
    for later, merge in later_commits:
        if merge:
            reading = sibling.load(MERGE_RESOLUTION_READER).read(root, later)
            if reading.why is not None:
                return ("unread", later, reading.why)
            kind, paths = "merged", reading.paths
        else:
            kind = "after"
            paths, line = touched_by(root, later)
            if line:
                return (FAILED, later, line)
        for path in paths:
            if not path.startswith(f"{item}/") or (
                only is not None and not named_in(item, path, only, pattern)
            ):
                return (kind, later, path)
    return None


def follows_inspection(root, sha, base, item):
    """`follows` as the inspection's two readers ask it of the commit `sha`
    its newest verdict block names: only the closing records may follow it,
    `CLOSING_RECORDS` and the files matching `CLOSING_PATTERN`, and each merge
    commit after it is read by what its resolution changed.
    `inspection` and `pr_body.py#cleared_at_head` both ask it here, so the
    arm and the inspection mark read one answer."""
    return follows(
        root,
        sha,
        base,
        item,
        only=CLOSING_RECORDS,
        merges=True,
        pattern=CLOSING_PATTERN,
    )


def merge_owing(root, sha, base, item):
    """[(kind, merge, said)] for each merge commit after `sha` that HEAD
    holds and BASE does not and that owes a round, oldest first, an empty
    list where none does: `("merged", merge, path)` where its resolution
    changed `path` outside `item/`, or `("unread", merge, why)` where
    `lib/merge_resolution.py#read` cannot read it; and the one entry
    `(FAILED, sha, line)`, as `follows` gives it, where the `rev-list` of the
    merges exits non-zero, since which merges the branch holds is then not read.
    Every merge is read, whatever commit stands before it: `follows`
    answers with the first commit that does not hold, so a merge behind it
    would never be asked. A merge git made on its own, and one whose
    resolution changed only paths under `item/`, owe nothing; the base's
    commits a merge brings are not the branch's."""
    out, line = asked(
        root, "rev-list", "--reverse", "--merges", "HEAD", f"^{sha}", f"^{base}"
    )
    if out is None:
        return [(FAILED, sha, line)]
    owing = []
    for merge in out.split():
        reading = sibling.load(MERGE_RESOLUTION_READER).read(root, merge)
        if reading.why is not None:
            owing.append(("unread", merge, reading.why))
            continue
        outside = [p for p in reading.paths if not p.startswith(f"{item}/")]
        if outside:
            owing.append(("merged", merge, outside[0]))
    return owing


# Where a merge commit's answer says what such a merge owes.
MERGE_OWES = (
    "`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the "
    "base into the branch*"
)


# The words, after what it is about, of each sentence of `follows_reason`
# that names a commit or a merge after it (`LATER`); `run_path.py` reads the
# broad gate arm's answer by them.
BEHIND = "is behind HEAD"


def follows_reason(found, what, outside="the work item's records"):
    """The sentence `follows`'s answer is refused with, about `what`."""
    kind, sha, path = found
    if kind == "unseen":
        return f"{what} names `{sha}`, which this repository cannot resolve"
    if kind == "off":
        return f"{what} names `{sha}`, which HEAD does not descend from"
    if kind == "merged":
        return (
            f"{what} {BEHIND}: merge {sha[:8]} after it changed `{path}` "
            f"in its resolution, outside {outside}"
        )
    if kind == "unread":
        return (
            f"{what} {BEHIND}: merge {sha[:8]} after it is one whose "
            f"resolution cannot be read ({path}), which counts as changing a "
            f"path outside {outside}"
        )
    if kind == FAILED:
        return (
            f"{what} names `{sha}`, and whether a commit follows it is not read: {path}"
        )
    return (
        f"{what} {BEHIND}: commit {sha[:8]} after it touches `{path}`, "
        f"outside {outside}"
    )


def frame_foot(text):
    """(the `Framed` mark as (when, who) or None, [(when, who, round)] for
    every `Reframed` line under it), read from the last non-empty line up."""
    reframes = []
    for line in reversed(BLOCKS.gfm_lines(text or "")):
        line = line.strip()
        if not line:
            continue
        r = REFRAME_RE.match(line)
        if r:
            reframes.append(tuple(group.strip() for group in r.groups()))
            continue
        m = MARK_RE.match(line)
        mark = (m.group(1).strip(), m.group(2).strip()) if m else None
        return mark, list(reversed(reframes))
    return None, list(reversed(reframes))


def frame(routing, root, item, declared):
    """[problem] for a declaration that says a framer drew the frame."""
    if declared.get("planning") != routing.BY_FRAMER:
        return []
    who = f"`{routing.PLANNING} | {routing.BY_FRAMER}`"
    problems = []
    spec = read_record(root, f"{item}/{OPTIN.DESIGN}")
    if spec is None:
        problems.append(f"declares {who} and git carries no {item}/{OPTIN.DESIGN}")
    if read_record(root, f"{item}/{OPTIN.PLAN}") is None:
        problems.append(f"declares {who} and git carries no {item}/{OPTIN.PLAN}")
    if spec is None:
        return problems
    mark, reframes = frame_foot(spec)
    if mark is None:
        problems.append(
            f"{item}/{OPTIN.DESIGN} does not end with `Framed <date> by <who>, before "
            "the build.`, with any `Reframed <date> by <who>, after round <N>.` "
            "lines under it"
        )
    elif mark[1] != routing.BY_FRAMER:
        problems.append(
            f"{item}/{routing.FILENAME} says {who} and {item}/{OPTIN.DESIGN}'s mark "
            f"says `{mark[1]}`"
        )
    for when, by, n in reframes:
        line = f"`Reframed {when} by {by}, after round {n}.`"
        if by != routing.BY_FRAMER:
            problems.append(
                f"{item}/{routing.FILENAME} says {who} and {item}/{OPTIN.DESIGN}'s "
                f"foot says {line}"
            )
    return problems


RULE_CHANGES_SAYS = (
    "`## Rule changes` does not parse, so `settle` cannot group this design by the "
    "sections it names and the settle has to read it whole: {reason}"
)
# A line `rule_changes.parse` names as one it did not read, with its reason,
# and a line of a `to` that `rules.py#unread_lines` names.
RULE_CHANGES_UNREAD = "not read: {why}"
# A check line inside an `add` or `change` `to` that `rules.py` refuses.
CHECK_LINE_SAYS = (
    "`skills/settle/scripts/rules.py`, the reader `agentic rules --check` uses, "
    "refuses this check line, which the build writes into `{file}` as it "
    "stands: {why}"
)
# A string constant of a test that an operation takes out of the policy root
# and its `to` does not hold (`rule_changes.py#pins`), named at the `from`.
PIN_SAYS = (
    "a test pins text this operation takes out of `{file}`: `{test}:{line}` "
    'holds "{literal}", and the `to` does not'
)
# A run of `passages.py#WINDOW` words a `to` shares with another rule document
# (`rule_changes.py#copies`), named at the `to`.
COPY_SAYS = (
    "this `to` repeats a passage of `{path}`: {count} of its runs of {window} "
    'words stand there, one of them "{run}"'
)
# A test file the pin reading could not parse or decode, after `not read: `.
TEST_UNREAD = "`{path}` could not be read as Python ({why}), so no pin in it is named"
# A rule document the copy reading could not open or decode, after `not read: `.
DOCUMENT_UNREAD = "`{path}` could not be read ({why}), so no copy of it is named"
# The section a `remove` with no `from` takes out, which the pin reading could
# not read in the working tree, after `not read: `.
SECTION_UNREAD = (
    "the section `{section}` of `{file}` that this `remove` takes out could not "
    "be read ({why}), so no pin in it is named"
)
# A listing of tracked files git could not make, after `not read: `.
LISTING_UNREAD = (
    "git could not list the tracked files `{pathspec}` matches, so none of them "
    "is read for a {what}"
)
# The operations whose `to` the build writes into the policy root.
WRITES_A_TO = ("add", "change")


class Unreadable(Exception):
    """A reader of a design could not run, and the sentence says why."""


_check_lines = None


def check_lines_reader():
    """`CHECK_LINES_READER`, loaded once, or Unreadable naming it."""
    global _check_lines
    if _check_lines is None:
        try:
            _check_lines = sibling.load(CHECK_LINES_READER)
        except (OSError, SyntaxError, ImportError, SystemExit) as exc:
            raise Unreadable(
                "the check-line reader `skills/settle/scripts/rules.py` would not "
                f"load ({exc})"
            ) from None
    return _check_lines


def check_lines_in(root, rel, ops, notices=None):
    """[(path, line, problem)] for each check line inside the `to` of an
    `add` or `change` of OPS, a design's operations at REL, that
    `rules.py#refused_lines` refuses, at its line in the design (`Op.lines`),
    its targets resolved in the tree at ROOT. Each line of such a `to` that
    `rules.py#unread_lines` names goes to NOTICES. A `from` is not read:
    nothing writes one into the policy root. Unreadable where `rules.py`
    will not load or cannot read the tree."""
    found = []
    for op in ops:
        if op.kind not in WRITES_A_TO:
            continue
        numbers = [number for number, _ in op.lines["to"]]
        text = "\n".join(said for _, said in op.lines["to"])
        checks = check_lines_reader()
        try:
            refused = checks.refused_lines(root, text)
            unread = checks.unread_lines(text)
        except checks.Unreadable as exc:
            raise Unreadable(
                "`skills/settle/scripts/rules.py` could not read the check lines "
                f"of {rel}: {exc}"
            ) from None
        found += [
            (rel, numbers[n - 1], CHECK_LINE_SAYS.format(file=op.file, why=why))
            for n, _heading, why in refused
        ]
        if notices is not None:
            notices.extend(
                (rel, numbers[n - 1], RULE_CHANGES_UNREAD.format(why=why))
                for n, _heading, why in unread
            )
    return found


def _tracked(root, pathspec, unread, what):
    """The paths git tracks under ROOT that PATHSPEC matches; where git cannot
    list them, [] and a notice on UNREAD naming WHAT goes unread."""
    out = git(root, "ls-files", "-z", "--", pathspec)
    if out is None:
        why = LISTING_UNREAD.format(pathspec=pathspec, what=what)
        unread.append(("", 0, RULE_CHANGES_UNREAD.format(why=why)))
        return []
    return [p for p in out.split("\0") if p]


# What stops the pin reading of one test file: it cannot be opened or decoded,
# or `ast.parse` refuses it or gives up on its nesting.
TEST_UNREADABLE = (
    OSError,
    UnicodeDecodeError,
    SyntaxError,
    ValueError,
    RecursionError,
    MemoryError,
)


def _read_tree(rules, root):
    """What the pin and copy reading reads of the working tree at ROOT:
    `literals`, `[(path, line, text)]` of every tracked `*.py` under `tests/`
    (`rule_changes.py#literals`); `documents`, `{path: text}` of every
    tracked rule document (`passages.py#in_corpus`); and `unread`, a notice
    for each listing git could not make and, at line 0, for each such test
    or document that could not be opened, decoded or parsed. A file git
    lists and the tree has deleted is skipped: it is no file of the tree the
    build or the settle writes into. A limit, not read for: a tracked path whose name is
    not UTF-8 reaches here with U+FFFD in place of its bytes, since `git()`
    decodes with `errors="replace"`, so it does not open and is skipped as
    deleted, unnamed; a rule document or a test with such a name is a shape
    outside the flow this check serves."""
    literals, unread, documents = [], [], {}
    for path in _tracked(root, "tests/*.py", unread, "pin"):
        try:
            with open(os.path.join(root, *path.split("/")), encoding="utf-8") as f:
                found = rules.literals(f.read())
        except FileNotFoundError:
            continue
        except TEST_UNREADABLE as exc:
            why = TEST_UNREAD.format(path=path, why=type(exc).__name__)
            unread.append((path, 0, RULE_CHANGES_UNREAD.format(why=why)))
            continue
        literals += [(path, line, text) for line, text in found]
    in_corpus = rules.passages().in_corpus
    for path in _tracked(root, "*.md", unread, "copy"):
        if not in_corpus(path):
            continue
        try:
            with open(os.path.join(root, *path.split("/")), encoding="utf-8") as f:
                documents[path] = f.read()
        except FileNotFoundError:
            continue
        except (OSError, UnicodeDecodeError) as exc:
            why = DOCUMENT_UNREAD.format(path=path, why=type(exc).__name__)
            unread.append((path, 0, RULE_CHANGES_UNREAD.format(why=why)))
    return {"literals": literals, "unread": unread, "documents": documents}


def _section_text(rules, root, op, fork=None):
    """`(text, None)` for the section OP takes out, as its document in the
    working tree at ROOT holds it (`rule_changes.py#section_lines`), or,
    where the build has taken it out there, as FORK, the merge base, holds
    it; `(None, why)` where neither holds it once or the document cannot be
    opened or decoded."""
    try:
        with open(os.path.join(root, *op.file.split("/")), encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        text = None
    except (OSError, UnicodeDecodeError) as exc:
        return None, type(exc).__name__
    span, why = rules.section_lines(text, op.section)
    if span is None and fork:
        # `git` answers None for a path FORK does not hold.
        before = git(root, "show", f"{fork}:{op.file}")
        span_before, _ = rules.section_lines(before, op.section)
        if span_before:
            text, span = before, span_before
    if span is None:
        return None, why
    return "\n".join(BLOCKS.gfm_lines(text)[span[0] - 1 : span[1]]), None


def pins_and_copies_in(root, rel, ops, sources, fork=None):
    """[(path, line, notice)] for OPS, a design's operations at REL, refusing
    nothing: each test literal an operation takes out of the policy root and
    its `to` does not hold (`rule_changes.py#pins`), at the first line of its
    `from`, or at the operation's line for a `remove` with no `from`, which
    takes its section out whole; and each rule document an `add` or `change`
    `to` shares a run of `passages.py#WINDOW` words with
    (`rule_changes.py#copies`), at the `to`'s first line. The tests and the
    rule documents are read from the working tree at ROOT once per run, into
    SOURCES (`_read_tree`), and the first call returns the notices for what
    could not be read there. A copy is counted in each document as all three
    kinds of the design's operations leave it, each `change`'s `from`
    replaced by its `to`, each text a `remove` takes out removed, and each
    other `add`'s `to` added (`rule_changes.py#copies`), so a passage the
    design moves is no copy, one a `change` keeps in its `to` still is, and
    one two `add`s put into two documents is one in each. A section a
    `remove` with no `from` takes out is read from the working tree, and from
    FORK, the merge base, where the build has already taken it out there; one
    it cannot read in either is named as not read at the operation's line."""
    if not ops:
        return []
    rules = rule_changes_reader()
    out = []
    if not sources:
        sources.update(_read_tree(rules, root))
        out += sources["unread"]
    window = rules.passages().WINDOW
    taking, gone = [], {}
    for op in ops:
        if op.old is not None:
            taken, at = op.old, op.lines["from"][0][0]
        elif op.kind == "remove":
            taken, why = _section_text(rules, root, op, fork)
            at = op.line
            if taken is None:
                said = SECTION_UNREAD.format(file=op.file, section=op.section, why=why)
                out.append((rel, at, RULE_CHANGES_UNREAD.format(why=said)))
        else:
            taken, at = None, op.line
        taking.append((op, taken, at))
        if taken:
            # What OP leaves in its file: a `change` puts its `to`
            # where its `from` stood, and a `remove` puts nothing there.
            gone.setdefault(op.file, []).append((taken, op.new))
        elif op.kind == "add" and op.new:
            # An `add` takes nothing out and puts its `to` into OP's file.
            gone.setdefault(op.file, []).append((None, op.new))
    for op, taken, at in taking:
        out += [
            (rel, at, PIN_SAYS.format(file=op.file, test=t, line=n, literal=said))
            for t, n, said in rules.pins(op, taken, sources["literals"])
        ]
        out += [
            (
                rel,
                op.lines["to"][0][0],
                COPY_SAYS.format(path=path, count=count, window=window, run=run),
            )
            for path, count, run in rules.copies(op, sources["documents"], gone)
        ]
    return out


def rule_changes_reader():
    """`RULE_CHANGES_READER`, as `lib/sibling.py#load` returns it, loaded on
    first use. An absent file is the loader's `SystemExit(2)`, which
    `rule_changes_of` catches beside a module that raises."""
    return sibling.load(RULE_CHANGES_READER)


def policy_root(root):
    """The policy root of the repository at ROOT: `lib/config.py#policy_root`
    of the `agentory/` root `lib/optin.py#home_at` resolves there."""
    config = sibling.load("lib/config.py")
    return config.policy_root(OPTIN.home_at(root, OPTIN.git_common_dir(root)))


def rule_changes_read(root, item, notices=None, sources=None, fork=None):
    """[(path, line, problem)] for the work item's `frame/design.md` whose
    `## Rule changes` section `rule_changes.parse`, the one reader `settle`
    groups by, refuses, or, where it parses, for each check line inside an
    `add` or `change` `to` that `rules.py` refuses (`check_lines_in`); []
    where git carries no design. Each line the parser names as one it did
    not read, and each line of a `to` `rules.py` names so, goes to NOTICES
    (`RULE_CHANGES_UNREAD`), and so does each test pin and copy of its
    operations (`pins_and_copies_in`), read into SOURCES. The reader is
    reached through `rule_changes_reader`, which raises where it will not
    load."""
    rel = f"{item}/{OPTIN.DESIGN}"
    text = read_record(root, rel)
    if text is None:
        return []
    parsed = rule_changes_reader().parse(text, policy_root(root))
    if notices is not None:
        notices.extend(
            (rel, line, RULE_CHANGES_UNREAD.format(why=why))
            for line, why in parsed.unread
        )
    found = [
        (rel, line, RULE_CHANGES_SAYS.format(reason=reason))
        for line, reason in parsed.errors
    ] + check_lines_in(root, rel, parsed.ops or [], notices)
    if notices is not None:
        notices.extend(
            pins_and_copies_in(
                root,
                rel,
                parsed.ops or [],
                {} if sources is None else sources,
                fork,
            )
        )
    return found


def rule_changes_of(root, items, notices=None, sources=None, fork=None):
    """[(path, line, problem)] from `rule_changes_read` over every work item
    directory of ITEMS, its notices going to NOTICES and what it reads of the
    tree to SOURCES, or None where a reader would not load or could not
    read, which is said on stderr. A git that did not answer
    (`lib/gitcmd.py#Failed`, a `SystemExit`) is no reader that would not
    load: it reaches `main`, which names the command."""
    found = []
    try:
        for item in items:
            found.extend(rule_changes_read(root, item, notices, sources, fork))
    except GITCMD.Failed:
        raise
    except (OSError, SyntaxError, ImportError, SystemExit) as exc:
        print(
            f"chain-check: the rule-changes reader would not load ({exc})",
            file=sys.stderr,
        )
        return None
    except Unreadable as exc:
        print(f"chain-check: {exc}", file=sys.stderr)
        return None
    return found


def edited_work_items(root, base, paths, moved, work_items):
    """The work item directories whose `frame/design.md` this pull request's
    own commits add or change: each path of PATHS that is
    `<WORK_ITEMS>/<id>/frame/design.md` exactly, WORK_ITEMS the `/`-joined
    directory of the work items, is not in MOVED, and that `carried_by`
    leaves this pull request's, in the order of PATHS."""
    depth = len(work_items.split("/")) + 1 + len(OPTIN.DESIGN.split("/"))
    return [
        p[: -len(OPTIN.DESIGN) - 1]
        for p in paths
        if p.startswith(f"{work_items}/")
        and len(p.split("/")) == depth
        and p.endswith(f"/{OPTIN.DESIGN}")
        and p not in moved
        and carried_by(root, base, p) is None
    ]


def verdict_problems(root, path, f):
    """[(path, line, problem)] for one finding's verdict: no close block, at
    its heading; a `fixed` whose commit HEAD does not descend from; a
    `fixed` whose commit changed no path the finding's or its close's
    `location:` names or lies under, named with what it did change."""
    kind, commit = f.verdict
    if kind == OPEN:
        return [(path, f.line, f"{f.heading} {DASH} {OPEN_SAYS}")]
    if kind != FIXED:
        return []
    said = f"{f.heading} {DASH} reads `{FIELDS.VERDICT} {FIXED} {commit}`, and "
    if not GITCMD.is_ancestor(root, commit, "HEAD"):
        return [
            (
                path,
                f.line,
                f"{said}HEAD does not descend from `{commit}`: a `{FIXED}` names "
                "a commit on this branch",
            )
        ]
    changed_paths = touched(root, commit) or []
    if any(under(p, q) for p in changed_paths for q in f.paths):
        return []
    named = ", ".join(f"`{q}`" for q in f.paths)
    did = ", ".join(f"`{p}`" for p in changed_paths) or "nothing git can list"
    return [
        (
            path,
            f.line,
            f"{said}`{commit}` touches no path its `{FIELDS.LOCATION}` names "
            f"({named}): it changed {did}. A fix that went elsewhere names that "
            f"path on a `{FIELDS.LOCATION}` line of its close block",
        )
    ]


def config_at(root, home):
    """The path of HOME's `config.json` as a line names it: from the top of
    the repository at ROOT, joined with `/`, where it stands in the tree,
    and as it stands on the disk where it does not."""
    path = os.path.join(home, "config.json")
    real, top = os.path.realpath(path), os.path.realpath(root)
    if GITCMD.inside(real, top):
        return GITCMD.git_path(os.path.relpath(real, top))
    return path


def confirmations(root, item):
    """The `confirms:` lines of the newest verdict block of the work item's
    `inspection.md`, each a `lib/fields.py` field; none where git carries
    no such file or the file holds no verdict block the reader reads. What
    the reader refuses in it is the inspection arm's to name."""
    text = read_record(root, f"{item}/{OPTIN.INSPECTION}")
    found = FIELDS.read(text, FIELDS.INSPECTION).blocks if text else []
    return found[-1].fields.get(FIELDS.CONFIRMS, []) if found else []


def records(routing, root, item, rel, base, notices=None, owed=None):
    """[(path, line, problem)] for a work item declared through the review
    chain: no record; a record `round_of` cannot read; a finding with no
    close block; a `fixed` naming a commit HEAD does not descend from, or
    one that changed no path the finding's or its close's `location:` names
    or lies under; what `channel` names between the rounds, each `fixed` or
    `rejected` finding the next record does not name among it, a `fixed` of
    the last record whose own `location:` names a place in the work item's
    own records, and whose commit touched them alone, passing as read at
    HEAD by the inspector; a last record
    behind HEAD; and a merge commit after the last record's `target:` that
    `merge_owing` reads as owing a round. A finding is named by its line and
    its heading. This is the rule the row *No fix that no round reads* of
    `skills/core/SKILL.md` cites.

    **A last pass that is small by count is the inspection's.** Each other
    `fixed` finding of the last record, and each commit after its `target:`
    that touches a path outside the work item's records, is judged by
    `lib/small_change.py#read` over the commits after that `target:`. Where
    they are not small by count, each is refused in the words of
    `VERIFYING_ROUND`, with the count and the bound or why there is none.
    Where they are, no verifying round is owed, and each such finding is
    owed a `confirms:` line in the newest verdict block of `inspection.md`:
    until it stands, the finding is named
    at its line in the words of `CONFIRMATION_OWED`. A `confirms:` line of
    that block that names no finding of the last record reading `fixed
    <commit>` is refused at its line. Those two go to OWED where it is
    given, since the inspector writes them beside the gate's run, and to the
    problems otherwise. The reading runs only where a finding or a commit
    is judged by it, and each member of the key it did not read goes to
    NOTICES at the config.

    **A merge after the last record's `target:` is read by its resolution,
    apart from the count.** `merge_owing` reads each one, whatever commit
    stands before it, since `follows` answers with the first commit that does
    not hold. A merge whose resolution changed a path outside the work item's
    records, or cannot be read, owes a verifying round whatever the count: the
    last record is refused with the words of `VERIFYING_ROUND`, and no
    `fixed` finding of it is owed a `confirms:` line, so each is judged as
    where the commits are not small by count. A merge git made on its own,
    and one whose resolution changed only the work item's records, owe
    nothing, and the branch's own commits are judged by the count as before.

    **A git command of that reading that exits non-zero is refused as not
    read.** `follows` answers `FAILED` for the target, or `merge_owing` for
    its listing of the merges, and the last record is refused once at line 0,
    naming git's line and in no words of `VERIFYING_ROUND`, since no round is
    owed for a failure. `merge_owing` is not asked after a `FAILED` answer of
    `follows`."""
    found = round_records(routing, root, item)
    if not found:
        return [
            (
                rel,
                0,
                f"declares `{routing.CHAIN}` and {item}/{routing.ROUNDS_DIR}/ "
                "holds no `round-N.md`",
            )
        ]
    problems, rounds = [], []
    for path in found:
        text = read_record(root, path)
        number = routing.round_number(path)
        read, errors = round_of(text, path, number)
        rounds.append(read)
        problems.extend(errors)
        for f in read.findings:
            problems.extend(verdict_problems(root, path, f))
    last = rounds[-1]
    if WORKTREE and notices is not None:
        notices.extend(sibling.load(FINDING_CHAIN_READER).notices(rounds))

    def in_records(f):
        return located_in_records(item, f) and records_only(root, item, f.verdict[1])

    judged = [f for f in last.findings if f.verdict[0] == FIXED and not in_records(f)]
    # A record naming no commit it reviewed was refused by `round_read`.
    behind = None if last.target is None else follows(root, last.target, base, item)
    # A merge is read apart from `follows`'s first answer, and only where the
    # target is one HEAD descends from and git answered the reading.
    owing = (
        []
        if last.target is None or (behind and behind[0] in ("unseen", "off", FAILED))
        else merge_owing(root, last.target, base, item)
    )
    tail = None
    if last.target is not None and (judged or (behind and behind[0] == "after")):
        reader = sibling.load(SMALL_CHANGE_READER)
        home = OPTIN.home_at(root, OPTIN.git_common_dir(root))
        tail = reader.read(root, home, item, last.target, base)
        if notices is not None and tail.notices:
            at = config_at(root, home)
            notices.extend((at, 0, said) for said in tail.notices)
    small = tail is not None and tail.small
    held = small and not owing
    count = "" if tail is None or small else reader.said(tail)
    problems.extend(channel(rounds, lambda f: in_records(f) or held, count))
    if behind is not None and not (small and behind[0] == "after"):
        problems.append(
            (
                last.path,
                0,
                follows_reason(behind, f"the last round's `{FIELDS.TARGET}`")
                + (f"; {VERIFYING_ROUND}; {count}" if behind[0] == "after" else ""),
            )
        )
    for merge in owing:
        problems.append(
            (
                last.path,
                0,
                follows_reason(merge, f"the last round's `{FIELDS.TARGET}`")
                + ("" if merge[0] == FAILED else f"; {VERIFYING_ROUND}"),
            )
        )
    inspector = problems if owed is None else owed
    fixed = {f.number for f in last.findings if f.verdict[0] == FIXED}
    confirmed = set()
    for said in confirmations(root, item):
        named = (int(said.match["round"]), int(said.match["finding"]))
        confirmed.add(named)
        if named[0] == last.number and named[1] in fixed:
            continue
        inspector.append(
            (
                f"{item}/{OPTIN.INSPECTION}",
                said.line,
                f"`{FIELDS.CONFIRMS} {said.value}` names no finding of the last "
                f"round record, {last.path}, that reads `{FIELDS.VERDICT} "
                f"{FIXED} <commit>`: a `{FIELDS.CONFIRMS}` line names a close "
                "the inspector read in place of a verifying round",
            )
        )
    for f in judged if held else []:
        if (last.number, f.number) not in confirmed:
            inspector.append(
                (
                    last.path,
                    f.line,
                    f"{f.heading} {DASH} reads `{FIELDS.VERDICT} "
                    f"{' '.join(x for x in f.verdict if x)}` in the last record, "
                    "and the commits after it are small by count, so no "
                    f"verifying round is owed: {CONFIRMATION_OWED}, a "
                    f"`{FIELDS.CONFIRMS} round-{last.number}#{f.number}` line in "
                    f"the newest verdict block of `{OPTIN.INSPECTION}`",
                )
            )
    return problems


# The parity arm at the pull request. Under a routing declaration
# answering the review chain, each round record carries the comparison on the
# `original:` line of its round block, which these read.
NO_ORIGINAL = (
    f"no `{FIELDS.ORIGINAL}` line in the round block: `{{config}}` declares a "
    "migration and this pull request changes a path outside the document "
    f"roots, so each round record's round block carries `{FIELDS.ORIGINAL} "
    "{sha}`, the migration config's baseline, written by the proofer once it "
    "compared the round's target with the original through `legacy-parity`"
)
OTHER_ORIGINAL = (
    f"`{FIELDS.ORIGINAL} {{said}}` names a commit other than the migration "
    "config's `Baseline commit`, {sha}: the line names the commit this round "
    "compared against, and a comparison against another original proves "
    "nothing"
)
NO_BASELINE = (
    "{why}: the migration config names the baseline every round record's "
    f"`{FIELDS.ORIGINAL}` line is compared with"
)


def parity_readers():
    """`(config, gate)`: `lib/config.py` and `lib/gate.py`. `gate.py`
    imports nothing, so the order does not matter. Raises what
    `lib/sibling.py#load` raises."""
    config = sibling.load("lib/config.py")
    gate = sibling.load("lib/gate.py")
    return config, gate


NO_INSPECTION_ORIGINAL = (
    f"no `{FIELDS.ORIGINAL}` line in the newest verdict block: `{{config}}` "
    "declares a migration, this work "
    "item answers `straight to the PR`, and this pull request changes a path "
    "outside the document roots, so no round record compares it and the "
    f"inspection carries `{FIELDS.ORIGINAL} {{sha}}`, the migration "
    "config's baseline, written once it compared the audited commit with the "
    "original through `legacy-parity`"
)


def original_of(text, rel, sha, config, missing=NO_ORIGINAL):
    """[(rel, line, problem)] for the `original:` line of a round record's
    round block, held against SHA, the `Baseline commit` of the migration
    config at CONFIG: a round block with no such line, said as MISSING at
    its opener, and one naming a commit that is not a prefix of SHA and of
    which SHA is not a prefix, at its line. An inspection's line is
    `inspection_original`'s. A record holding a line `lib/fields.py`
    refuses, an `original:` line in a finding block, a second one or one
    spelt otherwise among them, or holding no round block, is the records
    arm's refusal, and none is added here."""
    block = round_read(text, rel).round
    if block is None or FIELDS.read(text or "", FIELDS.ROUND_RECORD).refusals:
        return []
    said = block.fields.get(FIELDS.ORIGINAL)
    if said is None:
        return [(rel, block.line, missing.format(config=config, sha=sha))]
    commit = said.match["commit"]
    if commit.startswith(sha) or sha.startswith(commit):
        return []
    return [(rel, said.line, OTHER_ORIGINAL.format(said=commit, sha=sha))]


def inspection_original(text, rel, sha, config):
    """[(rel, line, problem)] for the `original:` line of the newest verdict
    block of the inspection TEXT at REL, held against SHA, the `Baseline
    commit` of the migration config at CONFIG: a newest block with no such
    line, at its opener, and one naming a commit that is not a prefix of SHA
    and of which SHA is not a prefix, at its line. An earlier block's line
    stands for no later run. An inspection `lib/fields.py`
    refuses, or one holding no verdict block, is the inspection arm's
    refusal, and none is added here."""
    found = FIELDS.read(text, FIELDS.INSPECTION)
    if found.refusals or not found.blocks:
        return []
    newest = found.blocks[-1]
    said = newest.fields.get(FIELDS.ORIGINAL)
    if said is None:
        return [
            (rel, newest.line, NO_INSPECTION_ORIGINAL.format(config=config, sha=sha))
        ]
    commit = said.match["commit"]
    if commit.startswith(sha) or sha.startswith(commit):
        return []
    return [(rel, said.line, OTHER_ORIGINAL.format(said=commit, sha=sha))]


def originals_of(routing, root, home, paths, items, direct=()):
    """[(path, line, problem)] for the round records of ITEMS, each declared
    through the review chain, and the `inspection.md` of DIRECT, each
    declared `straight to the PR`, where git carries the migration config at
    HEAD under HOME, the root's name (`lib/optin.py#HOME`), and PATHS, this
    pull request's, reach outside the document roots, `docs/` and HOME;
    `lib/gate.py#touches_code` decides that, and paths git could not list
    reach outside them. An inspection git does not carry is `inspection`'s
    refusal, and none is added here; an inspection's line is its newest
    verdict block's (`inspection_original`). A config whose `Baseline commit`
    names no SHA is one refusal naming it. None where `lib/` would not
    load, said on stderr."""
    config = f"{home}/{routing.optin.PARITY_CONFIG}"
    text = read_record(root, config)
    if text is None or not (items or direct):
        return []
    try:
        reads, gate = parity_readers()
    except (OSError, SyntaxError, ImportError, SystemExit) as exc:
        print(
            f"chain-check: the parity readers would not load ({exc})", file=sys.stderr
        )
        return None
    if not gate.touches_code(paths, home):
        return []
    sha, why = reads.baseline_commit(text)
    if sha is None:
        return [(config, 0, NO_BASELINE.format(why=why))]
    found = []
    for item in items:
        for rel in round_records(routing, root, item):
            found.extend(original_of(read_record(root, rel), rel, sha, config))
    for item in direct:
        rel = f"{item}/{OPTIN.INSPECTION}"
        said = read_record(root, rel)
        if said is not None:
            found.extend(inspection_original(said, rel, sha, config))
    return found


# A gate record with no run block: one of the older shape, its run written
# outside any block, or one nobody wrote a run into.
NO_RUN_BLOCK = (
    "no run block: since #1198 the run stands in an `aicd` block holding "
    "`run: <tree> against <base commit>`, which `agentic gate --base <base> "
    "--record <item>` appends below the text already there on a run that "
    "passed and on a run that failed only in test files that fail at the base"
)


def blocks_of(rel, text, kinds, notices=None):
    """`(blocks, problems)` of the record REL holding KINDS, read through
    `lib/fields.py`: every block, and each line it refuses as
    `(rel, line, why)`. Each fence it names as not read goes to NOTICES."""
    found = FIELDS.read(text, kinds)
    if notices is not None:
        notices.extend((rel, line, why) for line, why in found.notices)
    return found.blocks, [(rel, line, why) for line, why in found.refusals]


# What the broad gate arm's sentence on a newest run behind HEAD is about.
NEWEST_RUN = "the newest gate run"


# What the broad gate arm says where the root declares a check: the arm asks
# no gate record, and the check is read where it can be, after this one.
CHECK_DECLARED_SAYS = (
    "`{key}` names `{check}`, the check that runs the broad gate on the pull "
    "request's head, so this check reads no `{gate}` and refuses none, and "
    "`agentic pr-wait` and `agentic pr-merge` read that check"
)


def broad_gate(root, item, base, notices=None):
    """[(path, line, problem)] for the work item's `trail/gate.md`: absent,
    a line `lib/fields.py` refuses, no run block, or a newest run, the
    last block, behind HEAD. A fence named as not read goes to NOTICES.

    Where the root's `config.json` declares `Broad gate check`
    (`lib/broad_gate_check.py`) the arm opens no gate record: it answers no
    problem, and adds one notice naming the key and the check to NOTICES. A
    key that will not read is the one problem, at the config, since a key
    read as absent would ask for a record the repository no longer writes."""
    home = OPTIN.home_at(root, OPTIN.git_common_dir(root))
    check, refusal = BROAD_CHECK.declared(home)
    if refusal is not None:
        where = config_at(root, home)
        # A file that will not read is named once, by the path the problem
        # stands at, not by this machine's.
        prefix = os.path.join(home, "config.json") + " "
        return [
            (
                where,
                0,
                refusal[len(prefix) :] if refusal.startswith(prefix) else refusal,
            )
        ]
    if check is not None:
        if notices is not None:
            said = CHECK_DECLARED_SAYS.format(
                key=BROAD_CHECK.KEY, check=check, gate=OPTIN.GATE
            )
            notices.append((config_at(root, home), 0, said))
        return []
    rel = f"{item}/{OPTIN.GATE}"
    text = read_record(root, rel)
    if text is None:
        return [
            (
                rel,
                0,
                "git carries no gate record: the orchestrator starts "
                "`agentic gate --base <base> --record <item>` beside the "
                "inspector's spawn, and the run writes it on a run that passed and on "
                "a run that failed only in test files that fail at the base",
            )
        ]
    runs, problems = blocks_of(rel, text, FIELDS.GATE, notices)
    if problems:
        return problems
    if not runs:
        return [(rel, 0, NO_RUN_BLOCK)]
    sha = runs[-1].fields[FIELDS.RUN].match["commit"]
    behind = follows(root, sha, base, item)
    if behind is None:
        return []
    return [(rel, 0, follows_reason(behind, NEWEST_RUN))]


# The words a message opens with where it names the state of a work item's
# inspection, as `docs/forms/the-inspection.md` *The three states* gives
# them: cleared, which passes and says nothing here, lapsed and not cleared.
LAPSED = "the inspection has lapsed"
NOT_CLEARED = "the work item is not cleared"


# An inspection with no verdict block: one of the older shape, its verdict
# written outside any block, or one the inspector never filled.
NO_VERDICT_BLOCK = (
    "no verdict block: since #1198 the inspector's verdict stands in an `aicd` "
    "block holding `target: <sha> against <base>`, the `original:` line where "
    "one is owed and `Verdict:`, as `templates/records/sdd-inspection.md` "
    "shows; the inspector runs again at HEAD and appends one below the text "
    "already there"
)


def lapsed(found):
    """The problem of a newest block reading `cleared` that FOUND, the
    answer of `follows_inspection`, says a commit or a merge follows: it
    opens with `LAPSED`, names the commit, or the merge with the path its
    resolution changed or why that cannot be read, and ends with the
    inspector's run, after what a merge owes."""
    kind, later, said = found
    if kind == "merged":
        return (
            f"{LAPSED}: merge {later[:8]} after its commit changed `{said}` in "
            f"its resolution, outside the closing records; what the merge owes "
            f"is {MERGE_OWES}'s, and the inspector runs again"
        )
    if kind == "unread":
        return (
            f"{LAPSED}: merge {later[:8]} after its commit is one whose "
            f"resolution cannot be read ({said}), so it counts as changing a "
            f"path outside the closing records; what the merge owes is "
            f"{MERGE_OWES}'s, and the inspector runs again"
        )
    return (
        f"{LAPSED}: commit {later[:8]} after its commit touches `{said}`, "
        "outside the closing records; the inspector runs again"
    )


# The kinds of `follows`'s answer that name a commit or a merge after the
# commit asked about, as against one that cannot be read in this history.
LATER = ("after", "merged", "unread")


def inspection(root, item, base, notices=None):
    """[(path, line, problem)] for the work item's `inspection.md`: absent, a
    line `lib/fields.py` refuses, a fence nobody closed and a line that
    begins with `<!--` among them, no verdict block, or a newest block, the
    last, naming a commit with anything but the closing records after it,
    a merge after it whose resolution changed another path or cannot be
    read (`follows_inspection`), or a verdict other than `cleared`. A newest
    block reading `cleared` that such a commit or merge follows is refused
    as `LAPSED` (`lapsed`), and an absent file and a verdict other than
    `cleared` as `NOT_CLEARED`. A fence named as not read goes to NOTICES."""
    rel = f"{item}/{OPTIN.INSPECTION}"
    text = read_record(root, rel)
    if text is None:
        return [
            (
                rel,
                0,
                f"{NOT_CLEARED}: git carries no inspection file; the inspector "
                "writes it from `templates/records/sdd-inspection.md`, spawned "
                "beside the orchestrator's broad run",
            )
        ]
    verdicts, problems = blocks_of(rel, text, FIELDS.INSPECTION, notices)
    if problems:
        return problems
    if not verdicts:
        return [(rel, 0, NO_VERDICT_BLOCK)]
    newest = verdicts[-1]
    sha = newest.fields[FIELDS.TARGET].match["commit"]
    behind = follows_inspection(root, sha, base, item)
    cleared = FIELDS.verdict_word(newest) == FIELDS.CLEARED
    if behind is not None and behind[0] in LATER and cleared:
        problems.append((rel, 0, lapsed(behind)))
    elif behind is not None and behind[0] in LATER:
        problems.append(
            (
                rel,
                0,
                follows_reason(behind, "the inspection", "the closing records")
                + "; the inspector runs again",
            )
        )
    elif behind is not None:
        problems.append(
            (
                rel,
                0,
                f"{NOT_CLEARED}: "
                + follows_reason(behind, "the inspection", "the closing records"),
            )
        )
    said = newest.fields[FIELDS.INSPECTOR_VERDICT]
    if not cleared:
        line = f"{FIELDS.INSPECTOR_VERDICT} {said.value}"
        problems.append(
            (
                rel,
                said.line,
                f"{NOT_CLEARED}: the inspector's verdict reads `{line}`, and a "
                f"ready pull request needs `{FIELDS.CLEARED}`: fix what it names, "
                "or answer its question below the newest block, and the inspector "
                "runs again at the new HEAD and appends its block",
            )
        )
    return problems


# The pull request's body, read from the event payload, against what
# `agentic pr-body` composes at HEAD for the one judged work item it carries.
# `pr_body.py` loads this module at its own import, so the arm loads it
# inside `pr_body_reader` and never at module level.
PR_BODY = "skills/code-review/scripts/pr_body.py"
BODY_LINE = "the pull request's body, line {line}: {why}"
BODY_WHOLE = "the pull request's body: {why}"
BODY_UNREAD = "not read: the pull request's body, since {why}"
BODY_WORKTREE = (
    "the check reads the working tree (--worktree), and CI reads the body against HEAD"
)
BODY_SPLIT = (
    f"the pull request carries more than one judged work item holding "
    f"`{OPTIN.PR}`, and one body is one work item's"
)
BODY_NONE_HOLDS = (
    f"the pull request carries more than one judged work item and none holds "
    f"`{OPTIN.PR}`, and one body is one work item's"
)
BODY_INSPECTING_SAYS = (
    f"{INSPECTING}: the inspection the inspection mark stands on is not written yet, so "
    "a difference in the body prints and does not fail"
)

_pr_body = None


def pr_body_reader():
    """`PR_BODY`, loaded once, or Unreadable naming it."""
    global _pr_body
    if _pr_body is None:
        try:
            _pr_body = sibling.load(PR_BODY)
        except (OSError, SyntaxError, ImportError, SystemExit, ValueError) as exc:
            raise Unreadable(
                f"the body reader `skills/code-review/scripts/pr_body.py` would "
                f"not load ({exc})"
            ) from None
    return _pr_body


def body(root, items, text, why, base=None):
    """`(problems, notices)` of the pull request's body TEXT, against what
    `agentic pr-body` composes at HEAD for the work item of ITEMS, the judged
    work item directories that are not retired, compared through
    `pr_body.py#compared`, the function `agentic pr-body --check` calls. The
    inspection mark is read against BASE, the base the inspection arm reads, so
    the two arms ask one question at the head and at GitHub's merge of the
    branch into the base, which a checkout naming no `ref:` takes. Where
    TEXT is None the body is named as not read for WHY. The work item is
    the one of ITEMS holding `pr.md`, or the one of ITEMS where it is alone
    and holds none, which `compared` refuses at `pr.md`; where more than one
    holds a `pr.md`, or none does among several, the body is named as not
    read for each, in the sentence for that shape. A line of the body is
    refused on the work item's directory, naming the body's line; a record
    `compared` refuses is refused at its line, by its path from the work
    item's directory, which names the root's `config.json` for a language
    key; `compared`'s note, `inspection_mark`'s sentence, the sentence naming
    a `screenshots/` git cannot list, the sentence naming the
    lines of `pr.md` not read as a quote and the sentence naming the
    sections `agentic pr-body` folded, is a notice. Unreadable where
    `pr_body.py` will not load."""
    if text is None:
        return [], [("", 0, BODY_UNREAD.format(why=why))]
    holders = [i for i in items if read_record(root, f"{i}/{OPTIN.PR}") is not None]
    if len(holders) == 1 or (not holders and len(items) == 1):
        item = (holders or items)[0]
    else:
        split = BODY_SPLIT if holders else BODY_NONE_HOLDS
        return [], [(i, 0, BODY_UNREAD.format(why=split)) for i in holders or items]
    note, causes = pr_body_reader().compared(
        os.path.join(root, *item.split("/")), text, root, base=base
    )
    notices = [(item, 0, BODY_WHOLE.format(why=note))] if note else []
    problems = []
    for where, line, said in causes:
        if where is None:
            message = (
                BODY_LINE.format(line=line, why=said)
                if line
                else BODY_WHOLE.format(why=said)
            )
            problems.append((item, 0, message))
        else:
            path = posixpath.normpath("/".join(p for p in (item, where) if p))
            problems.append((path, line, said))
    return problems, notices


def local_root(root, routing):
    """The local-mode root of `root`, or "" where the root is shared or absent."""
    optin = routing.optin
    common = optin.git_common_dir(root)
    home = optin.home_at(root, common)
    if not home:
        return ""
    shared, _local = optin.home_paths(root, common)
    return "" if os.path.realpath(home) == os.path.realpath(shared) else home


def tracked_declarations(root, routing, work_items):
    """(path, parsed) for every routing declaration git carries at HEAD
    under WORK_ITEMS, the `/`-joined directory of the work items.

    The texts are read by one `git cat-file --batch` given the blob ids
    `ls-tree` lists (`lib/gitcmd.py#batch_texts`), whatever their number,
    and each reads as `read_record` reads it. A batch that exits non-zero,
    or answers `missing` for a blob, reads as a `show` that exited non-zero
    reads: an empty text, which `routing.parse` refuses. Under `WORKTREE`
    each is read from disk through `read_record`."""
    out = git(root, "ls-tree", "-r", "-z", "HEAD", "--", f"{work_items}/")
    listed = []
    for entry in (out or "").split("\0"):
        meta, _, path = entry.partition("\t")
        parts = meta.split()
        if len(parts) < 3 or parts[0] not in REGULAR:
            continue
        if os.path.basename(path) != routing.FILENAME:
            continue
        listed.append((path, parts[2]))
    if WORKTREE:
        texts = [read_record(root, path) for path, _blob in listed]
    else:
        texts = _blob_texts(root, [blob for _path, blob in listed])
    found = []
    for (path, _blob), text in zip(listed, texts):
        parsed = routing.parse(text or "")
        if parsed:
            found.append((path, parsed))
    return found


def _blob_texts(root, blobs):
    """[text or None] for each of BLOBS, blob ids, in their order, read by
    one `git cat-file --batch`, or by none where BLOBS is empty. None for
    each where the batch exited non-zero, and for a blob it answered
    otherwise than with its text."""
    if not blobs:
        return []
    r = GITCMD.git(
        root,
        "cat-file",
        "--batch",
        given="".join(f"{b}\n" for b in blobs).encode(),
        binary=True,
    )
    if r.returncode != 0:
        return [None] * len(blobs)
    return [text for text, _answer in GITCMD.batch_texts(r.stdout, blobs)]


def declared_for_this_branch(root, routing, work_items):
    """([the one declaration naming this branch], why there is none), read
    under WORK_ITEMS, the `/`-joined directory of the work items.

    The branch is `GITHUB_HEAD_REF` in a workflow and the checked-out branch
    elsewhere."""
    branch = os.environ.get("GITHUB_HEAD_REF") or routing.current_branch(root)
    if not branch:
        return [], (
            "the branch could not be read — a detached HEAD with no "
            "GITHUB_HEAD_REF — so no declaration was matched to one"
        )
    matching = [
        p
        for p, d in tracked_declarations(root, routing, work_items)
        if d["branch"] == branch
    ]
    if len(matching) > 1:
        return [], (
            f"{len(matching)} committed declarations name `{branch}`, which is "
            f"not one answer: {', '.join(sorted(matching))}"
        )
    if not matching:
        home = local_root(root, routing)
        if home:
            return [], (
                f"this repository keeps its root at {home} — local mode, where "
                "nothing under the root is committed. So no routing declaration "
                f"for `{branch}` can be read from what git carries, and the "
                f"review-chain check {PRINTED_TRAILERS}. `agentic mode shared` "
                "moves the root into the tree and gets the declarations judged."
            )
        return [], (
            "this pull request declared neither way, so the review-chain check "
            f"{JUDGED_TRAILERS}. Nothing git carries under `{work_items}/` "
            f"declares `{branch}`. Add {work_items}/<work-item>/"
            f"{routing.FILENAME} to declare."
        )
    return matching, ""


SETTLE_SAYS = (
    "retired: a settle — the work item's directory stood at the merge base "
    "and is gone whole"
)

# The pull request that moves the root to local mode deletes every
# declaration with the root.
ROOT_LEFT_SAYS = (
    "the tree the check reads has no top-level `{home}` entry, so nothing is "
    "declared: the routing declarations this pull request deletes left the "
    "tree with the root, and the review-chain check {trailers}"
)

# The trailer a session's commit ends with (`docs/checks/the-routing-check.md` *At
# the pull request*), and its one value that names no work item. TRAILER is
# the key a session writes. KEYS are the keys the check reads, written as their
# own literals and built from nothing above, so that a move of TRAILER takes no
# key from the check; git's own trailer parser matches them case-folded, and a
# message quotes the key as the commit carries it.
TRAILER = "AICD-Routing"
KEYS = ("IADD-Routing", "AICD-Routing")
NO_WORK_ITEM = "no work item"
UNDECLARED_TRAILER = (
    "commit {sha} carries `{key}: {item}`, and no routing declaration "
    "this pull request judges names that work item: commit its `routing.md`, "
    "naming this branch, or correct the trailer"
)
LOCAL_TRAILER = (
    "commit {sha} carries `{key}: {item}` in a repository whose root "
    "is local, where no routing declaration is committed for it to name: "
    "printed, not judged"
)
NO_WORK_ITEM_TRAILER = (
    "commit {sha} carries `{key}: " + NO_WORK_ITEM + "`: its session recorded "
    "that the change belongs to no work item, and nothing here checks it "
    "further"
)
# What the review-chain check did with the commit trailers where nothing is
# declared: judged them, or, at a local root, printed them
# (`trailer_findings`).
JUDGED_TRAILERS = "judged the commit trailers and nothing else"
PRINTED_TRAILERS = (
    "judged nothing: at a local root each commit's "
    + " or ".join(f"`{key}`" for key in KEYS)
    + " trailer is printed, not judged"
)


def routing_trailers(root, base):
    """`[(commit, key, value)]` for each trailer of this pull request's own
    commits under a key of KEYS, oldest first and in the order a commit holds
    them, or None where git cannot list them. The key is the one the commit
    carries, in the case it carries it.

    The commits are `base..HEAD` with merges left out, read by git's own
    trailer parser so the key matches as git matches it. A commit someone
    other than its author committed is not judged: a person's cherry-pick or
    rebase of a session's commit, and GitHub's squash or rebase-merge, carry
    a trailer their committer did not write, and a session's own commit is
    committed by its author. The two emails are
    compared as git records them, case-folded, so a session whose committer
    email differs from its author email is not judged either."""
    out = git(
        root,
        "log",
        "--no-merges",
        "--reverse",
        "-z",
        "--format=%H%x1f%ae%x1f%ce%x1f%(trailers:"
        + ",".join(f"key={key}" for key in KEYS)
        + ",separator=%x1e)",
        f"{base}..HEAD",
    )
    if out is None:
        return None
    found = []
    for entry in out.split("\0"):
        parts = entry.strip("\n").split("\x1f")
        if len(parts) != 4:
            continue
        sha, author, committer, lines = parts
        if author.strip().lower() != committer.strip().lower():
            continue
        for line in lines.split("\x1e"):
            key, _colon, value = line.partition(":")
            if value.strip():
                found.append((sha.strip(), key.strip(), value.strip()))
    return found


def trailer_findings(trailers, judged, local=False):
    """`(problems, notices)` for TRAILERS, each `(commit, key, value)`: a value
    naming a work item that is not among JUDGED, the ids of the declarations
    this pull request judges, is a problem; `no work item` is a notice. Where
    LOCAL, the root is under the common git directory and no declaration is
    ever committed, so a work item's value is a notice too."""
    problems, notices = [], []
    for sha, key, value in trailers:
        if value == NO_WORK_ITEM:
            notices.append(("", 0, NO_WORK_ITEM_TRAILER.format(sha=sha[:8], key=key)))
        elif local:
            said = LOCAL_TRAILER.format(sha=sha[:8], key=key, item=value)
            notices.append(("", 0, said))
        elif value not in judged:
            said = UNDECLARED_TRAILER.format(sha=sha[:8], key=key, item=value)
            problems.append(("", 0, said))
    return problems, notices


def commit_of(root, ref):
    """The commit `ref` names in `root`, or None. `resolves` asks it."""
    out = git(root, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    return (out or "").strip() or None


def resolves(root, ref):
    """Whether `ref` names a commit in `root`.

    `main` asks this of its `--baseline` before it reads anything at that
    ref, so a CI checkout too shallow to hold the base branch is exit 2
    rather than a diff read against nothing."""
    return commit_of(root, ref) is not None


def merge_base(root, ref):
    """The last commit `ref` and `HEAD` agreed on, or None.

    `main` asks `settled` at this commit, and not at `ref`. The ref it
    passes is the branch the pull request merges into, and that branch
    MOVES: the moment one work item squashes into it, every sibling branch
    cut before that squash has the squashed item's files at the ref and never
    had them at all.

    On a branch checkout the merge base is the fork point. At GitHub's merge
    of the head into the base, which a pull request check checks out where its
    workflow's checkout names no `ref:`, it is the base's tip. Either way a directory present there and absent here was
    removed by THIS branch, and one that arrived on the base after the branch
    was cut is not this branch's business.

    None for two states: unrelated histories (exit 1, empty output) and a
    `HEAD` that names no commit (exit 128). A shallow clone whose base ref
    resolves while their common ancestor sits beyond the graft lands in the
    first."""
    out = git(root, "merge-base", ref, "HEAD")
    return (out or "").strip() or None


def file_lengths(root, fork):
    """`(problems, notices)`, each `(path, 0, sentence)`, for the `File
    length` key of the root `lib/optin.py#home_at` resolves at ROOT, as
    `lib/file_length.py#read` reads HEAD's tree against FORK, the merge
    base. The arm runs on every pull request, declared or not, and holds no
    judgment of its own: what is counted, refused and named, each file
    grown past the guide among the notices, is the reader's.
    No root, which is what a check in CI finds where the root is local,
    reads no key and gives no line."""
    reader = sibling.load(FILE_LENGTH_READER)
    home = OPTIN.home_at(root, OPTIN.git_common_dir(root))
    found = reader.read(root, home, fork)
    problems = [(path, 0, said) for path, said in found.refusals]
    notices = [(path, 0, said) for path, said in found.notices]
    return problems, notices


def settled(root, ref, directories):
    """The DIRECTORIES that stood at REF, each a settle where it is gone whole.

    **The one predicate**, which `retired` asks of the merge base `main`
    computes, handing it only directories absent on its head side. Its rule
    is `docs/checks/the-fold.md` *The fold, and what tells it from a
    deletion*. A directory is settled when it held a
    file at REF. What its record held there and what the policy root holds
    of its design are not read: the settling session writes each section in
    its own words, and the settle's pull request states each decision for
    review. A directory a pull request empties only in part never reaches
    here, since its caller passes only the directories that are gone."""
    return {d for d in directories if tree_at(root, ref, d)}


def tree_at(root, ref, directory):
    """Repo-relative paths under `directory` at `ref`; the disk when `ref` is
    None. `directory` is `/`-joined, and so is every path returned. At a ref
    the paths come from `-z`, which quotes none, whatever `core.quotePath`
    says."""
    if ref is None:
        top = GITCMD.under_root(root, directory)
        out = []
        for here, dirs, files in os.walk(top):
            dirs.sort()
            for name in sorted(files):
                rel = os.path.relpath(os.path.join(here, name), root)
                out.append(GITCMD.git_path(rel))
        return out
    out = git(root, "ls-tree", "-r", "-z", "--name-only", ref, "--", directory)
    return [rel for rel in (out or "").split("\0") if rel]


def retired(root, fork, records):
    """The work item directories of the removed declarations that read as a
    settle: each stood at the merge base and is gone whole, asked of the one
    predicate, `settled`. RECORDS maps each declaration
    to its text at HEAD; a directory the disk still holds is a deletion of
    part of it, and never reaches the predicate."""
    gone = [os.path.dirname(rel) for rel, text in records.items() if text is None]
    gone = [d for d in gone if not os.path.isdir(os.path.join(root, d))]
    return settled(root, fork, gone)


def main(argv=None):
    """The check. Returns the exit code."""
    ap = argparse.ArgumentParser(
        prog="chain-check",
        description="At the pull request: the declared parties left the records "
        "they owe, and the records agree with HEAD.",
    )
    ap.add_argument("--baseline", metavar="REF", required=True)
    ap.add_argument("--root", default=".")
    ap.add_argument("--worktree", action="store_true")
    ap.add_argument(INSPECTING, action="store_true")
    args = ap.parse_args(argv)
    global WORKTREE
    WORKTREE = args.worktree
    try:
        # The run writes nothing, so git answers each read once in it, the
        # body arm's and the rule-changes arm's among them.
        with GITCMD.one_run():
            return _checked(args)
    except GITCMD.Failed as unanswered:
        print(f"chain-check: {unanswered.line}", file=sys.stderr)
        return 2


def _checked(args):
    """The check over parsed ARGS, for `main`, which reads a git that did
    not answer before the file-length arm; a git that does not answer after
    it is read here, so its line stands before the arm's notices. Returns
    the exit code."""
    try:
        routing = sibling.load(ROUTING)
    except (OSError, SyntaxError, ImportError) as exc:
        print(f"chain-check: the shared reader would not load ({exc})", file=sys.stderr)
        return 2
    root = OPTIN.toplevel(os.path.abspath(args.root))
    if not root:
        print(f"chain-check: {args.root} is not in a git repository", file=sys.stderr)
        return 2
    if not resolves(root, args.baseline):
        print(
            f"chain-check: --baseline {args.baseline} does not resolve in {root}; "
            "a shallow checkout lands here",
            file=sys.stderr,
        )
        return 2
    diff = changed(root, args.baseline)
    if diff is None:
        print(f"chain-check: cannot diff against {args.baseline}", file=sys.stderr)
        return 2
    paths, moved = diff
    fork = merge_base(root, args.baseline)
    home = routing.optin.HOME
    work_items = f"{home}/{routing.optin.WORK_ITEMS}"
    own, why = declared_for_this_branch(root, routing, work_items)
    # A declaration naming this branch is always this pull request's; any
    # other one another pull request's squash carried was judged there.
    declarations, carried = set(own), []
    for rel in changed_routing(paths, moved, work_items):
        by = None if rel in own else carried_by(root, args.baseline, rel)
        if by:
            said = CARRIED_SAYS.format(sha=by[0][:8], subject=by[1])
            carried.append((rel, 0, said))
        else:
            declarations.add(rel)
    declarations = sorted(declarations)
    # Where the tree the check reads has no top-level entry at the root's
    # name, nothing is declared: the pull request moving the root to local
    # mode leaves it so. That tree is HEAD, and the working tree under
    # `--worktree`, where `read_record` and `changed` read the declarations
    # from. An entry is anything at that name, a file or a link as much as a
    # directory, so a root that is not a directory, or one whose marker alone
    # left, keeps the declarations judged. Where git exits non-zero, `git()`
    # is None and the declarations stay judged.
    if WORKTREE:
        gone = not os.path.lexists(os.path.join(root, home))
    else:
        gone = git(root, "ls-tree", "HEAD", "--", home) == ""
    # At a local root every work item's trailer is printed, not judged
    # (`trailer_findings`), and the notice says which the run did.
    local = bool(local_root(root, routing))
    if declarations and gone:
        said = PRINTED_TRAILERS if local else JUDGED_TRAILERS
        declarations, why = [], ROOT_LEFT_SAYS.format(home=home, trailers=said)

    if args.inspecting:
        strict = True
        print(f"chain-check: {INSPECTING_JUDGED_SAYS}")
    else:
        state, where = pull_request_state(root)
        unseen = state == "unknown" and not event_payload_present()
        strict = state != "draft" and not unseen
        print(
            f"chain-check: {UNSEEN_SAYS} ({where})"
            if unseen
            else f"chain-check: judged as a "
            f"{'draft' if state == 'draft' else 'ready'} pull request ({where})"
        )
    if WORKTREE:
        print("chain-check: reading the working tree (--worktree); CI reads HEAD")
    kind = "error" if strict else "notice"
    # The file-length arm, on every pull request, declared or not. Every
    # notice of the run waits in `deferred` and prints in `finally`, where the
    # `Order` paragraph of the module docstring places each line. GitHub's
    # runner reads a workflow command on either stream.
    length_problems, length_notices = file_lengths(root, fork)
    for rel, line, message in length_problems:
        CONSOLE.emit(CONSOLE.annotate(kind, rel, line, message))
    code = 2
    deferred = list(carried)
    try:
        trailers = routing_trailers(root, args.baseline)
        if trailers is None:
            print(
                f"chain-check: cannot read the commits after {args.baseline}",
                file=sys.stderr,
            )
            return 2
        judged_ids = {os.path.basename(os.path.dirname(rel)) for rel in declarations}
        problems, notices = trailer_findings(trailers, judged_ids, local=local)
        if not declarations:
            deferred.append(("", 0, why))
            deferred.extend(notices)
            for rel, line, message in problems:
                CONSOLE.emit(CONSOLE.annotate(kind, rel, line, message))
            code = 1 if (problems or length_problems) and strict else 0
            return code

        # A declared work item's commit can write another work item's section
        # without touching its `routing.md`, so the diff's designs are read too.
        judged = {os.path.dirname(rel) for rel in declarations}
        edited = [
            item
            for item in edited_work_items(root, args.baseline, paths, moved, work_items)
            if item not in judged
        ]
        chained, direct = [], []
        # What the rule-changes arm reads of the tree for pins and copies, read
        # once on the first design with operations.
        sources = {}
        texts = {rel: read_record(root, rel) for rel in declarations}
        by_settle = retired(root, fork, texts)
        # The judged work items whose declaration reads, which the body arm
        # chooses its one work item from.
        bodied = []
        for rel in declarations:
            item = os.path.dirname(rel)
            text = texts[rel]
            if text is None:
                if item in by_settle:
                    notices.append((rel, 0, SETTLE_SAYS))
                else:
                    problems.append(
                        (
                            rel,
                            0,
                            "git does not carry this file at HEAD: a declaration CI "
                            "cannot open is not a declaration",
                        )
                    )
                continue
            declared = routing.parse(text)
            if declared is None:
                problems.append(
                    (
                        rel,
                        0,
                        "not a readable declaration: it needs a `Review`, a "
                        "`Destination` and a `Branch` row",
                    )
                )
                continue
            bodied.append(item)
            problems.extend((rel, 0, p) for p in frame(routing, root, item, declared))
            found = rule_changes_of(root, [item], notices, sources, fork)
            if found is None:
                return 2
            problems.extend(found)
            if declared["review"] == routing.CHAIN:
                # What the inspector writes beside the gate's run: a notice
                # under `--inspecting`, and a problem otherwise.
                owed = []
                problems.extend(
                    records(routing, root, item, rel, args.baseline, notices, owed)
                )
                (notices if args.inspecting else problems).extend(owed)
                chained.append(item)
            else:
                direct.append(item)
            notices.extend(unread(routing, root, item, item in chained))
            gate = broad_gate(root, item, args.baseline, notices)
            gate += inspection(root, item, args.baseline, notices)
            if args.inspecting:
                notices.extend((p, n, f"{INSPECTING_SAYS}: {m}") for p, n, m in gate)
            else:
                problems.extend(gate)
        text, said = (None, BODY_WORKTREE) if WORKTREE else pull_request_body()
        try:
            found, unread_body = body(root, bodied, text, said, args.baseline)
        except Unreadable as exc:
            print(f"chain-check: {exc}", file=sys.stderr)
            return 2
        notices.extend(unread_body)
        if args.inspecting:
            notices.extend((p, n, f"{BODY_INSPECTING_SAYS}: {m}") for p, n, m in found)
        else:
            problems.extend(found)
        found = rule_changes_of(root, edited, notices, sources, fork)
        if found is None:
            return 2
        problems.extend(found)
        found = originals_of(routing, root, home, paths, chained, direct)
        if found is None:
            return 2
        for rel, line, message in found:
            # The inspection's line is the inspector's to write, so `--inspecting` reads
            # it as it reads every other inspection check.
            if args.inspecting and rel.endswith(f"/{OPTIN.INSPECTION}"):
                notices.append((rel, line, f"{INSPECTING_SAYS}: {message}"))
            else:
                problems.append((rel, line, message))

        deferred.extend(notices)
        for rel, line, message in problems:
            CONSOLE.emit(CONSOLE.annotate(kind, rel, line, message))
        code = 1 if (problems or length_problems) and strict else 0
        return code
    except GITCMD.Failed as unanswered:
        # `main`'s line, said here so that it stands before the notices.
        print(f"chain-check: {unanswered.line}", file=sys.stderr)
        return 2
    except Exception:
        # An arm raised: its traceback is the reason, printed here so that it
        # stands before the notices `finally` prints on stderr. The run exits
        # 1, as an exception leaving the interpreter does, so no exit code
        # moves.
        traceback.print_exc()
        raise SystemExit(1) from None
    finally:
        stream = sys.stderr if code == 2 else sys.stdout
        for rel, line, message in deferred + length_notices:
            CONSOLE.emit(
                CONSOLE.annotate("notice", rel, line, message),
                lambda text: print(text, file=stream),
            )


if __name__ == "__main__":
    sys.exit(main())
