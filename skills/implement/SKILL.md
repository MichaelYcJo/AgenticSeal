---
name: implement
description: |
  Spec-driven implementation methodology: document layout (docs/ + agentory/), policy-first
  judgment, how each new case is shown able to fail, and review incorporation.
  Use when: implementing a feature, starting a ticket or deciding how to
  start one, incorporating review feedback, or when a repo needs its document
  layout bootstrapped.
---

# implement, spec-driven implementation

**Where your context does not hold the text headed *The core*, your next
message is one command that prints `skills/core/SKILL.md`, and nothing goes out
with it.** The core says how each other file is opened, so read its output
before you open one.

Methodology for implementing against a written design, leaving a case behind
each rule, and closing the loop with review. The crafter opens the parts of
this file that `agents/crafter.md` *Order of work* names, each at the step
that names it, and the framer reads the sections that step 1 of
`skills/implement/framing.md` *Order of work* names.

| The orchestrator opens | At this step |
|---|---|
| *1. Read the documents that outrank the code first* | before it collects the questions of the batch |
| *The language the records are written in*, *Document layout*, *3. The SDD file set* | before it creates the work item's directory and writes its first record |
| *A commit names its repository in the command that makes it*, *A work item's branch is never rewritten, and a correction is a new commit* | before its first commit |
| *The builder is the party that builds a phase or makes a fix pass*, *2. Implement test-first, and let each rule name its test* | before it builds a phase or writes a fix itself |
| *5. Incorporate review: read the round records first* | once a round's record stands |
| *4. The closing memo holds only what the diff cannot show* | before it writes, closes or drains a row of the memo |

A part of this file that a text cites is opened at the step that cites it.

**The orchestrator reads `skills/implement/orchestration.md` before the
first edit of a work item, and the parts of this file that the table above
names, each at its step**; the crafter opens neither
`skills/implement/orchestration.md` nor `skills/code-review/orchestration.md`,
nor `skills/implement/start-of-a-run.md`,
`skills/implement/reports-and-lessons.md`,
`skills/implement/agentic-route.md`,
`skills/implement/decisions-after-the-frame.md`,
`skills/implement/before-the-preflight.md`,
`skills/code-review/merge-of-the-base.md`,
`skills/code-review/the-rounds.md`,
`skills/code-review/dispatch-and-opening.md`,
`skills/code-review/preflight.md`, `skills/code-review/broad-run.md`,
`skills/code-review/after-the-inspection.md`,
`skills/code-review/open-pull-request.md` or
`skills/code-review/pr-first-part.md`, which hold parts cut from those
two, and everything below is the crafter's and the orchestrator's alike. Where a
sentence of this file, of `skills/implement/fix-pass.md` or of
`agents/crafter.md` cites a section of one of those files, the
citation says where an act of the orchestrator's is stated, and the
crafter takes what it does from the sentence that cites it.

## The language the records are written in

**Read `Record language` in `config.json` before writing any of the documents
below**, the same way `commit-pr-convention` reads its own key before a commit
or a pull request. The root is resolved the way every path in this skill is.

```json
{
  "Record language": "Korean"
}
```

It governs the **prose** of the records `templates/setup/config.md` *Record
language* lists. What an absent key is and does is
`templates/setup/config.md` *An absent language key is a refusal at the pull
request body, and never at a commit*.

**It is independent of `Commit and pull request language`.** Setting one does
not carry the other; `docs/layout/one-root-by-lifetime.md` *What the repository
decides for itself, and how it is read* gives the reasons.

**What stays English whatever it says** is what a checker reads literally
rather than a person: `templates/setup/config.md` *What no key governs*
lists it, and the `<!-- -->` markers stay English beside that list. A
translated field name is not a translation, it is a checker that stops
reading.

## Document layout

Every artifact this skill produces goes to one of two roots, and the second is
laid out by **lifetime**, not by who wrote it:

| Root | Lifetime | Test | Authority |
|---|---|---|---|
| `docs/` | Permanent, cumulative | Must still be true in 6 months | **Norms, ratified by humans.** Read when the repository has them; the documentation convention is the project's. The policy root (`docs/` unless `agentory/config.json`'s `Policy root` names another) is the baseline. Every work item's build writes the policy root in its own pull request: the frame's `## Rule changes` states each decision in one row, the `Rule` and the `Document` it lands in (`skills/settle/rule-changes.md` *Rule changes*), and the build writes the document, both editions where the index names a `.ko.md` edition. The build is not finished while a row's document does not state the decision, nor while text the decision removes still stands there, and a round reads a row the diff does not hold as a departure from the frame. Two work items open at one time whose rows name one section each write theirs in their own pull request: the one that merges later merges the release branch and keeps in the section what each adds, and the two meet in their plans' *Overlap with the release*. The settle after the release lists the sections each released work item's commits changed, and leaves a section as it stands where the section already states the decision the code bears out (`skills/settle/SKILL.md`); it writes by hand a rule an older design states and the policy root lacks. The policy in force is the policy root as the tree holds it |
| `agentory/threads/<work-item-id>/` | One work item | Its role ends when this work ships (the frame, the trail, the closing memo) | The contract this work executes against. It is a repository document and not tool state, for the reason the paragraph below on shared mode gives, and `frame/plan.md` is approved as *3. The SDD file set* states |
| `agentory/`, everything above `threads/` | Permanent | Everything this plugin maintains | Written and read by machines |

A `specs/` the project kept before the plugin is neither root: it is a
**reference root**, as `templates/setup/config.md` *Reference specs* says: history
read where the work touches what it describes, cited in `frame/design.md` where it was
read, and never written by anything this skill produces.

Inside the policy root, documents are grouped by who opens them and at which
step, and any party may open any group.

The places where the records root is looked for, and that `agentory/` names
the root in the plugin's texts, are stated in the opening paragraph of
`skills/core/SKILL.md`. The root's presence at one of those places, with a
`README.md` that opens with a marker of `lib/optin.py#MARKERS` holds, is what
tells the gates this repository runs the workflow. The place in the tree is shared mode:
committed, because gitignored files do not follow worktrees or other
machines. The place under the common git directory is local mode: every
linked worktree of the clone shares it, and it is never a commit candidate.
Where a repository holds a root at more than one of those places, the order
that paragraph gives decides, and no config key is read. What sits directly
under the root is permanent; what sits under `agentory/threads/` lives as
long as its work item. Each file the root holds,
and the question it answers, is in `docs/layout/the-record-layout.md`
*agentory/*, and each file of a work item's directory is in
`docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*.

The review round records live beside the work item they are about, with the
routing declaration and the rest of the SDD set
(`docs/forms/the-round-record.md`).
A work item's directory exists from its first commit, because routing is
written into it before the first edit.

**A record that says what the tree held names the commit that held it, so no file has to
follow the tree to keep that record true.** A round record carries the SHA it reviewed,
so it never asserts a present state and can live beside the contract. `plan.md`'s Status
column does the same: a closed phase's cell carries the commit that closed it. The
frame's account of the tree before the build does it too: the framer names the commit it
read once, at the head of `frame/design.md`, under its title, so each coordinate and
present-tense statement of the tree in `frame/design.md`, `frame/grounding.md` and
`frame/plan.md` is a claim about that commit, which the build was bound to move and HEAD
does not contradict. A sentence there that says what the work does or concludes is no
claim about that commit: the orchestrator rewrites it in place, as the next paragraph
states, and a reader holds it against HEAD.

**The frame is what HEAD holds.** A decision made after the frame's commit is written
into the frame in place, in the form `skills/implement/decisions-after-the-frame.md`
*Orchestrator: a decision made after the frame is committed* gives, and git keeps the
text it replaced. Each reader of the frame, the builder, the proofer, the inspector, a
framer spawned later and the settling session among them, reads each frame file its step
opens, of `frame/design.md`, `frame/grounding.md`, `frame/plan.md`, `frame/questions.md`
and the keep files, as HEAD holds it, and reads no row of *Judgments of the run* as
correcting any of them. Two frame statements that disagree are a defect of the frame,
and a round finds it in the file that holds it. A plan of an earlier release that holds
correction rows is read as the same file states
(`skills/implement/decisions-after-the-frame.md`). A decision reaches a later reader
through the committed frame and through no prompt, hand-back or memory of the run, so a
session that resumes a run reads the frame at HEAD.

**A record names a commit, a pull request or a workflow's run only after a
command read it.** The command runs in the session that writes the record: a
commit through `git show` or `git log`, and that the work item's branch holds
it through `git merge-base --is-ancestor <commit> HEAD`, run in a checkout of
that branch, whose exit 0 says the branch holds it, since `git show` and
`git log <commit>` still print a commit a rewrite took out of the branch; a
pull request through `gh pr view <N>`; and a workflow's run, such as the one
a merge's row names as standing in for the broad run, through `gh run view`.
A fact the record states of the commit, the pull request or the run, such as
that it exists, that the branch holds it, what it changed, the pull
request's state or the run's result, is one that output printed. A commit,
a pull request or a run taken from memory, from a summary such as a spawn
prompt, or from another record is read by command again before it is named,
since a mention in a file is no reading of it. Where no command can read
it, the record does not name it as read: it labels the claim `unverified`
and names who answers it. The rows of *Judgments of the run*, of `gaps.md`
and of `frame/questions.md`, and `frame/plan.md` *Overlap with the release*,
are such records, and so are a phase record and a close block's `answer:`.
check: tests/behaviour/test_a_work_items_branch_is_never_rewritten.py

**A repository with no policy documents judges from the SDD set.** The order
in which the documents outrank the code is *1. Read the documents that
outrank the code first* below. Most repositories hold no policy documents,
and no party writes policy documents nobody asked for to supply them: there
the SDD set is the root of judgment, and a policy document is a thing a
human decides to keep.

## Procedure

**The builder is the party that builds a phase or makes a fix pass: the
crafter or the orchestrator.** The orchestrator builds every phase and makes
every fix pass where `routing.md` answers `Implementation` with
`the session`, and in every route it makes the fix it writes after the last
round (`skills/code-review/orchestration.md` *Orchestrator: a phase is a
fresh crafter, and a fix pass resumes the implementer*). Each rule of this
file that names the builder binds both. So does each rule of
`skills/agent-contract/SKILL.md`, and a rule there that withholds an act
from every agent, such as the broad gate of contract rule 2 or the acts
contract rule 6 withholds, withholds it from the crafter and leaves the
orchestrator the acts its own procedure gives it. Where a rule has the
crafter name something in its hand-back for the orchestrator, the
orchestrator that builds acts on it at the point its build meets it, by the
step of its own procedure that acts on that hand-back.

### 1. Read the documents that outrank the code first

Judgment precedence: **policy (the policy root, `docs/` unless
`agentory/config.json`'s `Policy root` names another) > SDD
(`agentory/threads/`) > the ticket > existing code**.

A work item's design that contradicts policy gets fixed, not followed. **A ticket is a
request, not an authority**: it says what someone wants, which is why it ranks
above the code as it happens to be, and why it ranks below the documents that
were ratified. A ticket asking for something policy forbids is a question for a
person, not an instruction. The builder neither builds what the ticket asks
nor drops it: the crafter names the question in its hand-back, and the
orchestrator writes it as a row of `frame/questions.md`.

- Policy documents delegate to each other. "This document doesn't answer it"
  is not a policy gap until sibling documents in the same domain are checked.
- The builder reads `agentory/follow-up.md` before starting. It holds items
  whose answer exists but which waited on prerequisite work, and **this work
  may be that prerequisite.** In a work item with a frame, the frame's
  *Scope* holds an item this work is the prerequisite of, where step 2 of
  `skills/implement/framing.md` *Order of work* has the framer place it. A
  builder that meets such an item the frame does not hold builds nothing
  for it and names it, the crafter in its hand-back, and the item reaches
  the frame as a scope beyond the plan's row, a decision the orchestrator
  writes into the frame in place, the phase's row of *Phases* among its
  statements, as
  `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed* states. In a work item with no frame, the
  orchestrator that builds it includes the item. The orchestrator deletes
  the row of an item the work delivered, in a commit made before the round
  that reads it, as `skills/implement/before-the-preflight.md` *Orchestrator: drain
  the rows before the broad run, and keep the records* states of a row
  whose destination stands outside the work item's directory. The rows left
  in `agentory/follow-up.md` are the remaining scope.
- Verify clause numbers a ticket cites. Tickets are written before (or drift
  from) the documents they cite; a missing clause gets a freshly allocated
  number, stated as a row of the design's `## Rule changes` and written into
  the policy root by the build (*Document layout* above).
- A spawn prompt's facts arrive under `docs/running/the-run.md`'s
  handoff: coordinates rather than prose, each fact labelled
  executed, read, or unverified. What a fact with neither is, and why an
  aggregate is not a coordinate, is contract rule 5.

**The frame is judged before it is built to.** A `frame/design.md` and a
`frame/plan.md` another party drew are a drawing, and a drawing can be wrong
about the tree: a path its row states, a list it hands the builder, a file
it says exists. The builder checks them once it has read the work item's
records and the coordinates the handoff names, before anything is spent. A
*no* goes to `trail/phases/phase-N.md`'s `## What this phase found`, and the
crafter also names it in its hand-back.
The builder does not stop the phase for it, and builds to the part that
holds. A `chosen` row of `frame/plan.md` *Alternatives considered* or a
handover of `frame/design.md` *Data & interfaces* that the build cannot
keep as stated is such a *no*, named with what the build made instead.

The frame also names what it leaves, so that a silence of the frame has
one reading, and the builder reads each choice the build meets by the
sentences below. What a frame states and what it leaves are
`agents/framer.md` *A frame states the plan and leaves the code to the
build*'s. A `chosen` row and a handover are built as stated. A choice a
`left to the build` row names is the builder's, and so is a question a
row of `frame/questions.md` gives to `the work` (*3. The SDD file set*
below). Where the row names a reader, the builder writes what it took in
`trail/phases/phase-N.md`'s `## What this phase found`, where that reader
reads it, and in a fix pass where the sentences below give a gap a fix
pass fills. Where the build finds the row's ground false, because a
reader the row does not name breaks on the choice or the reader it names
cannot read the record it names, the choice is a gap of the frame, filled
and named as the sentences below state, and it reaches the frame as every
gap does. A choice the frame names nowhere is the builder's too where no
other person, no other program and no later phase breaks when it changes,
which is the guide's question. A choice one of them breaks on, and that
the frame neither decides nor leaves, is a gap of the frame. The builder
does not stop the phase at a gap: it fills the gap with the choice the
frame's decisions and the tree's conventions point to, and writes it in
`trail/phases/phase-N.md`'s `## What this phase found` as a gap, with what
it took and who reads the result. A fix pass writes no phase record
(`skills/implement/fix-pass.md` *A fix pass appends close blocks and writes
no phase record*), so it writes such a gap, with what it took and who
reads the result, in the `answer:` of the close block of the finding whose
fix met it, otherwise in the `answer:` of the last close block the pass
appends, and where the pass appends none, as in a repair an inspector's
`withheld` verdict asks for, in `gaps.md` `## Not done`. In a fix pass, a
gap whose fill needs a unit the frame does not name waits instead, as
`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold* states. The crafter's hand-back names each gap it
filled and each choice it took from a `left to the build` row, and the
orchestrator writes each gap, and each `chosen` row or handover the build
could not keep, into the frame in place, and sends it to a framer
where it leaves a design choice open, as
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* states.

### 2. Implement test-first, and let each rule name its test

**Each new case is shown able to fail by a command before the phase or the
fix pass closes.** A case that holds code which stood before the change is
shown red by `agentic red --from <the commit before the change> --tests
"<the case's command>" <path>...`, which writes the paths the change changed
as that commit holds them, runs the command, puts the paths back from HEAD,
and ends on a line opening `agentic red: red` where the case failed there. A
unit the change adds is shown so by `agentic mutate`, as *Mutation-test
every unit that adds behaviour* below states, since a case of a unit that
did not stand fails at its import whatever the unit does. Which of the case
and the code is written first is the builder's. A case asserting that
something is not named, counted, read or let through, which passes against
the code before the change, takes its red from contract rule 15. A rename
or a move adds no behaviour, and is
proved as `skills/verify/SKILL.md` *The narrow command still has to be
able to fail* says: by the cases it already has, with no case written
new. A rule the work
states or changes ends with a `check:` line naming that case. The line is
written in the policy document the builder writes the rule into, as the
rule's row in `frame/design.md` `## Rule changes` states, or in the
*Verifiable how* cell of the design's scenario table.
The case is then the record that the rule holds, and CI running the suite is
the check. A rule no case can hold carries no check line, and review reads
it. The shape of a rule is `skills/settle/rule-changes.md`
*A rule has one shape*.
check: tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/skills/test_revert_check.py

**A new test starts from its group.** Before writing a case, the builder
reads the tests of the function it covers and any pair a duplicate check in
the repository names, and adds the case to that group; a case that covers
nothing its group does not already cover is not added. In a repository
whose test files declare `TARGET`, `agentic layout --pairs` is that check.

**A case that drives a window or a process waits for each state it stands on.**
Before the builder writes a case that drives a window or a process that is not
the case's own, or changes such a case, it opens
`skills/code-review/when-a-case-acts.md`. It writes the case so that each act
and each read waits, through the harness's own wait for a condition, for the
state it stands on. Where the harness has no wait for that state, the builder
adds one to the case or to a helper only the tests read. A pass of the case at
full speed on the builder's machine does not show that the case waits. A case
of which the change edits only the title or one assertion is a changed case
too, and the builder reads it whole. The builder then states what each act and
read waits for on the line `Cases that drive another program:`, which names
each test file the phase adds or changes and is a bare `none` where there is
none. The line stands in the phase record, as
`templates/records/sdd-phase.md` gives it, and a builder that writes no phase
record puts it where `skills/implement/fix-pass.md` *A fix covers the class,
not the coordinate* says.
check: tests/text/test_a_moved_rule_leaves_its_definition.py

**The build holds to the request.** It adds no speculative feature, no
drive-by refactor and no TODO stub in a core path.

**Find the runner, and type the narrow form.** A wrapper in `bin/`, or
whatever the contribution guide names first, is cheap on the second call.
The builder types the commands the *Phase boundary* row of
`skills/verify/SKILL.md` *Scope: cheap and often, broad and once* states
for a phase, and the commands `skills/implement/fix-pass.md` *The narrow
set, then the read of the range* states for a fix pass, over the set that
row or the *Review rounds 1..n* row names, never the whole suite
(`docs/running/the-run.md` *The handoff*). Asking whether the suite
catches something is a coverage probe, a different act: the builder runs
it over the module that should catch it and reports it as a probe.

**Commit at the smallest step that stands on its own.** No gate stops a
commit: the routing is checked at the pull request
(`docs/checks/the-routing-check.md`). What an intermediate commit costs is a
property of the repository rather than a fact about committing: where
feature branches **squash** into their base, every commit the branch wrote
stops existing at the merge and none is left for anyone to read. The builder
reads from the repository whether its base squashes, before it counts on the
merge taking its intermediate commits out of the base's history; a
repository that merges without squashing keeps every commit in its history.

What committing *buys* is a separate matter, and that one holds everywhere. A
review round records the commit it read, so work still sitting in the working
tree is not visible to the reviewer at all: a commit names no file that was
not committed.

**A commit names its repository in the command that makes it.** Commit with
the repository's absolute path written out after `git -C`, in a command of
its own. Where a `cd` comes first, join it to the commit with `&&` and
nothing else. A file edit is contract rule 9's.

The builder's shell starts in the session's directory at every call, so a
command reaches the builder's worktree through a `cd`, and whatever follows
a `;` or a new line after that `cd` also runs where a failed `cd` leaves the
shell: the session's own directory. A commit written with its path out
lands where it says whichever way the `cd` went, and a person reading the
transcript can see where that is.
check: tests/behaviour/test_a_commit_names_its_repository.py

**A work item's branch is never rewritten, and a correction is a new
commit.** No commit the branch holds leaves its history: none is amended,
the branch is neither rebased nor reset to an earlier commit, and no push of
it is forced. The rule binds each party that commits on the branch, the
framer, the crafter and the orchestrator, and for a push the orchestrator,
which alone pushes (contract rule 6). It binds a commit pushed or not,
since a round record's `target:` line, a close block's `fixed` verdict and a
phase's Status cell name a commit before any push, and a party cannot tell
from its own context whether the orchestrator has pushed the commit it is
about to correct. A correction is a new commit on top. The base comes in by
a merge (`skills/code-review/merge-of-the-base.md` *A conflict with the
base is integrated by merging the base into the branch, never by a
rebase*), and a push the remote refuses because its branch holds a
commit the local branch lacks is answered by merging the remote branch,
never by forcing the push.
The reason is one for all four acts: the records name a commit by its hash,
as a round's `target:` line, a `fixed` verdict, a Status cell,
`trail/gate.md`, `inspection.md` and a row that names the commit a run ran
at do, and a rewritten commit leaves each naming a commit the branch no
longer holds. The pull request's check refuses that for a `target:` line
and a `fixed` verdict alone, and a forced push also takes away the commits
that the pull request's runs and other clones read. The rule's edge is the
branch in the repository the run works in, its worktrees included. A clone
a probe makes under its scratch directory is not that branch (contract rule
7). Where only a rewrite repairs a commit, such as one that holds a
secret's value or a trailer the pull request's check refuses, the run
rewrites nothing: the crafter names the commit in its hand-back, and the
orchestrator writes a row of `frame/questions.md` that `a person` answers,
whose default says the run rewrote nothing, as `docs/running/the-run.md`
*The run* leaves an act for the person.
check: tests/behaviour/test_a_work_items_branch_is_never_rewritten.py

**Before each commit, lint, format and typecheck the files it changes**,
with the tools the repository configures; the repository-wide run of each
is the broad gate's (contract rule 2), except the run over the tree at each
hand-back that the `Fast checks` key's command makes, as `skills/verify/SKILL.md`
*Scope: cheap and often, broad and once* states. Nothing runs them when a file is
saved, so the party that commits runs them. The project's own package
manager wins; where it names none, Python runs through `uv` and Node.js
through `pnpm`.

**Commit before a mutation run, and restore from `agentic mutate`'s copy.** A
revert through `git checkout -- <file>` restores the committed state and
takes every uncommitted fix in that file with it; `agentic mutate` writes the
original to a copy under the repository's git directory before its first run,
restores the file from that copy and compares the hash after the restore. A
run that ended without its restore, `SIGKILL` among the ends, leaves the copy,
and the next `agentic mutate` in the work tree writes the original back before
it runs; a `not restored` or a refusal names the copy to restore from.

**Mutation-test every unit that adds behaviour, and batch the mutants of one
file in one call.** The builder breaks one unit at a time, runs the cases
that cover it, and watches one go red; a unit that stays green while broken
has nothing behind it. A unit only renamed or moved adds nothing to break,
and owes no run where the move touches no seam (`skills/verify/SKILL.md` *The
narrow command still has to be able to fail*). The mutants of one file whose
cases one `--tests` command runs go in one `agentic mutate` call, one
`--replace` pair each, with the runner's flag that stops at the first failing
case, `-x` under pytest, in `--tests`; a second call is for another file or
for cases another command runs. A batch prints one line for each
mutant, so a builder that needs the case that noticed a mutant, or its failing
line, passes `--out <directory>` in that call, a directory of its own for the
call under its scratch directory, and opens the mutant's file there,
`<directory>/mutant-<n>.txt`. It runs no mutant again alone to read its output.

```
agentic mutate <file> --replace "<old 1>" "<new 1>" --replace "<old 2>" "<new 2>" --tests "<the runner> <module> -x -k <cases>" --out "<scratch>/mutants-<file>"
```

Each run is bounded at 300 s unless `--timeout` says otherwise, and a
timed-out run is a result to report. Where the runner starts pytest-xdist
workers by default, the builder adds `-p no:xdist` for a handful of cases.
Before its first run the builder opens `skills/verify/agentic-mutate.md`,
which gives the form of the call, its verdicts and their exit codes.
check: tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py tests/text/test_a_builder_reads_a_mutants_output_from_its_file.py

**Break each seam the change touches, and keep a case that fails on the
break.** After its commit the builder lists the seams its diff touches by the
row of `skills/verify/SKILL.md` *The narrow command still has to be able to
fail* that names them, and breaks each one with `agentic mutate`, the breaks
of one file in one call as the paragraph above states. The run is under the
narrow tests of the modules on both sides of the seam. Where no case fails on
a break, the builder keeps the case or the assertion that held the seam, or
writes a case, shown red against that break, that fails on it. Where a row of
`frame/design.md` `## Removes`, or a sort the frame gave, had the builder
remove that case, keeping it is a departure from the frame, written as *The
frame is judged before it is built to* above states for a statement the build
cannot keep. Each break is a mutation claim, in the form of *3. The SDD file
set* below. The sentence that introduces its fenced block names each seam the
run broke: a case by its test file and the opening words of its title, a call
by its `path#unit`. Where a break survived, that sentence names the case the
builder kept or wrote and the line of the run that shows it red after. A fix
pass writes the claim in the `answer:` of its close block.
check: tests/text/test_a_builder_breaks_the_seams_its_change_touches.py

**Three failed fixes stop the work.** After three failed fixes of one bug
the builder makes no fourth. The question it holds then, the architecture
question, is whether the structure the fixes adapt to should change, as
`skills/core/SKILL.md` *The rule a mechanism is kept against* asks. The
crafter hands it back, as `agents/crafter.md` *A stop at three failed fixes
is handed back* states, and the orchestrator that builds weighs it before
any further fix.

**A statement HEAD contradicts is fixed where the builder writes it, and
named where it does not.** A phase reads no range file. The read of a range
is a fix pass's, as `skills/implement/fix-pass.md` *The narrow set, then the
read of the range* states. The plan's last phase makes the two reads of
`skills/implement/sentences-against-the-code.md`, *The sentences the change
wrote* and *Each fact the change removed or changed*, before its runs, and a
phase that a later row follows makes neither. A row the run defers to an
issue is no later row, and that file states who makes the two reads where
the last rows are deferred after the phase before them closed. A phase whose
*Delivers* cell cites a fact of `frame/design.md` `## Statements of a
rewritten fact` rewrites that fact's statements as
`skills/implement/sentences-against-the-code.md` *The statements the frame
lists* states. Where the build or a read
shows the builder a statement HEAD contradicts, the builder fixes it where
it stands in a file the builder writes: the code, tests and documents of the
work, each file holding a sentence those two reads rewrite, `gaps.md`,
`changelog.md`, the phase record and the phase's Status cell in
`frame/plan.md`. A statement
HEAD contradicts in `routing.md`, or in a frame line the builder does not
write, the crafter names in its hand-back with its coordinate and the fact
HEAD gives, and the orchestrator repairs `routing.md`, or rewrites the
frame line in place, committed at the next point where a committed
tree is read, or sends it to
a framer where it leaves a design choice open, as
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* states; the orchestrator that builds
does the same itself. A
coordinate or a statement of the tree in a frame section dated to the
commit the framer read states that commit, not the present, and a sentence
there that says what the work does or concludes states the present
(*Document layout* above). Where the paragraph opening **A name is not
folded** of `skills/implement/decisions-after-the-frame.md` *Orchestrator:
a decision made after the frame is committed* gives a contradicted frame
statement no rewrite, the
builder writes the difference as a departure in `trail/phases/phase-N.md`'s
`## What this phase found`, or in a fix pass in the `answer:` of the close
block of the finding whose fix made it, and the crafter's hand-back names
it as no statement to fold.
check: tests/text/test_a_moved_rule_leaves_its_definition.py

### 3. The SDD file set

Which files of the set a work item has is the orchestrator's to decide, by
the ladder in `skills/implement/start-of-a-run.md` *Orchestrator: when a work
item is required*.

`questions.md` is not on that ladder: it starts with the batch collected
before the first edit (`skills/implement/start-of-a-run.md` *Orchestrator:
what needs a person is asked in one batch, before the first edit*) and
gains a row whenever an open question appears later, in a work item of any
size, and the batch is what keeps most questions from arriving that late.
The file's *Holds* cell in the table below says what stands
open in a row. A question is a row there and never a sentence of
`frame/design.md`, because an unanswered question in prose reads as decided.

**A row's `Who can answer` cell takes one of three values.** **a person**:
what the product should be, a value somebody has to be accountable for, a
run on the real path that needs a platform no machine of the run has
(`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
real path*), or an act that leaves the machine, which the run leaves for the
person (`docs/running/the-run.md` *The run*).
Where the work item's `Automation` row does not read `no`, such a row does
not block the build: the run builds on the row's default, and `agentic
pr-body` quotes the row for the person to overturn, above the changelog in
the pull request body where one opens; where none opens, the row stands in
`frame/questions.md` on the branch handed back. Where it reads `no`, the
orchestrator may put the row to the person (`docs/running/the-run.md` *The
run*). **a measurement**: a probe,
a command or a count settles it, so a person is the wrong instrument and a
row queued behind one wastes a round trip. **the work**: unknowable at
framing time; the phase that meets it decides it there and records the
decision in its phase record, and it does not travel back to the framer. **The framer
opens rows and does not own their answers**: the `Status` column is written
by whoever answered, as `answered <date> by <who>: **<name>**`, `<name>` the
name in bold of one option of the row's `Options & what each implies` cell,
never by whoever asked. An answerer whose choice is no option of the row adds
it to that cell with its name in bold, then names it.

A work item's directory is `agentory/threads/<unix-epoch-seconds>-<slug>/` (e.g.
`agentory/threads/1784780439-center-list-sort/`), bootstrapped from `templates/`. The
timestamp prefix keeps directories in creation order and collision-free
without a registry; the party that creates the directory takes it from
`date +%s`.

| File | Starts from | Written by | Holds | When |
|---|---|---|---|---|
| `routing.md` | `templates/records/sdd-routing.md` | the session that spawns the work, from the batch it asked, and never a subagent, which has no way to put the question to anybody | the routing answer | before the first edit, and so before a framer is spawned |
| `frame/design.md` | `templates/records/sdd-design.md` | the framer; the *Decision* cells of *Cases left out* the orchestrator | WHAT: the commit the framer read, scope, mandatory user scenarios & acceptance, the rule changes the build writes into the policy root (`## Rule changes`), and the framer's mark at its foot, with a `Reframed` line under it for each time the review chain sent the work item back (`docs/running/the-run.md` *The run* owns that rule and spells the line) | before implementing |
| `frame/grounding.md` | `templates/records/sdd-grounding.md` | the framer | the grounds of the frame: the policy clauses each scope edge, decision and phase stands on, the facts they stand on with the runs that gave them, and the alternatives dropped. The orchestrator opens it in its reading of the frame, a framer opens it for a fold or a routed `regression:`, and a proofer opens it only before a finding that disputes a fact or a decision the frame states; the crafter and the inspector open no part of it | before implementing |
| `frame/plan.md` | `templates/records/sdd-plan.md` | the framer; the orchestrator adds the rows of `## Judgments of the run` | HOW: phases as vertical slices, decisions with failure scenarios. It is what the build is approved against, as the sentence under this table states. Its last section holds the orchestrator's judgments of the run, each with its grounds and the document it stands on, which `agentic settle`'s dry run reads | before implementing, for work on the first rung of the ladder in `skills/implement/start-of-a-run.md` *Orchestrator: when a work item is required*; a judgment's row when it is made. On the second rung the orchestrator begins the file from the template with the first row it adds, and the file holds its title line and *Judgments of the run* alone; a crafter's item holds both frame files before the build, whatever its rung, by the row *`crafter` building with no frame* of `skills/implement/agentic-route.md` *Under agentic* |
| `frame/questions.md` | `templates/records/sdd-questions.md` | the framer opens the rows of the frame, and the orchestrator adds the rows the run writes, for a question it went on by default and for an act it left for the person (`docs/running/the-run.md` *The run*); each row's `Who can answer` cell names who closes it | the open questions, each with who answers it and its default. What stands open in a row is a question the tree and a probe could not settle, or what waits for a person to do: a run on the real path or an act that leaves the machine, as the value `a person` above names them. The file holds them so nothing ships on a silent assumption | one batch before the first edit, then as they arise |
| `frame/keep-<N>.txt`, and `frame/keep-<N>-paths.txt` where a path holds the old spelling | no template: `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* gives the form | the framer; the builder keeps it in step with the kinds the design keeps, as that section states | the lines, and the paths, the search of phase `<N>` prints at that phase's close | before implementing, for each phase whose search keeps a line |
| `gaps.md` | `templates/records/sdd-gaps.md` | the builder; the orchestrator closes the row of each run on the real path it takes, as `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* states | the closing memo: what went out unproved and who answers it, what was within reach and not taken, and what a fix pass that appends no close block would have written in one (below) | written from its template when the first phase closes; every later phase and fix pass adds to it |
| `user-flow.md` | `templates/records/sdd-user-flow.md` | the builder, from the code at HEAD | the Mermaid `flowchart` of the steps a user takes through what the merged work gives, each decision with its answers on its edges; `agentic pr-body` copies every line after its title into the pull request body, and the inspector reads it against the tree and the issue, a step HEAD contradicts being a note | once no round follows and before the inspector runs, where `frame/design.md` `## User flow` says the work changes a flow a user follows; a work item whose design holds no such section owes none |
| `trail/phases/phase-N.md` | `templates/records/sdd-phase.md` | the builder | what building this phase found, each departure from the frame among it, and never what the work removes, which the frame names as `docs/running/the-agent-set.md` *What each party writes, and when* says, and never the commit or what the phase was asked, which `plan.md`'s Status and Delivers cells own | written when the phase closes |
| `pr.md` | no template: `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part* gives its shape | the orchestrator | the pull request body's first part, after `pr.<lang>.md` where `config.json`'s two language keys differ, which `agentic pr-body` writes above the records' copy, a report of the result that no round and no inspection reads. What `pr.md` and `pr.<lang>.md` hold is stated in `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part* | once `inspection.md` reading `cleared` is committed, at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2, gives, with its `pr.<lang>.md` where the keys differ |

Reading `plan.md` and spawning the build is the approval, and no line
records it: the phase's Status cell is the trace that the build happened.

**`trail/phases/phase-N.md` holds one section, `## What this phase found`:
what a reader in another context acts on that `plan.md`'s cells do not
hold.** It holds each departure from the frame, a removal the frame did not
name among them (`docs/running/the-agent-set.md` *What each party writes,
and when*), each gap of the frame filled and each choice taken from a
`left to the build` row, for the framer and the round; a decision settled
while writing the code or a constraint found only by trying that the next
phase needs, for the next phase's builder and for a builder that resumes
the work after a usage limit or a crash; each `seen red` and mutation
claim, for the inspector; in the plan's last phase, the account of its
search, in the form
`skills/implement/sentences-against-the-code.md` *Each fact the change
removed or changed* states; and the suite commands and the census that steps
5 and 7 of `agents/crafter.md` *Order of work* send there. It ends with the line
`Cases that drive another program:`, for the round, as *2. Implement
test-first, and let each rule name its test* states. A `seen red` or
a mutation claim is two lines in a fenced block: the command as typed,
then the last line it printed. The words `seen red` stay in the sentence
that introduces the block. The record holds no account of what the diff
shows, and no sentence about what a run showed beside the run's own line.
Each decision it holds keeps its grounds and the document it was judged
against. A phase that found none of these writes one sentence that says
so beside that line, and the file is still written, since
`skills/code-review/scripts/run_path.py` reads a phase with no record as a
step that left none. A builder that resumes reads the
Status cells of *Phases* for the phases that closed, the record of each
closed phase, and the commits of the phase that has not closed.
What the phase was asked is the plan's Delivers cell, and a scope a spawn
gives beyond it is a decision the orchestrator writes into the frame in
place, the phase's row of *Phases* among its statements, before the spawn
(`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*), so the record copies neither. A
discovery reaches the next phase
only through that section or through the orchestrator retyping it into the
next spawn prompt, and the second goes missing without a trace when the
orchestrator does not.

**`plan.md`'s Phases table is the task list, and there is no other.** Each
phase carries a **Verified by** column, so it cannot be called done the way a
checkbox can be ticked, and a **Status** column that is empty, holds the
commit that closed the phase, or reads `deferred #N` for a phase the work
item handed to issue #N. The party that builds a phase fills its cell with
the commit as the phase closes, not at the end, and the party that defers a
phase fills it with `deferred #N`. Neither writes a tick or the word `done`:
a commit and an issue each name something someone can open, and a tick and
that word name nothing. Each writes the cell with `agentic status-cell <item>
--phase <N>` and either `--commit <rev>` or `--deferred <issue>`, never by
hand. Where the command refuses the table, that party repairs the row the
refusal names and runs the command again.

**A phase's records reach the branch in one commit, after the phase's runs.**
The commit holds the Status cell, the phase record, and `gaps.md` and
`changelog.md` as the phase leaves them, and no record of the phase stands in a
commit of its own. The cell names the last commit that holds the phase's code
or tests, since no commit names itself. The orchestrator's commits of its
records follow the paragraph opening **The orchestrator commits its records at
the points** of `skills/implement/orchestration.md` *Orchestrator: the order
inside a ticket*.

**`frame/design.md` ends with its frame's mark**, `Framed <date> by <who>, before the
build.`, where `<who>` is the `Planning` row's answer in `routing.md`,
`framer` or `the session`; `chain_check.py` refuses a `Planning | framer`
work item whose mark names anyone else.

### 4. The closing memo holds only what the diff cannot show

`agentory/threads/<work-item>/gaps.md` is not a summary of the work. `git diff --stat`
already holds the file list and the diff holds the detail; re-deriving them at
the end costs the builder a re-read of its own change and lands further from
the truth than the command would.

It holds `## Not verified` and `## Not done`, as the list below states, and
on the ladder's second rung `## Scope confirmation`, as the paragraph after
the list states; once the run ends, what they hold stands nowhere else. The
party that writes a row writes it **when it happens**: a call made at minute
ten is invisible by minute ninety, and reconstruction is the expensive way
to get a worse answer.

1. What was not verified, with **who has to answer it**, written at the
   moment the builder decides not to run something (`## Not verified`).
2. What was within reach and deliberately not taken, with its grounds, in
   prose, because those are decisions rather than pending claims (`## Not
   done`). A case that the *Decision* column of `frame/design.md` *Cases
   left out* marks `deferred` is one of those, and its line says what the
   case gives and where the cell says it goes. A fix pass that appends no
   close block also writes here what a close block would have carried: the
   account of its read of the range (`skills/implement/fix-pass.md` *The
   narrow set, then the read of the range*) and each gap of the frame it
   filled (*The frame is judged before it is built to* above). The line
   `Cases that drive another program:` stands here where
   `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*
   puts it here.

On the ladder's second rung (`skills/implement/start-of-a-run.md`
*Orchestrator: when a work item is required*) where no crafter builds the
item, `## Scope confirmation`
holds the one line that stands in place of `plan.md`'s phases and
alternatives, and not in place of the file: the work item holds a
`frame/plan.md` there too, begun from `templates/records/sdd-plan.md`, with
its title line and the section `## Judgments of the run` alone and every
other section of the template deleted, so the orchestrator's judgments of
the run, the prefix row among them, have the one home the policy gives them
(`docs/running/the-run.md` *The run*) and `agentic pr-body` composes the body.
Why the work exists is the changelog fragment's, and a departure from the
frame is the phase record's that made it. A memo with nothing unverified and
nothing left is correct and short: the `unverified: none` block with its
`grounds:`, and `nothing`.

**A row of the memo is one `aicd` block, and a script reads the blocks.** A
block opens with a line of three backticks and `aicd` alone, which is what
the commands write, and holds these lines in this order, one each:

```aicd
unverified: 1
item: S1 on the real path
answerer: before the preflight: the orchestrator
state: open
```

- `unverified:` the row's id, a whole number from 1 with no leading zero,
  which no other block of the memo holds.
- `item:` what was not verified.
- `answerer:` who or what can answer it.
- `state:` `open` or `closed`.
- `closure:` what closed the row, which the block holds exactly where its
  state is `closed`.

A value opens with a character that is no white space, holds no line break,
and is not one placeholder between `<` and `>` alone. A memo with nothing
unverified holds the one block `unverified: none`, then `grounds:` with the
reason, and no other key. A block is read wherever it stands in the memo,
and no heading and no line of prose decides a row. A memo that holds the
old form's head, a block the form refuses or no block of the form cannot be
counted: `agentic unverified` exits 1 on it, `agentic settle` keeps its
directory, the records arm of `agentic gate` refuses it, and `agentic
open-row` and `agentic close-row` refuse it, because zero reads as
"everything has been closed". The template's placeholder block is refused
so until it is filled in or replaced. A fence whose info string's first
word, case folded, is `aicd` or `iadd` and whose line is not the opener is
named as not read at its line and decides nothing.
check: tests/lib/test_gaps.py tests/skills/test_unverified_check.py tests/skills/test_settle.py

**The `answerer:` value of an open row opens with the kind of row it is, and
`agentic open-row` writes it.** The builder, and the orchestrator where it
opens a row, gives the command the row's text, the kind and the kind's
coordinate. The command composes the opening from them as `lib/answerer.py`
spells it, refuses a coordinate that does not resolve, and writes the row's
block after the memo's last block, `state: open` and one more than the
highest id, with the writer's own words after a colon where `--words` gives
them, which no script reads. No party spells an opening by hand. The kinds,
each the value of `--answer`:

- `later-act`, with `--phase <N>`: a promise that an act after the pull
  request's merge first applies, `<N>` being the number of the phase of
  `frame/plan.md` *Phases* whose *Verified by* cell gives the promise's
  run to that act.
- `broad-run`: the broad gate of `skills/agent-contract/SKILL.md` rule 2,
  which the orchestrator's broad run answers, or, where `agentory/config.json`
  names a check in `Test runner`, that check on the pull request's head,
  which `agentic pr-wait` reads.
- `pr-checks`, with `--workflow <path>`: a platform's cases that the checks
  of the work item's own pull request run, `<path>` being the path, from
  the repository's top, of the workflow file that runs them.
- `before-preflight`: a row of none of the three kinds above, which its
  answerer closes before the preflight.

```
agentic open-row <item> --row "S3 on Windows" --answer pr-checks --workflow .github/workflows/test.yml --words "the job windows"
```

`agentic open-row <item> --nothing --why <text>` writes the `unverified:
none` block with `<text>` as its `grounds:`, and the command begins the memo
from `templates/records/sdd-gaps.md` where none stands.

A closed row's `closure:` value takes none of the openings of those kinds:
it opens with one of the openings the paragraph below that opens **A closed
row's `closure:` line names exactly what closed the item.** gives. The
records arm of `agentic gate` reads the opening of each open row's
`answerer:` value through `lib/answerer.py`, refuses a value that holds
none, a row spelt `before the preflight` and a coordinate that does not
resolve, and reads the opening of each closed row's `closure:` value through
`lib/closed_row.py`, as that paragraph states; `agentic unverified`,
`agentic pr-body` and `agentic settle` do not read either opening.

**A person's item is a row of `frame/questions.md`, and no row of the memo.**
What a person answers, a question, an act left for the person or a run only
a person can take, stands in the row of `frame/questions.md` whose `Who can
answer` cell reads `a person`, and the memo holds no row beside it. An
`answerer:` value that opens `a person`, with a coordinate or without, holds
none of the openings of a kind, and the records arm refuses it; the
orchestrator closes such a row of a memo written before this rule ``
recorded in `frame/questions.md` ``.
check: tests/lib/test_answerer.py tests/skills/test_gate_records.py tests/skills/test_open_row.py tests/text/test_the_memo_form_gives_the_answerer_openings.py

A row is closed by changing its `state: open` to `state: closed` and adding
its `closure:` line, never by deleting the block, and its `answerer:` line
stays as it was:

```aicd
unverified: 2
item: how the gates render in a TUI
answerer: before the preflight: the orchestrator
state: closed
closure: recorded in `trail/rounds/round-1.md`: seen on screen, session of 2026-08-25
```

No check at the pull request refuses a deleted row, or a deleted file: the
proofer reads the closing memo's diff, where a row that left shows, and so
does a memo that left whole. That reading is what keeps "I verified it" and
"I tidied it away" from being the same edit.

**A memo of the old form is rewritten, each row as a block.** The old form
is a memo that holds the line
`| Item | Who must answer |`, the head of a table of rows, and nothing reads
it as rows. An open row takes its `item:`
from the first cell of its table row and its `answerer:` from the second. A
closed row, whose first cell opens with the word `closed`, takes its `item:`
from that cell without the word, its `closure:` from the second cell, and
its `answerer:` from the row's open text in the memo's history (`git log -p
-- <memo>`), or, where that history holds none, words saying the form before
kept no answerer for the row. The ids count from 1 in the table's order, and
the head and the table go. A memo with no row to rewrite, its table empty or
its `## Not verified` holding the line `- nothing` alone, with or without a
`why:` under it, takes the `unverified: none` block, its `grounds:` from that
reason, or, where it gives none, words saying the memo held no row.
check: tests/text/test_settle_reads_before_it_removes.py

**A closed row's `closure:` line names exactly what closed the item.** For
a run, it names the command as it ran, the commit it ran at, read as
`skills/implement/SKILL.md` *A record names a commit, a pull request or a
workflow's run only after a command read it* states, and what the run showed
of the item, in the terms its output gave. It claims no part of the item
that the run did not show: each such part, a scenario, a case or a platform
the run did not reach, stays open in a row of its own. A line whose own
words say that the condition the item asks about did not arise in the run
closes nothing. A row closed because what it asks no longer arises, such as
a case no drawing or no run can reach any more, is closed on an absence
claim, so its line names the search or the case that showed the absence, as
`skills/verify/SKILL.md` *An absence claim is only as good as the search
behind it* states. A reading of the code that no command checked shows no
absence (#1982, #1872). The value opens with one of two openings, in lower
case and with single spaces, and either ends there or goes on with a colon
and the writer's own words, which no script reads:

- `` ran `<command>` at `<commit>` ``: a run closed the item. `<command>`
  is the command as it ran, between single backticks, and holds no
  backtick. `<commit>` is 7 to 40 hexadecimal digits in lower case, between
  single backticks, naming the commit of the work item's branch whose tree
  the run read. What the run showed of the item follows the colon. The
  party that closes the row on the run writes it, through `agentic
  close-row`, which takes the run and writes the row's `state: closed` and
  this opening from what it ran, as `skills/implement/before-the-preflight.md`
  *Orchestrator: the runs on the real path* states. For a run
  taken before, `agentic close-row <item> --row <text> --taken-at <commit>
  -- <command> [<argument> ...]` writes it with the commit it is given and
  runs nothing.
- `` recorded in `<path>` ``: a record of the work item holds what closed
  the item, such as the broad gate's record, a round record, a phase
  record, or the row of `frame/plan.md` *Judgments of the run* that names
  the issue an item moved to. `<path>` is the record's path from the work
  item's directory, joined with `/` and between single backticks, and is
  not the memo's own. The party that closes the row on the record writes
  it through `agentic close-row <item> --row <text> --record <path>`, which
  runs nothing.

```aicd
unverified: 3
item: S1 on the real path
answerer: before the preflight: the orchestrator
state: closed
closure: ran `bin/test tests/x.py -q` at `abc1234`: 3 passed, exit 0
```

A row the settling session closes takes no opening, since the settle
closes it on a kind of its own table (`skills/settle/SKILL.md` *The settling
session's procedure*, step 6). The records arm of `agentic gate` reads the
`closure:` value of each closed row through `lib/closed_row.py`, refusing
what `docs/running/the-broad-gate.md` *What the gate runs* lists. It reads
nothing after the colon. `agentic
unverified` refuses the line only where its value is no value of the form, as
an empty one and the template's placeholder are, `agentic pr-body` copies the
block and `agentic settle` prints the line as it stands, and none of them
reads the opening. Whether the run or the record a line names can show the
item, and whether the line says more than its run or its record showed, stay
a reader's: a line that claims a part its run did not show is how a closing
goes out unproven, which no script reads and no verdict is withheld on, by
`agents/inspector.md` *Rules*.
check: tests/behaviour/test_a_work_items_branch_is_never_rewritten.py tests/lib/test_closed_row.py tests/skills/test_gate_records.py tests/text/test_the_memo_form_gives_the_closing_openings.py

### 5. Incorporate review: read the round records first

A fix pass, the crafter's or the orchestrator's, opens
`skills/implement/fix-pass.md` before it judges the first finding, and
follows it: where the pass starts, how it reads a finding and a paste-ready
fix, what it runs once the fixes are committed, and the close blocks it
appends to `trail/rounds/round-N.md`.
