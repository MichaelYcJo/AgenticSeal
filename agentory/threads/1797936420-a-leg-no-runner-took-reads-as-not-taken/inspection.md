# Inspection: 1797936420-a-leg-no-runner-took-reads-as-not-taken

## Claims re-run

Every run of a case below ran in a clone at 52d687e8c, and `git status --porcelain` printed nothing there before and after. `<scratch>` is the inspector's scratch directory.

| Claim | Source | Command | Result |
|---|---|---|---|
| The new cases are red against the four changed files as the base holds them | `trail/phases/phase-1.md` *Seen red* | `bin/agentic red --from ea3793464 --tests "bin/test tests/github/test_broad_gate_job.py tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_a_declaring_repository_takes_no_broad_run.py -q" .github/scripts/broad_gate_job.py skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md docs/releasing/branch-and-release.md` | holds: 11 failed and 33 passed with the base's files, each failure on the text or the line its case names, and exit 0 at HEAD |
| Each of the three mutants of the bracket on an `abandoned` result is red | `trail/phases/phase-1.md` *Mutation claim* | `bin/agentic mutate .github/scripts/broad_gate_job.py --replace 'if result == NOT_TAKEN:' 'if False:' --replace 'if result == NOT_TAKEN:' 'if True:' --replace 'NOT_TAKEN = "abandoned"' 'NOT_TAKEN = "abandon"' --tests "bin/test tests/github/test_broad_gate_job.py -x -q -p no:xdist" --out "<scratch>/mut"` | holds: 3 mutants, 3 red, 0 survived |
| The job list names the leg no runner took on run 51026759541, attempt 1 | `trail/phases/phase-1.md` *Runs of the plan's Verified by cell* | the job list command of `skills/code-review/orchestration.md`, with `/attempts/1` after the run's id | holds: `pytest (macos-latest, 3.12, 10)` with `cancelled`, 0 and 0, beside `broad gate` with `failure` |
| The layout and rules checks of `Fast checks` pass | `trail/phases/phase-1.md` *Runs of the plan's Verified by cell* | `bin/agentic layout --check tests` and `bin/agentic rules --check` | holds: exit 0 from each. The two `ruff` commands are the broad gate's and were not re-run |
| Round 1's finding 1 is closed: its case is red against the exit 1 row before the fix | `trail/rounds/round-1.md` finding 1, `answer:` | `bin/agentic red --from 8f29a4d2a --tests "bin/test tests/text/test_ci_is_dispatched_before_the_inspector.py -q" skills/code-review/gate-to-pull-request.md` | holds: 1 failed and 15 passed with the row before the fix, on the sentence that takes the failed check as part of the same state, and exit 0 at HEAD |
| The replaced sentence stands nowhere else | `trail/rounds/round-1.md` finding 1, `answer:` | `git grep -n -F 'otherwise reads the named checks' -- skills docs templates tests agents` | holds: no line. The row agrees with `skills/code-review/orchestration.md` on the log, the one rerun and the return, and `frame/design.md` *Scope* item 3, S8 and `changelog.md` state the same |
| A small change, first judged clause: a test holds the changed behaviour | `git diff 8f29a4d2a..HEAD` | the `red` run of finding 1's row above | holds: the case fails with the fix taken out |
| A small change, second judged clause: no format another program reads changes | `git diff 8f29a4d2a..HEAD` | read of the diff | holds: outside the records it changes one table cell of guidance and one case |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Asked 1: the broad gate job reports a leg no runner took in a line of its own, and stays red on it | `.github/scripts/broad_gate_job.py#_line` and `#failing`; the log of `broad gate` in run 51041596391, attempt 2, at 52d687e8c | holds: the job printed `pytest-wide: abandoned (not taken: no runner took at least one of its jobs)` and exited 1 |
| Asked 1: no workflow retries the leg | `.github/workflows/test.yml` | holds: the diff changes a comment alone, and no permission or job is added |
| Asked 2: the orchestrator's dispatch step tells the state from the run's list of jobs before it opens a log, by `cancelled`, a runner id of 0 and no steps | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* | holds: the command and the three values stand before any log. On run 51041596391 the command listed the macOS leg with `cancelled`, 0 and 0, and `broad gate` with `failure` |
| Asked 2: it reruns the failed jobs once | the same section | holds: one `gh run rerun <run> --failed`, and at a second time the job is named in the report and the inspector is not held |
| Asked 2: the step reads the list and not this repository's line | the same section | holds: it names no job, line or workflow of this repository |
| Done when: a run whose macOS leg no runner takes is reported by the broad gate job as not taken | run 51041596391, attempt 2 | holds: the run is that state, and the job reported it |
| Done when: the orchestrator's CI step names the reading of the job list and the one rerun that answers it | `skills/code-review/orchestration.md`, the same section | holds |

## Notes

No note.

```aicd
target: 52d687e8c923f46e0a8b27d8c0e0f2411d844a0f against ea3793464624d0de54578a91711a588fdf821333
confirms: round-1#1
Verdict: cleared
```
