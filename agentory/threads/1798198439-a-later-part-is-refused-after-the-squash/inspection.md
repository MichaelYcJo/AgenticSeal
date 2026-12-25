# Inspection: 1798198439-a-later-part-is-refused-after-the-squash

Each command ran in a clone of the audited commit in the inspector's scratch directory, unless its row says otherwise. *As recorded* means the command as the phase record at the row's source quotes it, whole.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The cases a later part passes in the pull request check are red against the code before the change | `trail/phases/phase-1.md`, the `agentic red` block | `bin/agentic red --from 3ea4be057 ... skills/code-review/scripts/chain_check.py`, as recorded | holds: exit 1 on the old code with 14 failed and 1 passed, exit 0 at HEAD; the one that passes is the case the record names, held by the `any` mutant below |
| Each guard and each compared value of `lib/earlier_part.py` that the round-record reading uses is held by a case | `trail/phases/phase-1.md`, the first `agentic mutate` block | `bin/agentic mutate lib/earlier_part.py ...`, as recorded | holds: 11 mutants, 11 red |
| Each guard and seam of the new reading in `chain_check.py` is held by a case | `trail/phases/phase-1.md`, the second `agentic mutate` block | `bin/agentic mutate skills/code-review/scripts/chain_check.py ...`, as recorded | holds: 10 mutants, 10 red |
| The cases of the earlier part's closed row are red against the code before the change | `trail/phases/phase-2.md`, the `agentic red` block | `bin/agentic red --from 0602113ce ... skills/verify/scripts/gate_records.py`, as recorded | holds: exit 1 on the old code with 4 failed, exit 0 at HEAD |
| The comparison of a closed row's `item:` and `closure:` values is held by cases | `trail/phases/phase-2.md`, the first `agentic mutate` block | `bin/agentic mutate lib/earlier_part.py ...`, the same three breaks of the comparison, the first written on one line | holds: 3 mutants, 3 red |
| Each guard and seam of the new reading in `gate_records.py` is held by a case | `trail/phases/phase-2.md`, the second `agentic mutate` block | `bin/agentic mutate skills/verify/scripts/gate_records.py ...`, as recorded | holds: 6 mutants, 6 red |
| Each pinned statement of the method file is held by a case | `trail/phases/phase-3.md`, the first `agentic mutate` block, and the `answer:` of `trail/rounds/round-1.md` finding 1 | `bin/agentic mutate skills/implement/merged-in-parts.md ...`, as recorded, with an eighth mutant that takes out the end of the sentence the fix added | holds: 8 mutants, 8 red |
| The sentence of `skills/implement/orchestration.md` that sends the orchestrator to the method is held by a case | `trail/phases/phase-3.md`, the second `agentic mutate` block | `bin/agentic mutate skills/implement/orchestration.md ...`, as recorded | holds: `test_the_orchestration_sends_the_orchestrator_to_the_method` fails |
| No text outside the work items' records still says that the check reads a commit only while its branch is open | `trail/phases/phase-3.md`, the account of the search | `git grep -n -e 'only while the branch' -e 'only as HEAD or an ancestor' -e 'while the pull request that' -- skills docs agents templates lib tests CONTRIBUTING.md ':!docs/experiments'`, in the audited tree | holds: no line. A search by words is a sample |
| Round 1 finding 1's case is red against the method before the fix | `trail/rounds/round-1.md`, the close of finding 1 | `bin/agentic red --from a572ee845 --tests "bin/test tests/text/test_a_work_item_merged_in_parts_has_a_method.py -q -p no:xdist" skills/implement/merged-in-parts.md` | holds: the case `the diff from a missing target` alone fails on the old text, and all pass at HEAD |
| Round 1 finding 1's close: a diff can start where the method now says, in a clone that lacks the last earlier `target:` | `trail/rounds/round-1.md`, the `answer:` of finding 1 | in a small repository squashed and cloned for this, `git diff <target>..HEAD -- <dir>`, then the same from the commit `git merge-base --all HEAD origin/main` prints | holds: the first exits 128, the second exits 0 and prints the later part's change. Item 5 of the frame's list says the same as the method |
| The first judged clause of a small change, for `e75245e23` | `skills/implement/orchestration.md` *A small change* | the red run above | holds: a case fails with the added sentence taken out |
| The second judged clause of a small change, for `e75245e23` | `skills/implement/orchestration.md` *A small change* | `git diff a572ee845..e75245e23` | holds: it changes a method's text, the frame's sentence and a test, and no format a program reads |

`frame/design.md` `## Removes` reads `nothing`, and `changelog.md` names no removal.

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| The check takes a later part of a work item whose earlier part the base holds by a squash or a rebase | `skills/code-review/scripts/chain_check.py#held_close` and `#records`, `lib/earlier_part.py`, and `skills/verify/scripts/gate_records.py#closings` for the closed rows of `gaps.md` | holds: the `fixed` closes, the last record's `target:` and the closed rows pass after a squash and after a rebase, in a clone that lacks the commits too |
| It still refuses a close the base does not hold | `lib/earlier_part.py#_close`, `tests/skills/test_chain_check.py#Test_held_close` | holds: a close that differs in number, commit or paths is refused, and so is one on a finding the base holds open, rejected or deferred |
| A `fixed` commit missing from the branch stands where the commit last shared with the base holds the same record, closing the same finding by the same commit at the same places | `lib/earlier_part.py#texts` and `#_close` | holds: the record is read at each commit `git merge-base --all HEAD <base>` prints, and number, verdict with its commit, and both sets of paths are compared |
| The base's tip is never read, so a rewritten base or a record edited after the merge is refused as before | `lib/earlier_part.py#texts`, and the cases `test_refuses_a_record_only_the_base_tip_holds` and `test_refuses_a_record_the_base_has_taken_out` | holds: the mutant that reads the base's tip is red |
| The method says how a work item merged in parts keeps its earlier rounds' closes | `skills/implement/merged-in-parts.md` items 2 and 3, reached from `skills/implement/orchestration.md` | holds: the closes stand by the record the base holds, and the records are left as they merged |

`changelog.md` was read against HEAD and the issue: no sentence of it is contradicted, and its process rows stand as `docs/layout/the-record-layout.md` asks.

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `gaps.md` rows 1 to 4, each closed as run at `12f9d9f42` | GitHub gives the head of run 51783472265 as `e75245e23`, so the suite ran there; `12f9d9f42` is where the watch command was typed. Only the work item's records differ between the two |

```aicd
target: f3364c93789697b369a2c0a6d7c9deb7c9f386a0 against 7d05d32adadfd18e4e5141c55e60ec5544fa40b1
confirms: round-1#1
Verdict: cleared
```
