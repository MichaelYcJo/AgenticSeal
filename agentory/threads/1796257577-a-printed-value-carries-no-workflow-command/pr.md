Closes #1770

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "A value a workflow step printed could be read by GitHub's runner as a workflow command, which is behaviour that was wrong; the branch makes every step that prints such a value run it between a stop and a resume line. A wrong behaviour corrected takes `fix:` by the table of `skills/commit-pr-convention/SKILL.md`, the prefix #1770 carries" (`frame/plan.md` *Judgments of the run*)
- "Do the release's own `publish-release` and `close-issues-on-release` runs pass with their steps wrapped, the tag, the note, the mark and the `dist` commit made as before? Those runs start when the release's pull request merges into `main`, after this work item's run has ended, so no party of the run reads them." (`frame/questions.md` Q1)
- "The cases of S3, S9 and S12, the pull request's own `hygiene` and `tests` runs, and the `label-merged-on-release-branch` run its merge into the release branch starts, stand for those workflows, and the work ships." (`frame/questions.md` Q1)
- "Do the pull request's own `hygiene` and `tests` runs show the stop line and the resume line of each wrapped step with the token as `***`, each step's verdict the one its command gave, and does the `label-merged-on-release-branch` run that its merge into the release branch starts pass with its step wrapped? The first two start only on the pull request's event and the last only on the push into the release branch, after the inspection, so no party of the run reads them before the verdict." (`frame/questions.md` Q2)
- "The dispatched `tests` runs 47008335915 (the probe of S14) and 47011021755 (every job, the Windows legs among them) stand for them, and the pull request merges once `agentic pr-wait` reads its checks green." (`frame/questions.md` Q2)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
