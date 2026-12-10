# Questions for the planner: under agentic the route follows what the item needs (#1929)

The judgments the issue left open that the tree answered, each standing where its grounds are:

- Whether the route keeps a count with another bound: `frame/plan.md` *Alternatives considered*, the row on the counted clause, and `frame/design.md` *Grounding*, the row of *Orchestrator: when a work item is required*.
- Whether *A small change* is rewritten whole or only leaves the route: `frame/plan.md` *Alternatives considered*, its two rows on *A small change*, and `frame/design.md` G4.
- What "the diff fits its context" is read from: `frame/plan.md` *Alternatives considered*, the rows on `Implementation`, and `frame/design.md` G2.
- Whether one review needs a new answer of the `Review` row, and whether it caps the rounds: `frame/plan.md` *Alternatives considered*, the rows on a third answer and on a cap.
- Where the decision on the inspector, the records and the broad run is taken: `frame/design.md` G11.
- Who takes the benchmark's second run: `frame/design.md` G11 and `frame/plan.md` *Phases*, the *Verified by* cell.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | which party the issue's "one review" is | The issue asks for "one review where the change is not a refactor of wiring or a removal of tests". Is that one review a round of the proofer, or the inspector's inspection, which no route drops? The issue's words, #1922's comments and the benchmark's record name the lean side's "one review against the issue and the code" and do not say which party of the process stands for it, so no read of the tree settles it, and no probe shows what the owner meant | a person | **one round of the proofer**: the frame as written. An item whose issue fixes the change goes `straight to the PR`, every other item takes one finding round as the point where the orchestrator weighs, and a refactor of wiring or a removed, moved or narrowed test keeps the default of three (`frame/design.md` S3 and S4). **the inspection alone**: every item goes `straight to the PR` unless it is a refactor of wiring or removes, moves or narrows a test, and only those take the review chain. A fold rewrites S3 and S4, drops the operation on `docs/running/the-run.md` from `## Rule changes` and *Scope* item 6, and restores the sentence on a framer and nothing more that `## Removes` takes out | One round of the proofer, as `frame/design.md` S3 and S4 state | answered 2026-12-10 by the orchestrator: **one round of the proofer** |
