# Routing: 1797678595-orchestration-md-cut-by-step

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/2032-orchestration-md-cut-by-step |

Answered 2026-12-19 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-19 for the milestone titled `release: 0.63.3`, which holds #2034, #2033 and this issue, #2032. In the same batch the owner approved 0.63.3 as the release's number, read from the three issues' `perf:` prefixes, and chose a Fable framer for this issue and Opus for the others. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Fable: the issue asks that `skills/implement/orchestration.md` be cut by the step that opens each part, and leaves open which sections each step needs, which supporting files they move to and what text moves to a docstring or a person's document. Those choices differ in what each party opens at each step, so more than one approach meets the issue's words.
- **Implementation `crafter`**: the frame drawn before the first edit holds four phases, each moving parts of the two files and the citations of them across the tree, built and verified before the next, which the orchestrator judges more than it can hold beside the release's other two items, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**, with the default of three rounds: the change moves and splits text that agents read and that other files cite by file and heading, which is the document-level form of a change that moves, splits or reconnects the calls between modules, so it keeps the default of three, as the **Review** bullet states.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release's other items are #2034, built first because every later pull request's broad gate runs the suite it shortens, and #2033, a measurement routed `direct`. The order the items merge in is the plans' *Overlap with the release*, as `skills/implement/merge-order.md` states.
