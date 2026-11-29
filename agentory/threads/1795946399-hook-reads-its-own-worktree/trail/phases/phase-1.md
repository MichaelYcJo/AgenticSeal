# Phase 1: 1795946399-hook-reads-its-own-worktree

## What this phase found

**The frame holds against the tree at `cad9a240`.** `lib/routing.py#open_declarations` read `git worktree list --porcelain` and every listed worktree's root, and `hooks/ask-under-automation.py#main` was its one caller, as design *Data & interfaces* says.

**Departure: the hook's dedupe of a work item across worktrees' copies goes, with its case.** One worktree's root holds one copy of each work item, so `main` no longer keeps a list of the items it has seen, and `tests/hooks/test_ask_under_automation.py` `test_refuses_naming_a_work_item_once_whatever_worktrees_hold_copies` pinned a reading no code makes now. The row stands in design *Removes*.

**Departure: `own_declarations` splits git's answer with `split("\n")`, not `splitlines`.** The census of `tests/lib/test_routing.py` `test_census` refused `.splitlines(` in `lib/routing.py`, and git's two lines hold no character other than `\n` that ends a line.

**Seen red** (executed).

- S1's case, `Test_main.test_accepts_a_call_from_a_worktree_another_runs_automation_from`, failed against `cad9a240`'s hook: the call from the main checkout printed the deny object.
- `Test_own_declarations.test_refuses_a_linked_worktrees_declaration_from_the_main_checkout` and `test_reads_a_local_root_by_the_calling_worktrees_branch` failed against `cad9a240`'s `open_declarations`, run with the reader's old name in the two cases: each answered the linked worktree's declaration from the main checkout.
- `test_reads_the_worktree_a_subdirectory_stands_in`: `agentic mutate lib/routing.py --replace 'top = os.path.normpath(lines[0])' 'top = cwd' --tests "bin/test tests/lib/test_routing.py -q -p no:xdist -k test_reads_the_worktree_a_subdirectory_stands_in"` printed `red: the cases failed against the mutation (exit 1)`.
- `test_refuses_a_detached_head` pins the outcome and not the `BRANCH_REF` guard: `agentic mutate lib/routing.py --replace 'if len(lines) < 2 or not lines[1].startswith(BRANCH_REF):' 'if len(lines) < 2:' --tests "bin/test tests/lib/test_routing.py -q -p no:xdist -k test_refuses_a_detached_head"` printed `SURVIVED`. Without the guard, a detached `HEAD`'s line `HEAD` slices to the empty branch, which no declaration names, so the answer is `[]` either way. The guard stays, since it states which line is a branch rather than leaning on that slice.

**Verified by** (executed, at the tree this phase commits): `uv run --no-project tests/run_tests.py -q tests/lib/test_routing.py tests/hooks tests/behaviour tests/text` passed but for `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for this work item's `gaps.md`, written in this phase's commit; `uvx ruff check` and `uvx ruff format --check` on the changed Python files exited 0.

**The version moves** to the version the release branch's name gives, in this commit, which adds `changelog.md` (plan *Operational impact*).
