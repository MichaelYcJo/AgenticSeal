# Questions for the planner: every workflow command is escaped (#1740)

The issue and the routing left these judgments open, and the tree answered each. Their grounds stand where each line points, and nobody reopens them here:

- Whether each writer escapes as the annotation writer does or prints through it: the two checks and the new module go through `lib/console.py`, and `release_mark.py` escapes inline (`frame/plan.md` *Alternatives considered*, the rows on one unit, on printing through the annotation writer, on each file's own spelling, and on `release_mark.py`).
- Whether the scripts under `.github/scripts/` may import `lib/`: the two checks already do, and `release_mark.py` loads it only when asked (`frame/design.md` *Grounding* G2 and G3).
- Which writers the class holds beyond the four the issue names: `frame/design.md` *Grounding* G8, the kinds table under *Scope*, and `frame/keep-1.txt`.
- What answers the hygiene step's `sed`: a module of its own (`frame/plan.md` *Alternatives considered*, the rows on `.github/scripts/rules_notices.py`, the `sed`, a stdin filter, `rules.py`'s own output, and a flag).
- What answers the version step's `$old`: the annotation drops it (`frame/plan.md` *Alternatives considered*, the three rows on the version refusal).
- Whether a `docs/` rule changes: no (`frame/design.md` *Rule changes*).
- The order beside the release's other work items: `frame/plan.md` *Overlap with the release*.

No question stays open, so the table holds no row.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
