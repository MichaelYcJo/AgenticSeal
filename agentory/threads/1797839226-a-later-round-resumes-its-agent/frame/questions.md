# Questions for the planner: 1797839226-a-later-round-resumes-its-agent

The judgments the issue left open that the tree answered:

- Where the rule stands: `frame/plan.md` A1, against A2.
- Which threshold the three acts read: `frame/plan.md` A4, against A5, on `frame/design.md` G2 and G3.
- Whether a finding round resumes the last proofer: `frame/plan.md` A6, against A7 and A8.
- What a resumed proofer reads again: `frame/plan.md` A9, against A10 and A11, as `frame/design.md` S4 states it.
- Whether an act after the cost reading is posted resumes: `frame/plan.md` A13, against A14, on `frame/design.md` G5.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Does a later inspection cost less resumed than fresh | The issue asks that an inspection after the work item's first resume the inspector, and `frame/plan.md` A12 frames it so. In `frame/design.md` G3 the one fresh later inspection cost 1,520,756 cache-read tokens, and the two resumed ones cost 5,663,207 together, each after a repair of another size. The tree cannot answer it: no record names which way an earlier inspector was run. No probe can either: a probe over older runs would have to find each inspector's transcript outside the working directories, and their repairs differ in size as these do, so their figures would not tell the way from the repair. The later inspections of the next milestone, read for Done when 2, answer it | a measurement | **Resume**: the rule as framed. A later inspection resumes the inspector that ran last, below the threshold. **Fresh**: a later work item makes every inspection after the first a fresh spawn, and rewrites S1, S5 and A12 | **Resume** | open |
