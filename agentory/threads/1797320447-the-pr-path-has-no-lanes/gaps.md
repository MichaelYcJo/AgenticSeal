# Closing memo: the pull request's path drawn in lanes, and the flow its work gives a user (#1872)

## Not verified

| Item | Who must answer |
|---|---|
| How GitHub's Mermaid renderer lays out the three lanes of the path's drawing, which no command here shows: the frame's Q1 | the owner, at this work item's pull request, as `frame/questions.md` Q1 asks |
| Whether GitHub draws a `subgraph` that holds no node, which H1's three lanes make of a drawing of a work item with no `routing.md`; no run drew one | the owner, with Q1's look, where a body holds such a lane |
| closed Phase 3 of `frame/plan.md` *Phases*: the texts of the framer, the crafter, the inspector and the orchestrator, and the two runs of phase 3 | the texts and the two operations of `## Rule changes` left to phase 3 were built in commit `9a23f6ca`, which `git log` reads on this branch, and `trail/phases/phase-3.md` records them; the two runs stay open in the two rows below |
| closed Phase 3's run (a), for S8 and the issue's third *Done when* item | a crafter spawned with `claude -p --agent agentic:crafter` and `--plugin-dir` a clone of the branch at `64809421`, the installed plugin turned off, wrote and committed `user-flow.md` alone in `37d4dff8`; `bin/agentic pr-body` of the branch, run on a scratch clone at the commit after the base merge with a probe `pr.md`, wrote the body with a section `## User flow` after `## Path of the work item` holding the drawing's lines, and `--check` of that body exited 0 |
| Phase 3's run (b), for S9: in a scratch clone of the branch at the phase's commit, the orchestrator writes a `user-flow.md` for this work item that draws a step the tree does not give, and an inspector spawned from that clone as its plugin directory returns `withheld` with a reason naming `user-flow.md` | the orchestrator, which takes the run and closes this row as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |

## Not done

Nothing of the rows of phases 1, 2 and 3 was left but the two runs above, which the phase's *Verified by* cell gives to the orchestrator.
