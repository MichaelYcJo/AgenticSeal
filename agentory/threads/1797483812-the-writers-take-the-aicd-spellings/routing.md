# Routing: 1797483812-the-writers-take-the-aicd-spellings

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/2017-the-writers-take-the-aicd-spellings |

Answered 2026-12-17 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-17 for the milestone titled `release: 0.63.0`, which holds #2013 and step 2 of #2017. In the same batch the owner answered that #2013 is built first and #2017 after it, and that every framer of the run is Opus. A second question of the same batch, put once `gh issue view 19 -R MichaelYcJo/iadd-workflows` read that issue open and `gh api repos/MichaelYcJo/iadd-workflows/contents/spec` listed `iadd.md` and `iadd.ko.md` on 2026-12-17, was answered: this item builds all of step 2 but the specification's links, takes the line and the tagline as the owner chose them in MichaelYcJo/iadd-workflows#19, leaves every link at `spec/iadd.md`, and its pull request says `Part of #2017`. The issue's body holds that answer under *Decided in the batches of 2026-12-17*. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Opus: the issue names the writers and the method's name as classes, "the plugin writes the AICD spellings" and "its skills, agents, templates and README name the method AICD", and leaves open which units write each spelling, which mentions of the name are the method's and which are the record's history, and how the root marker `# What IADD keeps in agentory/` and the core's hook header `IADD core from` move, which the release of step 1 left to this item's frame. The approaches differ in what a later reader and a check read.
- **Implementation `crafter`**, Sonnet: the writers and the name stand across scripts, hooks, skills, agents, templates and docs, so the plan is expected to hold more than one phase, each built and verified before the next, which is more than the orchestrator holds beside the run, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**: the change alters what gate and check scripts write and text an agent reads, so the issue does not fix the change and it is not small by *A small change*. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **One work item**: step 2 less the links is what this run builds, and its pull request says `Part of #2017`, because the link move finishes the issue.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. It merges after the release's other work item, #2013, as the owner answered.
