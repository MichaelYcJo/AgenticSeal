### Changed

- **A row of a closing memo, `gaps.md`, is one `aicd` block in place of a table row (#2038).** The block holds `unverified:`, `item:`, `answerer:` and `state:`, and `closure:` once the row is closed. A memo with nothing unverified holds `unverified: none` with a `grounds:` line. `agentic unverified`, `agentic settle` and the records arm of `agentic gate` read the blocks wherever they stand, and `agentic open-row` and `agentic close-row` write them. `agentic open-row --nothing` now requires `--why`.

- **A memo in the old table form is no longer read as rows.** A memo that holds the line `| Item | Who must answer |` makes `agentic unverified` exit 1, makes `agentic settle` keep its directory, and is refused by the gate, `open-row` and `close-row`, each naming the line. Rewrite each row as a block, as `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* states. A settle's step 6 does this for a released memo before it decides the memo's open rows. A work item in flight that merges this release rewrites its own memo once.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The builder, the orchestrator and the settling session write and close a memo row as an `aicd` block, and the settle's step 6 rewrites a memo of the old form before it decides its rows | a table cell was read by a looser rule than the other records, and one form is read the same way here and by the other reader of these memos | #2038 |
