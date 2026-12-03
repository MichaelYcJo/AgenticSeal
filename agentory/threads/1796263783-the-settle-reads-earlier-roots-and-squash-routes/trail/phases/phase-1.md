# Phase 1: 1796263783-the-settle-reads-earlier-roots-and-squash-routes

## What this phase found

**The frame held.** Each coordinate of `frame/design.md` *Grounding* that the build leaned on opened as stated (`skills/settle/scripts/settle.py`, the loader of siblings, `git`'s `--literal-pathspecs`), and no `chosen` row or handover needed a change. Read at `998723313`.

**H1 as built.** `settle.py` holds `removing_commits(root, ref, present)`. It returns the full hash of each removing commit, newest first, before the window, `[]` where none removed a plan, and raises `RuntimeError` with what git said. `earlier_judgments` takes its removing commits from the same `removed_by(deleted_plans(...))`, so the two cannot differ. The arguments are `root`, `ref` and `present`: no `specs`, because the reader now takes the `threads` directory name from `WORK_ITEMS` (`frame/plan.md` *Alternatives considered*, row 14, left to the build). Phase 2's range opens at the first hash it returns. `present` is the set `work_items(records, specs)` gives, as `survey` already holds it.

**Choices taken from the `left to the build` rows.**

- Row 15: one `git log` over the whole history, filtered by the regex `[^/]+/threads/([^/]+)/frame/plan\.md` of `removed_plan_re`, for the deletions, and a second, of the adds, for the release (`adding_plans`). No other form was tried. The whole-history log read 748 kB of adds in 0.05 seconds in this repository.
- Row 18: outside the policy root, the places that stated the change and that the search of `frame/design.md` *Grounding* did not print were the docstring of `test_a_plan_added_where_another_is_deleted_names_its_release`, which named `adding_commits` and the log over `agentory/threads`, and the docstring of `test_a_deleted_plan_where_another_is_added_is_still_read`, which named `earlier_judgments`. Both are rewritten in the commits above. Row 16 and row 17 belong to phase 2.

**A defect of the frame's ground the build met.** With no pathspec the log lists every path of the repository, and the old parser took any field that opens with U+0001 as a commit header. A path of the repository that opens with U+0001 and holds two spaces would be read as a commit. The build reads a header through `COMMIT_FIELD_RE`, which wants the 40 to 64 hex digits of the full hash, and `listed_paths` is the one reader of the log's fields, which `adding_commits` now uses too. `frame/design.md` did not name it, so it is a gap of the frame, filled as above, and `Test_report::test_a_path_opening_with_the_commit_marker_is_no_commit` pins it.

**A unit the frame did not name.** `pull_request_number(subject)` replaces the two places that read `(#N)` of a subject (`adding_commits` and `earlier_judgments`), and now serves `adding_plans` as the third. It moves a rule and adds none.

**Seen red.** Against the tree at `b2774938d`, with only `settle.py` put back, five of the new cases fail: `test_a_plan_removed_under_an_earlier_root_name_is_read` (an `IndexError` on the empty section), `test_a_commit_that_renames_the_root_is_no_removing_commit` (the plan under `iadd/` is not in the section), `test_a_moved_plans_release_is_the_oldest_commit_adding_it_under_any_name`, `test_a_removed_plan_under_an_earlier_name_that_cannot_be_read_is_named`, and `test_removing_commits_lists_each_newest_first_and_none_where_none_removed` (no attribute `removing_commits`). `test_a_plan_moved_between_root_names_whose_directory_stands_is_not_read` passes against the old tree, which never reads `iadd/`, so its red is the mutation below that removes the `present` guard.

**Mutation, `agentic mutate` over `settle.py` at `8f8371339`, six mutants, all red.** The first directory of the regex fixed to `agentory`; the once-only check keyed by the path and not by the work item; the `present` guard replaced by `True`; the oldest add kept by `setdefault` in place of the last write; the header test read loosely; `removed_by` reversed. A first batch of seven at `998723313` left two alive: the loose header, which the case for the U+0001 path then pinned, and `leaf = "threads"` in place of the last directory of `specs`, an equivalent mutant, which the build removed by taking the name from `WORK_ITEMS` and dropping the `specs` argument.

**Runs on the real path.**

- `bin/agentic settle --all-earlier --released-at HEAD` at this repository's top, at `8f8371339`: exit 0, 555 lines that hold `^:seal/threads/`, none that hold `^:iadd/threads/`. The first of them is `235d41ff2^:seal/threads/1794383424-the-gate-ships-a-copy-of-one-workflow/frame/plan.md:54`.
- In a `git clone --no-local` of `/Users/michael/Documents/GitHub/owlery` made in the builder's scratch directory and checked out detached at `33f57033`, from the clone's top: `/Users/michael/Documents/GitHub/AgenticSeal/bin/agentic settle --all-earlier --released-at HEAD`: exit 0, 252 lines that hold `^:seal/threads/`, the first row `02d1bb73^:seal/threads/1795797447-322-workflows-compose-around-iadd/frame/plan.md:78`. The clone's working tree stayed clean (`git status --short` printed nothing), and the source repository was not touched.

**What the run showed beyond the case.** Both runs name many removed plans as `not read`, for a table whose cells hold a `|` in prose. That is the reader's rule for a plan under the standing name too, and not a result of this phase.

**Not read as removed plans.** A plan of the older layouts `<name>/specs/<id>/plan.md` and `specs/<id>/plan.md` is neither read nor named, as `frame/design.md` *Scope* states under out of scope.

**For phase 2.** `skills/settle/SKILL.md` *What the dry run shows* now reads the bullet **The judgments earlier settles removed** as the new rule. Phase 2's bullet **The commits that add no work item** goes after it. The test file `tests/skills/test_settle.py` holds helpers `committed`, `at`, `earlier_block` and `standing` that its cases can use.
