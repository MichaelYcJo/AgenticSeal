# Closing memo: 1796161678-a-merge-after-the-inspection-lapses-it

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, once the review rounds settle |
| *Done when* 1 for `agentic pr-merge` with the real `gh` (`frame/design.md` S6). Phase 1 holds it by `tests/skills/test_pr_merge.py` `Test_main::test_refuses_a_merge_resolved_by_hand_after_the_inspection`, whose `gh` is the module's stand-in. The run needs this work item's own open pull request, which no machine of the run has before the pull request opens: from a clone of the branch under a scratch directory, at an unpushed commit that merges a conflicting base by hand after the cleared inspection, `agentic pr-merge <N>` exits 1 and names both that HEAD is not the pull request's head and that the inspection has lapsed (`frame/questions.md` Q2) | the orchestrator, once the pull request opens, as `frame/questions.md` Q2's default lets it, and as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states for a run on the real path it takes |

## Not done

nothing
