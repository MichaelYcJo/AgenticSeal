# Routing: 1796882739-headless-run-stops-after-first-spawn

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1927-headless-run-stops-after-first-spawn |

Answered 2026-12-10 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-10, for every issue of the milestone titled `release: 0.56.0`. In the same batch the owner set the framer's model to Opus, the order (#1927 first, then #1924, #1923 and #1929 side by side), asked that each issue take the lightest route it allows with the reason written here, and asked to be asked before the re-measurement of #1922's benchmark runs, because it is costly. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1927's Asked 2 leaves the design open: a text rule, a `Stop` hook that refuses the stop while a spawned agent of the run is live, or the command that drives a headless run. The weighing against concrete failure cases is the framer's work the benchmark found pays (#1922, owlery#1130).
- **Implementation `the session`**: the change is expected to be one hook or one text rule with its cases, a diff that fits the orchestrator's context, so no crafter is spawned for it.
- **Review `through the review chain`**: the change alters when a session may end its turn, and a defect in a hook stops every session that runs it, so it is not small by `skills/implement/orchestration.md` *A small change* (its second judged clause where the hook reads a stored file, and its counted clause where the hook and its registration are two files). One round is the expected cost.
- **The measurement of *Done when***: one headless run of a work item on an Owlery issue is not taken inside this work item. The owner gave it to the re-measurement of #1922 on 2026-12-10, answering the orchestrator's question put after the inspection at `1715e6e95` withheld on it: that re-measurement runs headless on Owlery issues with the release's other changes in place, so it shows this run. It stays a row of `gaps.md` `## Not verified` whose answerer is the owner, and the issue closes when the release reaches `main` after that measurement.
- **Merge order**: this item merges first in the release; the three others start after it lands.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
