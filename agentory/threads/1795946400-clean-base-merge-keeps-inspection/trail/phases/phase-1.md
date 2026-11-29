# Phase 1: 1795946400-clean-base-merge-keeps-inspection

## What this phase found

**The frame holds against the tree at `624fdaa2`, except for how `--base` is resolved.** `pr_body.py#main` passed no base to `inspection_mark` or `compared`, and `_cleared_at_head` read the inspection's own `target:` base where none was given, as design G4 says.

**Departure: `agentic pr-body --base` takes a revision git resolves, and does not load `skills/verify/scripts/broad_gate.py#resolve_base` (design G13, *Scope* item 1).** With the gate's module loaded from `pr_body.py`, `tests/behaviour/test_every_entry_point_runs_at_the_floor.py::test_what_runs_before_any_floor_is_linted_at_the_floor` refused thirteen modules the gate reaches, among them `skills/verify/scripts/broad_gate.py` and `skills/implement/scripts/agentic.py`, as run before any floor is checked and not held at the floor in `ruff.toml`. Holding them there would put a constraint on every one of them for one spelling. The value is passed to `_cleared_at_head`, which resolves it with `git rev-parse --verify` as it resolves the inspection's own base, and names a base it cannot resolve with `BASE_UNSEEN`, writing no mark. The orchestrator gives `agentic pr-body --base` the ref `agentic gate` resolved its `--base` to, which `skills/code-review/gate-to-pull-request.md` names; a bare branch name resolves to the local branch here.

**Seen red** (executed). `tests/skills/test_pr_body.py` `Test_main.test_keeps_the_mark_across_a_clean_merge_of_a_moved_base`:

- `agentic mutate skills/code-review/scripts/pr_body.py --replace '    mark, note = inspection_mark(args.item, root, base=base)' '    mark, note = inspection_mark(args.item, root)' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k test_keeps_the_mark_across_a_clean_merge_of_a_moved_base"` printed `red: the cases failed against the mutation (exit 1)`: the written body carried no mark.
- The same command with `compared(args.item, _body(args.body), root, base=base)` replaced by `compared(args.item, _body(args.body), root)` printed `red`, and `--check` refused the body's line 5 for the mark the records then do not give.

**Verified by** (executed, at the tree this phase commits): `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/lib/test_closing.py tests/evals/test_rule_cases.py tests/text tests/behaviour -q` passed but for `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for this work item's `gaps.md`, written in this phase's commit; `uvx ruff check` and `uvx ruff format --check` over `pr_body.py` and `tests/skills/test_pr_body.py` exited 0.
