Closes #1822

- "Which prefix the pull request's title takes: `perf:`." (`frame/plan.md` *Judgments of the run*)
- "A version-only pull request into a release branch ran five `pytest` legs whose tree the release pull request reads again, and the change stops that duplicate run without changing what any check decides on the release." (`frame/plan.md` *Judgments of the run*)
- "When are the runs on the real path of `plan.md` *Phases* taken? Each needs GitHub Actions on a pull request whose base already holds the new `test.yml`." (`frame/questions.md` Q1)
- "(a) The orchestrator reads *Done when* 2 on this item's own pull request before it merges it, *Done when* 1 on the release's version-move pull request, and *Done when* 3 on the release pull request. Until then the case reading `test.yml` in the tree holds each, and a wrong result is repaired by a pull request into the release branch before the release pull request merges." (`frame/questions.md` Q1, the default until answered)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
