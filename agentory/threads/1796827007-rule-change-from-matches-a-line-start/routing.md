# Routing: 1796827007-rule-change-from-matches-a-line-start

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1916-rule-change-from-matches-a-line-start |

Answered 2026-12-09 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-09, for every issue of the milestone titled `release: 0.55.0`. The owner approved that number on 2026-12-09, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1916's *Done when* leaves open where the refusal stands, `lib/rule_changes.py#apply_op` or the check that applies a release's designs in merge order, and how the settle keeps text an earlier operation added.
- **Implementation `crafter`**: the change spans `lib/rule_changes.py`, its cases and the settle's text, more than the orchestrator should build while it holds the run of three work items.
- **Review `through the review chain`**: the change alters what a check refuses and what the settle writes, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
