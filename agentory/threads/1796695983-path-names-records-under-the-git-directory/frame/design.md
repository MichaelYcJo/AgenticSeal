# Design: 1796695983-path-names-records-under-the-git-directory

## Grounding

The tree as read at `67e233130`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/SKILL.md` *Document layout* | In local mode the `agentory/` root stands under `$(git rev-parse --git-common-dir)`, so a work item's records stand under the git directory, which S1 names. |
| `skills/implement/orchestration.md` *A small change* | The change stays within one file outside its tests and alters no format another program reads, which *Scope* holds it to. |

- **executed**: in a scratch repository with git 2.50.1, run from `.git/agentory/t`: `git rev-parse --show-toplevel` printed `fatal: this operation must be run in a work tree` and exited 128; `git rev-parse --git-common-dir` printed the repository's `.git` as an absolute path. The issue reports the same refusal with git 2.54. So the question for the top level, asked first, ends `_checkout` with `OUTSIDE` before its test of the git directory is reached, and the test of the git directory can be asked from the records' own directory.
- **read**: `lib/optin.py#git_common_dir` answers from any directory: where no `.git` directory stands under it, it asks `git rev-parse --git-common-dir` there, and answers "" where git does not.
- **read**: `tests/skills/test_run_path.py`, the case `test_refuses_to_draw_a_change_of_records_kept_under_the_git_directory` compares the note with its reason cut off at `" ("`, so it passes whichever reason the note gives; the case beside it, `test_refuses_to_read_records_under_the_git_directory_git_is_told`, asserts `UNDER_GIT_DIRECTORY` where `GIT_DIR` is set.

## Scope

In:
1. `run_path.py#_checkout` decides whether the work item stands under the repository's common git directory before it asks git for the top level of a checkout, so S1 holds without `GIT_DIR` and S2 holds as it does today.
2. The case `test_refuses_to_draw_a_change_of_records_kept_under_the_git_directory` asserts the whole note, reason included, as S1 states it.

Out:
- The wording of `OUTSIDE`, `UNDER_GIT_DIRECTORY` and `HISTORY_NOT_READ`: the issue asks for the right reason, not new words.
- Any other reader of `--show-toplevel` in the tree: the issue names `_checkout` alone.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 records under the git directory | Given a work item under `.git/agentory/threads/` and no `GIT_DIR`, when `agentic path` draws it, then its one stderr note is `HISTORY_NOT_READ` with the reason `UNDER_GIT_DIRECTORY` | the case of *Scope* item 2, and `bin/agentic path` on such a work item in a scratch repository |
| S2 git told its directory | Given the same work item with `GIT_DIR` set to the repository's `.git`, then the note is the same as in S1 | `test_refuses_to_read_records_under_the_git_directory_git_is_told`, unchanged |
| S3 records outside any repository | Given a work item in a directory no repository holds, then the note gives the reason `OUTSIDE`, as today | the case of the tree that reads `OUTSIDE`, or a new one where none asserts it |
| S4 records in a checkout | Given a work item in a checkout's `agentory/threads/`, then `_checkout` answers the top level and the item's path as today, and no note is written | the suite of `tests/skills/test_run_path.py` |

## Data & interfaces

The work has no handover: `_checkout`'s return value and its three callers stay as they are.

## Rule changes

- nothing
  why: no document under `docs/` or `skills/` states which reason the stderr note of `agentic path` gives for records kept under the git directory (`git grep` of both reasons' words under `docs` and `skills/**/*.md` finds none); the reason lives in `run_path.py` alone

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence of the `GIT_DIR` case's docstring saying that without `GIT_DIR` the case above reads `OUTSIDE` | `tests/skills/test_run_path.py`, the docstring of `test_refuses_to_read_records_under_the_git_directory_git_is_told` | it is false once S1 holds; nothing replaces it |

Framed 2026-12-08 by the orchestrator, before the build.
