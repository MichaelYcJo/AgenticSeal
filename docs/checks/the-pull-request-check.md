# The pull request check

What `skills/code-review/scripts/chain_check.py` reads at a pull request, for
a person who changes it; the inspector cites its code.

## What the check reads at the pull request

**`chain_check.py` reads the declaration, the frame, the `## Rule changes`
section of each `frame/design.md` it parses, the records, the broad gate's
file, the inspector's inspection, the pull request's body where the run's
event payload holds it, the `IADD-Routing` and `AICD-Routing` trailers of the pull request's
own commits, the line counts of the commits after the last round record
with `agentory/config.json`'s `Small change` key, on every pull request
`agentory/config.json`'s `File length` key with the line counts of the
files its `paths` name, where `agentory/parity.json` is declared the
migration config's `Baseline commit`, and, against a design's operations,
the string constants of the test files under `tests/` and the rule
documents; of a round record it reads nothing else.** It judges the
`routing.md` naming the pull request's branch and every one its own commits
add or change. A ready pull request fails on any refusal, each named
`path:line  why`; a draft, or a run that observed no pull request,
prints the same lines and exits 0. The run of `agentic gate` under
`--inspecting`, in the preflight and in the broad run alike, reads no
pull request's state and judges as at a ready pull request, so a
refusal the pull request would meet arrives before it opens. The arms
that read what is written after that run, `trail/gate.md`,
`inspection.md` with its `original:` and `confirms:` lines, and the body the
inspection mark stands in, print there and do not fail.
check: tests/skills/test_chain_check.py

**An item is judged at the pull request that carries it.** A declaration
that reached the branch inside another pull request's squash, where every
commit after the base that touched it is a squash merge GitHub committed with
a subject ending `(#N)`, was judged at that pull request. The check names it
with the squash and judges nothing else of it. So the release pull request
into `main` judges the declarations naming the release branch and those a
commit made on the release branch itself changed, never an item squashed into
it, whose records name commits the squash orphaned. It errs both ways, by
the commit's signature: a squash a person committed, or one whose subject
lost its number, reads as the branch's own and is refused loudly, and a
commit someone makes under GitHub's identity with a number reads as carried.
check: judged-where-carried

**Of a round record the check reads its `aicd` blocks and its finding headings, and refuses what it cannot read.** It reads every block `docs/forms/the-round-record.md` *The round record* describes, and a ready pull request fails for any line that grammar refuses. It names each file under `trail/rounds/` whose name is no `round-N.md` as one it did not read, so a record under another name is a line of the check's output and never a silent pass, and it names each fence whose info string's first word, case folded, is `iadd` or `aicd` and whose line is neither of the block's openers, which changes no exit code. It fails, too, while a finding has no close block; for a `fixed` naming a commit HEAD does not descend from, or one that changed no path the finding's or its close's `location:` names; for a reference naming no earlier record, or a finding that record does not hold, and any reference in round 1; and for a `fixed` or `rejected` finding the next record names on no `confirms:`, `reopens:` or `regression:` line. An `aicd` block inside another fence is part of that fence, so a finding whose block stands inside its fix block lacks its finding block and is refused for it, and a whole finding written inside a closed fence is no finding: the orchestrator's read of the record before its commit, against the template, is what catches it. A record written before the fields stood in blocks holds no round block, and is refused with one message naming the template. A fence that never closes, which would hide every block after it, is refused at the line that opened it. A line
outside every fence that begins with `<!--` is refused at its line, because
the check reads a comment as text. Each refusal names the record, the line and the
finding's heading. No emoji is read, and neither severity nor answer
decides anything. It errs two ways where the
shape holds and the fact does not: a `fixed` commit that touches a named path and fixes nothing passes, and who reads the fix is the verifying round's proofer, whose `confirms:` line the check then requires, or the inspector where the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives the fix to it; and a fence
closed on the wrong line hides the lines between it and its false closer
without being unclosed, which the orchestrator's reading of each record
against the template and the next round's reading of the earlier records
are there to catch.
check: round-record-read-by-label

**The last record is at HEAD, or only the work item's own records follow
it, or the commits that follow it are small by count and the inspection
confirms each of its `fixed` findings that no round read; and none of its
findings is `rejected`.** The commits after the last record's `target:`
are small by count where `lib/small_change.py` reads them so, by the
counted clause of `skills/implement/orchestration.md` *A small change* and
`agentory/config.json`'s `Small change` key. A `rejected` finding of the
last record is refused and owes a verifying round, since no round after it
read the rejection. A `fixed <commit>` finding of the last record whose
own block's `location:` names a place under `agentory/threads/<id>/`, and
whose commit touched only that directory, passes: the inspector reads it
at HEAD (`agents/inspector.md` step 2), and a path outside the directory
that the finding names beside a record owes no round, since the inspector
reads what the finding asked of that path (step 4). In this repository's
round records up to 2026-11-27, 19 findings that named such a path were
fixed by a commit that touched the records alone, and no round after one
found a change that path was owed and did not get (#1632). Every other `fixed` finding of the last record, and every commit after the last record's `target:` that touches a file outside `agentory/threads/<id>/`, is judged by the count. Each merge commit after that `target:` is read by what its resolution changed, through `lib/merge_resolution.py`, and not by the base's commits it brings, which were each reviewed in their own pull request. A merge whose resolution changed a path outside `agentory/threads/<id>/`, or whose resolution cannot be read, owes a verifying round whatever the count, since a resolution made by hand is a change no round read: the last record is refused with the words that one is owed, and no `fixed` finding of it is owed a `confirms:` line. A merge that git makes the same way on its own, and one whose resolution changed only the work item's records, owe nothing.
A git command of that reading that exits non-zero, the listing of the
merges among them, refuses the last record once, naming git's line and
owing no round, since what follows the `target:` was then not read.
Where the commits are small by count, no
verifying round is owed, and each such finding is owed a `confirms:` line
in the newest verdict block of `inspection.md`: until that line stands,
the check names the finding and says the inspector's confirmation is
owed, so a ready pull request fails on that line and a draft prints it. A
`confirms:` line of that block that names no finding of the last record
reading `fixed <commit>` is refused at its line. Where the commits are not
small by count, or the key will not read, each such finding and the first
such commit is a fix nobody reviewed, refused with the count and the bound,
or why there is none, and with the words that a verifying round is owed,
since a change to the records does not answer, unread by a round, a
finding the round placed wholly outside them. Those are the rule the row
*No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not
licence to skip a party* cites. A last record whose findings all read
`deferred <home>` or a `fixed` that passes, or that holds none, passes.
check: last-record-at-head

**Where `agentory/config.json` names no check in `Test runner`, the broad run has one home, `trail/gate.md`, on either routing answer.**
`agentic gate --record <item>` appends there, on a run that passed and on
a run that failed only in test files that fail at the base's code, below
the block of every earlier run, an `aicd` block holding
`run: <tree> against <base>`; then, on the second kind of run, an
`on-base:` line naming each such file the record of the gate's own run
at the base holds failing, and an `on-base-by-hand:` line naming each
such file the orchestrator named after its own run at the base, each
path in backticks; then, where the run read a file the change grew past the
`File length` key's `guide`, one `grew:` line naming the guide and each such file
with its line count; and last, where the copy of the plugin that ran is not
the gated tree's own and its manifest names a release, `plugin: <version>`,
the release whose gate took the run. It appends nothing where the last
block names the same run, the same files on those two lines and the same
release, so a plugin updated between two runs at one commit leaves a block
naming the release that composes now. The check reads the shape of an
`on-base:` and an `on-base-by-hand:` line and decides nothing on the
files they name, which the inspector reads. Where the run passed on the
command's second run at `HEAD`, the gate also appends one line directly below that block for each file the first
run failed, which names the file in backticks and the word
`failing in one run of two`. Every other run that fails appends no block, and
appends at the end of the file one such line for each file it read `failing in one run of two`,
which also names the failed run's tree and base. Those lines stand outside
every block, so the check reads them as prose and decides nothing on them,
and a file that holds such lines and no run block is refused as one with
no run block. The `grew:` line states what that run read at its tree,
`agentic pr-body` copies it with the block, and the check decides nothing
on it; the `plugin:` line is read by the workflow's step before the check
(below). At a ready pull request its newest run, the last block, is HEAD,
or only the work item's records follow it.
check: tests/skills/test_gate_file.py tests/skills/test_chain_check.py

**Where `agentory/config.json` names a check in `Test runner`, the broad gate arm reads no `trail/gate.md`.** The check the key names runs the broad gate on the pull request's head, in the same workflow run as this check or in a run beside it, so this check cannot read its result: `agentic pr-wait` and `agentic pr-merge` read it, and the base branch's ruleset holds a person's merge where it requires the check. The arm opens no gate record, refuses none that is absent or behind HEAD, and prints one notice naming the key and the check. A key that will not read is refused at `agentory/config.json`, since a key read as absent would ask a record the repository no longer writes. The value `local` is the key written out and reads as an absent key does. `lib/broad_gate_check.py` is the key's one reader.
check: tests/skills/test_chain_check.py

**The check reads no record of the old table's shape.** It opens the
records of the work items this pull request's own commits declare or change
and no other, so a record a merged pull request left behind is never judged
at a pull request again, whatever its shape. One reader outside the check still opens merged records: the release
workflow's `mark` job reads every record of a release with the
`chain_check` of the tree it runs from. A record of an older shape under an item this pull request carries holds no round block, and is refused with the message that names the template. A work item in flight across a change to the grammar meets the change as its records stand: its round records are rewritten into blocks, and its `inspection.md` and `trail/gate.md` take a block below their old text when the inspector and `agentic gate --record` run again. An added field is never supplied after the round that would have written it, so an item whose records predate an added field merges before the change or has its rounds written after it. A record written before a line was added lacks
it, and the lack is no finding for a later round.
check: old-table-shape-refused

**The check reads the diff as declarations, not as file identity.** It diffs
without rename detection, so a deleted declaration beside a similar added one
is two declarations and the deletion is judged, except where the tree the
check reads has no top-level `agentory` entry. A deletion whose work item's
directory stood at the merge base and is gone whole reads as a settle and
is accepted (`docs/checks/the-fold.md` *The fold, and what tells it from a
deletion*). A declaration moved with its
bytes unchanged is neither judged nor missed, because the pull request that
only moved it did not make it.
check: tests/skills/test_chain_check.py

**The check parses the `## Rule changes` section of the `frame/design.md` of
every work item whose `routing.md` it judges, and of every work item
`frame/design.md` the pull request's own commits add or change, with
`skills/settle/scripts/rule_changes.py`, the one reader of that
section, and a section the reader refuses is a refusal at the line the
reader names, carrying the reader's reason.** `settle` groups the
released designs by the sections their rule changes name, and a design
whose section does not parse joins no group, so a section first read
there is a rule change the settle can place only by reading the whole
design, with no pull request left to fix it in. A
declared work item can edit another work item's section without
touching that work item's `routing.md`, which is why the diff is read
as well as the declarations. A pull request that declares nothing
reads no `frame/design.md`. A `frame/design.md` a squash of another pull request
carried, and one the pull request only moved, are read at the pull
request that made them. A `frame/design.md` with no `## Rule changes` section
is left alone here, and the settle reads such a design whole. The refusal
reads a fact from the file and puts no question to a person.
check: rule-changes-read-at-the-pull-request

**Where `agentory/parity.json` is declared and the change reaches outside
`docs/` and `agentory/`, every round record of a work item declaring `through the review chain` carries one `original:` line in its round block naming the migration config's baseline.** The check reads `agentory/parity.json` at HEAD
and the paths the pull request changes against its base, through the
parity arm's own rule for a change confined to the document roots. A
diff it cannot read ends the check with exit 2 before any record is
judged. A ready pull request fails while a round record holds no
`original:` line, or holds one whose commit and the
`Baseline commit` key's SHA are not one a prefix of the other, and a
migration config whose `Baseline commit` holds no SHA fails it too. Each refusal names the record,
or the config, and both commits where two are compared. The proofer writes the line in the round where it compared that
round's target with the original through `legacy-parity`. A round that
could not resolve the original writes no line and raises an `unread`
finding, so the refusal stands until a round compares. What the check
cannot read is whether the comparison was a good one, which is the
proofer's.
check: parity-at-the-pull-request

**Where `agentory/parity.json` is declared and the change reaches outside
`docs/` and `agentory/`, the `inspection.md` of a work item declaring
`straight to the PR` carries one `original:` line in its newest verdict block naming the migration config's baseline.** The inspector writes it after comparing the audited
commit with the original through `legacy-parity`, and the check reads it by
the rule a round record's line is read by: a ready pull request fails while
the inspection holds no such line, or one whose commit and the
`Baseline commit` key's SHA are not one a prefix of the other. What the
check cannot read is whether the comparison was a good one, which is the
inspector's.
check: parity-in-the-inspection

**On every pull request, the check reads the `IADD-Routing` or `AICD-Routing` trailer of
each of its own commits, as `docs/checks/the-routing-check.md` *At the pull
request* states.**
check: routing-trailer-at-the-pull-request

**Where the tree the check reads has no top-level `agentory` entry, the
check reads nothing as declared.** The tree is HEAD, and the working
tree under `--worktree`. The pull request that moves a root to local
mode deletes every `routing.md` with the root, and a deleted declaration
is otherwise judged. With no `agentory` entry there is nothing to declare,
so the check judges the trailers as for any pull request that declares
nothing. Where git cannot say whether HEAD has the entry, the
declarations stay judged.
check: nothing-declared-nothing-owed

**Each check line inside an `add` or `change` `to` of a design whose `## Rule changes`
the check parses is read by `skills/settle/scripts/rules.py`, the reader `agentic rules
--check` uses, and a line that reader refuses is a refusal at its line in the design,
carrying the reader's reason.** The build writes each `to` into the policy root as it
stands, where `agentic rules --check` reads the line. The check reads the line in the
design, so a line that reader refuses is refused at the operation that states it, and
its correction is the frame's and not a second edit of the policy root. A line that
opens like a check line and is not one is named at its line as not read and refuses
nothing. A `from` is read for no check line, since nothing writes a `from` into the
policy root.
check: a-check-line-in-a-to-is-read-at-the-pull-request

**For each operation of a design whose `## Rule changes` the check parses, the check
names the test pins and the copies the operation will make, each as a notice at the
operation's line in the design, and refuses nothing for them.** A pin is a string
constant of at least four words in a Python file under `tests/`, read through `ast` with
its docstrings left out, that a `from` holds, or the section a `remove` with no `from`
takes out, and that the `to` does not hold. The section a `remove` takes out is read
from the working tree, and from the merge base with the base branch where the build has
already taken it out there. A copy is a run of 15 words a `to` shares with another rule
document, read as `tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads
one, through `skills/settle/scripts/passages.py`. The build writes a design's operations
into the policy root in the work item's own pull request, so a pin and a copy meet the
suite there. A narrow run reads the files of the slice it touched, so without the notice
a pin in a file outside that slice meets the suite first at the broad run, after the
rounds. The proofer weighs each notice at review. A pin of a rule's wording and a copy
another file keeps once the operation is written are findings, and the build repoints a
pin of a fact. A source the reading cannot read, a test file, a rule document, a section
a `remove` names or a file listing, is named as not read. A pin the reader cannot list,
such as a literal built at run time, meets the suite at the work item's broad run.
check: a-rule-change-names-the-pins-and-copies-it-breaks

**Where the run's event payload holds the pull request's body, a ready
pull request passes only where that body is what `agentic pr-body` composes
at HEAD for the one judged work item the pull request carries: its
`pr.md`, the heading, the inspection mark where the `Pull request inspection mark` key reads `yes` and the work item is cleared at HEAD, the quotes of the prefix row and of each row a person answers, the records' copy, a link to each file git carries under the work item's
`screenshots/` at HEAD, where the work item holds a round record, the
flowchart of its path in lanes with what each step did listed under it, and each line after the title of the work item's `user-flow.md` where it stands.** The
layout of that body is `docs/forms/the-inspection.md` *The inspection*'s.
A body that lacks a screenshot's link, or links it at another commit,
differs on that line, and the refusal names the file. Where `agentory/config.json`'s two language keys differ, the body
the check compares opens with the work item's `pr.<lang>.md` and then
`pr.md`, as `agentic pr-body` composes it, and where either key is absent
the check refuses on `agentory/config.json`, as `agentic pr-body` does. The
check reads the body from the file `GITHUB_EVENT_PATH` names, the file it reads the draft state from, and compares it through
the function `agentic pr-body --check` compares with, so the orchestrator's check of a body file and the pull request read the body by one code path. Each differing line is
refused on the work item's directory at line 0, since the body is no
file of the checkout, and the refusal names the body's line and the
record's line, the fixed line, the screenshot's link or the drawing's line
the composition gives there; a cause
placed at a record, such as a missing `pr.md`, is refused at that
record's path and line. A body written before the inspector's verdict
differs on the mark's line alone, and the refusal names that line. The
mark's address carries no version, so the installed plugin and the copy
the check runs compose one line whatever release each is. Where the
payload holds no body, as a run outside CI, `--worktree` and the run of
`agentic gate` under `--inspecting` do, the body is named as not read and
nothing is decided on it; under `--inspecting` a difference is a notice.
Where the pull request carries more than one judged work item holding a
`pr.md`, or several judged work items none of which holds one, the body
is named as not read for each, since one body is one work item's. The
workflow runs on `edited`, because a body edit is no commit and the
`edited` payload carries the new body. It errs where the
payload is not the body GitHub shows: a re-run of an old run replays the
body the run began with, and an `edited` event on a merged pull request
runs the check against a tree the branch's commits are not in, where the
red gates nothing. In local mode nothing is declared, and the body is held by the orchestrator's run of `agentic pr-body` after the inspection alone.
check: body-is-what-pr-body-composes

**On every pull request, declared or not, the check reads
`agentory/config.json`'s `File length` key, refuses each file past the
key's `limit` that its `exceptions` do not name, and names each file
past its `guide` that the pull request grew.** The gate runs on the
orchestrator's machine, and a pull request a person opens never passes
through it, so the limit is held here as well. The key's home is
`templates/setup/config.md` *File length*, which states what is
counted, refused and named and what each state of the key does, a
`config.json` that will not read among them, and
`lib/file_length.py` is its one reader, for this check and for
`agentic gate`. A refusal fails a ready pull request and prints at a
draft, as every refusal of the check does, and a grown file's notice
refuses nothing. A base the check cannot diff ends it with exit 2
before this reading, as before every other arm, so nothing is counted
there.
check: tests/skills/test_chain_check.py

**The workflow runs the check from the release that the gate record of the
branch's work item names, and from the release its own clone step pins
where no record names one.** A session composes its records and its pull
request body with the plugin it has installed, and the check compares the
body with what its own copy composes, so a check from another release can
fail a body that nothing is wrong with.
`skills/code-review/scripts/checks_release.py`, run from the pinned clone
as a step of `templates/setup/hygiene.yml` before the check, reads the
`plugin:` line of the last run block of that work item's `trail/gate.md`
and clones the tag it names. No record names a release on a pull request
whose branch no `routing.md` names, in a tree with no records root, and
where the last run block holds no such line, as every record the plugin's
own repository writes from its tree. A `plugin:` line of another shape is
named as not read and decides nothing. A named release that cannot be
cloned, or whose clone holds no `lib/stop_commands.py`, fails the job and
is not replaced by the pinned one, because a check from a release the
record does not name is the mismatch this rule removes. The pinned script
reads a record that a later release wrote, so a release keeps what that
script reads: the `Branch` row of `routing.md`, the path `trail/gate.md`,
a run block's first line `run:`, and the `plugin:` line in its one spelling.
The run block's fence is the exception. A pinned script of v0.62.0 or later
reads a block opened with `aicd` or with `iadd`, one of a release before
v0.62.0 reads `iadd` alone, and `agentic gate --record` writes `aicd`. So a
workflow pinned to a release before v0.62.0 reads no release from such a
record, its checks run from the pin, and the pin's check refuses each round
record whose blocks open with `aicd` as holding no round block, until
`agentic pr-checks remove` and then `agentic pr-checks install` write the
workflow again. A workflow file that holds no such step runs its pinned
check on every pull request, and a pinned check whose reader does not know
the `plugin:` line refuses it.
check: tests/skills/test_checks_release.py tests/e2e/teammate/test_teammate_flow.py

**The workflow checks out the pull request's head commit, and the check
runs there, never at GitHub's merge of that commit into the base.**
GitHub attaches the workflow's run to the head commit, and the head is
the commit the broad run and the inspection judge. A checkout that names
no `ref:` takes the merge GitHub prepares, whose tree holds every change
the base gained since the branch forked, as the base stood when the run
started, and GitHub does not run the check again when the base moves.
The arms that read only commits read no commit of the base at that
merge. Five readings take files of that tree outside the work item's
records, though: the file length arm counts every file of the tree, the
rule changes arm resolves each check line's targets in it, the body arm
composes the body with the language keys and the inspection mark key of
the root's `config.json`, the parity arm reads the root's `parity.json`,
and the records arm's count of a small change reads the `Small change`
key. So at the merge a file of the base past the limit, a test the base
moved, or a key the base changed refused a branch for what only the base
changed (#2013). The tree that lands is read at the head once the head
holds the base's tip, which the orchestrator reads before it hands the
pull request over and `agentic pr-merge` reads again before the squash
(`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the
base into the branch*). The arms still read a merge
commit as before, because a workflow written before this rule checks out
GitHub's merge until `agentic pr-checks remove` and then `agentic
pr-checks install` write it again.
check: the-check-runs-at-the-head
