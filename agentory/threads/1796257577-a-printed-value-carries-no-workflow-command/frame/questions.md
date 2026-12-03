# Questions for the planner: a printed value carries no workflow command (#1770)

The issue left these judgments open, and the tree, the runner's source or a probe answered each. Their grounds stand where each line points, and nobody reopens them here:

- Which steps print a value they do not control: every `run:` step but those the table marks exempt (`frame/design.md` *Grounding* G3 and G5, and the table under *Scope*).
- Whether a wrapper or a rule for new steps answers it: both, the wrapper and a census that holds every step to it (`frame/plan.md` *Alternatives considered*, A1 to A8 and A17 to A19).
- What `::stop-commands::` reaches: both of the runner's spellings, one step, and the two streams of that step's process read in no fixed order (`frame/design.md` *Grounding* G1 and G2, and `frame/plan.md` *Alternatives considered*, A9).
- Whether GitHub's hosted runner leaves a command inside the stop unread: a probe the orchestrator dispatches on this branch answers it (`frame/design.md` *Scope* item 11 and S14, and `frame/plan.md` *Alternatives considered*, A24 and A25).
- Whether this work answers #1740's row on the escape: the same probe queues a notice holding `%` (`frame/design.md` *Scope* items 11 and 12).
- Whether a `docs/` rule changes: no (`frame/design.md` *Rule changes*).
- The order beside the release's other work items: `frame/plan.md` *Overlap with the release*.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Do the release's own `publish-release` and `close-issues-on-release` runs pass with their steps wrapped, the tag, the note, the mark and the `dist` commit made as before? Those runs start when the release's pull request merges into `main`, after this work item's run has ended, so no party of the run reads them. | a person | **Yes**: nothing changes. **No**: the failing step names what the wrapper broke there, and a fix goes into the next release. | The cases of S3, S9 and S12, the pull request's own `hygiene` and `tests` runs, and the `label-merged-on-release-branch` run its merge into the release branch starts, stand for those workflows, and the work ships. | open |
| Q2 | Do the pull request's own `hygiene` and `tests` runs show the stop line and the resume line of each wrapped step with the token as `***`, each step's verdict the one its command gave, and does the `label-merged-on-release-branch` run that its merge into the release branch starts pass with its step wrapped? The first two start only on the pull request's event and the last only on the push into the release branch, after the inspection, so no party of the run reads them before the verdict. | a person | **Yes**: nothing changes. **No**: the failing step names what the wrapper broke there, and a fix follows on the release branch before the release's pull request. | The dispatched `tests` runs 47008335915 (the probe of S14) and 47011021755 (every job, the Windows legs among them) stand for them, and the pull request merges once `agentic pr-wait` reads its checks green. | open |
