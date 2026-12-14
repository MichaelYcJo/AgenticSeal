# Closing memo: policy documents state the old rule until the settle (#1970)

## Not verified

| Item | Who must answer |
|---|---|
| The broad run (the full suite, the repository-wide lint and the typecheck) at the tip of phase 1 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The broad run (the full suite, the repository-wide lint and the typecheck) at the tip of phase 2 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| What a builder does under the rule: the rule's first application by a builder, which the later act of the first build of a work item whose design holds an operation applies first, under the release that carries this work. The reading that holds the rule before the merge, the cases that read `skills/implement/SKILL.md`, `skills/settle/SKILL.md` and `skills/settle/rule-changes.md`, passed | the builder of that work item, whose round reads its diff against the design's operations |

## Not done

Nothing within reach was left. The operations of the designs built before this rule are left to the next settle, as `frame/design.md` *Scope* states, and the cases for them are the existing ones of `tests/skills/test_settle.py`. `changelog.md` is written in this phase.
