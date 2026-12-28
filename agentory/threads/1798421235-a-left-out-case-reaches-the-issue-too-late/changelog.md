### Fixed

- **A case the frame leaves out now says what the base does in it, so one that worked before is not deferred (#2190).** The table *Cases left out* of the design template has a column *What the base gives in it, and what shows it*, directly before the column on what the built work gives. The framer fills it, and handles a case in which something that worked at the base no longer does. The orchestrator opens what the cell names, runs nothing, and compares the two results before it defers. A row that lacks the result or what shows it goes back to the framer once to be filled, and that is no proposal. It is not deferred until it is filled. A frame drawn by an earlier release has no such column, so its rows are filled before the build begins. Once a build has begun they stand, and the review round judges them as before.
- **A deferral that departs from an item of the issue now stands in that item before the build begins (#2189).** The orchestrator writes the exception into the item, or into the file that holds the issue's body where there is no tracker, and only then writes the *Decision* cell. Where the item cannot be edited, the case is not deferred. A run that stops between the two writes leaves an open row. A deferral whose exception was missed, found once the build has begun, goes back to `open`, so that the review round judges the case. The inspector's rule on the time of an exception is unchanged. Nothing enforces the order: no script reads the table or the exception's time.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-28 | A row of the left-out cases states what the base gives and what shows it, and no row without it is deferred | a case that had worked was deferred on a row that said nothing of the base | https://github.com/MichaelYcJo/AgenticSeal/issues/2190 |
| 2026-12-28 | A deferral's exception is written into the issue's item before the *Decision* cell, both before the build begins | the inspector takes a later exception as an agent's word and withholds | https://github.com/MichaelYcJo/AgenticSeal/issues/2189 |
