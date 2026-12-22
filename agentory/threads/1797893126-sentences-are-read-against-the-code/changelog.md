### Changed

- **A change reads its own sentences against the code before the inspection (#2090).** At the close of the plan's last phase and in each fix pass, the builder reads each sentence the change wrote against what the sentence describes, searches the tree for each fact the change removed or changed, and rewrites each sentence that is false or still states the old fact. `skills/implement/sentences-against-the-code.md` holds the two reads. A phase that a later one follows makes neither, and a phase handed to an issue is no later one: where the orchestrator hands the last phases to an issue after the phase before them closed with neither read, the orchestrator makes the two reads. The last phase's record holds an account of its search, which the round reads and the inspector samples. The builder of a last phase and each fix pass read more than before.

- **The orchestrator reads the changelog fragment against the code before the inspector's spawn.** It rewrites in place each sentence HEAD contradicts.

- **A repair of a `withheld` reason adds no clause the reason did not name.** It changes the words the reason names, and each other statement of the same fact is still corrected.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The builder of a plan's last phase and each fix pass read each sentence the change wrote against the code, and search for each fact the change removed or changed | each `withheld` verdict of release 0.67.0 stood on a sentence of these kinds, most of them outside the diff | #2090 |
| 2026-12-22 | The orchestrator reads `changelog.md` against HEAD before it composes the pull request body's records | a commit of the orchestrator's after the builder's read is read by no builder | #2090 |
| 2026-12-22 | A repair of a `withheld` reason changes the words the reason names and adds no clause it did not name | a clause a repair adds is a sentence no reader has judged | #2090 |
