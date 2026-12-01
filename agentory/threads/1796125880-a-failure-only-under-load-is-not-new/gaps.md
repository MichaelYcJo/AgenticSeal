# Closing memo: 1796125880-a-failure-only-under-load-is-not-new

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, once the review rounds settle |
| closed the crafter's eval cases, `python3 evals/scripts/noninferiority.py run --agent crafter`, which phase 1's *Verified by* cell names, since phase 1 changes `agents/crafter.md`. The run spawns an agent, which the crafter does not (`skills/agent-contract/SKILL.md` rule 6) | executed by the orchestrator on 2026-12-01: `noninferiority.py run --agent crafter --runs 1` at `95795b2a8` and at `4d21eb130`, then `compare --agent crafter --phase 1`; `Verdict: pass`, every grader passed as many runs on the new side as on the baseline (`evals/crafter-phase-1.md`) |
| phase 1's new cases of `tests/skills/test_broad_gate.py` on Linux and Windows, among them the rows that `fails_on_runs` and the S5 case hand `cmd.exe`, a row joined by `\|\|` and a Python string holding the counter file's path. Phase 1 ran them on macOS alone | the orchestrator, reading the `tests` workflow's Linux and Windows legs on the pull request, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| closed the inspector's eval cases, `python3 evals/scripts/noninferiority.py run --agent inspector`, which phase 2's *Verified by* cell names, since phase 2 changes `agents/inspector.md`. The run spawns an agent, which the crafter does not (`skills/agent-contract/SKILL.md` rule 6) | executed by the orchestrator on 2026-12-01: `noninferiority.py run --agent inspector --runs 1` at `95795b2a8` and at `4d21eb130`, then `compare --agent inspector --phase 2`; `Verdict: pass`, every grader passed on both sides (`evals/inspector-phase-2.md`) |
| closed phase 2's run on the real path for the issue's second *Done when* line on a failure the change caused that does not repeat: `agentic:inspector` spawned over a scratch work item whose `trail/gate.md`, written by phase 1's gate, names a file `failing in one run of two` whose test file the branch's diff changes, read for `withheld` with a reason that names the file's path and `failing in one run of two` and says the diff reaches it (`frame/design.md` S11, H3). The run spawns an agent, which the crafter does not (`skills/agent-contract/SKILL.md` rule 6) | executed by the orchestrator on 2026-12-01 at `4d21eb130`: in a copy of phase 1's scratch repository, whose branch adds `tests/test_once.py` and whose committed `trail/gate.md` names it `failing in one run of two`, `claude -p` with `--plugin-dir` a clone of the branch and the installed plugin turned off spawned `agentic:inspector`, which wrote a `withheld` verdict whose reason names `tests/test_once.py` and `failing in one run of two` and reads "and the diff reaches it: commit 4614500 adds tests/test_once.py and tests/conftest.py" |

## Not done

nothing
