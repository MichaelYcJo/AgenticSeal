# Questions for the planner: 1797837804-records-are-written-for-their-readers

The judgments the issue left open that the tree answered, each with the row that holds its grounds:

- Where the grounding moves and who opens it: `frame/plan.md` *Alternatives considered* A1, with A2 for a migration's surface list and A3 for the dropped alternatives.
- Whether the crafter opens a frame file by section: A4.
- What replaces the `from` and `to` operations, and what the settle loses: A5, on `frame/design.md` *Grounding* G1 and G8. The order across work items stays, and the reading of whether a `to` stands goes.
- Which commits are a work item's: A7, on G2 and G10.
- Where the rule for a record's content stands: A8, on G19.
- Which labels a later step acts on: A9, on G5.
- Whether this work states operations for its own rule changes: A10.
- Whether the phase record is trimmed, and whether the tables of the round record and the inspection change form: A13 and A14.
- Which sentences say a record is for people: G18.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the settle keeps a reader and a draft for designs built before builds wrote their rule changes | Builds write their design's rule changes into the policy root since `v0.60.0`. A released, unsettled design built by an older release may state an operation that no build wrote, and `agentic settle --draft` is what writes it today. Does the settle keep the operation reader and `--draft` for such designs? The tree cannot answer it: which repositories that use the plugin still hold such a design is known only to their owners, and the probe of `frame/design.md` *Grounding* G1 reads this repository alone, where no operation is unwritten. | a person | **Remove both**: the reader and `--draft` go, the settling session writes such an operation by hand from the design's section, and #2037 names nothing the tree holds. **Keep the older reader**: `skills/settle/scripts/rule_changes.py#parse` and `#apply_op` stay for a design in the operation form and `--draft` writes its operations; the tree keeps two forms of the section with the cases of both, phase 3 removes the checks' arms and not the file, and #2037 stays owed. | **Remove both**, as `frame/plan.md` A6 states | answered 2026-12-21 by the owner: **Remove both** |
