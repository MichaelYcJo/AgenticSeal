# Questions for the planner: a failed broad gate reaches the orchestrator, not an inspection (#2041)

Judgments the ticket left open that the tree or a probe answered, so nobody reopens them:

- Asked 2, whether the four early reads of `trail/gate.md` predate the wait on the gate's PID: `frame/design.md` G2.
- Asked 1, whether the orchestrator stops an inspector spawned beside a failed gate, weighed against an inspector spawned again: `frame/plan.md` *Alternatives considered*, the first row, on `frame/design.md` G12.
- Asked 3, whether the inspector starts beside the gate or once it has ended, and what each costs: `frame/plan.md` *Alternatives considered*, the first and second rows, on `frame/design.md` G4 and G5.
- Whether the core's row *No inspection without the broad run* changes: `frame/design.md` `## Grounding`, the first row of the clause table.
- Whether the grounds sorted `one-of-two` leave the inspector's step: `frame/design.md` *Scope*, out.
- Whether the promise's run on the real path waits for a later work item's tail: `frame/plan.md` *Alternatives considered*, the rows on that run.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the inspector's re-runs beside the gate make the gate fail | Does a gate fail, or read a file `failing in one run of two`, more often with the inspector's re-runs on the same machine than alone? The frame of #1925 named that load as the risk no read settles. No probe of the framer answers it: the answer compares tails run both ways, each of which starts a session and its parties, and no subagent starts one. The reading is the run blocks and `failing in one run of two` lines of `trail/gate.md` over a release's work items, with `agentic cost --spawns` on their transcripts, set beside `frame/design.md` G3 | a measurement | **the load shows no effect**: the side-by-side start stands on the figures of `frame/design.md` G12. **the load makes gates fail**: each such failure costs a gate's run and a discarded audit, and the second row of `frame/plan.md` *Alternatives considered* is weighed again in a work item of its own | the load shows no effect | open |
