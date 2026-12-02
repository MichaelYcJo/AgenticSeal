# Questions for the planner: the 19 Test_records cases run the check in process (#1792)

The issue and the routing left these judgments open, and the tree or a probe answered each. Their grounds stand where each line points, and nobody reopens them here:

- How the three-part timing is taken on the Windows leg, and what the dispatched run carries to print it: wall clocks in a probe case, its report in the reason of its skip (`frame/plan.md` *Alternatives considered* D1 and D3; `frame/design.md` *Grounding* G4, G5 and G8, and H1).
- Which cases keep running the check as a process: two, one accepting and one refusing (`frame/plan.md` *Alternatives considered* D2; `frame/design.md` *Grounding* G6 and G11, and H4).
- How many Windows runs, and at which commits: one at phase 1's commit and one at HEAD after the rounds (`frame/plan.md` *Alternatives considered* D4 and D7; `frame/design.md` H2 and H5).
- Whether the change waits on what the timing shows: no (`frame/plan.md` *Alternatives considered* D5).
- Whether the cases' own `git` build changes here: no (`frame/plan.md` *Alternatives considered* D8; `frame/design.md` *Scope*).
- Whether a rule of the policy root changes: no (`frame/design.md` `## Rule changes`).
- Whether another item of the release meets this one, and whether this item carries the version move: no to both (`frame/plan.md` *Overlap with the release*).

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
