# Closing memo: 1796125880-a-failure-only-under-load-is-not-new

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, once the review rounds settle |
| the crafter's eval cases, `python3 evals/scripts/noninferiority.py run --agent crafter`, which phase 1's *Verified by* cell names, since phase 1 changes `agents/crafter.md`. The run spawns an agent, which the crafter does not (`skills/agent-contract/SKILL.md` rule 6) | the orchestrator, which takes the run and closes this row as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| phase 1's new cases of `tests/skills/test_broad_gate.py` on Linux and Windows, among them the rows that `fails_on_runs` and the S5 case hand `cmd.exe`, a row joined by `\|\|` and a Python string holding the counter file's path. Phase 1 ran them on macOS alone | the orchestrator, reading the `tests` workflow's Linux and Windows legs on the pull request, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |

## Not done

nothing
