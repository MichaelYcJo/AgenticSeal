### Changed

- **An agent now ends the calls of each message within 120 seconds, and a wait within 180, so its conversation cache is still there at its next request (#2192).** Claude Code keeps an agent's conversation in that cache for five minutes, and a request after that pays 25 times as much for the whole conversation. A waiting call could run for ten minutes, and several waits could go out in one message. The new contract rule 25 bounds the calls of a message together at 120 seconds, sends a longer run to the background, and has a call that waits go out alone with a bound of 180 seconds. A text written at length, such as a script, an edit or a record, goes out before a call that may last over a minute. An agent now wakes about every three minutes while it waits on a long run. The session's own waits are unchanged at 540 seconds. A proofer or an inspector whose cache has expired is still resumed for its later round or inspection, and `docs/running/the-agent-set.md` now holds the measured cost of that choice. Nothing enforces the rule: an agent that does not follow it pays as before. One loss stays possible: an agent that thinks for more than three minutes before a message with a foreground run that lasts nearly its whole bound, or for more than two before a wait that lasts its whole bound, still writes its conversation again once.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-28 | An agent ends the calls of each message within contract rule 25's bounds, and a later run is read for lost caches through a row of the follow-up list | a ten-minute wait was twice the life of an agent's cache | https://github.com/MichaelYcJo/AgenticSeal/issues/2192 |
