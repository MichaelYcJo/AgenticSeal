# Phase 1: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

## What this phase found

### The comparison of H2

The program of `frame/design.md` H2, run over `17474b956` with old `skills/implement/orchestration.md` and new `orchestration.md`, `start-of-a-run.md` and `reports-and-lessons.md`, printed these lines. The text moved by a program that cuts at headings and at the paragraph **Two parties read the row.**

```
left 1: It holds the order of the parties, the one batch of questions asked before the first edit, the rows of the routing declaration, the test of a small change, the ladder that says whether a work item has a frame, what the person is told during a run, and where a decision or a lesson is written.
left 1: The parts cut from it stand in files of their own, each opened at the step this file names it at: the reading of the frame at the spawn in §, the route chosen under `agentic` in §, a decision made after the frame is committed in §, the runs on the real path and the drain of the rows in §, and a correction the person gives during a run in §.
left 1: § is the other half, and the orchestrator reads both.
left 1: The orchestrator branches from the branch the pull request lands on, which it decides as the paragraph opening The orchestrator decides which branch the pull request lands on below states, and writes § before the first edit (§).
left 1: The orchestrator writes such a rule under `## Why this way` in the work item's §, with its source: the batch question and its answer, the document's path and section, or the row's coordinate, which § gives.
left 1: The orchestrator reads where each work item stands as the paragraph of § opening Where a work item stands is read from §'s Status column, § and the phase records. states, beside the spawns it has running and what it was refused, since a refused merge leaves no record.
left 1: Two parties read the row.
left 1: A lesson seen a second time in one run takes the home the paragraph opening A problem that recurs within a run gets a prevention home at once gives it.
came 1: It holds the order of the parties.
came 1: The parts cut from it stand in files of their own, each opened at the step this file names it at: the one batch of questions asked before the first edit, the rows of the routing declaration, the test of a small change and the ladder that says whether a work item has a frame in §, opened before the orchestrator collects the questions of the batch and at a section of it, where a text cites one; what the person is told during a run, and where a decision or a lesson is written, in §, opened once the batch is answered and before a decision or a lesson is written; the reading of the frame at the spawn in §, the route chosen under `agentic` in §, a decision made after the frame is committed in §, the runs on the real path and the drain of the rows in §, and a correction the person gives during a run in §.
came 1: § is the other half, and the orchestrator opens the parts of it that the table in its opening names, each at the step the table gives.
came 1: Before the orchestrator collects the questions of the batch, it opens §, and it opens a section of that file later where a text cites one.
came 1: The orchestrator opens § once the batch is answered, before the first reply of the run, and again where it is to write a decision or a lesson.
came 1: It prints each file in a call of its own, because the shell shows 30,000 bytes of one command's output and saves a longer one to a file.
came 1: The orchestrator branches from the branch the pull request lands on, which it decides as the paragraph opening The orchestrator decides which branch the pull request lands on of § states, and writes § before the first edit (§).
came 1: # implement, the start of a run
came 1: The orchestrator opens this file before the orchestrator collects the questions of the batch, and at a section of it, where a text cites one.
came 1: It holds the one batch of questions asked before the first edit, how the work is routed with the rows of the routing declaration and the test of a small change, and when a work item is required.
came 1: Two parties read the row of a kept correction.
came 1: The orchestrator writes such a rule under `## Why this way` in the work item's §, with its source: the batch question and its answer, the document's path and section, or the row's coordinate, which the paragraph opening Two parties read the row of a kept correction. gives.
came 1: Before the first reply of the run, the orchestrator opens §.
came 1: # implement, the reports and the lessons
came 1: The orchestrator opens this file once the batch is answered, before the first reply of the run, and where a decision or a lesson is to be written.
came 1: It holds the status line each reply ends with and the home of each decision and lesson.
came 1: The orchestrator reads where each work item stands as the paragraph of § opening Where a work item stands states, beside the spawns it has running and what it was refused, since a refused merge leaves no record.
came 1: A lesson seen a second time in one run takes the home the paragraph opening A problem that recurs within a run gets a prevention home at once of § gives it.
```

Each line is accounted for here:

- J3: the `left` lines opening "It holds the order", "The parts cut from it" and "is the other half", with the `came` lines that replace them.
- J1: the sentence "The orchestrator branches from the branch the pull request lands on", in `left` and in `came`.
- J4: **Two parties read the row.** and **Two parties read the row of a kept correction.**
- J6: the sentence "The orchestrator writes such a rule under `## Why this way`".
- J7: the sentence "A lesson seen a second time in one run". The sentence "The orchestrator reads where each work item stands" is J7 too, and it differs by more than J7 gives, as the first departure below states.
- J29: "Before the orchestrator collects the questions of the batch", "The orchestrator opens § once the batch is answered", "It prints each file in a call of its own" and "Before the first reply of the run".
- Titles and openings: the `came` lines of the two new files' titles and of the two sentences under each.

J2 and J5 print nothing, since the program leaves citations out.

### Departures from the frame

- **J7's quoted lead is cut to its opening words.** `reports-and-lessons.md` cites the paragraph **Where a work item stands**, which stays in `orchestration.md`, by those words. The lead whole is a run of 16 words that `tests/text/test_no_passage_is_pasted_into_a_second_file.py` counts as a copy across the two files. `tests/text/test_the_person_is_told_where_each_issue_stands.py` pins the shorter form, so that one assertion changed. The rule on the order's row lead does the same (`test_the_rule_on_what_a_row_states_stays_in_the_order_under_its_own_lead`).
- **J3 points at a table that phase 4 writes.** The sentence of `orchestration.md` on `skills/implement/SKILL.md` names "the table in its opening". That table is H5's, so the sentence is false from this phase's commit until phase 4's.
- **Two assertions of a test changed beyond a path.** `the_order()` in `tests/text/test_the_rules_have_one_owner.py` asserted that the batch heading follows the order. It asserts now that the order is the last heading of its file, which keeps what the assertion held: no heading inside the order narrows the cases. `_block` in `tests/text/test_a_moved_rule_leaves_its_definition.py` reads a first step, whose block keeps its number after a blank line.

### Choices taken from `left to the build`

- **The wording of H1's sentences and of the openings** (row "The wording of the new files' openings"). Step 1 says "and again where it is to write a decision or a lesson", and the opening of `orchestration.md` says "before a decision or a lesson is written", in place of H1's "where a decision or a lesson is to be written". One wording in all three places was a run the paste check counts. The new file's own opening keeps H1's words.
- **Which test holds each re-pointed path.** The suites of the row named the cases. Each reads the new file with its assertion unchanged, the departures above excepted.

### Sentences read in their new place

The paragraph **Two parties read the row of a kept correction.** cites *Orchestrator: what needs a person is asked in one batch, before the first edit*, which is now the section it stands in. It is true and was left.

The places of R1 that name no section were read. `bootstrap.md`, `merged-in-parts.md`, `multi-repository.md` and `routing-question.md` were rewritten to `start-of-a-run.md`. The READMEs' start of a session, `lib/core.py` and `docs/checks/the-routing-check.md` stand.

`skills/implement/SKILL.md` still says the orchestrator reads that file before the first edit. R6 is phase 4's.

### Runs

The row's suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_settle.py tests/skills/test_gate_records.py -q`. The `Fast checks` command ran over the tree and exited 0.

The new entries were seen red over the files as `17474b956` holds them:

```
agentic red --from 17474b956 --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k cut_from" skills/implement/orchestration.md skills/implement/start-of-a-run.md skills/implement/reports-and-lessons.md skills/implement/kept-corrections.md
agentic red: red (exit 1 with the paths as 17474b956 holds them, exit 0 at HEAD 71a6914cf; 2 of 4 paths did not stand at 17474b956, and 2 files of HEAD's were taken out; 0.7s)
```

The breaks were seen red, with `<cut>` standing for `"bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -x -q -p no:xdist -k cut_from"`. In `orchestration.md`: a moved lead copied back, and three of step 1's and the opening's conditions removed.

```
agentic mutate skills/implement/orchestration.md --replace "**The orchestrator commits its records at the points where a committed tree is" "**A lesson seen once is given a home or judged not worth one.** Copy.<blank line>**The orchestrator commits its records at the points where a committed tree is" --replace "1. Before the orchestrator collects the questions of the batch, it opens" "1. Before the orchestrator starts, it opens" --replace "batch is answered, before the first reply of the run, and again" "batch is in, and again" --replace "the questions of the batch and at a section of it" "them and at a section of it" --tests <cut> --out <scratch>/mutants-orch
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (0.9s)
```

In `start-of-a-run.md`: the sentence naming the reports file, one condition of the opening and one moved lead.

```
agentic mutate skills/implement/start-of-a-run.md --replace "over. Before the first reply of the run, the orchestrator opens" "over. The orchestrator opens" --replace "questions of the batch, and at a section of it, where a text cites one. It" "questions of the batch. It" --replace "**A crafter's item is framed whatever its rung**" "**Framed whatever its rung**" --tests <cut> --out <scratch>/mutants-start
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.7s)
```

In `reports-and-lessons.md`: one condition of the opening and one moved lead.

```
agentic mutate skills/implement/reports-and-lessons.md --replace "first reply of the run, and where a decision or a lesson is to be written." "first reply of the run." --replace "**A lesson seen once is given a home or judged not worth one.**" "**A lesson seen once is weighed.**" --tests <cut> --out <scratch>/mutants-reports
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```
