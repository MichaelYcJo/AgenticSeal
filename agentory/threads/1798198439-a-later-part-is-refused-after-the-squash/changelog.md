### Fixed

- **A work item that merges in more than one pull request is no longer refused after an earlier one was squashed or rebased (#2145).** The later branch holds round records and `gaps.md` rows that name commits it does not descend from. The pull request check refused each such `fixed` close and the last round record's `target:`, and the records arm of `agentic gate` refused each such closed row. Both now take such a close, `target:` or row where the base already holds it as written, read at a commit the branch shares with the base. A close or a row whose commit or other compared value the later branch changes is judged as its own. A new file, `skills/implement/merged-in-parts.md`, says how the orchestrator takes a work item on after a pull request of it merged. A connected repository whose workflow runs the check of an earlier release is still refused until its work is gated with a release that holds this change.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | The row *No review without a build* and the two checks take a record of a commit off the branch where the base holds the same record | after a squash or a rebase, a later pull request of one work item was refused for the earlier one's judged closes | #2145 |
| 2026-12-25 | The orchestrator follows `skills/implement/merged-in-parts.md` before the first commit of a later part's branch | no document said how such a work item goes on | #2145 |
