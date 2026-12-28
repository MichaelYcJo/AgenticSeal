---
name: verify
description: |
  Evidence protocol for completion claims (the Inspection Test): name the proving
  command before running it, show the check can fail, bind the result to a
  tree state, and label every claim executed, read or unverified.
  Use when: about to say done, fixed, passes, or complete; before a commit;
  before handing work to the review chain.
user-invocable: false
---

# The Inspection Test

The crafter opens two sections of this file at steps 5 and 7 of
`agents/crafter.md` *Order of work*: *The narrow command still has to be
able to fail*, for its table, and *Scope: cheap and often, broad and once*,
for its *Phase boundary* row and the paragraphs under the table.
`agents/crafter.md` *Job* also sends the crafter to *An absence claim
is only as good as the search behind it* for the lines of a keep file a phase
adds, changes or removes. The framer is sent to the same section for a keep
file, and to *Scope: cheap and often, broad and once* for a phase's suites.
Contract rule 25 sends each agent to the paragraph there opening **A suite's
command runs to its exit code in one call.** The proofer is sent from
`skills/code-review/SKILL.md` to *2. Able to fail* and to *The narrow command still has to be able to fail*.
`agents/inspector.md` cites *The hand-back's labels carry the claims,
and the one inspection is the inspector's* for the rule that section states.
The orchestrator reads this file with `skills/verify/orchestration.md`, which
holds the orchestrator's own two acts, the broad gate and the measurement of
each run, and which the crafter and the inspector do not open. Each
instruction below that names no actor binds the party making the claim.

A completion claim is a mark, and a mark must be *earned*: **a check that
cannot fail proves nothing, and evidence that outlives its tree state proves
less than nothing.** Freshness alone accepts any green command as proof; this
protocol asks more of the command.

A claim stands only when all four conditions hold.

## The four conditions

### 1. Named before run

State the proving command **before** executing it, next to the claim it
proves. Choosing the command after seeing what passes is how a test suite's
green becomes "feature works": the mapping from claim to command is the
verification, and the run only executes it.

### 2. Able to fail

Show the check CAN go red. For a bug fix: the reproduction failed before the
change (or fails when the change is reverted). For a new test: it was
observed failing against the pre-change code, shown by `agentic red` as
contract rule 15 states, or against a break of a unit the change adds,
shown by `agentic mutate`, except that a new test asserting that something
is not named, counted, read or let through, where it passes against the
pre-change code, is shown red the way contract rule 15 states. A check that has never been seen red is a
counterfeit mark. This is the condition generic gates skip, and the one
that catches assertion-free tests, mocked-away behavior, and wrong-file test
runs.

#### An absence claim is only as good as the search behind it

"There are no callers", "the original has no such branch", "nothing reads
this column": these are claims about the whole tree, and their entire
evidence is that one search did not find something. An existence claim comes
with a coordinate anyone can open; an absence claim comes with nothing to
open, so the cost of checking it is asymmetric and it tends to pass unread.

Condition 2 applies to the search itself: **run it against a case known to be
present.** A pattern that finds nothing there was broken, not the tree empty.
Report the command and the scope it ran over, so the next session re-runs it
instead of re-inventing it.

**A search that is to print lines the design keeps compares them with a
keep file.** A phase has at most one content search that is to print
lines the design keeps at its close, and its *Verified by* cell in
`frame/plan.md` names it. Where the design keeps lines of several patterns
in one phase, the cell joins them into one pattern, as `-P 'first|second'`,
over one pathspec, the union of their pathspecs where they differ. That
search has the keep file `frame/keep-<N>.txt`. A search that is to print
no line stays a search of its own and has no keep file. A *Verifiable how*
cell in `frame/design.md` that rests on a search that keeps lines names
the phase whose search it is, and runs no search of its own. The keep
file of phase `<N>` holds each line its search is to print
at that phase's close, written as `git grep` prints it with no line
number, `path:content`, and sorted under `LC_ALL=C sort`. Those lines are
the lines the design keeps and the lines a later phase changes or removes.
Where an earlier phase runs the same search, a phase's own lines are the
lines its keep file lacks and the earlier phase's keep file holds. Where
the old spelling stands in a path, `frame/keep-<N>-paths.txt` holds, the
same way, each path the path search is to print. A keep file names each
line it keeps, so a second line in a file that holds a kept line is
printed. A file named in the cell, a pathspec that excludes the file, or a
pattern narrowed past the kept line would hide that second line.
`frame/design.md` gives the reason for each kind of kept line, as a table
of kinds where many lines share one, and names the lines a later phase
changes or removes by the facts, each an `R<n>` of its
`## Statements of a rewritten fact`, that the phase's *Delivers* cell cites.
It does not copy the lines.

The commands below run from the repository's top level, because `git grep` run
from a subdirectory searches that subdirectory alone and prints paths
relative to it. `--no-color --no-line-number` keep a person's git
configuration from adding colour and line numbers to what `diff` compares.
`<dir>` is the work item's directory from the top level,
`agentory/threads/<work-item-id>`, which the commands exclude because the
frame quotes the search's pattern. `<pathspec>` states what the search is
about, `.` for a rename.

```
git grep --no-color --no-line-number -P '<pattern>' -- <pathspec> ':!<dir>' | LC_ALL=C sort | diff - <dir>/frame/keep-<N>.txt
git ls-files -- '<pathspec of the old spelling>' ':!<dir>' | LC_ALL=C sort | diff - <dir>/frame/keep-<N>-paths.txt
```

Each command prints nothing and exits 0 when the phase is done, and its
exit code is `diff`'s. A line that opens with `<` is a line the tree holds
and the keep file does not: a leftover, or a line the phase wrote that
holds a kept kind. A line that opens with `>` is a line the keep file
holds and the tree does not: a kept line the phase changed or removed.
Where the records root is local, the work item's directory stands outside
the tree, the exclusion is dropped, and `<dir>` in the `diff` operand is
the directory's path under that root.

**The framer writes each keep file before the build, and the builder keeps
it in step with the kinds the design keeps.** The framer writes it from
the commands' output at the commit `frame/design.md` names under its
title. Where a phase rewrites a kept line, as a rewrap does, or writes a
line that holds a kept kind, the builder writes the line, in the same
commit, into each keep file of its own phase or a later one that holds the
line by the statement of what a keep file holds, above. A kept line the
tree no longer holds leaves those keep files the same way.
A line of no kept kind goes into no keep file. A new kind is a departure
from the frame: the builder names it in the phase record, and the
orchestrator corrects the frame for it as
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* states. The phase record names
each line the phase added, changed or removed in a keep file, with its kind, and the round reads each against
the reasons `frame/design.md` gives. A fix pass's range file prints the
lines a range changes in a keep file, and no more.

An absence that no search shown to find a known case has demonstrated is
`unverified` and reads "not found", which is a different sentence from "not
there". Never promote one to a document: a policy or a rule built on a
search nobody could repeat is the same defect as a `read` reported as
passing, and the defect shows later, when a reader acts on the document.

#### A unit: `agentic mutate`

`agentic mutate` asks condition 2 of one unit, one break at a time, and
`skills/verify/agentic-mutate.md` holds the command, its verdicts and their
exit codes. A party that proves condition 2 of a unit opens that file
before it runs the command.

### 3. Bound to the tree

Evidence attaches to a tree state, not to a session. Note the state the
proof ran against (commit + dirty files); **any edit after the run voids
the claim**: re-run, don't re-tell.

### 4. Each claim labelled executed, read or unverified

Every claim carries one of three labels:

- `executed`: ran it, read the full output, checked the exit code.
- `read`: inferred from reading code, which is a judgment and not proof.
- `unverified`: names who or what can answer it.

Reporting a `read` as passing is the lie this whole skill exists to prevent.

## Procedure

1. List the claims this response is about to make.
2. For each, name the proving command (condition 1). Where no command exists,
   label the claim `read` or `unverified`, never "should work".
3. Run fresh; read the FULL output; record the exit code and the line that
   proves or refutes (conditions 2 and 3).
4. Where any claim is red or unproven, report the actual state. The claim is
   withheld, not negotiated.

## The hand-back's labels carry the claims, and the one inspection is the inspector's

An agent hands its claims back under condition 4's three labels, and a
proofer's report says what its review looked at. Neither holds a verdict
block: the inspector's `inspection.md` is the one record that holds one.

Two properties tell the inspector's inspection apart from every other account of a
run.

- **Scope.** An agent's hand-back covers what that agent touched. The
  inspector's inspection covers a tree that nobody edits outside the work
  item's records, which is why the rule that nothing outside those records
  is edited between the broad run and the pull request
  (`skills/code-review/broad-run.md` *Orchestrator: what the broad run covers
  and how it is read*) is one that inspection
  rests on.
- **Form.** The inspector's inspection is the only one drawn, and only over a verdict
  that earned it: the stamp is drawn from the inspector's `inspection.md` reading
  `cleared`, once per work item, at the end of the turn in which that file is
  written, as `docs/checks/the-stamp.md` *The stamp* states. The broad gate
  draws nothing: its line reads `BROAD GATE PASSED` or `BROAD GATE FAILED`
  and judges nothing. So seeing the drawing means the last inspection
  cleared the work.

A text that names an instance of an inspection says whose it is, as "the
inspector's inspection" does, by the rule `skills/writing-style/SKILL.md`
*여럿이 가질 수 있는 것은 누구 것인지 밝힌다* states.

## Scope: cheap and often, broad and once

Condition 3 decides where a broad check belongs. Evidence binds to a tree
state, so **any run followed by an edit was spent, not banked**.

Review rounds are edits already scheduled. Running the whole suite before
them measures a tree that is going to change.

| When | What runs | Label |
|---|---|---|
| Each slice | the tests for what the slice just wrote | `executed`, narrow |
| Phase boundary | for a phase a later phase of the plan builds on: the cases the phase's plan row names, each test file the phase changed, each test file that reads a path the phase changed, and the repository's tree-wide test files; for the plan's last phase, its only phase among them: the cases its plan row names and each test file the phase changed, and each test file that reads a path the phase changed and the tree-wide test files are the broad run's, in the last row, where the `Broad gate` key's command runs their suite, and stay in this set where it does not; for either, one command for each suite that owns a file of the set: the commands the phase's *Verified by* cell names | `executed`, scoped |
| Handoff to review | the command of the `Fast checks` key, once, over the tree, where the repository declares one, and nothing else broad | that run `executed`; the suite is `unverified`, and says so |
| Review rounds 1..n | the cases the fixes added or changed and each test file the fixes changed, with one command for each suite that owns a file of the set; each test file that reads a path the fixes changed and the tree-wide test files are the broad run's, in the last row, where the `Broad gate` key's command runs their suite, and stay in this set where it does not | `executed`, scoped |
| **Once the build and any review rounds have ended** | full suite, lint, typecheck, **once**, by the orchestrator | `executed`, broad, once |

The last row is the orchestrator's: `skills/verify/orchestration.md` *The
broad gate* says when it is taken, and `skills/code-review/broad-run.md` how
it is read against the base commit.

**The builder runs the `Fast checks` key's command once over the tree at
each hand-back.** `templates/setup/config.md` *Fast checks* gives the key: the
checks of the broad command that read the whole tree in seconds, which no
agent's other run reaches before the hand-back. The run comes after the
phase's other runs and before the commit that closes the phase, and in a
fix pass after the narrow set and before the hand-back. It covers every phase
and every fix pass, since the builder cannot know which hand-back is the
last. On a failure in a path the work item's branch changed since it was cut,
the builder repairs the path, with the repository's formatter for a format
failure and by hand for a test class the layout check refuses, moving its
cases where the repository's contribution guide puts them. It commits the
repair as a new commit, runs the test files the repair changed under their
suite, and runs the command again until it exits 0. A
failure in any other path, such as one a merge of the base brought, the
builder repairs nowhere: it names the path and the failing check in its
hand-back, and the orchestrator decides. A value that chains its checks with
`&&` runs none after the first that fails, so the builder then runs, each on
its own, every check the value chains after the failing one, acts on each as
this paragraph states, and names each of those runs with its command and exit
code in its hand-back. A command that exits with a code
that says a tool was not found, such as 127, is not the code's result: the
builder names the run `unverified` with the orchestrator as its answerer, and
quotes the line that said what was missing. The hand-back names the run
`executed` with the command and its exit code, names a key that will not read
as not read, and keeps the suite `unverified` (contract rule 2). Where the
repository declares no key, the builder runs nothing here.
check: tests/text/test_broad_gate_rule.py

**The plan's last phase and a fix pass run the files they changed, because
the broad run reads the rest of each suite its command runs.** The broad
run follows the last phase and the last fix pass, so their run of the files
that read a changed path or of the tree-wide files measures a tree that the
broad run measures again, wherever the `Broad gate` key's command runs
their suite. A file of a suite that command does not run, such as a
built-app or end-to-end suite a repository keeps out of it, has no later
run, so the last phase or the fix pass runs it under its own suite. A
change that breaks a test file of the broad run's suites that it did not
change fails the broad run there, which names the file, and the work
returns to the implement and review loop as `skills/code-review/broad-run.md`
*Orchestrator: what the broad run covers and how it is read* states of a `new`
failure. A phase a later phase builds on keeps the wide set, since the
next phase's builder starts on its tree before any broad run reads it.

**A plan row that names a class of test files gives the last phase the
files it names by name, and no more of the class than the *Phase boundary*
row keeps.** A plan row names a class by a command that lists the files that
read given paths, or in words. For the plan's last phase, the cases of the
set are the cases and files the plan row names by name, and the files the
phase changed. A member of the class is in the set only where the *Phase
boundary* row keeps it there: a member that reads a path the phase changed,
or a tree-wide test file, goes to the broad run where the `Broad gate` key's
command runs its suite, and stays in the set where it does not. A file the
plan row names by name stays in the set whether or not it reads a changed
path. A phase a later phase builds on keeps the class, since its set already
holds each file that reads a changed path.

**A suite's command runs to its exit code in one call.** The party running
a set types each suite's command in one call that ends when the command
does, with its output in a file under its scratch directory (contract rule
17), reads the exit code as contract rule 1 states, and opens the file for
its failing lines where the code is not 0. A run goes in the background where it
may last longer than contract rule 25 lets an agent's run take in the
foreground, or 540 seconds for the session, and the party may start any other
run there to work while it runs: a suite, a timing script and a probe are
examples. `<bound>` is, for an agent, the seconds contract rule 25 gives a wait,
and 540 for the session, below the 600,000 ms that one call may run. The command that starts a
run in the background records the
run's PID in a file under the scratch directory as its first act, and writes
the run's exit code to a file under it as its last act. The party waits with a
foreground call whose command ends at the first of three: the exit-code file
stands, the run's PID is gone, or a bound the command holds, such as
`i=0; until [ -f <exit file> ] || ! kill -0
"$(cat <pid file>)" 2>/dev/null || [ "$i" -ge <bound> ]; do sleep 5; i=$((i+5));
done`. The call's timeout stands above that bound. Where the call ends with no
file and the PID standing, the party takes the next such call. Where it ends
with no file and the PID gone, the run was killed before its last act. No call
waits on a run while another call waits on it, and no wait waits on a line of
the run's output, which a run that dies first never prints. No call reads the
run's output before the run has ended, as its file or its PID's absence shows:
each such call is one more model call that pays for the party's context, as
`skills/core/SKILL.md` *A document is cut by who opens it and at which step,
so a party opens only what its step needs* states. The party opens the
output after that, for its failing lines or for why the run died.

**A test file reads a path when its cases open it, import it or load it,
directly or through another test file.** A file that writes the path's name
only into a fixture it builds, a parameter or a docstring does not read it,
and the change cannot move its result. A file that builds fixture
repositories holding a records directory is the common case, and often the
costliest to run for nothing. No test file names a new work item's records
by their path, so only a file that walks the records directory reads them,
and that file is one of the tree-wide test files.

**The tree-wide test files are the ones the repository's contribution guide
names as reading its whole tree**, so a rule the tree is held to runs in
the broad run, and at each phase boundary the *Phase boundary* row gives
them to, whatever path the change touched.
Where the guide names none, they are the test files that glob the
directory holding a changed path.

**A suite is a command the repository runs test files with**: a unit
runner, a built-app or end-to-end runner, an eval harness. A test file
belongs to the suite whose command runs it. A file named to a runner it
does not belong to is not run as its suite runs it: the runner can collect
nothing from it, or skip it, and still come back green. So the *Phase
boundary* set runs under each suite that owns one of its files, and
`frame/plan.md`'s *Verified by* cell for the phase names those commands.

Narrowing is not permission to go quiet. A suite the party making the claim did
not run is `unverified` with who answers it, never omitted: condition 4 is what makes
the smaller scope honest rather than a loophole. The loophole reopens three
ways, below.

### The narrow command still has to be able to fail

Condition 2 does not relax when the scope shrinks. A smaller command is still
a command being chosen, and it is easier to choose wrong: it can come back
green because it examined nothing. A Python linter aimed at a directory that
holds no Python reads this way:

```
$ ruff check docs/
warning: No Python files found under the given path(s)
All checks passed!                                        (exit 0)
```

Exit 0, nothing read, and a green line in the hand-back. Before a narrow
command counts, say which files it opened. If the answer is none, the honest
row is `unverified`, not a passing one.

What can fail depends on what changed, which is the axis worth picking the
command from:

| What changed | What can fail |
|---|---|
| Prose only: docs, comments, docstrings | Whatever actually parses those files. Often nothing does, and then there is no proof to earn here. |
| A comment or docstring inside source | That the module still imports. |
| Logic | The tests covering that file. |
| Names or places only: a unit, file or directory renamed or moved, with its body, signature and output unchanged | Every file that named the old name or path. The existing cases, run at the new name or path, prove it, with a census showing the old spelling is gone from the files no case imports: an entry in the census of old spellings where the repository keeps one, and otherwise the frame's commands for the old spelling printing nothing, the commands of *An absence claim is only as good as the search behind it* where the design keeps a line, each command named in the phase record. It owes no case written new, and no `agentic mutate` run where the move touches no seam of the next row, because it adds no behaviour. A case only re-pointed to the new name or path, with its assertions unchanged, touches no seam. A unit whose body, signature or output changes beside its name is the *Logic* row. |
| A seam the change touches: a call that wires in a unit the change moves out of a module it splits, or a behaviour a case held that the change removes, moves or narrows | A break of the seam that a case left after the change fails: the call taken out or turned into a failed try, or the removed assertion made false. A call a split wires in is held by the cases of the modules on both sides of it, and a case that holds only the extracted unit does not hold the call. A break that no case fails on leaves the seam unheld, and the case or the assertion that held it stays, or a case that fails on the break is written, whether or not a case at the base failed on the same break. No party breaks a seam at the base to decide whether a case is owed. |
| A merge, or a dependency bump | The broad gate's checks over the merged tree. What breaks is outside what was edited, so a scope drawn around the edit cannot see it. For a merge of the base into a work item's branch, `skills/code-review/broad-run.md` *Orchestrator: a merge after the newest broad run* says whether the broad run or the pull request's checks at HEAD take them, and where `Test runner` names a check, that check's run at the merge's push does (`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch*). |

check: evals/behaviour/crafter/rule-crafter-rename/

The last row is the one that gets narrowed by mistake. A merge is the moment
the tree stops being the one that was tested.

### The answerer has to exist

`unverified; CI covers it` satisfies condition 4 on its face and voids it
underneath. The row names an answerer, and nothing checked there was one: a
repository's workflows can assign reviewers, deploy on push and validate a
migration graph while none of them runs the suite, and a pre-commit hook runs
on the committer's machine alone.

Resolve the answerer before writing the row:

```
agentic deferrals .              # which CI and hook lines match a test runner word
agentic deferrals . --kind all   # tests, lint, typecheck
```

It reads each command line against the runner words it holds, and separates
three outcomes that a reader otherwise collapses into one:

- a CI file holds a line a runner word matches, and the tool names the file
  with that line;
- only a local hook holds one, and the hook runs on the committer's machine
  only;
- no CI or hook line matched a runner word.

The command exits 0 on whatever it read. A match is a reading of words, and
a kind with no matching line is not a finding that nothing runs it, so open
the CI files and read what they run. A file it names does not yet make the
row true either. The tool reads no trigger, so open each CI file it names
and read the trigger there: a workflow that runs on push to the default
branch alone, or on a schedule, runs after the change merges and answers no
deferral made before that.

It reads command text rather than a YAML graph, so a runner reached through a
composite action, a reusable workflow, or a script it cannot see reads as
absent. Where the CI files run the check by a path the words miss, the row
stands on what the agent read in them, and the miss is a finding about this
tool.

### And something has to read the row afterwards

An answerer that exists still answers nothing if nobody returns to the row.

```
agentic unverified .    # what is still open, and where
```

It never fails for an open item: punishing an honest row is how sessions learn
to write none. It fails for a memo it cannot count, because a tolerant reader
reports zero there and zero reads as "everything has been closed". Close a
row by changing its block to `state: closed` and adding a `closure:` line
saying what closed it, as `skills/implement/SKILL.md` *A closed row's
`closure:` line names exactly what closed the item* states; the block stays.

A row or a memo deleted rather than closed is the proofer's to read, in the
closing memo's diff (`skills/implement/SKILL.md` *4. The closing memo holds only
what the diff cannot show*).

## The cost of a run that repeats

Scope decides how often the expensive command fires. It does nothing about
what the command costs, and the narrow run is the one that multiplies: every
slice, every round.

So before paying a check's cost at every slice and round, measure where the
time goes, since the part that looks slow is often not the part that is, and
look for a faster path the project already has: a parallel runner in the
lockfile, installed and unused, a target in the Makefile that is not the
default, or a recipe in a README line or a comment. A recipe in a comment is
not a recipe: nobody runs it, and an agent least of all. Repairing one is
cheaper than paying its absence once per round.

**Capture once, filter locally.** A command re-run to see its output a
different way returns nothing the first run did not already have. Redirect to a file
and read the file:

```
out=<scratchpad>/<work-item-id>/run.txt; mkdir -p "$(dirname "$out")"
uv run pytest <scope> > "$out" 2>&1; tail -8 "$out"
grep '^FAILED' "$out"                # same run, second question
```

The sign of a repeat is a second call that differs from the first only
after the pipe. The file is under the scratchpad and carries the work item
id, never a name every session on the machine would also pick: agents of
one session share one scratchpad, so a generic name is overwritten by a
sibling work item's run.

`agentic cost` reads a finished transcript and reports the split: command
time, model time between calls, the repeats, and how many tools went out per
turn. None of it is visible from inside the session:

```
agentic cost --latest          # newest transcript for this repo
agentic cost <transcript.jsonl>
```

## Counterfeits (stop on sight)

- Output quoted from an earlier run: freshness is per tree state, not per
  conversation.
- "Tests pass" for a claim no test covers: green suite, unproven claim.
- Satisfaction vocabulary before the run: should, probably, seems, likely.
- A new test that passed on first run and was never seen red (condition 2).
- Partial evidence generalized: one endpoint checked, "API works" claimed.
- A broad run reported as the gate's pass when edits followed it, including
  the one small fix made after it.
- A pre-existing failure counted as this work's, or waved past without
  being named. Both need the base comparison; neither survives it.
- A narrow command that was green because it opened no files: a linter
  pointed at a directory holding none of its language, a test path that
  collected zero tests. Condition 2 does not relax with the scope.
- A check that stopped before reaching the code it was aimed at: a config
  error, a collection error, two modules under one name. The run ends early
  and cheaply, and "it was fast" reads as "it was clean". It is neither a pass
  nor somebody else's problem: that axis now has no answer, and the honest row
  is `unverified` with the cause named.
- A failure count with no base state behind it. "1 failed" is a claim about
  a change only where what the tree failed before the change is known.
- A deferral to an answerer nobody resolved. "CI covers it" in a repository
  where nothing runs it is the `unverified` label doing the opposite of its
  job: it reads as handled.
