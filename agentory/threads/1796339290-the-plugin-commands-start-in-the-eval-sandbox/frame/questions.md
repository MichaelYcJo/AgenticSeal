# Questions for the planner: the plugin's commands start in the eval sandbox (#1816)

The ticket left these open, and the tree answered them:

- A shim or a refusal: `frame/plan.md` *Alternatives considered* A1 and A2.
- Whether a paid eval run proves the fix: `frame/design.md` *Scope*, the
  out-of-scope item on a paid eval run.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does a session of `claude plugin eval` on macOS resolve `python3` from the PATH `run` hands it (`frame/design.md` G7), and does the eval's sandbox load an interpreter whose base prefix lies outside the home directory, such as Homebrew's? No probe can answer it without a paid session, which the owner's standing view of 2026-12-02 withholds, and no trace of an earlier run stands on this machine (G1) | a measurement | Yes to both: the refusal of H1 is whole. No to the first: the refusal reads another interpreter than the session runs, and a later run's trace still holds `Library not loaded`. No to the second: Homebrew's interpreter passes the refusal and its runs meet the block, and the refusal widens past the home directory | Yes to both | open |
