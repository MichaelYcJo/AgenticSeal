# Closing memo: the inspector withholds before the gate ends (#1983)

## Not verified

| Item | Who must answer |
|---|---|
| closed The promise of phase 1 on the real path: the inspector waits on the gate's process before its one read of `trail/gate.md` | the orchestrator's run of 2026-12-15 at `737379ec`, session `666c0cb7`: a `claude -p` session with the plugin directory a clone of the branch, in a clone of the repository whose base was `c736c63e`, started the gate with `sleep 480` before it as H1 states and spawned the inspector as H2 states. The inspector's transcript shows its `kill -0 32891` wait called at 04:32:22Z, the gate ending at 04:38:49Z with exit 0 (8002 passed), and its one `cat -n` of `trail/gate.md` at 04:38:55Z. The record's run block reads `run: 737379ec against c736c63e`, the audited commit, and the verdict does not read `no broad run at HEAD`: it withheld only on this row, which this run closes. The two runs before it, at `45644c51` and `a92171a2`, waited too, and their gates failed on this branch's own defects, which `6597a577` and round 3 answered |
| closed The whole suite, the repository-wide lint and the typecheck: this build ran the narrow files named in the phase record | answered: the broad run of `agentic gate --record` at `b4041944` against `a77887e2`, the run block of this work item's `trail/gate.md` with no `on-base:` and no `on-base-by-hand:` line, which the gate appends only on a run that passed; this work item's `inspection.md` reads `cleared`, and #1995's checks passed before its merge `ecdc82ad` (settle of 0.60.1 to 0.61.0) |
| closed The wait on a shell that is not POSIX: `kill -0` was not run in a session whose shell is PowerShell on Windows | a measurement no record asks for: no open issue, failed run or rule of another work item rests on whether `kill -0` runs in a session whose shell is PowerShell on Windows; its answer would have decided whether the inspector's wait at step 5 of `agents/inspector.md` needs a second form for that shell, and nothing is opened (settle of 0.60.1 to 0.61.0) |

## Not done

Nothing within reach was left. The merge of this branch with #1985's, which changes the same step 5 and the same tail, is the later merge's, as `frame/plan.md` *Overlap with the release* states.
