# Closing memo: 1797694830-preflight-refuses-record-faults

## Not verified

| Item | Who must answer |
|---|---|
| The suite over the whole tree, and the repository-wide lint and typecheck | the orchestrator's broad run (`skills/verify/orchestration.md` *The broad gate*) |
| The cases on Linux and Windows: every run of phase 1 was on one macOS machine | the pull request's checks (`.github/workflows/test.yml`, which runs on `pull_request`) |
| closed The preflight on this branch: the records arm refuses `frame/design.md:241`, the second `add` of `## Rule changes`, because its `to` repeats a sentence of the first `to` that the paste check refuses, and the tree's row links to that sentence's paragraph instead (`trail/phases/phase-1.md`) | `bin/agentic gate --preflight --base origin/release/next` at `3c5831569`, after the correction row of `frame/plan.md` *Judgments of the run* that rewrites the operation's `to` in place, printed no refusal of the records arm, and `python3 skills/verify/scripts/gate_records.py --base origin/release/next` exited 0 there |
| closed S6 on a record of the reading: the Status cell of `402765c4`, which G6 names, reads `` built `fd8fc6af8`, fixed `de4760825` ``, which is no commit as `agentic path` reads one, so the preflight there passed; S6 is shown on a built record alone | the correction row of `frame/plan.md` *Judgments of the run* committed in `3c5831569` rewrites G6 and *Scope* item 5 to S6's cases on records the build wrote, as the crafter's run at `5eb0d3d29b` printed `PREFLIGHT PASSED` |

## Not done

nothing
