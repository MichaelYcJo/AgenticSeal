# Questions for the planner: the proofer reads the issue and the code first (#1924)

The issue left these judgments open, and the tree answered them. Each line points at the grounds and restates none.

- Which checks of records against records a script reads exactly, and which become a nit: `frame/plan.md` *Alternatives considered*, the rows "No script is added" and "The class of a nit is drawn by consequence".
- What form a nit takes, and why it is no third severity: `frame/plan.md` *Alternatives considered*, the rows on a `## Nits` section and on a `severity:` that reads `nit`; `frame/design.md` G6 and G8.
- What "changes behaviour" means for a departure from the frame: `frame/design.md` *Scope* item 4.
- Whether a round also runs a revert check, or mutates the new logic: `frame/plan.md` *Alternatives considered*, the two `rejected` rows on them.
- How the issue reaches the proofer: `frame/design.md` H1 and G9.
- Who corrects a nit: `frame/plan.md` *Alternatives considered*, the row on the orchestrator's own commit; `frame/design.md` G7 and G10.
- Whether the benchmark's second run stands inside this work item: `frame/design.md` *Scope*, *Out*, and G1.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether a round still opens a finding on a subject the diff placed outside the module the frame gave it | Asked 1 says a finding that the build departs from the frame comes only where the departure changes behaviour. `agents/proofer.md` *Rules*, the rule opening **A round reads where the diff put each subject the frame placed**, opens a finding on a departure that changes the code's structure and no behaviour. Does Asked 1 end that finding? The tree does not answer it: the issue names neither that rule nor structure, and the measurement counted no finding of that rule apart from the others. No probe answers it either, since what the owner means by behaviour there is the owner's to say. | a person | **keep the placement finding**: the rule stays as it stands, and a round still opens a `should` finding on logic the diff put in another subject's file. **make it a nit**: such a departure becomes a row of `## Nits` located at the frame's *Scope* item or `chosen` row, and no fix pass moves the logic. | **keep the placement finding**, the frame as written: `frame/design.md` *Scope*, *Out*, leaves that rule unchanged | answered 2026-12-10 by the orchestrator: **keep the placement finding** |
