# Questions for the planner: 1795946399-hook-reads-its-own-worktree

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Should an orchestrator in the main checkout that runs a work item in a linked worktree still be refused at its question, at the cost of refusing every parallel session? | the owner | (a) read the calling worktree alone, so that orchestrator is not refused for its own run, and is refused for the run of whichever session the main checkout's branch names; (b) keep every worktree, so every session of the clone is refused for every run | (a), design G1: the hook's docstring weighs a wrong allow as one question that should have waited, and a wrong deny as an outage | open |
