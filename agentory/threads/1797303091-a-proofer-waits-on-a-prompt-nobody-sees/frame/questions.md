# Questions for the planner: a proofer waits on a prompt nobody sees (#1982)

Settled by the tree and the harness's documentation, and not reopened here:

- The issue's first question, which paths an agent reads outside its worktree, its clone and its scratch directory, and which can prompt: `frame/design.md` G6.
- The issue's second question, whether the agents' texts say how to read a saved result: they do not (`frame/design.md` G5).
- A rule of the contract against a hook, a setting or a line in each spawn prompt: `frame/plan.md` *Alternatives considered*.
- Opening a saved result with `Read` against making the call again: `frame/plan.md` *Alternatives considered*, the second row.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | which condition raised #1938's round 2 prompt | Which of the conditions of `frame/design.md` G3 held the proofer's `sed -n` of its saved output in #1938's round 2: the permission mode, a `permissions.blockReadsOutsideWorkingDirectories` setting, an auto mode classifier review, or a command the parser could not trace; and whether the session was attended. The tree cannot answer it, since the transcript stands in the owner's `<config dir>`, outside the repository. No probe could run here: reproducing it needs a background agent whose prompt nobody answers, a harness behaviour no subagent can trigger without itself waiting, and the spawn kept this framer's reads inside its worktree and scratch directory | a measurement | **A path outside the working directories**: rule 23 is the cure as framed. **A command the parser could not trace**: contract rule 21 owns that class, rule 23 still keeps the read away, and the finding goes to rule 21's weighing. **No prompt at all**: the stall had another producer, and a new issue names it, while rule 23 still removes a read that G3 shows can prompt | The frame as written: rule 23 stops the read whichever condition held | open |
