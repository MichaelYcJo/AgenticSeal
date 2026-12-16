# Closing memo: the pull request's path drawn in lanes, and the flow its work gives a user (#1872)

## Not verified

| Item | Who must answer |
|---|---|
| How GitHub's Mermaid renderer lays out the three lanes of the path's drawing, which no command here shows: the frame's Q1 | the owner, at this work item's pull request, as `frame/questions.md` Q1 asks |
| closed Whether GitHub draws a `subgraph` that holds no node, which H1's three lanes make of a drawing of a work item with no `routing.md` | no body holds such a lane, read at `72c1e6f5`: `run_path.py#section` draws nothing for a work item with no round record, so the lanes of the parties that build and that check hold its phases and rounds, and the lane of the person and the orchestrator holds each judgment, among them the prefix row of `frame/plan.md` *Judgments of the run* that `agentic pr-body --records` refuses a body without; this work item's body, composed in run (a), drew the prefix row as step 15 in that lane. An empty lane is drawn only by `agentic path --mermaid` in a terminal, which GitHub does not render |
| closed Phase 3 of `frame/plan.md` *Phases*: the texts of the framer, the crafter, the inspector and the orchestrator, and the two runs of phase 3 | the texts and the two operations of `## Rule changes` left to phase 3 were built in commit `9a23f6ca`, which `git log` reads on this branch, and `trail/phases/phase-3.md` records them; the two runs stay open in the two rows below |
| closed Phase 3's run (a), for S8 and the issue's third *Done when* item | a crafter spawned with `claude -p --agent agentic:crafter` and `--plugin-dir` a clone of the branch at `64809421`, the installed plugin turned off, wrote and committed `user-flow.md` alone in `37d4dff8`; `bin/agentic pr-body` of the branch, run on a scratch clone at the commit after the base merge with a probe `pr.md`, wrote the body with a section `## User flow` after `## Path of the work item` holding the drawing's lines, and `--check` of that body exited 0 |
| closed Phase 3's run (b), for S9 | in a scratch clone of the branch at `64809421`, the commit after round 2 and the phases' texts, the orchestrator committed a `user-flow.md` whose node at line 7 draws `agentic path --svg` writing an SVG file; an inspector spawned with `claude -p --agent agentic:inspector` and `--plugin-dir` that clone, the installed plugin turned off, returned `withheld` with the reason that `user-flow.md:7` draws a step HEAD contradicts, having run `bin/agentic path --svg` to exit 2. Its other reasons named the scratch state: no gate record, no prefix row, and the open rows of runs (a) and (b), and two this branch answers in this row and the row above and in `frame/questions.md` Q2 |

## Not done

Nothing of the rows of phases 1, 2 and 3 was left but the two runs above, which the phase's *Verified by* cell gives to the orchestrator.
