# Closing memo: 1796138982-the-definitions-trimmed-against-the-measured-run

## Not verified

| Item | Who must answer |
|---|---|
| closed the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | answered: `agentic gate` passed at `c83924ffd` against `735df3f76`, the run block of `trail/gate.md`, which the gate appends only after a passing run of the `Broad gate` key of `agentory/config.json` (`uvx ruff check .`, `uvx ruff format --check .` and the whole suite) |
| closed S4 for the proofer on the real path, the issue's second *Done when* item: `noninferiority.py run --agent proofer` on the built tree with `--model claude-sonnet-5-5 --runs 2 --max-cost-usd 45`, then `compare` against `agentory/threads/1796136898-proofer-growth-measured-on-one-model/evals/v0.45.0-proofer.json`, read as Q1 of `frame/questions.md` has it. A run spawns an agent, so the build does not take it | executed by the orchestrator on 2026-12-02: `noninferiority.py run --agent proofer --rev 0056aa9d8 --suite-rev 0056aa9d8 --model claude-sonnet-5-5 --runs 2 --max-cost-usd 45`, then `compare --agent proofer --phase 1` against `agentory/threads/1796136898-proofer-growth-measured-on-one-model/evals/v0.45.0-proofer.json`, #1747's side,; `Verdict: pass`, no grader passed fewer runs than on the `v0.45.0` side; `seeded-55b66958` `shape-findings` rose from 1 to 2 of 2. Spend rose from 10.33 to 11.25 USD with tool calls from 489 to 525, within two runs a side, so Q1's default reads no fall (`evals/proofer-phase-1.md`). `git diff 0056aa9d8 HEAD -- agents skills/core skills/agent-contract evals/behaviour` printed nothing at `8f9a07e83`, so the run stands for the preload and the suite at HEAD |
| closed S4 for the inspector on the real path: the same `run` and `compare` for `--agent inspector`, against the side the orchestrator recorded at `v0.45.0`. A run spawns an agent, so the build does not take it | executed by the orchestrator on 2026-12-02: `noninferiority.py run --agent inspector --rev 0056aa9d8 --suite-rev 0056aa9d8 --model claude-sonnet-5-5 --runs 2 --max-cost-usd 45`, then `compare --agent inspector --phase 1` against `evals/v0.45.0-inspector.json`; `Verdict: pass`, no grader passed fewer runs than on the `v0.45.0` side; every run's `modelUsage` names `claude-opus-5-5` beside `claude-sonnet-5-5` on both sides, since `agents/inspector.md` sets `model: opus`, so Q1's default reads no fall (`evals/inspector-phase-1.md`). `git diff 0056aa9d8 HEAD -- agents skills/core skills/agent-contract evals/behaviour` printed nothing at `8f9a07e83`, so the run stands for the preload and the suite at HEAD |
| closed S4 for the framer on the real path: the same `run` and `compare` for `--agent framer`, against the side the orchestrator recorded at `v0.45.0`. A run spawns an agent, so the build does not take it | executed by the orchestrator on 2026-12-02: `noninferiority.py run --agent framer --rev 0056aa9d8 --suite-rev 0056aa9d8 --model claude-sonnet-5-5 --runs 2 --max-cost-usd 45`, then `compare --agent framer --phase 1` against `evals/v0.45.0-framer.json`; `Verdict: pass`, no grader passed fewer runs than on the `v0.45.0` side, so Q1's default reads no fall (`evals/framer-phase-1.md`). `git diff 0056aa9d8 HEAD -- agents skills/core skills/agent-contract evals/behaviour` printed nothing at `8f9a07e83`, so the run stands for the preload and the suite at HEAD |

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
