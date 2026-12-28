### Changed

- **An agent now ends the calls of each message within 180 seconds, so its conversation cache is still there at its next request (#2192).** Claude Code keeps an agent's conversation in that cache for five minutes, and a request after that pays 25 times as much for the whole conversation. A waiting call could run for ten minutes, and several waits could go out in one message. The new contract rule 25 bounds the calls of a message together, sends a longer run to the background, and has a call that waits go out alone. A script and a run of it that may last over a minute go out in two messages. An agent now wakes about every three minutes while it waits on a long run. The session's own waits are unchanged at 540 seconds. A proofer or an inspector whose cache has expired is still resumed for its later round or inspection, and `docs/running/the-agent-set.md` now holds the measured cost of that choice. Nothing enforces the rule: an agent that does not follow it pays as before. A message that takes over two minutes to write without a script, followed by a run that lasts nearly the whole bound, can still lose the cache once.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-28 | An agent ends the calls of each message within contract rule 25's bound, and a later run is read for lost caches through a row of the follow-up list | a ten-minute wait was twice the life of an agent's cache | https://github.com/MichaelYcJo/AgenticSeal/issues/2192 |
