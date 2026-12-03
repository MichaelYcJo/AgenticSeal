# Routing: 1796255375-two-values-files-of-one-moment

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1778-two-values-files-of-one-moment-lose-their-order |

Answered 2026-12-03 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-03, in the one batch for the request that names #1778, #1770, #1732, #1584 and #1546. The same batch approved the release's number, 0.50.0, on 2026-12-03, from the prefixes `fix:` of #1778, #1770 and #1732 and `feat:` of #1584 and #1546 against the 0.49.0 that `main`'s `.claude-plugin/plugin.json` held that day. The owner left the order to the orchestrator, which takes this item first: its case fails a Windows leg on a first run in about three of four runs, as the issue's comments of 2026-12-02 record, and every later item of the request runs that leg. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue's second *Asked* item leaves a decision open, whether two values files of one key may share a moment in `skills/verify/scripts/stamp.py`, and the probe in the issue's comment of 2026-12-02 proposes an answer whose frame stayed in a scratch clone. The change alters which values file the module reads as a work item's stamp, behaviour a check acts on, so it takes a frame before the build (`skills/implement/orchestration.md` *Orchestrator: when a work item is required*).
- **Implementation, crafter.** The repository owner asked on 2026-12-03, before the build, that the run's crafters run on Sonnet rather than the orchestrator building; the orchestrator spawns this work item's crafter on Sonnet, and `frame/plan.md` *Judgments of the run* holds the change from the row first written.
- **Review, straight to the PR.** The expected change is small by `skills/implement/orchestration.md` *A small change*: one file outside the tests and fewer than 50 lines; a case forced to an equal clock holds the changed behaviour; and the name form `<moment>-<key>.json` that older copies of the plugin match stays as it is, so no format another program reads changes. Where the diff reaches past those grounds, the route is raised to the review chain.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
- **Order.** This item merges first of the request's items. The version moves at the end of the release in a pull request of its own, so this item carries no move.
