### Removed

- **No note follows an `Edit` of a work item's record any more (#2208).** The plugin's hook after each `Edit` named the places in the work item's records that still held the replaced words. It wrote 32 notes in the kept sessions read. After 8 of them, one of the next eight `Edit` calls changed a place the note named. Edits made through a shell command were not counted, so 8 is a lower bound. It is gone, and the update needs no action. `agentic replace` still names those places and prints what it printed before. A copy left by an `Edit` is now for the writer's own search and the review round to find.
- **A fix pass no longer waits for a design where its fix needs a new part (#2209).** A fix pass was told to stop where its fix needed a new function, file or other named part, until a framer had designed it. No fix pass in the 21 work items read had recorded such a wait. The rule is gone, with the framer's answer that designed the part. A fix pass now builds what its fix needs, and the review that reads the fix reads the new part with it. A decision that leaves a design choice open still goes to a framer, and so does a regression the frame caused.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-29 | The orchestrator reads the places `agentic replace` names | no hook names the copies an `Edit` left | https://github.com/MichaelYcJo/AgenticSeal/issues/2208 |
| 2026-12-29 | A fix pass builds what its fix needs and no longer waits for a framer to design a new part | no recorded pass waited | https://github.com/MichaelYcJo/AgenticSeal/issues/2209 |
