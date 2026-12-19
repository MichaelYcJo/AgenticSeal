# Plan: the suite's long cases split, and the history of a work item read once

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-19 | Which prefix the pull request's title takes: `perf:`. | The work changes no verdict, output or instruction: `agentic path` and `agentic pr-body` draw what they drew before, in fewer git commands, and the suite judges what it judged before, across more workers. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-19 | Which cause the issue's second item names: the module the cases run, not their fixture. | Measured before the first edit with a counter of git commands around the slowest case, `test_accepts_the_steps_in_the_order_of_the_commits_they_name`: 654 `merge-base --is-ancestor` calls over 72 distinct pairs, made by `lib/record_history.py`, and 0.23 s of fixture setup in a 19.7 s call. The issue's body was rewritten in place before the first edit, and its comment of 2026-12-19 records why. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| 2026-12-19 | Whether the rounds go on past round 2: they end at round 2, one round short of the default of three. | Round 1 read the whole diff against `111cd3fa6` and found 2 findings, a `must` and a `should`, both fixed; round 2, the verifying round over `94b778b6e..79935227a`, confirmed both and found no defect, with probes comparing `_ancestry` with `_holds` over every kind of name it built. A third round would read the same diff again with no signal left open, and the inspector reads the whole change at its step. | `docs/running/the-run.md` *The run* |
