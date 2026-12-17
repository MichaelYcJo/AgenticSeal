# Closing memo: 1797483812-the-writers-take-the-aicd-spellings

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate over the tree at the last commit: the full suite and the repository-wide lint. Phase 1 ran the files of its *Verified by* cell, each test file that names a changed path, and the `Fast checks` command, on macOS | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The cases on the platforms of `.github/workflows/test.yml` other than macOS | CI, read by the orchestrator at the pull request |
| The behaviour suites under `evals/behaviour/` with the changed graders (`proofer` and `inspector`): no agent ran against them, and `evals/scripts/noninferiority.py` needs a new baseline (`frame/design.md` G12) | the owner, who takes the baseline |
| A check pinned to a release before v0.62.0 refusing a record this release wrote (S15): read from `README.md`, with no run of an older release's code | the owner, on a repository whose workflow pins such a release |

## Not done

- The writer's reader statements keep naming `iadd` before `aicd` (`lib/fields.py#INFOS`, `lib/fields.py#OPENERS`, `lib/fields.py#NEAR`). G2's table keeps those lines, and a reorder would have added each to `frame/keep-4.txt` with no gain for a reader.
- The fixtures of old records keep the opener `iadd`: `tests/conftest.py#iadd_block` and the cases that read an old record, and the scaffolds under `evals/behaviour/` (*Scope* items 11 and 12). A docstring there that describes such a fixture names `iadd` on purpose.
- The method's name in prose, the trailer, the hook's header and the moved document are phases 2 to 4.
