# Closing memo: 1796618525-the-path-list-holds-one-short-line-per-step

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; only the narrow suites of phase 1's cell ran, and they passed | the orchestrator, who takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 2; only the narrow suites of phase 2's cell ran at `1ce0123ac`, and they passed, with `uvx ruff check` and `uvx ruff format --check` over `lib`, `skills`, `tests` and `evals` | the orchestrator, who takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The Linux and Windows legs of the suite for `lib/questions.py`, `lib/frame_parts.py`, `pr_body.py` and `run_path.py`, which read text and ask git for a commit's diff | CI at the pull request |
| The policy documents `docs/forms/the-inspection.md`, `docs/running/what-a-script-gates.md` and `docs/running/the-run.md`, which still state the whole copy and the form of a `Status` cell: `frame/design.md` *Rule changes* items 1 to 5 state their new text, and no file under `docs/` is in this diff (*Scope* item 11) | the settle after the release, which writes each section as its group's latest decision |

## Not done

Nothing of phase 2's *Delivers* cell is left. The list a person reads in `agentic path` and in the body for a phase, a judgment and a withheld inspection's reason is still the writer's one cell, whole, as `frame/questions.md` Q1 asks and its default keeps; a short form for those steps is a later issue if the owner answers Q1 that way.
