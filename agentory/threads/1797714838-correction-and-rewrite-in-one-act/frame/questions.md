# Questions for the planner: a correction row is placed by a command that refuses it while a part it names stands unrewritten (#2049)

The issue left these open, and the tree or a probe answered them:

- Whether the structure changes before a check is added to it, and which of the issue's three options is built: `frame/plan.md` *Alternatives considered*, A1 to A6.
- What each option costs the orchestrator for one correction, and what a work item in flight meets: the same rows, and `frame/plan.md` *Operational impact*.
- How many of the 21 grounds each option would have prevented, and which grounds are counted: `frame/design.md` G3 and G4, and the same rows.
- What each reader would read were the row kept alone: `frame/plan.md` *Alternatives considered*, A5, on `frame/design.md` G5.
- Whether the preflight reads the row after the fact: `frame/plan.md` *Alternatives considered*, A3.
- Which parts the command compares, and why the pact anchor table, a keep file and the prefix row are not among them: `frame/design.md` H2 and *Scope*, *Out* item 3.
- Whether the decision of #1639, that no script reads the orchestrator's rows, still holds: `frame/design.md` *Grounding*, the row of `docs/running/the-run.md`, and the second operation of `## Rule changes`.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the pull request body goes on copying each phase's `Verified by` cell | `agentic pr-body` copies the plan's *Phases* section whole into the body, so a `Verified by` cell is a part the orchestrator rewrites in place after a decision. In 7 of the 21 grounds the part left stale was such a cell (`frame/design.md` G3: `bfa935de`, `4b398c1e` ground 1, `f0c6d542` grounds 1 and 2, `2d5f23f2`, `deb07791`, `0a008c26`), and 4 of the 7 are grounds the command of this work does not prevent. Should the body stop copying that cell, so that a correction row alone corrects it, as it corrects every sentence no script reads? The tree does not say whether the person who reads a pull request body uses the cell, and no probe reads that | a person | **The body keeps the cell**: nothing changes beyond this work, and a `Verified by` cell stays a part rewritten in place. **The body drops the cell**: a later work item has `agentic pr-body` compose the phases' rows without it, the rule's list names the `Delivers` cell in place of the row, and the reader of a body sees how a phase was verified in `gaps.md` and the round records alone | **The body keeps the cell**: the frame as written | open |
