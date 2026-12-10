# Routing: 1796827005-agents-inherit-no-mcp-tools

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1918-agents-inherit-no-mcp-tools |

Answered 2026-12-09 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-09, for every issue of the milestone titled `release: 0.55.0`. The owner approved that number on 2026-12-09, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1918 leaves design choices open: each agent's tool list, whether what the harness hands an agent survives the list, and the way a repository opens one MCP server to one agent, which the owner's remark of 2026-12-09 on the issue weighs. The change reaches every agent definition and the documents that describe the agent set.
- **Implementation `crafter`**: the change spans the agent definitions, their cases and the texts that describe them, more than the orchestrator should build while it holds the run of three work items.
- **Review `through the review chain`**: the change alters what every agent may call, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Merge order**: this item and #1917 both may change `agents/crafter.md`; the milestone's description puts this item first, and the plans' *Overlap with the release* state the order.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
