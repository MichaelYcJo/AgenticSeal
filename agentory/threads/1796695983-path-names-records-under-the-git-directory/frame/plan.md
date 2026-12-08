# Implementation Plan: 1796695983-path-names-records-under-the-git-directory

## Technical context

The tree as read at `67e233130`.

`skills/code-review/scripts/run_path.py#_checkout`, which `flow` and the two other readers of the records' history call; `lib/optin.py#git_common_dir` and `lib/gitcmd.py#inside`, which its test of the git directory uses today. The order of git's answers stands in `frame/design.md` *Grounding*.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Ask `git_common_dir` of the work item's own directory, test `inside` against it, and ask `--show-toplevel` only after | none found: git answers the common directory from inside it (*Grounding*), and from a checkout it answers as it does today | chosen: it keeps the test `_checkout` makes today, whether the item stands under the common git directory, and only moves it first |
| Ask `git rev-parse --is-inside-git-dir` first | it answers `true` for any git directory, a linked worktree's own among them, a wider question than the reason `UNDER_GIT_DIRECTORY` names | rejected |
| Read `--show-toplevel`'s exit 128 as "under the git directory" | git exits 128 for other refusals too, outside any repository among them, so S3 would name the wrong reason | rejected |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `agentic path` says that records kept under the git directory stand there, and not outside a checkout, where `GIT_DIR` is not set; *Scope* items 1 and 2 | `bin/test tests/skills/test_run_path.py -q`, with the case of *Scope* item 2 shown red before the change; S1 on the real path: `bin/agentic path` on a work item under `.git/agentory/threads/` of a scratch repository, with `GIT_DIR` unset | 550300f47 |

## Overlap with the release

#1867, #1868, #1863 and #1856, the release's other work items, have merged into `release/next` (read at `67e233130` on 2026-12-08); #1856 changed `run_path.py`, and this branch starts after it. None is open.

## Operational impact

None: no migration, no new variable and no dependency; the stderr note of `agentic path` names a different reason in local mode.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | Is the work's risk platform-specific, so that the other platforms run before the broad run? Yes: `_checkout` compares real paths with `lib/gitcmd.py#inside`, which reads drives and separators, so the `tests` workflow was dispatched on the branch: run 47969528192 at `b059b4fc5` passed on every leg. | `gh run view 47969528192 --json jobs` and the jobs' logs; `gaps.md` `## Not verified` | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* |
| 2026-12-08 | Which prefix the pull request's title takes: `fix:`. `agentic path` named records kept under the git directory as standing outside a git checkout, a defect #1857 reports against the reason the note means; the work adds no command and no argument. | `changelog.md`; `git diff --stat origin/release/next...HEAD` changes `skills/code-review/scripts/run_path.py` and its test alone | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the prefix table |
