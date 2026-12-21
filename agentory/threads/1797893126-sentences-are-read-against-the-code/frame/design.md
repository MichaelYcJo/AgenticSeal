# Design: 1797893126-sentences-are-read-against-the-code

The tree as read at `d5a1c291f45438f2d35b20ad7afa0ee9bbb12098`.

## Scope

The issue asks for three changes, and the owner's comment of 2026-12-22 widens the
first: a sentence a change writes is read against the code it describes, and each fact
the change removed or changed is searched for across the tree before the inspection,
with each sentence that still states it rewritten in the same change. The frame puts
both reads where the change is written, so that a round reads each correction they make,
and adds the orchestrator's read of the changelog fragment and the rule on a repair's
words that the issue asks for.

In:

1. **A new file holds the two reads: `skills/implement/sentences-against-the-code.md`.**
   Its opening names who opens it and at which step: the builder at the close of the
   plan's last phase (*Scope* item 2) and in each fix pass (*Scope* item 3), and the
   orchestrator at the steps *Scope* items 4 and 5 name. It holds two sections, one for
   each read, and the texts of *Scope* items 2 to 6 cite them and restate neither.
   - **The sentences the change wrote.** Each sentence the change added or rewrote
     outside the work item's directory, in a document, a definition, a docstring, a
     comment, a message or a test's name, and each sentence of the work item's
     `changelog.md`, is read against what it describes at HEAD: the code of each path it
     describes, and the text that states a rule it restates. A sentence that states a
     universal, such as one saying only, each, every, any or none, or that states a
     count, is read against every path or member it covers. A sentence HEAD contradicts
     is rewritten where the builder writes it, and named where it does not, as
     `skills/implement/SKILL.md` *A statement HEAD contradicts is fixed where the
     builder writes it, and named where it does not* states.
   - **Each fact the change removed or changed.** The builder lists each fact its
     change removed or changed, such as a count, a name, a path, a value, a heading, a
     section, a behaviour or a rule, from its diff and from the frame's `## Removes`,
     `## Rule changes` and *Scope*. Which facts the list holds is the builder's reading.
     For each fact it runs the search of contract rule 19 on each name and word the
     fact carries, the name of what the fact is about among them, such as the party,
     the file, the key or the command, from the repository's top, with the paths
     printed first and every line of the list read, as contract rule 24 keeps such a
     list whole. Each sentence the search prints that still states the old fact is
     rewritten in the same change: where the builder writes the file, in that file; in
     a frame line or `routing.md`, named as the same paragraph of
     `skills/implement/SKILL.md` states; in a document of the policy root that no row of
     `## Rule changes` names, as a gap of the frame, filled and written as
     `skills/implement/SKILL.md` *The frame is judged before it is built to* states. A
     sentence that states a named moment, such as another work item's records or a
     dated document, stays, as contract rule 19 states of a named moment. A change that
     removed or changed no fact ends this read at its empty list, and the account says
     so.
2. **The plan's last phase closes with the two reads.** The plan's last phase is the
   phase of the last row of `frame/plan.md` *Phases* when the builder is spawned for
   it, and its reads cover the work item's own commits, every phase's, against the
   code at HEAD. In `agents/crafter.md` *Order of work*, the builder of that phase opens
   the new file after the commit and mutation runs of step 6 and before the runs of
   step 7, makes both reads, and commits each correction, so that the phase's runs and
   the `Fast checks` command hold the corrections. A phase that a later row follows
   makes neither read. A row the run defers to an issue is no later row: where the
   orchestrator defers the last rows of *Phases* after the phase before them closed
   with neither read, the orchestrator makes the two reads over the work item's
   commits as the builder, before the round that reads them. In `skills/implement/SKILL.md` *A statement HEAD contradicts is
   fixed where the builder writes it, and named where it does not*, the opening
   sentence that a phase closes with no read of its range is rewritten: a phase still
   reads no range file and runs no `agentic range`, the read of a range stays a fix
   pass's, and the plan's last phase makes the two reads of the new file. Neither
   `skills/implement/SKILL.md` nor `agents/crafter.md` names `agentic range` after the
   change, as `tests/text/test_a_moved_rule_leaves_its_definition.py` asserts today. In
   `skills/implement/SKILL.md` *3. The SDD file set*, the paragraph on
   `trail/phases/phase-N.md` names the search's account (H1) among what the record
   holds. The orchestrator that builds is bound as the builder, by
   `skills/implement/SKILL.md` *The builder is the party that builds a phase or makes a
   fix pass*. Acceptance rows *Last phase*, *No fact changed*, *Earlier phase* and
   *Where a stale sentence stands*.
3. **A fix pass makes the two reads inside its read of the range.** In
   `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, the
   read of the range reads each sentence its hunks add or rewrite as the new file's
   first section states, and the sentence opening "Then the builder finds the other
   places across the tree that state each rule its range reworded or removed" gives way
   to a citation of the new file's second section, which widens it from a rule to each
   fact (`## Removes`). The pass's facts are those its range removed or changed. The
   paragraph opening **The account of that read quotes its commands** keeps each
   `git grep` among the commands the account quotes. A repair an inspector's `withheld`
   verdict asks for and a fix the orchestrator writes after the last round already take
   this read, by the same section and by `skills/code-review/orchestration.md`, the
   paragraph opening **Two commits after the build are the orchestrator's**. Acceptance
   row *Fix pass*.
4. **The orchestrator reads the changelog fragment before the body's run.** In
   `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2,
   before its run of `agentic pr-body <item> --records`, the orchestrator reads
   `changelog.md` whole, each sentence as the new file's first section states, and
   rewrites in place each sentence HEAD contradicts. The rewrite is a change of its own
   to a record, so `skills/implement/decisions-after-the-frame.md` *A commit that
   changes a statement reaches every statement of the fact* binds it, and it reaches
   the branch in the commit before the preflight. Acceptance row *Fragment*.
5. **A repair of a `withheld` reason changes the words the reason names and adds no
   clause the reason did not name.** In `skills/code-review/gate-to-pull-request.md`,
   the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens
   no pull request.** states it for both kinds of repair it names, the repair to the
   records alone and the repair outside them. Each other statement of the same fact is
   corrected as contract rule 19 states, and each sentence the repair writes is read as
   the new file's first section states. Acceptance row *Repair*.
6. **The policy root states the rules** of `## Rule changes`.
7. **The cases.** A case reads in the tree the new file and each text of *Scope* items
   2 to 5 that cites it, and holds the facts those items state. The case
   `tests/text/test_a_moved_rule_leaves_its_definition.py#test_a_phase_closes_without_the_read_of_its_range`
   pins the rewritten opening of *Scope* item 2 in place of the sentence "A phase
   closes with no read of its range", and keeps its other assertions. Each other case
   that pins a sentence *Scope* items 2 to 5 rewrite is rewritten with it.

Out:

- **The inspector's and the proofer's reads stay as they stand.** The inspector is the
  party that judges the change independently of the builder (`frame/grounding.md`,
  the clause of `skills/core/SKILL.md` *Each agent judges its own target, independently
  of the others*), so the builder's reads stand before it and replace none of its
  steps.
- **Contract rule 19 is not changed.** What it leaves to this work is
  `frame/grounding.md` F5, and the reads go to the builder's file and not to the
  contract (`frame/grounding.md` *Alternatives dropped*).
- **No script lists the words a diff removed**, and `agentic range` keeps its one form
  for a fix pass (`frame/grounding.md` F6 and F7).
- **`hooks/edit-leaves-copies.py` stays as it stands**: its weighing is the owner's row
  of `agentory/follow-up.md` that #1612 wrote (`frame/grounding.md` F9).
- **Owlery's own lesson, MichaelYcJo/owlery#1786,** is that repository's work.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| Last phase | Given the plan's last phase, when its builder closes it, then before the phase's runs it has read each sentence the work item's commits added or rewrote outside the work item's directory, and each sentence of `changelog.md`, against what the sentence describes at HEAD, a universal or a count against every path or member it covers, has searched for each fact the commits removed or changed, and has rewritten each sentence HEAD contradicts or that still states an old fact, where it writes the file | a case reading `agents/crafter.md`, `skills/implement/SKILL.md` and the new file in the tree; and a crafter spawned for a last phase, the orchestrator's run of `frame/plan.md` *Phases* |
| Account | Given the plan's last phase closed, then its `trail/phases/phase-N.md` holds the search's account as H1 states it | the same case, reading `skills/implement/SKILL.md` *3. The SDD file set*; and the same spawned crafter's phase record |
| No fact changed | Given a change that removed or changed no fact, when the last phase closes, then the builder runs no search and the account says that the change removed or changed no fact | the case reading the new file |
| Earlier phase | Given a phase that a later row of *Phases* follows, when it closes, then its builder makes neither read and runs no `agentic range` | the case reading `agents/crafter.md` and `skills/implement/SKILL.md` |
| Where a stale sentence stands | Given the search prints a sentence that still states an old fact, then the builder rewrites it in a file it writes, names it in the hand-back where it stands in a frame line or `routing.md`, writes it as a filled gap where it stands in a document of the policy root that no row of `## Rule changes` names, and leaves it where it states a named moment | the case reading the new file |
| Fix pass | Given a fix pass, when it reads its range, then it reads each sentence its hunks add or rewrite as the new file's first section states, searches for each fact its range removed or changed as the second section states, and quotes each `git grep` in its account | the case reading `skills/implement/fix-pass.md` and the new file |
| Fragment | Given the last round leaves no finding open, when the orchestrator reaches its run of `agentic pr-body <item> --records`, then it has first read `changelog.md` whole against HEAD and rewritten in place each sentence HEAD contradicts | the case reading `skills/implement/orchestration.md`; and this work item's orchestrator taking its step 2 from the branch's text |
| Repair | Given a `withheld` reason, when the orchestrator or a fix pass repairs it, then the repair changes the words the reason names, adds no clause the reason did not name, corrects each other statement of the fact as contract rule 19 states, and reads each sentence it writes as the new file's first section states | the case reading `skills/code-review/gate-to-pull-request.md` |
| Interrupted or older | Given a last phase whose builder stopped before its close, when a builder resumes it, then the reads are made before the phase's runs as for a first spawn; given a work item whose last phase closed under an earlier release, then no read is owed for that phase, and each later fix pass makes the reads of *Fix pass* | the case reading `agents/crafter.md` |

## User flow

The work changes no flow a user follows: it changes steps that the builder and the
orchestrator take inside a run, and what a person sees of a run, the pull request body
and its release note, keeps its form.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The account of the last phase's search stands in its `trail/phases/phase-N.md` under `## What this phase found`. For each fact the builder searched for, it holds the search commands as typed in one fenced block, then one line for each place the search printed that the build leaves standing, naming the place's path and the reason it stands. A place the build rewrote is not named, since the phase's commits show it. Where the change removed or changed no fact, the account is one sentence saying so. Where the orchestrator makes the reads after deferring the last rows, it writes the account into the `trail/phases/phase-N.md` of the last phase that closed, under the same heading, and writes `changelog.md` first where no phase wrote it. No script reads it | the round, which reads the account as a claim; the inspector, which samples a search claim and runs it again at step 3 of `agents/inspector.md` |

## Rule changes

| Rule | Document |
|---|---|
| The builder reads each sentence its change wrote against what the sentence describes, and searches the tree for each fact the change removed or changed, at the close of the plan's last phase and in each fix pass, so that a round reads each correction before the inspector meets the sentence; and the orchestrator reads the changelog fragment against HEAD before the inspector's spawn | `docs/running/the-agent-set.md`, the heading *One contract every agent receives, and one definition each* |
| A repair of a `withheld` reason changes the words the reason names and adds no clause the reason did not name | `docs/running/the-agent-set.md`, the heading *One contract every agent receives, and one definition each* |
| The record of the plan's last phase holds the account of its search, which the round reads and the inspector samples | `docs/layout/the-record-layout.md`, the heading *agentory/threads/<work-item-id>/* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence that has a fix pass find the other places across the tree that state each rule its range reworded or removed | `skills/implement/fix-pass.md` *The narrow set, then the read of the range* | the second section of `skills/implement/sentences-against-the-code.md`, which the fix pass cites and which reaches each fact, a rule among them (*Scope* item 3) |
| The rule that a phase closes with no read of what its change wrote, the round alone reading it | `skills/implement/SKILL.md` *A statement HEAD contradicts is fixed where the builder writes it, and named where it does not* | the plan's last phase makes the two reads of `skills/implement/sentences-against-the-code.md`, and the rest of the paragraph stands (*Scope* item 2) |

No mechanism goes. The reads this work adds stand before the inspector's steps 3 and 4,
which read the same kinds of sentence as the change's independent judge and stay
(*Scope*, Out). The inspector's reads are what caught every sentence of
`frame/grounding.md` F1, at two or three inspector runs for each of the four work items
(F8). No other mechanism reads a sentence of the change against the code before the
inspection: the round reads the diff, and the sentences F1 names stood outside it or
passed it (F1), and the edit hook reads the records alone (F9).

Framed 2026-12-22 by framer, before the build.
