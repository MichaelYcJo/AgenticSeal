# Inspection: 1798511389-two-checks-that-do-not-earn-their-cost-leave

`<head>` and `<at-base>` are the inspector's own clones at the audited commit and at the base, and `<scratch>` is its scratch directory.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| S1: `--check` and `--pairs` give what they gave | `trail/phases/phase-1.md` *Scenarios* | `bin/agentic layout --check tests` and `bin/agentic layout --pairs tests` in `<at-base>` and in `<head>`, then `diff` of each pair of outputs | holds: exit 0 in each run, and both diffs print nothing |
| S2: `--moved` gets the usage and exit 2, and nothing is checked out | `trail/phases/phase-1.md` *Scenarios* | in `<head>`: `bin/agentic layout --moved HEAD --from a --to b`, `git worktree list`, `bin/agentic layout --check --to a` | holds: usage and exit 2 for both calls, and one worktree listed |
| S3 and the seams: each guard of a conversion is seen red without the analyser | `trail/phases/phase-1.md` *Scenarios* and *The seams* | in `<head>`: one `agentic mutate skills/verify/scripts/session_cost.py` call with the record's four `--replace` pairs, `--tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist" --out <scratch>/mut` | holds: 4 mutants, 4 red. The `count` mutant fails `test_a_nan_token_count_does_not_end_the_report`, the other three `test_a_sum_of_entered_values_does_not_end_the_report` |
| The removals of `## Removes` and of `changelog.md` are gone | `frame/design.md` *Removes*, `changelog.md:3` | `git grep` outside `agentory/threads/` for `--moved`, `move check`, `_moved_main`, `Test_moved`, `SITE_KINDS`, `GUARD_SHAPES`, `test_every_int_conversion`, `INT_PROTOCOL`, `undischarged`, `analyser`, and for the words of the rule on conversions; `diff` of the case names of both test files at the base and at HEAD | holds: no unit, case or sentence of either check stands. Only the analyser's cases and the move check's cases left. The search is a sample |
| round-1#1, the close: the text applies the finding's class | `trail/rounds/round-1.md:45` | `git diff c2f6a884f..62123abfd`, read against the finding and `CONTRIBUTING.md` *The test layout* at the base | holds: one count covers a group, an old file that keeps cases is counted before and after, and a module with a case added, cut or merged carries the table. H1 states the same, and the three nits are corrected |
| round-1#1, the first judged clause: a case fails with the change taken out | `skills/implement/start-of-a-run.md` *A small change* | in `<head>`: `CONTRIBUTING.md` as `c2f6a884f` holds it, then `bin/test -q` over the 19 files that `git grep -l CONTRIBUTING -- 'tests/behaviour/test_*.py' 'tests/text/test_*.py'` lists; `git grep -n -F -e 'only moved' -e 'One count covers' -e 'added, cut' -e 'items pytest' -e 'counted both' -- tests` | does not hold: 441 passed with the change taken out, and the search prints nothing |
| round-1#1, the second judged clause: no format another program reads is altered | `skills/implement/start-of-a-run.md` *A small change* | `git diff --stat c2f6a884f..HEAD` and the diff above | holds: prose of `CONTRIBUTING.md` that a person follows, and records |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Decided: the analyser leaves with its cases, and the cases that run the report on numbers out of range stay | `tests/skills/test_session_cost.py`, `skills/verify/scripts/session_cost.py#token_thirds`, `docs/running/measuring-a-run.md` | holds |
| Decided: `agentic layout --moved` leaves with its tests and its text in `CONTRIBUTING.md`; a move is confirmed by the count of collected items and the review, and a module whose cases are rewritten carries its mutation table | `skills/verify/scripts/test_layout.py`, `tests/skills/test_test_layout.py`, `CONTRIBUTING.md` *The test layout* | holds |
| What each check caught and costs is posted, with the commands | the first comment of #2204 | holds |
| The owner's decision on each is recorded on the issue | the body's *Decided* and the first comment | holds |
| Both checks are removed with their tests, their text and every other statement of them | the diff, and the search above | holds |
| Both rows leave `agentory/follow-up.md` | `agentory/follow-up.md` *Schedulable items with nowhere else to go* | holds |
| The release note | `changelog.md:3`, against HEAD and the runs above | holds |

## Notes

No note.

```aicd
target: 57bbcf0332a822010b6ebd567aefc173eb5f1784 against 8c10d7e6fa9ae0bd418a592e92a3b147ba5ed9b0
Verdict: withheld reason: ground (b), a fix no round read: round-1#1, closed `fixed 62123abfd` by the orchestrator, fails the first judged clause of `skills/implement/start-of-a-run.md` *A small change*. The changed behaviour that no case holds is what `CONTRIBUTING.md` *The test layout* (`:377-387`) now has a contributor record: the mutation table for a module with a case added, cut or merged, and one item count over a group of modules rebuilt together, with an old file that keeps cases for a later group counted before and after. With `CONTRIBUTING.md` as c2f6a884f holds it, the 19 test files of `tests/behaviour/` and `tests/text/` that name the document pass (441 passed), and no test holds the new words. The text itself answers the finding, and the second judged clause holds
```
