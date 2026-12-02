Closes #1743
Closes #1771

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "The tree already asked the pull request body to carry what a change removes and what a deployer must not miss, and the orchestrator chose by hand which sentences of the records to quote into `pr.md` before the first round, so the body left out what the records held and every round spent itself on that copy; the change has `agentic pr-body` copy the two frame sections and has `pr.md` written once, after the rounds, which corrects how the body met a rule the tree stated rather than giving a user something new to use." (`frame/plan.md` *Judgments of the run*)
- "Which of #1743's options does the work build, and which party reads the pull request body's first part before a merge? The tree cannot answer it and no probe can: it is the owner's choice of how the process works, and the owner asked for a recommendation and chose none in words (#1743's comment of 2026-12-02, `frame/design.md` *Grounding* G1)." (`frame/questions.md` Q1)
- "Option 2, with the inspector reading `pr.md`. The run builds it on the orchestrator's recommendation, and an answer at the pull request can still change it." (`frame/questions.md` Q1)
- "Does the body arm of the pull request check, run on GitHub's runner with the pull request's event payload, pass this work item's pull request, whose body holds the two frame sections (`frame/design.md` S7)? No probe can answer it before the pull request opens: the run needs GitHub's runner and its payload, a platform that no machine of the run has, and the payload exists only once the pull request is open, after `agentic gate --preflight`. The person is the owner, who reads the pull request's checks before the release merges into `main`." (`frame/questions.md` Q2)
- "The run takes no such run before the preflight. The orchestrator's `agentic pr-wait <N>` at the open pull request, which reads that check among the others at HEAD, and `agentic pr-merge`'s refusal to merge where a check fails, stand in for it." (`frame/questions.md` Q2)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
