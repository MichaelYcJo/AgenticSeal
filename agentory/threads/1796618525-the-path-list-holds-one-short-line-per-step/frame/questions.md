# Questions for the planner: the path list holds one short line per step (#1873)

The judgments the issue left open that the tree answered, and where their
grounds stand:

- Where a question's summary is written: `frame/plan.md` *Alternatives
  considered*, the row of the `Summary` cell of its own.
- How a `Status` names the chosen option, and how it is compared:
  `frame/design.md` H2, and the `frame/plan.md` row of the bold name
  compared exactly.
- What an open question's line shows: the `frame/plan.md` row of its summary
  and `open`.
- Whether the refusal reads every work item or only one with a round
  record: the `frame/plan.md` row of the refusal where the path's section
  stands.
- Whether the drawing changes for the two points the issue names:
  `frame/design.md` G3.
- In which order a round's counts by severity stand: the `frame/plan.md` row
  of the order of the first finding.
- Whether a change of the frame keeps its rows' ids: the `frame/plan.md` row
  of the headings and no row.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Should phases, judgments and inspection reasons get a short form too? | The issue names four kinds of step for a short line: a question, a round, a fix and a change of the frame. The other steps keep the one cell their writer wrote, whole, and over #1853's work item those lines ran 341 to 510 characters for a phase's `Delivers` cell, up to 483 for a judgment's `Judgment` cell, and 358 for a withheld inspection's reason (`frame/design.md` G1). Whether those steps get a short form of their own is what the list should be, which neither the tree nor a probe settles. | a person | **Keep them whole**: this work builds the four kinds the issue names, and each other step stays one line holding its writer's cell whole. **Give them a short form**: a later issue adds a short cell for a phase to the plan's `## Phases` table, a short cell for a judgment to *Judgments of the run* and a short form for an inspection's reason, each with its template and its check, and this work item is built as framed | **Keep them whole** | open |
