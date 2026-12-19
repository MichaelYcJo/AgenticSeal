# Routing: 1797678600-suite-long-cases-split

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/2034-suite-long-cases-split |

Answered 2026-12-19 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-19 for the milestone titled `release: 0.63.3`, which holds this issue, #2034, with #2033 and #2032. In the same batch the owner approved 0.63.3 as the release's number, read from the three issues' `perf:` prefixes. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **No `Planning` row**: the work is a performance pass that changes no verdict, output or instruction, the second rung of *Orchestrator: when a work item is required*, and the issue fixes the change once its body was rewritten in place on 2026-12-19 from the measurement of where the slow cases spend their time: the census sweep split so xdist spreads it, and `lib/record_history.py` answering each pair of commits from one reading of their ancestry. The session builds it, so no frame is drawn and `frame/plan.md` holds its title and *Judgments of the run* alone.
- **Implementation `the session`**: one change to a test file and one to a module of `lib/` with its cases, which the orchestrator holds beside the run.
- **Review `through the review chain`**, with the default of three rounds: the census sweep's one case is split into a case per tracked file, which moves an existing test, as the **Review** bullet names.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release's other items are #2032, framed in its own worktree, and #2033, a measurement routed `direct`; this item merges first, because every later pull request's broad gate runs the suite it shortens.
