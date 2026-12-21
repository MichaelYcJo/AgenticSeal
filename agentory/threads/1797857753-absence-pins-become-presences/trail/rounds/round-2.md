# Review round 2: 1797857753-absence-pins-become-presences

```aicd
target: 36ae1fd4f, fixes f0e8f0d23..36ae1fd4f
```

The range holds the two fix commits `a11ccb53f` and `75daba547`, the closes at `c9648fb57`, the merge of the base `c30e79854` and the plan's row at `36ae1fd4f`. So the round read `skills/code-review/merge-round.md` first. It then reviewed the branch's own commits, which `git log --ignore-submodules=none --no-merges -p f0e8f0d23..36ae1fd4f ^edbd5818` prints, and the merge's resolution, which `git show --remerge-diff c30e79854` prints as one hunk. It then judged the fourteen again at the merged tree.

From round 1 the round carried where each presence stands and which case reads it. It reached each verdict again at `36ae1fd4f`, in a clone of its own, by breaking each presence once more (`## Probes`).

## Findings

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the changelog's sentence (`changelog.md:3`) and the comment above the kept line (`tests/evals/test_rule_cases.py:497-501`) now say that the grader reads the verdict line alone and does not match a row of `## Notes`. That is what its pattern `^Verdict:.*whisper` with `match: 'not_contains'` does, and what the assertion below the comment holds. The finding's search, run again at the target, prints the opposite reading only in row 12 of `trail/phases/phase-1.md:22`, a record no later step acts on. The finding's class was that one claim stated in the release note and in the code, and the fix reaches both. The fix replaces no mechanism and is no race, and the finding holds no `recurs:` line, so no other list is owed. Executed: `git grep -n -F "refus" -- agentory/threads/1797857753-absence-pins-become-presences tests/evals/test_rule_cases.py`.

```aicd
confirms: round-1#2
```
What holds: the docstring of `test_the_template_carries_the_tables_sections_and_verdict_block` (`tests/behaviour/test_the_inspector_inspects.py:97-99`) names the three headings the case pins, and the comment below it says the same. The finding's two searches, run again at the target, print nothing. Executed: `git grep -n -F -e "records read" -e "two headings" -- tests/behaviour/test_the_inspector_inspects.py`.

What matched: the fix diff touches no seam. It changes a comment, a docstring and a record, and no assertion, so it owes no break. Read: `git log -p a11ccb53f -1`, `git log -p 75daba547 -1`.

What matched: the merge's resolution holds. #2082 had re-pointed assertion 10, the absence `records in one commit, and spawn the inspector again`, to `start`. This branch had dropped the line, and the resolution keeps the drop. #2082 also re-pointed the two presences above the line, which carry its fact, the preflight before the repair's restart. At the merged tree, a break of either presence turns `test_a_repair_of_the_records_alone_runs_the_preflight_before_its_spawn` red (`## Probes`). `git show --remerge-diff c30e79854` prints no other hunk resolved by hand. Executed.

What matched: the fourteen hold at the merged tree. `git diff 671b0812e c17c5f702 -- tests` still prints the same fourteen added lines. The merge changed no case of the fourteen except by the hunk above and by `spawn` becoming `start` in the two presences of row 10 of `trail/phases/phase-1.md`. The wordings of the thirteen dropped lines, `start` among them, stand in no case: `git grep` printed only `skills/code-review/orchestration.md:200`, a sentence on the inspector reading a fix and not the memo row's citation. They stand in no step of `agents/inspector.md` either: a read of step 2, step 4 and the whole definition at the target found none of `outgoing record`, `*Judgments of the run*`, `*Operational impact*`, `` `before the preflight` ``, `gate_records`, `records arm` or `the arm`, and found no other dropped word in step 2 or step 4. Each presence that carries a dropped line's fact, broken again at the target, turns its case red, in the five texts the merge changed (`agents/inspector.md`, `skills/code-review/gate-to-pull-request.md`, `skills/implement/agentic-route.md`, `agents/proofer.md` and `skills/code-review/orchestration.md`) and in the three it left alone. The other cases' presences that round 1 named stand at their new lines: `opens no other record` at `tests/behaviour/test_the_inspector_inspects.py:1050`, and `the memo only describes the run and no verdict is withheld on it` at `:1633`. The kept line's rule, `agents/inspector.md` *Rules*, is not changed by the merge. Executed and read.

## Nits

| What differs | Location |
|---|---|
| The row says the merge `c30e79854` carries #2082, #2086 and #2069. Its second parent brings `edbd5818` (#2089, the work item of #2082) and `c071edaa` (#2088, the work item of #2086) alone. #2069 merged as #2087 at `49dd3153a`, the commit this branch was cut from, so the merge does not carry it | `agentory/threads/1797857753-absence-pins-become-presences/frame/plan.md` *Judgments of the run*, row of 2026-12-21 on the merge of the base |
| The second paragraph says the branch does not hold #2082 and that the judgment at the merged tree comes later. The merge `c30e79854` brought #2082, and the row of `frame/plan.md` *Judgments of the run* records the judgment made | `agentory/threads/1797857753-absence-pins-become-presences/gaps.md` *Not done* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The whole suite, the repository-wide lint and the typecheck at the target. The round ran only its breaks, by contract rule 2 | `gaps.md` `## Not verified` | the orchestrator, by the broad run |

## Probes

`<clone>` is the round's own clone of the branch at `36ae1fd4f`, under its scratch directory. Each command ran from `<clone>` with `--out` set to a directory of that scratch directory. The clone's `git status --porcelain` printed nothing after the last command.

| Command | Result |
|---|---|
| `bin/agentic mutate agents/inspector.md` with six `--replace` pairs: `only for the claims step 3 samples` to `for the claims step 3 samples`; `Every other record of the work item only describes the run` to `Every outgoing record of the work item is read for a reason`; `and you open no frame to settle` to `and you open the frame to settle`; `` `changelog.md` against HEAD as step 4 reads one. `` to `a record step 4 lists against HEAD as step 4 reads one.`; `the preflight's, run before your spawn, so no reason of yours names it.` to `` yours: run the records arm of `gate_records.py`, and a reason names it. ``; and `reason of ground (a) of the rule` to `reason of the rule`; `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k TestDefinition"` | 6 mutants, 6 red. Mutants 1 and 2 failed `test_the_grounds_of_a_withhold_stand_once_in_the_rules`, on step 2's sentence and on the rule's sentence. Mutant 3 failed `test_step_4_gives_a_reason_for_the_change_that_departs_from_the_issue`. Mutant 4 failed `test_the_release_note_is_a_ground_at_a_first_run_and_at_a_re_run`. Mutant 5 failed `test_a_record_of_the_run_is_a_note_and_the_inspector_opens_none_for_one`. Mutant 6 failed `test_the_grounds_of_a_withhold_stand_once_in_the_rules` on `ground (a)` in step 4, and the step-4 case beside it |
| `bin/agentic mutate skills/code-review/gate-to-pull-request.md` with three `--replace` pairs: `other row stays as it stands.` to `other row stands open where the inspector judges it may.`; `` records in one commit, run `agentic gate --preflight --base <base>` at that `` to `records in one commit, and start the inspector again at that`; and `commit, run the preflight at that commit, and start the inspector again on` to `commit, and start the inspector again on`; `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k 'tail_reads_the_open_rows or repair_of_the_records_alone'"` | 3 mutants, 3 red. Mutant 1 failed `test_the_tail_reads_the_open_rows_before_the_preflight` on `Every other row stays as it stands`. Mutants 2 and 3 failed `test_a_repair_of_the_records_alone_runs_the_preflight_before_its_spawn`, each on its own phrase |
| `bin/agentic mutate skills/implement/agentic-route.md --replace "the records arm of the preflight refuses a crafter's work item"` with `` `agents/inspector.md` step 4 refuses a crafter's work item ``, `--tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist -k records_arm"` | red: `test_the_row_of_a_crafter_without_a_frame_cites_the_records_arm` failed |
| `bin/agentic mutate agents/crafter.md --replace "run and closes the row. The row of the suite" "run, for the inspector that reads the row. The row of the suite" --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k order_citation"` | red: `test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` failed |
| `bin/agentic mutate skills/implement/fix-pass.md --replace "which tells the orchestrator that closes the row where the run is" "which tells the inspector that reads the row where the run is" --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k order_citation"` | red: `test_the_fix_pass_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` failed |
| `bin/agentic mutate agents/proofer.md --replace` with ``note**), so a nit gives it no `withheld` reason.`` to `note**), and it reads only the records step 4 lists.`, `--tests "bin/test tests/text/test_review_axes.py -q -p no:xdist -k a_nit_gives_the_inspector"` | red: `test_a_nit_gives_the_inspector_no_reason_because_a_record_of_the_run_is_a_note` failed |
| `bin/agentic mutate skills/code-review/orchestration.md --replace` with ``describes the run is a note there, by `agents/inspector.md` *Rules*.`` to `describes the run is read only where it is a record step 4 lists.`, `--tests "bin/test tests/text/test_review_axes.py -q -p no:xdist -k a_nit_gives_the_inspector"` | red: the same case failed |
| `bin/agentic mutate templates/records/sdd-inspection.md --replace "## Notes" "## The outgoing records" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k template_carries"` | red: `test_the_template_carries_the_tables_sections_and_verdict_block` failed |
