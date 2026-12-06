# Closing memo: 1796522458-the-path-reads-questions-once-and-marks-what-is-owed

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check of `agentory/config.json`'s `Broad gate` key, over the tree after the build and any review rounds. Phase 1 ran the *Phase boundary* set `trail/phases/phase-1.md` names, and linted and format-checked the files it changed | the orchestrator, by `skills/agent-contract/SKILL.md` rule 2 and `skills/verify/orchestration.md` *The broad gate* |
| Phase 1's cases and its runs on the real path on Ubuntu and Windows: they ran on macOS alone, `lib/questions.py` among them | the orchestrator, from the `tests` workflow's Linux and Windows legs on the pull request, as `frame/plan.md` *Operational impact* names them |
| Phase 2's cases and its run on the real path on Ubuntu and Windows: they ran on macOS alone, the cases of `tests/skills/test_run_path.py` that ask the broad gate arm among them | the orchestrator, from the `tests` workflow's Linux and Windows legs on the pull request, as `frame/plan.md` *Operational impact* names them |
| Phase 3's cases on Ubuntu and Windows: they and the `agentic mutate` runs of `trail/phases/phase-3.md` ran on macOS alone. The member `a line break` of `test_refuses_to_place_a_row_where_git_lists_no_history_of_the_frame` is skipped on Windows, where no path holds a line break, so there the guard it holds is held by no case | the orchestrator, from the `tests` workflow's Linux and Windows legs on the pull request, as `frame/plan.md` *Operational impact* names them |

## Not done

- **Records kept under the git directory are named as standing outside a git checkout.** Where `GIT_DIR` is not set, `git rev-parse --show-toplevel` run inside the git directory exits 128 with git 2.54 (`trail/phases/phase-3.md`), so `run_path.py#_checkout` answers `OUTSIDE` before it reaches its test of the git directory, and in local mode the stderr lines of `agentic path` say "outside a git checkout" where they mean that the records are kept under the git directory. The case `test_refuses_to_draw_a_change_of_records_kept_under_the_git_directory` asserts the note without its reason, so it passes either way. Phase 3 reaches the test of the git directory with `GIT_DIR` set, pins its sentence there, and changes no sentence the command writes, because `frame/design.md` *Scope* item 5 asks for cases and no change of what the command says. Who decides whether the order of the two tests changes: the orchestrator, as a follow-up issue.
