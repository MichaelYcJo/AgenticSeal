# Closing memo: 1797483812-the-writers-take-the-aicd-spellings

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate over the tree at the last commit: the full suite and the repository-wide lint. Phases 1 to 3 each ran the files of their *Verified by* cell, each test file that names a changed path, and the `Fast checks` command, on macOS | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The cases on the platforms of `.github/workflows/test.yml` other than macOS | CI, read by the orchestrator at the pull request |
| The behaviour suites under `evals/behaviour/` with the changed graders (`proofer` and `inspector`): no agent ran against them, and `evals/scripts/noninferiority.py` needs a new baseline (`frame/design.md` G12) | the owner, who takes the baseline |
| The trailer's promise on the real path (S6): a session started with a clone of the branch as its plugin directory, in a scratch repository with a shared root, makes a change routed `direct` and commits it, and `git log -1 --format='%(trailers)'` prints `AICD-Routing: no work item`. The run spawns a session, so phase 2 took none; its cases read the convention and the other texts in the tree | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| A check pinned to a release before v0.62.0 refusing a record this release wrote (S15): read from `README.md`, with no run of an older release's code | the owner, on a repository whose workflow pins such a release |

## Not done

- The writer's reader statements keep naming `iadd` before `aicd` (`lib/fields.py#INFOS`, `lib/fields.py#OPENERS`, `lib/fields.py#NEAR`). G2's table keeps those lines, and a reorder would have added each to `frame/keep-4.txt` with no gain for a reader.
- The fixtures of old records keep the opener `iadd`: `tests/conftest.py#iadd_block` and the cases that read an old record, and the scaffolds under `evals/behaviour/` (*Scope* items 11 and 12). A docstring there that describes such a fixture names `iadd` on purpose.
- The method's name in prose, the hook's header and the moved document are phase 4's.
- First setup keeps writing the IADD marker line (`frame/questions.md` Q1, on its default). The template's first line and `lib/optin.py#MARKER` move after a release that carries the reader of the AICD marker is out, which is a later change.
- The reader statements of the trailer keep naming `IADD-Routing` beside `AICD-Routing` (S7), and `skills/settle/scripts/no_item_commits.py`'s docstring still gives `IADD-Routing: no work item` as the example line of a listed commit's trailer, which the commit carries as written. `chain_check.py#KEYS` and `no_item_commits.py#KEYS` keep both keys, and a commit of this branch keeps the trailer it was written under.
