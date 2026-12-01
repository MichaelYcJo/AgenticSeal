Closes #1749

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "`docs/releasing/release-checklist.md` *The release pull request* already makes a preload that grew a row for the judgment, and a growth split across releases reached no such row because the table compared with the last tag alone; the column makes the table meet that rule. `feat:` came closest, since the column is new to read." (`frame/plan.md` *Judgments of the run*)
- "How many releases before the last tag does the older tag stand (H2)?" (`frame/questions.md` Q1)
- "4" (`frame/questions.md` Q1)
- "Does the `release-report` job's summary on the release pull request into `main` show the fifth column against the tag H2 names, beside the change against the last tag?" (`frame/questions.md` Q2)
- "The person preparing the release reads the table there before the merge, as `docs/releasing/release-checklist.md` *The release pull request* has them do, and the work item ships on the build's run in the clone" (`frame/questions.md` Q2)
- "What the pull request states for `CONTRIBUTING.md` *What a change to a gate must carry*, since the change edits `.github/workflows/test.yml`: the change blocks more and allows nothing more, its prompt budget is 0, and it ran on macOS alone." (`frame/plan.md` *Judgments of the run*)
- "The `release-report` step now also fails where `git worktree add` of the older tag fails, and where the script cannot read the older tree, at exit 2 (`frame/design.md` S5); the job then reads red on the release pull request, and the table still holds no row to a number. A wrong deny costs one read of the job's log, where a fifth column read from a tree the script could not read would mislead the weighing, which nothing then catches. The step and the script ask nobody anything. The step's lines ran in a clone on macOS and never on GitHub's `ubuntu-latest` runner, the job's own platform (`frame/questions.md` Q2)." (`frame/plan.md` *Judgments of the run*)
- "The work extends a report that fails nothing, with one column and the step's read of one more tag. Nothing in the tree reads growth across releases today, so nothing does what the column does and nothing can go in return (G9)." (`frame/design.md` *Removes*)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
