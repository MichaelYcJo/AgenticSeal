# Routing: 1797469223-the-readers-take-the-aicd-spellings

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/2017-the-readers-take-the-aicd-spellings |

Answered 2026-12-17 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-17 for #2017. In the same batch the owner approved the milestone titled `release: 0.62.0` and answered that this run builds step 1 of #2017 only, the readers; step 2, the writers and the method's name in the skills, agents, templates and README, waits for a release that carries step 1 and is asked again then. The issue's body holds that answer under *Decided in the batch of 2026-12-17*. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Opus: the issue names the readers as a class, "every script and check that reads a trailer or a block", and leaves open which units read them, how each accepts the second spelling, and whether a check that names a line by its spelling names the new one. The approaches differ in which records a check reads and in the cases that fail.
- **Implementation `crafter`**, Sonnet: the readers stand in several modules, among them `lib/fields.py`, `skills/code-review/scripts/chain_check.py`, `skills/settle/scripts/settle.py`, `skills/settle/scripts/no_item_commits.py` and `skills/implement/scripts/agentic.py`, each with its own cases, so the plan is expected to hold more than one phase, each built and verified before the next, which is more than the orchestrator holds beside the run, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**: the change alters gate and check scripts and text an agent reads, so the issue does not fix the change and it is not small by *A small change*. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **One work item**: step 1 is the whole of what this run builds, and its pull request says `Part of #2017`, because step 2 finishes the issue.
- **The issue as rewritten on 2026-12-17**: after the batch, the issue's body was rewritten. It now says the specification names none of the spellings, so #2017 decides them; it widens step 2 with the specification's line and tagline and the move of `docs/method/iadd.md` to `docs/method/aicd.md`; and it adds a *Done when* line moving every link from `spec/iadd.md` to `spec/aicd.md` once MichaelYcJo/iadd-workflows#19 renames the file. Step 1's line is unchanged, so this item's scope stands. The link line is not built here: `gh issue view 19 -R MichaelYcJo/iadd-workflows` read the issue open on 2026-12-17, and `gh api repos/MichaelYcJo/aicd-workflows/contents/spec` answered 404, so no `spec/aicd.md` stands to link to yet.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
