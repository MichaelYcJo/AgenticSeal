# Routing: 1797483780-ci-reads-the-bases-changes-as-the-branchs

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/2013-ci-reads-the-bases-changes-as-the-branchs |

Answered 2026-12-17 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-17 for the milestone titled `release: 0.63.0`, which holds #2013 and step 2 of #2017. In the same batch the owner answered that #2013 is built first and #2017 after it, and that every framer of the run is Opus. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Opus: the issue reports a symptom seen in Owlery's copy of the check and says that whether the plugin's own `chain_check.py` reads a base change through HEAD under this checkout is unverified. Its *Done when* makes the change conditional on that reading, so the issue does not fix the change: the answers differ in whether `templates/setup/hygiene.yml` and `.github/workflows/hygiene.yml` change at all, and in the cases that fail.
- **Implementation `the session`**: the change the issue names, where one is owed, is a checkout `ref:` and a case, which is expected to be one phase the orchestrator holds beside the run, as the **Implementation** bullet weighs it. Where the frame holds more than one phase that the orchestrator judges more than it can hold, the route is raised to `crafter`.
- **Review `through the review chain`**: the change touches a workflow that runs the pull request's checks, a format another program reads, so the second judged clause of *A small change* does not hold. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release's other work item, step 2 of #2017, merges after this one, as the owner answered.
