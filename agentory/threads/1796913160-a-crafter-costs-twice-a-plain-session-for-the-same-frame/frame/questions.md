# Questions for the planner: a crafter given a frame costs 2.3 times a vanilla session given the same frame (#1926)

Judgments the issue left open that the tree and the transcripts answered:

- Which rules produce the crafter's extra calls: `frame/design.md` *The reading of Asked 1*.
- Whether a command that shows a case red already exists: `frame/design.md` G5.
- Whether the closing read goes for a fix pass too: `frame/plan.md` *Alternatives considered*, the row on removing it for a fix pass.
- Whether mutation stays: `frame/plan.md` *Alternatives considered*, the row on keeping it.
- Which directory holds A1 and which V1: `frame/design.md` G1.
- Whether a crafter's records are committed with the work they record: `frame/design.md` G10.
- Whether the crafter reads only the sections of the frame it acts on: `frame/design.md` G11.
- Whether the crafter reads a *Judgments of the run* row as a correction: `frame/plan.md` *Alternatives considered*, the row that leaves it on #1939.
- What the wide set of a phase boundary caught: `frame/design.md` G12.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Which run takes the re-measurement, and which vanilla result it reads | #1926's *Done when* gives the re-measurement to #1940, by the owner's decision of 2026-12-11, so this work item's run takes none of it. V1's transcript, its clone and the prompt it was given are on no issue and not on the machine that framed this work (`frame/design.md` G1), so no search and no probe there reaches them. Which run measures the changed crafter, and which vanilla result does it stand beside? | a person | **the recorded V1**: the owner brings V1's run directory and transcript from the machine that ran it, and the measure and both blind reviews read V1 itself. **a new vanilla run**: the orchestrator runs one plain session on this machine, in a second clone at `2ad9bcba`, with the installed plugin disabled and this prompt, which the framer wrote because V1's is not recorded: "Build phase 1 of work item `1796730553-the-daemons-decisions-are-tested-through-a-running-daemon` in this repository, as its `frame/design.md` and `frame/plan.md` under `agentory/threads/` state it. Write or change the tests the plan names, run the tests that read the changed files until they pass, run the typecheck, and commit. Do it yourself: do not spawn any agent. Report what you changed and whether the tests and the typecheck passed." Its result is reported as V2. The changed crafter's calls, weight and USD are read against V1's recorded figures and against V2's, its minutes and its diff against V2's alone, and the post on #1926 says that V1's own diff was not reviewed. **#1940's run**: this work item's run measures nothing and opens its pull request without the re-measurement. #1940 measures the changed crafter, and its item 2 reads it against V1's recorded figures and a new vanilla run, V2; `frame/design.md` H6 holds what that run takes from this frame, V2's prompt among it | #1940's run | answered 2026-12-11 by the owner: **#1940's run** |
