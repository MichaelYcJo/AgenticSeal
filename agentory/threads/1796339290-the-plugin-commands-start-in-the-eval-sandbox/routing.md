# Routing: 1796339290-the-plugin-commands-start-in-the-eval-sandbox

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1816-pyenv-python-cannot-start-in-the-eval-sandbox |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that opened milestone `release: 0.50.3` (#1822, #1804, #1816, #1685, #1730 and #1598). The same batch approved the number 0.50.3. The orchestrator chose that #1822, #1804, #1816, #1685 and #1730 run side by side, since each changes files no other of them changes, and that #1598 starts once #1730 has merged; the milestone's description states that order. The version moves at the end of the release in a pull request of its own, so this item carries no move. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue leaves a design choice open: a shim that lets the plugin's commands start inside the sandbox, as `evals/scripts/noninferiority.py#write_git_shim` does for `git`, or a refusal of the side before it spends anything, naming the library. The change alters what `noninferiority.py run` does, a command's output.
- **Implementation, crafter.** Four other work items run beside this one, so the orchestrator keeps no build in its own context.
- **Review, through the review chain.** The change is not small by `skills/implement/orchestration.md` *A small change*: either answer changes what a run starts with or refuses, which the side's later sessions read.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.

The issue is a fix of the eval harness and adds no case, baseline or judge to the behaviour suite; its *Done when* lets a refusal before the first session stand, which a case shows without a paid eval run.
