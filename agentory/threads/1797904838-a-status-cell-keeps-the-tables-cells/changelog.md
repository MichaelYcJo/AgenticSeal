### Added

- **`agentic status-cell` writes a phase's Status cell, so a row keeps the table's cell count (#2101).** `agentic status-cell <item> --phase <N> --commit <rev>` writes the commit, and `--deferred <issue>` writes `deferred #<issue>`, into the row of phase `<N>` of `frame/plan.md` *Phases*. It refuses, and writes nothing, where `agentic path` would not read the table, where the table does not hold the phase once, or where the value does not resolve. A row broken by hand is therefore refused at the next phase's close, not only at the preflight.

### Changed

- The crafter writes its phase's Status cell with the command, never by hand, and so does the party that defers a phase. Where the command refuses the table, that party repairs the row the refusal names and runs the command again.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | A phase's Status cell is written with `agentic status-cell`, and the crafter may repair a row its refusal names | a hand-typed row lost its shape twice in one milestone | https://github.com/MichaelYcJo/AgenticSeal/issues/2101 |
