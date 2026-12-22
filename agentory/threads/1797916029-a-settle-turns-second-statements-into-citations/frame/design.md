# Design: a settle turns a fact stated in a second file into a citation of its home

The tree as read at `23f3c6bc7`.

## Scope

This design names each step of the procedure by its number after the change,
as H2 gives the numbers.

In:

1. `skills/settle/SKILL.md` *The settling session's procedure* gains one step,
   placed and numbered as H2 states, that holds what rows A1 to A8 of *User
   scenarios & acceptance* state. This is the issue's *Done when* 2.
2. The same procedure's last step, the pull request's, asks for the list H1
   states. This is the reading that holds the issue's *Done when* 1 before
   the merge; the next settle is the act that first applies it.
3. Each citation of a step the new step renumbers, as H2 lists them, names
   the new number in the same commit: the two citations inside the procedure
   and the case in
   `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py`
   that reads the pull request's step by its number (row A10).
4. `docs/releasing/release-checklist.md` *Settle what earlier releases left
   behind* cites the procedure for what the settling session does between
   `agentic settle` and `agentic settle --apply`, in place of restating its
   acts, as the row of `## Rule changes` states (row A9).
4a. `docs/checks/the-fold.md` and the sentence of the procedure's step 4
   that said the rest of a document stays as it was narrow that sentence to
   the write of a section, and cite the later step that writes other rule
   files, as the second row of `## Rule changes` states.
5. A case under `tests/` that reads `skills/settle/SKILL.md` in the tree and
   holds rows A1, A2 and A6, shown red with the sentences it pins deleted.

Out:

- **A sweep of the copies standing in the tree today.** The issue asks for a
  step every settle takes, and its *Done when* 1 is the next settle's list.
  The three pairs of #2120 are that item's.
- **Any change to `agentic settle` or another script.** The step is the
  settling session's reading, and no script lists candidate copies, as
  `frame/plan.md` *Alternatives considered* gives the reason.
- **The other restatements of the procedure in the release checklist's
  section.** The paragraph opening **Before `agentic settle --apply`, the
  settling session reads the dry run's *The judgments*** restates step 5,
  which this work leaves as it stands, so nothing in it goes stale. The
  sentences saying what the dry run prints and what `--apply` removes state
  what each command does. Step 8 meets them at a later settle, because this
  work's commit changes the section, so the dry run of the settle that
  reads this work's release lists the section in a group.
- **The builder's own search for each fact a change rewrote**
  (`skills/implement/sentences-against-the-code.md` *Each fact the change
  removed or changed*) and the paste check
  (`tests/text/test_no_passage_is_pasted_into_a_second_file.py`). Both stay,
  as `## Removes` gives the reason.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 The procedure holds the step | Given `skills/settle/SKILL.md` at HEAD, when a settling session reads *The settling session's procedure*, then step 8 has it read the facts steps 4 and 5 read, as row A2 gives them, for a fact stated in more than one rule file, keep each such fact in its home, and turn each other statement into a citation of the home | the case of *Scope* item 5, reading the file in the tree |
| A2 Where the read starts and what it searches | Given the decisions steps 4 and 5 read, which are each rule a group's designs state in `## Rule changes`, each decision a promoted document adds to a group, each rule step 5 writes by hand and each section step 5 rewrites from a recurring kind of judgment, when step 8 runs, then for each such fact the settling session runs the search contract rule 19 states, from the repository's top, and reads each line it prints | the case of *Scope* item 5 holds that the step starts from steps 4 and 5 and cites contract rule 19; the proofer reads the rest |
| A3 What step 8 rewrites | Given a line the search printed, when it stands in a rule file, which is a file `agentic rules --check` reads (`skills/settle/scripts/rules.py#rule_files`), in a file other than the fact's home, and states the fact, then it becomes a citation of the home by its path and, in italics, the heading the home's statement stands under. A line in any other file, such as a docstring, a test, `README.md` or a record under `agentory/threads/`, is not rewritten by step 8, and a pin a new citation breaks is changed at step 11 as that step states. A `.ko.md` edition of a document follows its English edition in the same commit, and is no second statement. A sentence that states a named moment stays, as contract rule 19 states | the proofer's reading of step 8 |
| A4 Which file keeps the fact | Given a fact stated in more than one rule file, then its home is one of the rule files in which the search printed a line that states the fact. So every citation step 8 makes points to a statement of the fact, and step 8 writes no statement into a file that held none. Among those files, the home is the one the party that acts on the fact opens at the step where it acts on it, as `skills/core/SKILL.md` *The first value: efficient development through the AICD process* cuts documents. Where two parties act on it from different files among them, the home is the one that states the form or the rule the two share, since the same section gives a form two parties exchange one home both cite. Where that test leaves no single file, as for a fact no party acts on, the home is the one the policy root's index, `<policy root>/README.md`, names for the question the fact answers. Where neither test decides, as where the file a test names states none of the fact, the settling session takes one of those files as a default, as step 7 states, and writes it down for the pull request body | the proofer's reading of step 8 |
| A5 Two statements that disagree | Given two statements of one fact that say different things, then the home is written as the code bears it out, as step 4 decides between two designs, and the other statement becomes a citation of it | the proofer's reading of step 8 |
| A6 What the pull request lists | Given a settle that took step 8, when it opens its pull request at step 12, then the body holds the list H1 states, or the one sentence H1 gives where the step found no fact stated twice or read no decision | the case of *Scope* item 5 for the step's text; the next settle's pull request for the issue's *Done when* 1 |
| A7 The person is asked nothing more | Given step 8, then it puts no question to the person: the two questions of *Directories a person names* stay the settle's only ones, and a home the tree does not decide takes the default of A4 | the proofer's reading of step 8 |
| A8 A settle that stops part way | Given a settling session that stops after step 8 made some citations, when a session resumes the settle, then it reads the citations made from the settle branch's commits and from the changes the stopped session left uncommitted, for the list H1 states, and judges again each statement left, since a settle keeps no log (`skills/settle/SKILL.md` *A settle is not a work item*) | the proofer's reading of step 8 |
| A9 The release checklist cites the procedure | Given `docs/releasing/release-checklist.md` *Settle what earlier releases left behind*, then its paragraph under the three commands cites `skills/settle/SKILL.md` *The settling session's procedure* for what the settling session does between `agentic settle` and `agentic settle --apply`, and restates none of the procedure's acts. It still names `agentic settle --apply`, the path `skills/settle/SKILL.md` and the citation of *A document past its ceiling is split, never trimmed*, which `tests/text/test_settle_reads_before_it_removes.py` holds | the proofer's reading against the row of `## Rule changes`; the named case keeps passing |
| A10 The renumbered citations resolve | Given the procedure after the change, then step 5 names the pull request's step as step 12, step 9 names the broad gate's step as step 11, and the correction case reads the pull request's step as step 12 | `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py` |
| A11 An older copy of the procedure | Given a settling session that reads a copy of the procedure from a release before the one that carries this work, then it takes no step 8 and its pull request holds no such list, which is no failure of this work | none: a statement for the owner who reads that settle's pull request |

## User flow

The work changes no flow a user follows: the person answers the same two
questions before the settle's first edit and reviews the same pull request,
and the step it adds is the settling session's, asking nobody.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The settle's pull request body holds, for each fact step 8 found stated in more than one rule file: the fact, in one sentence; the file kept as its home, with the heading; each statement turned into a citation, by its path and heading; and each statement found and left standing, by its path, with why it stands. The list says that the read started from the facts steps 4 and 5 read, the released work items' decisions and those of each promoted document, so a copy of any other fact was not read. Where step 8 found no fact stated twice, or steps 4 and 5 read no decision, one sentence says which | the owner, who reviews the settle's pull request |
| H2 | Step 8 of `skills/settle/SKILL.md` *The settling session's procedure* is the new step, after step 7 and before the step that runs each rule's `check:` targets. The steps numbered 8, 9, 10 and 11 at `23f3c6bc7` become 9, 10, 11 and 12, and steps 1 to 7 keep their numbers. The citations of a renumbered step at `23f3c6bc7` are step 5's `names the row in step 11 with that reason`, which becomes step 12, step 8's `step 10 runs every one`, which becomes step 11 in the renumbered step 9, and the case in `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py` that reads `step(11)` and names step 11 in its docstring and its pinned sentence | that case; each later text that cites a step of the procedure by its number, the settling session among its readers |

## Rule changes

| Rule | Document |
|---|---|
| The release checklist's settle section cites the settling session's procedure for what the session does between the dry run and `--apply`, and restates none of the procedure's acts | `docs/releasing/release-checklist.md`, the heading *Settle what earlier releases left behind* |
| The settle's write of a section leaves the rest of that document as it was, and a later step of the procedure may write other rule files to turn a second statement into a citation | `docs/checks/the-fold.md`, the heading *The fold, and what tells it from a deletion* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The restatement of the settling session's acts: the question before the dry run, the proposal and the second question for a named directory, the read and write of each group's section, the promoted decisions, the closing of each open row, and what the pull request body names and states | `docs/releasing/release-checklist.md` *Settle what earlier releases left behind* | `skills/settle/SKILL.md` *The settling session's procedure*, steps 1, 3, 4, 6 and 12, which the paragraph cites |

The step is a rule this work adds, and no mechanism goes with it. The
builder's search for each fact a change rewrote
(`skills/implement/sentences-against-the-code.md` *Each fact the change
removed or changed*) finds the copies a change leaves of the facts it
rewrites, and the crafters of 0.68.1 ran on a definition that lacked it, so
its first catch record is still to come (#2111). The paste check
(`tests/text/test_no_passage_is_pasted_into_a_second_file.py`) refuses a run of
`skills/settle/scripts/passages.py#WINDOW` words two rule documents share, a kind of copy step 8 does not
search for. Its catch on record is pull request #2104, whose checks failed on every leg
because a sentence of `skills/implement/orchestration.md` repeated 15 words of the
paragraph of `skills/implement/sentences-against-the-code.md` it cites; the repair
reached the release branch in that pull request's squash, `9d4ce01cf`. Its cost is one run in each broad gate, and on record one false refusal:
two correct links to one row of the core were counted as a copy, which #1579 found and
which its normaliser now reads as one token, as the module's docstring states. Step 8
reads only the facts steps 4 and 5 read (row A2), so the copies of every other fact stay
for those two to meet.

Framed 2026-12-22 by framer, before the build.
