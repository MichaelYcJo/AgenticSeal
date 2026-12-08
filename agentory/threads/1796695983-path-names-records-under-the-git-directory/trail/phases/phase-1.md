# Phase 1: 1796695983-path-names-records-under-the-git-directory

## What this phase found

**The frame held.** `_checkout` was at the coordinate `frame/design.md` *Grounding* names, and `git_common_dir` answered from the item's own directory as read there. No `chosen` row or handover was left unkept, and no row was left to the build.

**The change.** `skills/code-review/scripts/run_path.py#_checkout` asks `OPTIN.git_common_dir(here)` and tests `GITCMD.inside` against it before it asks for `--show-toplevel`. The change is 3 lines added and 3 removed in that one file.

**Seen red.** The case of *Scope* item 2, `test_refuses_to_draw_a_change_of_records_kept_under_the_git_directory`, with its new whole-note assertion, was run in a clone of `c3e0057a3` in the builder's scratch directory, with the new test file copied over. It failed on `assert notes == [PATH.HISTORY_NOT_READ.format(why=PATH.UNDER_GIT_DIRECTORY)]`: the note read `(outside a git checkout)` where `(the records are kept under the git directory)` was asserted. The case beside it, `test_refuses_to_read_records_under_the_git_directory_git_is_told`, passed there, as S2 says it does today.

**Mutation.** `agentic mutate` over `run_path.py`, `-k 'git_directory'`: the mutant `if False and ...` of the test was red; the mutant that asks `git_common_dir` of `os.path.dirname(here)` survived. It is equivalent: the parent of a work item under `.git` stands under `.git` too, so git answers the same directory.

**S3 and S4.** The cases that assert `OUTSIDE` already stand: `test_refuses_to_draw_a_change_where_git_cannot_read_the_history` and `test_refuses_to_place_one_kind_of_row_where_git_does_not_read_the_records`, with `test_refuses_to_place_a_row_where_git_gives_no_answer` beside them for the other refusals. All of `tests/skills/test_run_path.py` passes, 151 cases.

**Real path.** `bin/agentic path` on a work item under `.git/agentory/threads/` of a scratch repository, `GIT_DIR` unset through `env -u GIT_DIR`, wrote one note naming `the records are kept under the git directory`. The same item copied to a directory no repository holds wrote `outside a git checkout`.

**Removed.** The sentence of the `GIT_DIR` case's docstring that said the case above reads `OUTSIDE` without `GIT_DIR`, as `frame/design.md` *Removes* states.
