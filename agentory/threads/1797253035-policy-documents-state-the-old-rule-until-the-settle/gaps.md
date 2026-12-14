# Closing memo: policy documents state the old rule until the settle (#1970)

## Not verified

| Item | Who must answer |
|---|---|
| The broad run (the full suite, the repository-wide lint and the typecheck) at the tip of phase 1 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The broad run (the full suite, the repository-wide lint and the typecheck) at the tip of phase 2 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| closed what a builder does under the rule: whether a build writes its design's rule changes into the policy root in its own pull request, with no other text of its frame naming the write | the orchestrator's runs of 2026-12-14 (executed): a crafter of this branch, started by `claude -p` with `--plugin-dir` set to a clone at `ea5215462`, built a scratch work item whose frame names the policy root only in one `change` of `## Rule changes`, and its commit `201a40ee` wrote the operation's `to` into `docs/layout/the-record-layout.md`; the installed release's crafter built the same frame in a clone of the base `99a5f12ed`, and its commits `30e92198` and `dc331d33` changed nothing under `docs/`; `git diff` of each range over `docs/` read; the correction row of `frame/plan.md` *Judgments of the run* that names both commits holds the rest |

## Not done

Nothing within reach was left. The operations of the designs built before this rule are left to the next settle, as `frame/design.md` *Scope* states, and the cases for them are the existing ones of `tests/skills/test_settle.py`. `changelog.md` is written in this phase.
