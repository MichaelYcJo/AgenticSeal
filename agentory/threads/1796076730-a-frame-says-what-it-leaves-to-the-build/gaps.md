# Closing memo: 1796076730-a-frame-says-what-it-leaves-to-the-build

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator |
| The issue's second and fourth *Done when* items, on what a framer does under the built definition: a framer spawned from `agents/framer.md` and the templates at the branch's head frames #1705 in a scratch clone, nothing leaves the clone, and the frame is read against design S1 to S5. The run spawns an agent, which no agent of the build can do (contract rule 6), as the *Verified by* cell of `frame/plan.md` *Phases* row 1 states. Where #1705 is no longer open, the orchestrator takes another open issue whose change is to a script and names it here (`frame/plan.md` *Alternatives considered*, the row on that run) | the orchestrator, where `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places the run |
| The framer cases under `evals/behaviour/framer/` as *Scope* item 9 leaves them, design S12: `python3 evals/scripts/noninferiority.py run --agent framer --rev <the merge base with the release branch> --out agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/evals/baseline-framer.json`, the same command with `--rev HEAD` and `--out` naming `framer-new.json` beside it, then `python3 evals/scripts/noninferiority.py compare --agent framer --phase 1 --old <the first file> --new <the second> --out` naming `framer-phase-1.md` beside them. The baseline fails the header grader, which reads a header the merge base's definition does not write. The harness spawns agents, which no agent of the build can do (contract rule 6) | the orchestrator, where `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places the run |

## Not done

nothing
