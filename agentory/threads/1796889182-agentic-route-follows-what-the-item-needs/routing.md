# Routing: 1796889182-agentic-route-follows-what-the-item-needs

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1929-agentic-route-follows-what-the-item-needs |

Answered 2026-12-10 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-10, for every issue of the milestone titled `release: 0.56.0`. In the same batch the owner set the framer's model to Opus, the order (#1927 first, then #1924, #1923 and #1929 side by side), asked that each issue take the lightest route it allows with the reason written here, and asked to be asked before the re-measurement of #1922's benchmark runs, because it is costly. #1927 merged into the release branch on 2026-12-10 as #1932. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Fable: the owner said on 2026-12-10, after the batch, that a design that is core or important goes to a Fable framer, and this one changes a rule every later run is held by. #1929 asks to rewrite the route's criteria in `skills/implement/orchestration.md` *Under agentic* and *A small change*, whose wording is open, and *A small change* is cited by `skills/code-review/scripts/chain_check.py`, `lib/small_change.py` and the inspector, so the rule stands in more than one document.
- **Implementation `the session`**: the change is the criteria's text and the readers that cite it, with their cases; the orchestrator builds it where the frame's diff fits its context, and raises the route to a crafter where it does not.
- **Review `through the review chain`**: the change alters how every later run is routed, text an agent acts on across more than one file, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **The benchmark run of *Done when***: #1922's comment *The plan after the benchmark* of 2026-12-10, the owner's plan for this milestone, places the re-measurement as stage 3, the gate of 0.56.0, after the three stage-2 issues, "this issue's benchmark on `release/next` through `--plugin-dir`". So the *Done when* item that runs #1922's benchmark again is taken by that re-measurement and not inside this work item; it stays a row of `gaps.md` `## Not verified` whose answerer is the owner, who is asked before it runs.
- **Merge order**: #1924, #1923 and #1929 run side by side; the order they merge in is the one their plans' *Overlap with the release* state, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
- **Rounds, by the criteria this work writes**: the change removes an existing case, `## Removes` row 5, so it keeps the default of three finding rounds and not one review.
