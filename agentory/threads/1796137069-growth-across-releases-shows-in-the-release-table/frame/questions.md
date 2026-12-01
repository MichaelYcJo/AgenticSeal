# Questions for the planner: 1796137069-growth-across-releases-shows-in-the-release-table

The ticket left these open, and the tree answered them. Nobody reopens them without opening what was opened:

- Which second reference point the table takes: `frame/plan.md` *Alternatives considered*, the rows on the second reference.
- Whether a script can read the tag a `flow-baseline` comment measured: `frame/design.md` *Grounding* G5.
- Which rows carry the second column: `frame/plan.md` *Alternatives considered*, the rows on the fifth column.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | How many releases before the last tag does the older tag stand (H2)? | a person | 1: the column spans two releases, the least that shows the issue's proofer case (G1). 4: it spans five. 9: it spans ten. A larger count shows slower drift, and keeps one large step on the page for more release pull requests, each of which weighs it again. The tree cannot answer this: it is how far back the owner wants each release weighed, and no reading decides that. At the cadence of G8 (16 releases in the 7 days to 2026-12-01), 4 spans about two days of releases | 4 | open |
| Q2 | Does the `release-report` job's summary on the release pull request into `main` show the fifth column against the tag H2 names, beside the change against the last tag? | a person | The job runs only on a pull request into `main` (G6), on GitHub's runner, which no machine of this run has; the build runs the step's lines in a clone (`frame/plan.md` *Phases*). Yes: the issue's first *Done when* line holds on GitHub too. No: the step's run on GitHub differs from the clone's, and a fix goes into the release branch before the release merges | The person preparing the release reads the table there before the merge, as `docs/releasing/release-checklist.md` *The release pull request* has them do, and the work item ships on the build's run in the clone | open |
