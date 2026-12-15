### Fixed

- **An open `gaps.md` row that gives the suite, the lint or the typecheck to the orchestrator's broad run now has one reading at the inspection (#2000).** Two inspectors read such a row two ways: one withheld on it, the other read it as answered by `trail/gate.md`. No party can close the row before the inspector reads it, since the broad run starts after the preflight beside the inspector's spawn, so the first reading withheld nearly every work item. Step 4 of `agents/inspector.md` now names the row as a third kind of open row that gives no `withheld` reason, answered by step 5's reading of the gate record; where step 5 finds no broad run at the audited commit, its `no broad run at HEAD` is the verdict. A platform the broad run's machine lacks, the files of a suite its command does not run, and any other content joined to the row are read as a row of their own. The orchestrator's two texts, `skills/code-review/gate-to-pull-request.md` and `skills/implement/orchestration.md`, no longer have it close that row before the preflight. A case of `tests/behaviour/test_the_inspector_inspects.py` pins the three texts.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-15 | `agents/inspector.md` step 4 names the broad run's row as a third kind of open `gaps.md` row that gives no `withheld` reason; `skills/code-review/gate-to-pull-request.md` and `skills/implement/orchestration.md` leave that row open through the inspection and no longer have the orchestrator close it before the preflight | two inspectors read one open row that defers the suite to the broad run two ways, and the withheld reading cost nearly every work item a second inspection | https://github.com/MichaelYcJo/AgenticSeal/issues/2000 |
