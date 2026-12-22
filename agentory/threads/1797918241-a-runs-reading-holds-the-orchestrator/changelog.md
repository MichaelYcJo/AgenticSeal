### Added

- **A run's posted reading now holds the orchestrator (#2118).** `agentic cost --work-item` prints an `orchestrator` row and its lines for each session that spawned a segment of the work item. The lines under the segment table state the session's context at the first spawn naming the work item, the mean and largest context, and the output, cache write and cache read of the model calls from that spawn to the last call that names the work item. A window that also holds another work item's spawns names that item, and the reading does not divide the figures. `--post` carries the block with the segment rows. `docs/running/measuring-a-run.md` states what the block holds and where it goes.
- **A session is told its context once, at its first spawn of one of the plugin's agents (#2118).** The `Agent` hook reads the usage numbers of the session's transcript and prints the token count to the person and to the session. It allows and refuses no call, and prints nothing where the transcript cannot be read. A session that an earlier release already marked is printed no line.
- **A request's run starts in a fresh or a cleared session (#2118).** `docs/running/the-run.md` *The run* states that the clear comes before the request and its batch, and that a clear after the batch is a hand-over to another session.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | A posted work-item reading holds the orchestrator's calls and its context at the first spawn | the orchestrator was about 35 % of a measured run and no reading showed it | #2118 |
| 2026-12-22 | A request's run starts in a fresh or a cleared session, and the hook reports the context at the first spawn | the orchestrator pays again for the context it carries on each call | #2118 |
