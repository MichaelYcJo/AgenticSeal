# Routing: 1797547200-the-specifications-links-move-to-aicd

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/2017-the-specifications-links-move-to-aicd |

Answered 2026-12-18 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-18 for the milestone titled `release: 0.63.1`, which holds the last part of #2017: the move of the specification's links. In the same batch the owner answered that `README.ko.md` quotes the line and the tagline in the Korean words of `spec/aicd.ko.md`. The issue's body holds both answers under *Decided in the batch of 2026-12-18*. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `the session`**: the issue fixes the change. Its *Done when* names each place, every link to the specification's file, its repository and its site, and what stands there after, the AICD name of each, and the owner's answer fixes the Korean quote. No approach other than the rename meets those words.
- **Implementation `the session`**: the plan holds one phase, which the orchestrator holds beside the run, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**, with the default of three rounds: the change edits text a person reads and a value of `.claude-plugin/plugin.json`, and it rewrites what the case `tests/text/test_the_plugin_names_the_method_aicd.py#test_a_readme_quotes_the_line_and_the_tagline` asserts of `README.ko.md`, taking the English quote out of it. A change that narrows an existing test keeps the default of three and never goes `straight to the PR`, as the **Review** bullet states.
- **One work item**: the link move is what remains of #2017, so its pull request says `Closes #2017`.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release holds no other work item.
