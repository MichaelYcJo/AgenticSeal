# Questions for the planner: a printed value carries no workflow command (#1770)

The issue left these judgments open, and the tree, the runner's source or a probe answered each. Their grounds stand where each line points, and nobody reopens them here:

- Which steps print a value they do not control: every `run:` step but those the table marks exempt (`frame/design.md` *Grounding* G3 and G5, and the table under *Scope*).
- Whether a wrapper or a rule for new steps answers it: both, the wrapper and a census that holds every step to it (`frame/plan.md` *Alternatives considered*, A1 to A8 and A17 to A19).
- What `::stop-commands::` reaches: both of the runner's spellings, one step, and the two streams of that step's process read in no fixed order (`frame/design.md` *Grounding* G1 and G2, and `frame/plan.md` *Alternatives considered*, A9).
- Whether this work makes a step print a line that answers #1740's row on the escape: no (`frame/design.md` *Scope* item 11), and the run that would answer it is named in `frame/plan.md` *Phases*, phase 2.
- Whether a `docs/` rule changes: no (`frame/design.md` *Rule changes*).
- The order beside the release's other work items: `frame/plan.md` *Overlap with the release*.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | On GitHub's hosted runner, is a workflow command that a value forms between the wrapper's stop line and its resume line left unread, in both of the runner's spellings (`::<command>::` at a line's start, `##[<command>]` anywhere in a line), with the command's stderr joined to its stdout as H1 states? The answer needs a run on GitHub's runner whose output carries such a value. This branch should carry no such value in its tree, its commits or its pull request's body, and no machine of the run can start a hosted runner. | a person | **Yes**: the defence holds as `frame/design.md` *Grounding* G1 and G2 read it, and nothing changes. **No**: the stop does not hold where the runner's source says it does, the wrapper of H1 does not answer the class, and the work goes back to the framer. | The runner's source at `ff017d183d7d82cef4a14b47d293e61c0b488775` (G1, G2) stands, and the work ships. | open |
| Q2 | Do the release's own `publish-release` and `close-issues-on-release` runs pass with their steps wrapped, the tag, the note, the mark and the `dist` commit made as before? Those runs start when the release's pull request merges into `main`, after this work item's run has ended, so no party of the run reads them. | a person | **Yes**: nothing changes. **No**: the failing step names what the wrapper broke there, and a fix goes into the next release. | The cases of S3, S9 and S12, the pull request's own `hygiene` and `tests` runs, and the `label-merged-on-release-branch` run its merge into the release branch starts, stand for those workflows, and the work ships. | open |
