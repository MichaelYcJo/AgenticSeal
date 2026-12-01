# Routing: 1796136898-proofer-growth-measured-on-one-model

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/1747-proofer-growth-measured-on-one-model |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-01, in the one batch for milestone 138 (#1747, #1749, #1748). The same batch fixed the measurement: every side runs on Sonnet 5.5 with `--runs 2` and `--max-cost-usd 45`, and a side the ceiling cuts short is recorded and the comparison goes on; the issue body carries those answers. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, the session.** The cases pin `claude-opus-5-5` in each `case.yaml` and `evals/scripts/noninferiority.py` `run` hands `claude plugin eval` no model, so the owner's answer can only be kept by one option that `run` passes to the eval. The change has one coordinate and no design choice open, and the rest of the issue is a measurement and its report.
- **Implementation, the session.** The diff is one option in one script and its case, which threatens nothing the orchestrator has to hold.
- **Review, straight to the PR.** The change is small by `skills/implement/orchestration.md` *A small change*: one file outside the tests, well under 50 lines; a case fails with the option taken out; and `--model` is an option `claude plugin eval` already documents, sent only where `run` is given it, so no format another program reads changes, and the saved side's JSON keeps its fields. The measurement's records are the work item's own records.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
