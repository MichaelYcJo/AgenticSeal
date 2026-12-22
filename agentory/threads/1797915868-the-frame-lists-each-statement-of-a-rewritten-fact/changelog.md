### Added

- **A frame lists each statement of a fact the work rewrites (#2111).** `frame/design.md` gains the section `## Statements of a rewritten fact`, in the form `templates/records/sdd-design.md` gives. For each fact it holds what changes it, the search that found its statements, and one row for each statement, marked `rewritten`, `removed` or `stands`. A sentence elsewhere in the tree that still states an old fact can then be found while the frame is read, not at the first review round.

### Changed

- The framer writes each place its search for a changed fact prints as a row of that section. Before, a place it judged to hold stood in `frame/grounding.md`, which the crafter does not open. A line that a search cell prints and the build changes is a row of that section too, and the grounding file no longer keeps the run of a search cell.
- A phase's *Delivers* cell cites each fact whose statements that phase rewrites, by its `R<n>`, and the builder of that phase rewrites them.
- The orchestrator's reading of the frame looks in the section for a missing fact, a missing statement and a `stands` row that no longer holds. A finding round reads each listed statement at its target.
- The builder's own search for the facts its change removed or changed still runs, and its account no longer names a place the frame's table already names as `stands`.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The frame lists each statement of a rewritten fact, and the builder, the orchestrator's reading and the finding round read the list | in one milestone both work items drew their main first-round finding from a statement left standing | https://github.com/MichaelYcJo/AgenticSeal/issues/2111 |
