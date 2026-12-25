# Questions for the planner: a dispatch runs the legs its pull request runs, and a Windows shard shares its cases evenly (#2154)

Judgments the ticket left open that the tree answered:

- How a dispatch asks for the two legs: `frame/plan.md` *Alternatives considered*, D1 and D4.
- How the gate tells that skip from another: the same table, D2 and D3.
- Where the option stands so that no job name grows: the same table, D5.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether group 4 stays within 60 s on GitHub's Windows runners | Does group 4 take at most 60 s longer than the next slowest shard in the three runs of `frame/plan.md` *The three runs*? `frame/grounding.md` F3 answers it for a model of the scheduler. The model holds no fixture cost and no runner's speed, and no probe could run on a Windows runner | a measurement | **Within 60 s**: the issue's third *Done when* item is met. **Past 60 s in one or more**: the item is not met. The orchestrator opens a fold with each shard's job seconds and its part's measured seconds, and the inspector is not spawned before the fold is built. The first phase stands either way | the frame as written: `--dist worksteal` on the Windows shards | answered 2026-12-25 by the three measured runs: **Within 60 s** |
