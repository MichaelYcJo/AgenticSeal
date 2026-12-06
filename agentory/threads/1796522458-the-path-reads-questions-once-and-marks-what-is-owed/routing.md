# Routing: 1796522458-the-path-reads-questions-once-and-marks-what-is-owed

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1844-the-path-reads-questions-once-and-marks-what-is-owed |

Answered 2026-12-06 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-06, in the one batch for the request that runs milestone `release: 0.51.3` (#1844, #1845 and #1846). In the same batch the owner chose that the framer runs on the session's model, Opus 5.5, and that the settle of the released work items runs as a request of its own after this release, not in this run. The milestone was open, so the batch proposed no release number. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **One work item for the three issues.** #1844 asks that `agentic path` and `agentic pr-body` read the lines of a `frame/questions.md` table through one reader, #1845 asks that `agentic path` mark as in progress the step a withheld inspection's repair owes next, and #1846 asks for a case that holds each path of `agentic path`'s step ordering and anchoring. All three change `skills/code-review/scripts/run_path.py` and its cases, and the owner opened the milestone on the proposal that they go as one work item with #1844 first. Three work items would each pay a broad run, an inspection and a pull request for parts that share one file and one test set. The work item finishes all three issues.
- **Planning, framer.** #1844 leaves open whether the two commands share one reader or keep two on stated grounds, and where that reader stands; #1845 leaves open how `flow` reads what a repair owes from `chain_check.py`'s records arm.
- **Implementation, crafter.** The change rewrites what two commands read and adds the cases #1846 asks for; the orchestrator keeps no build in its own context.
- **Review, through the review chain.** The change alters which question rows `agentic pr-body` quotes in the body that `chain_check.py`'s body arm composes again in every repository that installs the plugin, a format another program reads, and it changes more than one file outside its tests, so it is no small change by `skills/implement/orchestration.md` *A small change*.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3. The base is the release branch. This item is the release's only work item, and it carries no version move: the version moves in the release's last pull request, as `docs/releasing/branch-and-release.md` states.
