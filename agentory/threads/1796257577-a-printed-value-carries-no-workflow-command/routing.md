# Routing: 1796257577-a-printed-value-carries-no-workflow-command

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1770-a-printed-value-can-carry-a-workflow-command-after-a-line-break |

Answered 2026-12-03 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-03, in the one batch for the request that names #1778, #1770, #1732, #1584 and #1546. The same batch approved the release's number, 0.50.0, on 2026-12-03, from the prefixes `fix:` of #1778, #1770 and #1732 and `feat:` of #1584 and #1546 against the 0.49.0 that `main`'s `.claude-plugin/plugin.json` held that day. The owner asked on 2026-12-03 that the run's crafters run on Sonnet, and that a Fable framer be put to the owner before it runs; this item's framer runs on Opus. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue leaves open which steps print values they do not control and whether a wrapper such as `::stop-commands::` or a rule for new steps answers it, and the class reaches the workflows of `.github/workflows/` and the workflow `templates/setup/hygiene.yml` ships to every repository that installs the plugin's checks.
- **Implementation, crafter.** The build follows the frame's list of steps; the orchestrator does not hold it while it runs the request.
- **Review, through the review chain.** The change reaches several workflow steps and what a check prints, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
- **Order.** This item follows #1778, merged into the release branch before this one was branched. The version moves at the end of the release in a pull request of its own, so this item carries no move.
