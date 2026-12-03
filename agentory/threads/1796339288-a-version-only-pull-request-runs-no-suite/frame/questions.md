# Questions for the planner: a version-only pull request into a release branch runs no suite (#1822)

The issue left two judgments open that the tree answered:

- How a workflow learns that a pull request into a release branch changes `.claude-plugin/plugin.json` alone: `plan.md` *Alternatives considered* A1 and A7.
- How a skipped leg reads to a required check: `frame/design.md` *Grounding* G2 and G5.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | When are the runs on the real path of `plan.md` *Phases* taken? Each needs GitHub Actions on a pull request whose base already holds the new `test.yml`. Before this item's pull request opens, only a branch pushed under `release/` gives such a base, and a push there starts `.github/workflows/label-merged-on-release-branch.yml`, which writes labels to issues. That is an act that leaves the machine. The framer's environment runs no workflow and pushes nothing, so neither the tree nor a probe answers it. | a person | (a) The orchestrator reads *Done when* 2 on this item's own pull request before it merges it, *Done when* 1 on the release's version-move pull request, and *Done when* 3 on the release pull request. Until then the case reading `test.yml` in the tree holds each, and a wrong result is repaired by a pull request into the release branch before the release pull request merges. (b) The orchestrator pushes a probe branch under `release/` from this item's head and opens a pull request into it that changes `plugin.json` alone, before this item's pull request opens. That reads *Done when* 1 before the merge, at the cost of the label workflow's run on the probe's push and a branch and a pull request to remove. | (a) | open |
