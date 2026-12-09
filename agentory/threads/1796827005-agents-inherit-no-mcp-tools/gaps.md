# Closing memo: 1796827005-agents-inherit-no-mcp-tools

## Not verified

| Item | Who must answer |
|---|---|
| `frame/design.md` A1, A2 and A5 on the real path: that each of the five agents, spawned from the branch's definitions with MCP servers connected and no server named `agentic-<name>`, holds no `mcp__` tool and hands back through `SubagentHandback`, in the foreground and the crafter also in the background, and the per-call difference in context at its first call and at its second against the crafter's definition at the release branch, as `frame/plan.md` phase 1 *Verified by* gives the G2 probe rerun. The shape case holds the lists in the tree, and no run in this phase spawned an agent | the orchestrator, which takes the run and closes this row with the per-call differences, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| `frame/design.md` A3: that a crafter under its list still builds a phase and runs a fix pass with no call failing for want of a tool, by `python3 evals/scripts/noninferiority.py run --agent crafter` with `--tree` at the phase's commit and a baseline side at the merge base, then `compare`, and one fix pass by the branch's crafter loaded as G2 loads it | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| `frame/design.md` A4 and the trial of A7: that a server registered as `agentic-framer` through `--mcp-config` reaches the framer, which loads and calls its tool, and that the crafter of the same session holds none of its tools | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| `frame/design.md` G7 on Linux and Windows: whether `Grep`, `Glob` and `PowerShell` resolve there and whether an agent under the list launches and works there. Every run of the frame and of this phase was on one macOS machine | the repository owner, on a Linux or Windows machine running the release that carries this work |
| `frame/design.md` A8: that under a Claude Code that hands an agent no `SubagentHandback`, the agent's final message is its report as before the list. No older build runs on this machine | the inspector, which reads it as a claim of the design |
| The Linux and Windows legs of `.github/workflows/test.yml` for `tests/text/test_every_agent_reads_the_contract.py`: the cases ran on one macOS machine | the pull request's CI |
| The suite over the whole tree, the repository-wide lint and the typecheck | the orchestrator, in the broad gate |

## Not done

- The search for other places that state what an agent's definition holds was a sample: `git grep -n -i -E "inherit|mcp__|mcp server|tools of the session|SendMessage|subagent_type" -- ':!agentory/threads' ':!tests' ':!*.py'` and `git grep -n -I -i -e "frontmatter" -e "tools:" -e "every tool" -- docs skills agents templates CONTRIBUTING.md README.md README.ko.md ':!agentory/threads'`. It found no sentence that states an agent inherits the session's tools, and the dated experiments under `docs/experiments/` that name a `tools:` line stand as records of their runs. A sentence that states the inheritance in other words is not found by it. The rule's sentence for the policy root is the settle's, through `frame/design.md` `## Rule changes`.
