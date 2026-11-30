# Closing memo: 1796021870-a-frame-states-the-plan

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator |
| Whether a framer spawned from the release that carries this work writes frames that state each fact in one place and hold no code detail. No case can hold it, since it is a reader's judgment (design G2), and this work item's own frame ran under the definition before it (`frame/plan.md` *Operational impact*) | the orchestrator, at its read of the first frame a framer of the next release writes (`skills/implement/orchestration.md` *The frame is read against the issue at the spawn*) |

| Whether the cases under `evals/behaviour/framer/` pass against the refactored `agents/framer.md`. A run of the eval harness spawns agents, which no agent of the build can do (contract rule 6), so `frame/questions.md` row 1 holds it | the orchestrator, by a run of the eval harness, as `frame/questions.md` row 1 states |
| The issue's promises that say what a framer or a crafter then does: that a framer spawned from the built definition names a run on the real path for each promise in each *Verified by* cell, and that a crafter labels such a promise `executed` only from that run. Only an agent spawned from the built definitions runs them, which no agent of the build can spawn (contract rule 6), so `frame/questions.md` row 2 holds them. The suite's cases hold what the files state, and no more | the orchestrator, as `frame/questions.md` row 2 states. Design *Scope* item 14 has the orchestrator take such a run after the build and before it spawns the inspector, and row 2's default has it read the first frame and hand-back of a run under the release that carries this work; the phase record names the two |

## Not done

nothing
