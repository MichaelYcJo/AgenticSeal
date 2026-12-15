# Questions for the planner: a broad run that fails only in cases the base also fails (#1985)

The issue asked three questions, and the tree answered each. Each line points at the place that holds its grounds:

- What the record states for a case that fails at the base, and how the gate shows the base's failure: `frame/design.md` G1 and G3, and `frame/plan.md` *Alternatives considered*, the rows on the gate's run at the base, on an earlier record and on the two lines.
- Whether the inspector reads that record as a run it can clear over, and which row of the core the reading meets: `frame/design.md` G9, and `frame/plan.md` *Alternatives considered*, the rows on what else the command failed in and on the row's second cell.
- Whether such a case fails the pull request's CI, and whether the person is asked before the merge: `frame/design.md` G12, and `frame/plan.md` *Alternatives considered*, the row on the pull request's CI.
- Who wrote the prose lines of `trail/gate.md` in the two runs the issue cites: `frame/design.md` G5.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether a command the gate cannot measure may be cleared on runs an agent took by hand | For a `Broad gate` command that starts no pytest, the gate reads no file's result, so the frame has the orchestrator run each failing file at the base itself and name it to the gate, and has the inspector run it again and read the command's output (`frame/design.md` S6, S13 and S16). A row of the core that is not open to judgment is then met, for such a command, on two agents' runs and one agent's reading, with no script's record behind them. The tree cannot answer whether that is acceptable, and no probe can: it is a value somebody answers for, what may reach the base on an agent's reading. | a person | **By hand**: the frame as written. The two runs of #1968's re-run would clear, and a failure of the branch that both agents take for the base's reaches the pull request, where the body names the file. **Measured only**: the gate records such a run for a pytest command alone, `--on-base-by-hand` and the `on-base-by-hand:` line are not built, and a command that starts no pytest stays the person's to repair or to move the failing case out of, so those two runs withhold again. | By hand | open |
