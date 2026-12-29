# Inspection: 1798511389-two-checks-that-do-not-earn-their-cost-leave

`<head>` and `<at-base>` are the inspector's own clones at `57bbcf033` and at the base, and `<scratch>` is its scratch directory.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| S1: `--check` and `--pairs` give what they gave | `trail/phases/phase-1.md` *Scenarios* | `bin/agentic layout --check tests` and `bin/agentic layout --pairs tests` in `<at-base>` and in `<head>`, then `diff` of each pair of outputs | holds: exit 0 in each run, and both diffs print nothing |
| S2: `--moved` gets the usage and exit 2, and nothing is checked out | `trail/phases/phase-1.md` *Scenarios* | in `<head>`: `bin/agentic layout --moved HEAD --from a --to b`, `git worktree list`, `bin/agentic layout --check --to a` | holds: usage and exit 2 for both calls, and one worktree listed |
| S3 and the seams: each guard of a conversion is seen red without the analyser | `trail/phases/phase-1.md` *Scenarios* and *The seams* | in `<head>`: one `agentic mutate skills/verify/scripts/session_cost.py` call with the record's four `--replace` pairs, `--tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist" --out <scratch>/mut` | holds: 4 mutants, 4 red. The `count` mutant fails `test_a_nan_token_count_does_not_end_the_report`, the other three `test_a_sum_of_entered_values_does_not_end_the_report` |
| The removals of `## Removes` and of `changelog.md` are gone | `frame/design.md` *Removes*, `changelog.md:3` | at `b56f2aa1e`: `git grep` outside `agentory/threads/` for `--moved`, `move check`, `_moved_main`, `Test_moved`, `SITE_KINDS`, `GUARD_SHAPES`, `test_every_int_conversion`, `INT_PROTOCOL`, `undischarged`, `analyser`, and for the words of the rule on conversions; at `57bbcf033`, whose tests are the same: `diff` of the case names of both test files against the base | holds: no unit, case or sentence of either check stands. Only the analyser's cases and the move check's cases left. The search is a sample |
| round-1#1, the close, as `f37014fd1` leaves the text | `trail/rounds/round-1.md:45`, `trail/rounds/round-2.md` *Confirmations* | `git diff c2f6a884f..b56f2aa1e -- CONTRIBUTING.md`, read against the finding and `CONTRIBUTING.md` *The test layout* at the base | holds: a group with a module written anew or with a case added, cut, merged or changed carries the table for each of its modules, as at the base. A group whose cases were only moved carries one count, with an old file that keeps cases counted before and after |
| The reason of the first verdict block: no round read round-1#1's fix, and no case holds it | the first verdict block | `git log --no-merges --name-only 57bbcf033..b56f2aa1e ^8c10d7e6f`; `trail/rounds/round-2.md`; `python3 skills/code-review/scripts/chain_check.py --baseline 8c10d7e6f --root <root> --inspecting` | settled: round 2 read `f37014fd1`, the last commit that touches a path outside the records, confirms round-1#1 and holds no finding. The check names no confirmation owed, so the judged clauses of a small change are not asked of the fix |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Decided: the analyser leaves with its cases, and the cases that run the report on numbers out of range stay | `tests/skills/test_session_cost.py`, `skills/verify/scripts/session_cost.py#token_thirds`, `docs/running/measuring-a-run.md` | holds |
| Decided: `agentic layout --moved` leaves with its tests and its text in `CONTRIBUTING.md`; a move is confirmed by the count of collected items and the review, and a module whose cases are rewritten carries its mutation table | `skills/verify/scripts/test_layout.py`, `tests/skills/test_test_layout.py`, `CONTRIBUTING.md` *The test layout* | holds |
| What each check caught and costs is posted, with the commands | the first comment of #2204 | holds |
| The owner's decision on each is recorded on the issue | the body's *Decided* and the first comment | holds |
| Both checks are removed with their tests, their text and every other statement of them | the diff, and the search above | holds |
| Both rows leave `agentory/follow-up.md` | `agentory/follow-up.md` *Schedulable items with nowhere else to go* | holds |
| The release note | `changelog.md:3`, the sentence `f37014fd1` rewrote among them, against HEAD and the runs above | holds |

## Notes

No note.

```aicd
target: 57bbcf0332a822010b6ebd567aefc173eb5f1784 against 8c10d7e6fa9ae0bd418a592e92a3b147ba5ed9b0
Verdict: withheld reason: ground (b), a fix no round read: round-1#1, closed `fixed 62123abfd` by the orchestrator, fails the first judged clause of `skills/implement/start-of-a-run.md` *A small change*. The changed behaviour that no case holds is what `CONTRIBUTING.md` *The test layout* (`:377-387`) now has a contributor record: the mutation table for a module with a case added, cut or merged, and one item count over a group of modules rebuilt together, with an old file that keeps cases for a later group counted before and after. With `CONTRIBUTING.md` as c2f6a884f holds it, the 19 test files of `tests/behaviour/` and `tests/text/` that name the document pass (441 passed), and no test holds the new words. The text itself answers the finding, and the second judged clause holds
```

```aicd
target: b56f2aa1e9729a3152eda14ebb3aac2b1c3b1aaf against 8c10d7e6fa9ae0bd418a592e92a3b147ba5ed9b0
Verdict: cleared
```
