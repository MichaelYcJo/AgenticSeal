# Questions for the planner: 1796769424-pr-wait-ends-at-a-job-no-runner-took

The issue left these open, and the tree, the issue's own sentences or a probe answered them, so no row asks them again:

- How the wait tells a job no runner took from one a person stopped: `frame/design.md` *Grounding* G4 and G11, and H2.
- Where a repository sets the time, and what an absent setting does: `frame/plan.md` *Alternatives considered*, the row that opens "A key of `agentory/config.json`".
- What the wait answers when no rerun starts: `frame/design.md` *User scenarios & acceptance*, the row *No rerun starts*.
- Whether a started rerun needs a new read to be seen: `frame/design.md` *Grounding* G7.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | The hold has not run against a real job no runner took | The issue's first promise is seen only where a pull request's HEAD holds a job that GitHub cancelled for want of a runner, in a repository that reruns it and declares `Rerun wait`. GitHub decides when that happens, so neither the tree nor a probe of the framer, the build or the orchestrator can make one. Does the work merge on the cases that stand in, or wait for the run on the real path? | a person | **Merge on the stand-in**: the cases run `agentic pr-wait` through a stub `gh` whose job answers what GitHub answered for such a job on 2026-12-09 (`frame/design.md` *Grounding* G4 to G8). After the release, a person writes `Rerun wait` in a repository that reruns, and at the next such job checks that the wait holds and then answers from the rerun. **Hold the merge**: the work waits until a person has run this branch's `bin/agentic pr-wait` on such a pull request, which can take days. | **Merge on the stand-in** | open |
