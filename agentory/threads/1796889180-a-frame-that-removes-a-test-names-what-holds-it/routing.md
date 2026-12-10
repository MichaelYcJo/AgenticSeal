# Routing: 1796889180-a-frame-that-removes-a-test-names-what-holds-it

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1923-a-frame-that-removes-a-test-names-what-holds-it |

Answered 2026-12-10 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-10, for every issue of the milestone titled `release: 0.56.0`. In the same batch the owner set the framer's model to Opus, the order (#1927 first, then #1924, #1923 and #1929 side by side), asked that each issue take the lightest route it allows with the reason written here, and asked to be asked before the re-measurement of #1922's benchmark runs, because it is costly. #1927 merged into the release branch on 2026-12-10 as #1932. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `the session`**: #1923 fixes the change at its coordinate: one sentence for every existing test a frame removes, moves or narrows, standing where the frame names the change of tests and asked for by `skills/implement/framing.md` (Asked 1), with the framer's weighing of alternatives left as it is (Asked 2). No design choice is open, so the orchestrator draws the frame itself.
- **Implementation `the session`**: one rule of the framer's step with its text case, a diff that fits the orchestrator's context.
- **Review `straight to the PR`**: the expected change is small by `skills/implement/orchestration.md` *A small change*: one file outside its tests, under 50 lines, a text case that fails with it taken out, and no format another program reads. Where the build outgrows that, the route is raised to the review chain before the next commit.
- **The benchmark run of *Done when***: #1922's comment *The plan after the benchmark* of 2026-12-10, the owner's plan for this milestone, places the re-measurement as stage 3, the gate of 0.56.0, after the three stage-2 issues, "this issue's benchmark on `release/next` through `--plugin-dir`". So the *Done when* item that runs #1922's benchmark again is taken by that re-measurement and not inside this work item; it stays a row of `gaps.md` `## Not verified` whose answerer is the owner, who is asked before it runs.
- **Merge order**: #1924, #1923 and #1929 run side by side; the order they merge in is the one their plans' *Overlap with the release* state, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
