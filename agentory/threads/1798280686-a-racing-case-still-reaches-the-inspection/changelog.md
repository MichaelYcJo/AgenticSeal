### Fixed

- **A builder and a review round now state what each test case that drives another program waits for (#2181).** A case that acts or reads before the state it stands on is reached passes on a fast machine and fails on a slower one. The builder was already told to read the description of such cases, and nothing showed whether it had. The phase record and the round record now each hold the line `Cases that drive another program:`. It names, for each such case the change adds or edits, what each act and read waits for, and it names each other changed test file with what its cases drive. A case counts as edited where only its title or one assertion changed, and it is read whole. Where a round cannot tell by reading that an act waits for its state, it delays the other program and runs the case. The orchestrator returns a round record that does not answer to its reviewer once. A fix pass that changes a test file writes the line in its close block, or in the closing memo where it has no close block.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-26 | The builder and each review round state, per test case that drives another program, what every act waits for; a round delays the program where the wait is in doubt, and the orchestrator returns a round record that does not answer | the rule was shown to a builder and not acted on, and nothing a later party read said so | https://github.com/MichaelYcJo/AgenticSeal/issues/2181 |
