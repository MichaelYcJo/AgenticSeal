# Questions for the planner: the gate refuses the part of two record faults that a script reads exactly (#2042)

The issue left these open, and the tree or a probe answered them:

- Which part of the `gaps.md` fault a script reads exactly: `frame/design.md` G3 and G4, and `frame/plan.md` *Alternatives considered*, A1 and A3 to A5.
- Which part of the frame-cell fault a script reads exactly: `frame/design.md` G5 to G7, and `frame/plan.md` *Alternatives considered*, A1, A11 and A12.
- Whether the issue's example of a correction row that names a part no commit rewrote is such a part: `frame/design.md` G8, and `frame/plan.md` *Alternatives considered*, A2.
- Whether a reading that is no exact one is printed as a notice: `frame/plan.md` *Alternatives considered*, A6.
- Where the arm runs, and in which file it stands: `frame/plan.md` *Alternatives considered*, A7 to A9c.
- Where the line stands between the arm and the inspector: `frame/design.md` *Scope*, *Out* items 1 and 2.
- How many of the 47 grounds the arm refuses, as far as the frame reads it: `frame/design.md` G9.
- What a case is seen failing on, where no `main` or release ref holds the record: `frame/design.md` G13 and G14, and `frame/plan.md` *Alternatives considered*, A10.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether a memo that a `cleared` verdict stood on is "a record of the reading's list" | The issue's first *Done when* item asks for each refused part "a case seen failing on a record of the reading's list". For the `gaps.md` fault the part a script reads exactly is a memo its reader refuses, and no ground of the 26 is one (`frame/design.md` G3). The one such memo on the list stands at a verdict that reads `cleared`, which the inspector did not catch. Does that record meet the item for the memo's read (`frame/design.md` S1)? The tree does not say which records the issue's author meant by the list, and no probe can: it is the meaning of the issue's own words | a person | **It counts**: S1 is built with its case on that memo, and the pull request body says that the arm refuses none of the 26 grounds and names the `cleared` record it does refuse. **It does not count**: S1, S2, S3 and their cases are not built, the arm reads no `gaps.md`, and the pull request body says that no part of the `gaps.md` fault is refused | **It counts**, the frame as written | open |
