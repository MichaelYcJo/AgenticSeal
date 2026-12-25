### Fixed

- **The builder is told of a test case that acts before its state before it writes one (#2147).** The crafter or the session that builds now opens the description of the class, `skills/code-review/when-a-case-acts.md`, before it writes or changes a case that drives a window or a process that is not the case's own. It makes each act and each read wait for the state it stands on. Before, the inspector was the first party to see such a case, and each cost a repair and a second inspection.
- **A repair of test files alone after a withheld verdict goes to the inspector, with no verifying round.** A test file here is a path the `tests` globs of the `Small change` key match. Where the first judged clause of a small change fails and the second holds, a case that acts before its state included, the verdict's reason names no reader of the repair. Where the reason says that a verifying round reads the pass, a round still reads the repair.
- **A later inspection re-runs, of the earlier claims, those that the commits since its last verdict touched and those its reasons name.** This holds also where a review round wrote a record in between, and where the records sit under the git directory. Before, such a run took the whole sample again. A verdict that stands on no audit, or a listing of the commits that fails, still gives a whole audit. A run after a withheld verdict now also reads the closes that verdict left unconfirmed.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | The builder opens the description of a racing case before it writes or changes a case that drives a window or a process that is not the case's own | the inspector was the first party to see such a case in two runs of #1922 | https://github.com/MichaelYcJo/AgenticSeal/issues/2147 |
| 2026-12-25 | A withheld reason over a failed first judged clause alone names no reader of the repair, so a repair of tests alone is read by the inspector's next run | a reason's words sent a one-file test repair to a verifying round | https://github.com/MichaelYcJo/AgenticSeal/issues/2147 |
| 2026-12-25 | A later inspection re-runs the touched claims alone, also after a round record and in local mode | a run after a round record took the whole sample again for a change to one test file | https://github.com/MichaelYcJo/AgenticSeal/issues/2147 |
