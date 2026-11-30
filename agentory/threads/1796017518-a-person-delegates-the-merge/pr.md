Closes #1682

- "Which prefix the pull request's title takes: `feat:`." (`frame/plan.md` *Judgments of the run*)
- "Question 3 of `skills/implement/routing-question.md`, *the merge*, asks for the delegation." (`frame/design.md` D3)
- "Where the batch reaches no person, the row reads `the person`: a permission is not granted on a default." (`frame/design.md` D3)
- "`agentic pr-merge` reads the row through `lib/routing.py`, and merges only where it reads `the orchestrator` in that one spelling (G2)." (`frame/design.md` D2)
- "A row whose value is neither answer is named as not read, and the command refuses." (`frame/design.md` D2)
- "`agentic pr-merge <N>` runs from a checkout of the work item's branch and merges only where every read below holds." (`frame/design.md` D4)
- "It exits 0 where the merge was made, 1 where a read did not hold, naming each, and 2 where it could not ask or could not read the answer." (`frame/design.md` D4)
- "On exit 1 or 2 it merges nothing by other means, and says in its report which read did not hold; the merge is then the person's, as without the delegation." (`frame/design.md` D5)
- "The command refuses more than it allows: any read it cannot make leaves the merge to the person, as before this work." (`frame/plan.md` *Operational impact*)
- "The limit is named where the rule stands: a merge typed outside the command, such as a bare `gh pr merge`, is held by the rule alone, and no mechanism refuses it." (`frame/design.md` D1)
- "Prompt budget: question 3 adds one question to the batch, once per request whose pull requests go into a branch other than the default branch, in the call question 1 already takes." (`frame/plan.md` *Operational impact*)
- "None of the existing mechanisms can go in return." (`frame/design.md` *Removes*)
- "What the command takes out is a wait, not a mechanism: each work item's hand merge into the release branch, where the person delegated it." (`frame/design.md` *Removes*)
- "Platforms: the command asks `gh` and `git` through `lib/gitcmd.py`; the build runs on macOS, and Linux and Windows run in CI on the pull request." (`frame/plan.md` *Operational impact*)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
