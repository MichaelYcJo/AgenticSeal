# Closing memo: 1796161678-a-merge-after-the-inspection-lapses-it

## Not verified

| Item | Who must answer |
|---|---|
| closed the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | answered: this work item's `trail/gate.md`, written by `agentic gate --record` only on a passing run, records the `Broad gate` command's run at `7e78459ba` against `27192b579` |
| closed *Done when* 1 for `agentic pr-merge` with the real `gh` (`frame/design.md` S6). Phase 1 holds it by `tests/skills/test_pr_merge.py` `Test_main::test_refuses_a_merge_resolved_by_hand_after_the_inspection`, whose `gh` is the module's stand-in. The run needs this work item's own open pull request, which no machine of the run has before the pull request opens: from a clone of the branch under a scratch directory, at an unpushed commit that merges a conflicting base by hand after the cleared inspection, `agentic pr-merge <N>` exits 1 and names both that HEAD is not the pull request's head and that the inspection has lapsed (`frame/questions.md` Q2) | answered: run on 2026-12-02 from a `--no-local` clone of the branch under the scratch directory, with `origin` set to the GitHub repository and the real `gh`. In it, `origin/release/next` was moved locally to a probe commit `d14a238d` that edits a line of `hooks/ask-under-automation.py` the branch changed, and the branch was reset to the cleared inspection's commit `8366fc6b3` and merged it, resolving the conflict by hand, as the unpushed merge `28d16ae2`. `bin/agentic pr-merge 1765` exited 1, printed `not merged`, and named both refusals: this checkout's HEAD `28d16ae2` is not the pull request's head `11252fc61`, and the inspection has lapsed because merge `28d16ae2` changed `hooks/ask-under-automation.py` in its resolution. `gh pr view 1765` read the pull request `OPEN` at head `11252fc61` after the run (executed) |

## Not done

nothing
