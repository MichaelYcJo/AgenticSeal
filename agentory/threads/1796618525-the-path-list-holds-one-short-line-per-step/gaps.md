# Closing memo: 1796618525-the-path-list-holds-one-short-line-per-step

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; the narrow suites of phase 1's cell passed, the files of `tests/text` and `tests/behaviour` that read this work item's directory (`test_chain_hooks_hardening.py`, `test_this_repository_passes_its_own_checks.py`) failed before this memo stood and are rerun in the same suites after it | the orchestrator, who takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The Linux and Windows legs of the suite for `lib/questions.py` and `pr_body.py`, which read text only | CI at the pull request |

## Not done

Phase 1 left `run_path.py` as it stands: its list still copies a question's whole `Question` and `Status` cells, and phase 2 rewrites it from the reading `trail/phases/phase-1.md` names. Scope items 6 to 10 are phase 2's.
