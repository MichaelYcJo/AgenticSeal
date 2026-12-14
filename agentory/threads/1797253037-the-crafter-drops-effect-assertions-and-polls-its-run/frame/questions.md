# Questions for the planner: the crafter drops effect assertions and polls its run (#1926, reopened)

The reopening left three judgments open that the tree answered. Each points at the place that holds its grounds:

- Whether the text, a check or the review chain answers the dropped assertions: `frame/plan.md` *Alternatives considered*, the rows on the builder's breaks, the round alone, the framer's checklist and a script.
- Whether the `until … sleep` wait broke the rule: `frame/design.md` G7, and the row on the exit-code file in `frame/plan.md` *Alternatives considered*.
- Whether the dropped assertions come from #1926's earlier change, which #1940 could not tell without A1's diff: `frame/design.md` G3 and G4.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether S6's run includes the blind reviews | The orchestrator's run of S6 spawns the changed crafter on owlery#1044 part 1 and applies the three breaks the reviewers found. Should it also run two blind reviews of that build against V2, as #1940 did? The tree cannot answer this, and no probe can: it is a choice of spend on a measurement the issue's *Done when* gives to #1940 | a person | **Breaks only**: one crafter run, then the three breaks of G1 and the H1 claims read at its HEAD. This shows whether the rule acts, but not whether a reviewer now prefers the build. **Breaks and blind reviews**: the same run, then two reviewers given #1922's prompt, as #1940's crafter measure ran. This costs two reviewer runs more, and it gives the comparison with V2 that reopened the issue | **Breaks only** | open |
