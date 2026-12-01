# Closing memo: 1796138982-the-definitions-trimmed-against-the-measured-run

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, before the inspector |
| S4 for the proofer on the real path, the issue's second *Done when* item: `noninferiority.py run --agent proofer` on the built tree with `--model claude-sonnet-5-5 --runs 2 --max-cost-usd 45`, then `compare` against `agentory/threads/1796136898-proofer-growth-measured-on-one-model/evals/v0.45.0-proofer.json`, read as Q1 of `frame/questions.md` has it. A run spawns an agent, so the build does not take it | the orchestrator, which takes the run and closes this row as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| S4 for the inspector on the real path: the same `run` and `compare` for `--agent inspector`, against the side the orchestrator recorded at `v0.45.0`. A run spawns an agent, so the build does not take it | the orchestrator, which takes the run and closes this row as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| S4 for the framer on the real path: the same `run` and `compare` for `--agent framer`, against the side the orchestrator recorded at `v0.45.0`. A run spawns an agent, so the build does not take it | the orchestrator, which takes the run and closes this row as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |

## Not done

One sentence that *Scope* item 5's read met was left standing. In
`agents/inspector.md` *Job*, the clause "the pull request opens with that
body after your verdict, or is given it where already open" states what the
orchestrator does, and the inspector acts on it nowhere. The first `chosen`
row of `frame/plan.md` *Alternatives considered* lets such a sentence go
where the acting party's text states it. The build's search did not find
that statement in `skills/code-review/orchestration.md` *Orchestrator: the
pull request opens once the work item is cleared*, the section that holds
the orchestrator's opening of the pull request. The clause stays until a
reader names where the orchestrator's text states it.
