# Inspection: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

`<m>` stands for `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` and `<t>` for `tests/text/test_a_moved_rule_leaves_its_definition.py`. Each run was in a clone at the audited commit, whose `git status --porcelain` was empty before the runs and after them.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The case on supporting files is red over the old files | `trail/phases/phase-4.md:66` | `agentic red --from 17474b956 --tests "bin/test <m> -q -p no:xdist -k each_supporting_file" skills/implement/orchestration.md skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md` | holds: red, naming the two `orchestration.md` files at 46,593 and 49,799 bytes |
| The case on the tables of the two `SKILL.md` files is red over the old files | `trail/phases/phase-4.md:71` | `agentic red --from 17474b956 --tests "bin/test <m> -q -p no:xdist -k each_skill_past" skills/implement/SKILL.md skills/code-review/SKILL.md` | holds: red, naming both files as holding no table |
| The cases on the moved reasons and on the posted token table are red over the old files | `trail/phases/phase-4.md:78` | `agentic red --from d677d5188 --tests "bin/test <t> -q -p no:xdist -k 'shape_stand or posted_token'" skills/implement/routing-question.md docs/running/the-routing-declaration.md skills/verify/orchestration.md` | holds: both cases red, on the missing heading and the missing rule |
| The entries for the pieces of `gate-to-pull-request.md` are red over the old files | `trail/phases/phase-3.md:123` | `agentic red --from fd86508c6 --tests "bin/test <t> -q -p no:xdist -k cut_from"` over the seven paths the claim names | holds: red. Two cases fail on the missing file and one on the order not naming `skills/code-review/preflight.md` |
| Each unit of the size check goes red when broken | `trail/phases/phase-4.md:90` | `agentic mutate <m>` with four of the units: the bound's comparison, the byte count, the bound on a named part, the listing of the files | holds: 4 mutants, 4 red |
| A part taken out of the table of `skills/implement/SKILL.md` goes red | `trail/phases/phase-4.md:97` | `agentic mutate skills/implement/SKILL.md`, the file set and the memo taken out in turn, over `<m>` | holds: 2 mutants, 2 red |
| The step and a lead of `skills/code-review/broad-run.md` are held by a case | `trail/phases/phase-3.md:135` | `agentic mutate skills/code-review/broad-run.md`, the condition of its opening and the lead **It belongs to the orchestrator.** changed in turn, over `<t>` | holds: 2 mutants, 2 red |
| A repository whose key names a check is sent to `broad-run.md` nowhere | `trail/phases/phase-3.md:155` | `agentic mutate skills/verify/orchestration.md`, the condition after "which the orchestrator opens" taken out, over `<t>` | holds: red |
| A review session's sentence is held by a case for both paths | `trail/rounds/round-1.md`, the close of finding 1 | `agentic mutate skills/code-review/SKILL.md`, each path taken out in turn, over `<t>` | holds: 2 mutants, 2 red |
| The order's step that measures the run, and its line in the opening, are held by a case | `trail/rounds/round-1.md`, the close of finding 2 | `agentic mutate skills/implement/orchestration.md`, each citation of `skills/verify/orchestration.md` taken out, and the path of `skills/code-review/after-the-inspection.md` in the order, over `<t>` | holds: 3 mutants, 3 red |
| No old sentence is lost and none stands twice | `trail/rounds/round-1.md` *Confirmations* | a script over each sentence of the cut files at `ba30b74c8` against `skills/`, `docs/` and `agents/` at HEAD, each sentence with no exact match then read against its rewrite | holds: each unmatched sentence stands rewritten for its new place, and no sentence stands more often than before |
| `gate-to-pull-request.md` is gone and nothing cites it | `frame/design.md` *Removes*, row 1 | `git grep -n 'gate-to-pull-request' -- . ':!agentory/threads'` | holds: no line |
| The opening of the removed file is gone | `frame/design.md` *Removes*, row 2 | the script of the sentences above | holds: the four openings stand in its place, and nothing says one file holds the steps |
| The reasons left the routing question's file | `frame/design.md` *Removes*, row 3 | `skills/implement/routing-question.md` and `docs/running/the-routing-declaration.md` *Why the routing question has its shape* read whole | holds: the reasons stand in the second alone |
| A session opened the pieces at the end of the run, each shown whole | `gaps.md`, row 5 | each command and result size read from the session's transcript | holds: `preflight.md`, `after-the-inspection.md`, `open-pull-request.md` and `skills/verify/orchestration.md` came back inline in one `cat` each, and `broad-run.md` was not opened |
| The reading of this work item prints an orchestrator block with the figures the rule names | `gaps.md`, row 6 | `agentic cost --work-item agentory/threads/1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads` | holds: one block, 285,859 at the first spawn and 362,789 largest, naming three other work items; its running totals have grown since the row |
| The dispatched run passed at the commit the memo names | `gaps.md`, row 1 | `gh run view 51796039701 --json headSha,conclusion,jobs`; `git diff --stat 25643a580 HEAD -- . ':!agentory'` | holds: success, `broad gate` among its jobs, and nothing outside the records changed after it |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Direction 1: `skills/implement/orchestration.md` cut in three, the search for kept corrections beside the batch | `skills/implement/orchestration.md`, `skills/implement/start-of-a-run.md`, `skills/implement/reports-and-lessons.md` | holds: the search opens the section of the batch |
| Direction 2: `skills/code-review/orchestration.md` cut in three | `skills/code-review/orchestration.md`, `skills/code-review/the-rounds.md`, `skills/code-review/dispatch-and-opening.md` | holds |
| Direction 3: `gate-to-pull-request.md` cut in three | `skills/code-review/preflight.md`, `skills/code-review/after-the-inspection.md`, `skills/code-review/open-pull-request.md` | holds |
| Direction 4: one file for the orchestrator's own broad run, from the three files named | `skills/code-review/broad-run.md` | holds |
| Direction 5: `skills/implement/SKILL.md` is not split, and its opening says which section is opened when | `skills/implement/SKILL.md:19` | holds |
| Direction 6: the reasons of the routing question move | `docs/running/the-routing-declaration.md` *Why the routing question has its shape* | holds |
| Direction 7: the token table carries the orchestrator's row and the context at the first spawn | `skills/verify/orchestration.md` *Measure the run, and feed the flow log* | holds |
| No rule is dropped or reworded beyond what its place needs, and no party is told to read less than its step needs | the comparison of sentences above; the tables of the two `SKILL.md` files | holds |
| *Done when*: every piece opened whole is under the limit, and a check holds that | `wc -c skills/*/*.md`; `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` | holds: the largest supporting file is `skills/implement/fix-pass.md` at 22,677 bytes, and the `SKILL.md` files past the limit beside an `orchestration.md` are opened by part |
| *Done when*: each piece is named at its step, and each rule stands in one piece | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*; `skills/code-review/preflight.md` for `broad-run.md` | holds |
| *Done when*: each citation of a moved section reaches it | a script over each citation of a path with a heading or a paragraph's lead, outside the tests and the records | holds: each miss was a string split across lines in a script, a placeholder, or a path of an old experiment or an evaluation |
| *Done when*: a posted token table holds the orchestrator's row | `skills/verify/orchestration.md` *Measure the run, and feed the flow log*; the reading above | holds: the rule asks for the row and the command prints its figures; this item's own table is posted after the merge |

## Notes

No note.

```aicd
target: c924a0be3f3c8226132c6528c597d00cf9cc1713 against ba30b74c8b900a38bc65583f738fa7c51a3ea343
Verdict: cleared
```
