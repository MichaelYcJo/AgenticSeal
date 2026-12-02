# Closing memo: a frame names what the build fills

## Not verified

| Item | Who must answer |
|---|---|
| Design S13, a framer acting on the checklist: a framer spawned from `agents/framer.md` and the templates at the branch's head frames an open issue whose change is to a script and its tests, in a scratch clone, and its frame is read against design S1 to S4 and H3. The run spawns an agent, so `frame/plan.md` *Phases* row 1 gives it to the orchestrator. Phase 1's cases read the files in the tree and say nothing of what a framer does with them | the orchestrator, who takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places it |
| The framer eval suite's run and its comparison: the two `python3 evals/scripts/noninferiority.py run --agent framer` runs and the `compare --agent framer --phase 1` that `frame/plan.md` *Phases* row 1 names. Each run spawns agents, so it is the orchestrator's | the orchestrator, who takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places it |
| The orchestrator and a builder acting on phase 2's sentences: that a choice taken under a `left to the build` row is sent to no framer, and that a builder writes it in the phase record. Phase 2's cases read the two files in the tree and say nothing of a party acting on them. No run of this work item starts an orchestrator or a builder on a frame that holds such a row | the orchestrator of the next work item whose frame holds a `left to the build` row that names a reader, who reads the phase record of the build against the row |

## Not done

Phase 2 built design *Scope* items 6 to 11, and `changelog.md` carries no version move, as `frame/plan.md` *Operational impact* states. Design S12, a frame committed before this work, is read and not run: the definition of a gap stands as it read in `skills/implement/SKILL.md` and `skills/code-review/SKILL.md`, and no frame already committed was rebuilt to it.
