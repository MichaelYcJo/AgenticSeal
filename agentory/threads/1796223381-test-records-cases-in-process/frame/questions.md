# Questions for the planner: the 19 Test_records cases run the check in process (#1792)

The issue and the routing left these judgments open, and the tree or a probe answered each. Their grounds stand where each line points, and nobody reopens them here:

- How the three-part timing is taken on the Windows leg, and what the dispatched run carries to print it: wall clocks in a probe case, its report in the reason of its skip (`frame/plan.md` *Alternatives considered* D1 and D3; `frame/design.md` *Grounding* G4, G5 and G8, and H1).
- Which cases keep running the check as a process: two, one accepting and one refusing (`frame/plan.md` *Alternatives considered* D2; `frame/design.md` *Grounding* G6 and G11, and H4).
- How many Windows runs, and at which commits: one at phase 1's commit and one at HEAD after the rounds (`frame/plan.md` *Alternatives considered* D4 and D7; `frame/design.md` H2 and H5).
- Whether the change waits on what the timing shows: yes, it is built where the predicted saving reaches the spread of the baseline runs (`frame/plan.md` *Alternatives considered* D5; `frame/design.md` *Grounding* G1, G4 and G5).
- Whether the cases' own `git` build changes here: no (`frame/plan.md` *Alternatives considered* D8; `frame/design.md` *Scope*).
- Whether a rule of the policy root changes: no (`frame/design.md` `## Rule changes`).
- Whether another item of the release meets this one, and whether this item carries the version move: no to both (`frame/plan.md` *Overlap with the release*).

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Where phase 2 takes D5's branch of *Scope* item 7, should the follow-up it drafts (H6 of `frame/design.md`) be opened on this repository's tracker? Opening an issue leaves the machine, and no document orders the run to open one for a recommendation (`docs/running/the-run.md` *The run*), so the tree cannot settle it and no probe can. Where phase 2 builds *Scope* items 4 to 6, the row does not apply | a person | Open it: the `git` spawns of the cases get an issue with A1's figures behind it. Leave it: #1792 stays open under `Part of #1792`, and the draft stands in `trail/phases/phase-2.md` | Not opened; the draft stands in `trail/phases/phase-2.md`, and `pr.md` quotes this row | open |
