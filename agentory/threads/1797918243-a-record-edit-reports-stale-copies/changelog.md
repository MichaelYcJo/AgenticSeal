### Added

- **`agentic replace` replaces one exact text in a work item's record and names the places it finds still holding the replaced words (#2119).** `agentic replace <record>` reads the old text, a line `<<< with >>>` and the new text from stdin. It refuses, and writes nothing, where the old text does not stand at exactly one place in the record, or where the file is not a record it reads, such as a file under `trail/` or `inspection.md`. After the replacement it lists the places it finds in the work item's records that still hold the words, by the same look the `PostToolUse` hook runs after an `Edit`. A copy in other words or beside other words is not looked for, and where it finds no place it says so. The places never change the exit code. So a rewrite made through the shell with this command gets that look.

### Changed

- The orchestrator rewrites a decision into the frame with `Edit` or with `agentic replace`, reads each place either one names, and rewrites each that states the decision's fact.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The orchestrator may rewrite a record's statement with `agentic replace`, and reads the places it names | the look for stale copies ran after an `Edit` alone, and the orchestrator rewrites its records through the shell | https://github.com/MichaelYcJo/AgenticSeal/issues/2119 |
