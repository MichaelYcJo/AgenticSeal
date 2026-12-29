### Removed

- **No note follows an `Edit` of a work item's record any more (#2208).** The plugin's hook after each `Edit` named the places in the work item's records that still held the replaced words. It wrote 32 notes in the kept sessions read, and 8 of them were acted on. It is gone, and the update needs no action. `agentic replace` still names those places and prints what it printed before. A copy left by an `Edit` is now for the writer's own search, the review round and the inspector to find.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-29 | The orchestrator reads the places `agentic replace` names, and searches the work item's directory for the other statements of a fact it changes, whichever way it edits | no hook names the copies an `Edit` left | https://github.com/MichaelYcJo/AgenticSeal/issues/2208 |
