### Changed

- **A mutation run now stops each mutant at its first failing case (#2157).** The example of `agentic mutate` that an agent copies ran every selected case against each mutant, although the first failing case already decides `red`. The example now holds pytest's `-x` and takes the mutants of one file in one call, and the command's file says what another test runner takes instead. The builder, the proofer and the inspector are each told to use this form. `skills/verify/agentic-mutate.md` now holds what a party needs to run the command and read its verdict, and the mechanics stay in the scripts' docstrings. The command and its verdicts are unchanged.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | A round breaks the seams of one file whose cases one command runs in one `agentic mutate` call, and the inspector re-runs in one call the claims on one file that name the same cases, each run stopping at the first failing case | a run of every case after the first failing one costs time and changes no verdict | #2157 |
