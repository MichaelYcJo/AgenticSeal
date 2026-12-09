# Routing: 1796850564-a-crafter-reads-one-short-call-at-a-time

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1917-a-crafter-reads-one-short-call-at-a-time |

Answered 2026-12-10 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-10, for #1917 of the milestone titled `release: 0.55.0`. The same batch approved the A/B run of the issue's *Done when*: four runs of one Owlery work item, two by the crafter of 0.54.0 and two by the changed crafter, on this machine, at about USD 50 in all. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **A new work item from `release/next`**: an earlier work item for #1917, `1796827006-crafter-context-accumulates`, was built on another machine and its branch was never pushed. Its A/B run rejected its one change, a crafter cut at a context budget and continued by a fresh crafter from a handover, and the owner said on 2026-12-10 that nothing of it is to be carried on. Its A/B table and its scripts stand in the comments of #1917, which this item's frame cites as the issue's.
- **Planning `framer`**: the issue asks to compute each candidate's saving from the transcripts before choosing a change, and the earlier item's A/B run showed that a candidate which lowers the context per call can raise the calls and the cache writes by more. The choice of candidates, and where each rule stands, is the frame's.
- **Implementation `crafter`**: the change reaches agent definitions and the texts that send the crafter to them, more than the orchestrator should build while it holds the A/B run.
- **Review `through the review chain`**: the change alters how every crafter works, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Merge order**: #1918 (#1919) and #1916 (#1920) are merged into `release/next`, so this item is the milestone's last and its base already holds them.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
