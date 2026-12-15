# Questions for the planner: two harness runs share a scratch leaf (#1980)

The issue's question and the judgments it left open that the tree answered:

- Where the scripts choose the scratch directory: `frame/design.md` *Grounding* G4, with G3 for what Claude Code does with the choice they leave to it.
- What two runs can share through it: `frame/design.md` *Grounding* G1, G2, G5 and G6.
- How a run's scratch directory is named and made: the `chosen` row of `frame/plan.md` *Alternatives considered*.
- Whether the agents' scratch rule changes: the row on rule 17 of `frame/plan.md` *Alternatives considered*.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether `CLAUDE_CODE_TMPDIR` moves a session's scratchpad | Does a `claude -p` session started with `CLAUDE_CODE_TMPDIR` set to a directory take its scratchpad under that directory, also when its working directory lies inside another session's scratchpad? The tree cannot answer it, since Claude Code makes the choice (`frame/design.md` *Grounding* G3 and G7). No probe could run in the framer's environment: the run starts a `claude -p` session, an agent spawn that contract rule 6 withholds from the framer. | a measurement | **The variable moves it**: the frame stands as written, and the run on the real path of `frame/plan.md` *Phases*, phase 1, holds the issue's *Done when*. **It does not**: the `chosen` row's premise fails, the run on the real path shows the shared scratchpad, and the work returns to the framer, which weighs the rejected row that refuses a run directory inside a scratchpad. | **The variable moves it**. The orchestrator's run on the real path of phase 1 answers the row. | open |
