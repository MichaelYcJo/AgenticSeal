### Fixed

- **An inspection run after a round read a repair no longer judges that repair as unread (#1954).** Where `inspection.md` held a verdict block, the inspector's re-run read the commits since the block's `target:` as fixes no round read, so a repair a verifying round had read and passed was withheld again, and the closes of that round were never opened. A `confirms:` line of an earlier record, which the check refuses, was carried into the new block as well. `agents/inspector.md` *Rules*, the rule *The inspection covers HEAD, and a re-run audits what came after*, now has the run audit as a first run does where a commit its first command lists touches a path under `trail/rounds/`, or where that command exits non-zero. Such a run reads the round's record and its closes through steps 2 to 4 and the check step 4 runs. A run whose records root no commit holds, as in local mode, audits as a first run does too. A run with no round record since the block reads as it did.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-13 | The inspector's rule for a run after a verdict has the run audit as a first run does where a round record was written or changed after the newest block, or where the records root is uncommitted | A repair a verifying round read was withheld as a fix no round read, and a `confirms:` line of an earlier record was refused by the check | https://github.com/MichaelYcJo/AgenticSeal/issues/1954 |
