### Fixed

- **A frame that says a failure ends "as today" now shows what the base gave, and the review round runs it at both commits (#2177).** A frame could call a result unchanged when the base did not give it, and a review round took the word. The framer now writes `at the base:` with the events in their order, what they gave, and the command or the quoted line that shows it. A finding round runs the same events at the base and at the target instead of closing the row by reading, and a result the base gave better is a finding. The orchestrator looks for a missing `at the base:` before the build, and resumes the reviewer where a round's record holds neither both results nor a reason it could not run them.

### Changed

- **A case that a frame leaves out is now decided before the build, so a finding round does not reopen it afterwards (#2176).** Each row of *Cases left out* says what handling the case would take, and the orchestrator decides it as built or deferred before the first build. A deferred case is written into the frame with its grounds and where it goes, is named in the closing memo, and a finding round that runs it raises nothing on it. Where the case departs from a *Done when* item of the issue, the item in the issue's body is rewritten to except it, with the date and time. The inspector takes that exception as part of the item only where it is timed before the build. Where a framer drew the frame, a case decided as built goes to it, and it rejects none. A case is not deferred where something that worked at the base stops working, where the issue names the case, or where the harm the issue describes can come in it from a state the merged version can bring about. A case that nobody decided on is judged as before, and a frame drawn before this change is read the same way.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-26 | A frame's "as today" about a failure shows the base's result, and the finding round runs it at the base and at the target | a frame called a result unchanged that the base did not give, and the framer, two rounds and two inspections passed it | https://github.com/MichaelYcJo/AgenticSeal/issues/2177 |
| 2026-12-26 | The orchestrator decides each left-out case before the build, within three bars, and the finding round passes a deferral that holds them | a round raised a case the frame had left out with a reason, and building it cost a second framer run and a second round | https://github.com/MichaelYcJo/AgenticSeal/issues/2176 |
