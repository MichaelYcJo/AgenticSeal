# Closing memo: 1797303093-mutation-check-cases-wait-two-seconds

## Not verified

| Item | Who must answer |
|---|---|
| the cases in scope on a slow or loaded CI runner (Windows legs under `-n auto`): the build ran them on macOS only, with a 3-second start-up delay standing in for a slow runner | the orchestrator, who takes the broad gate; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* is where it takes the run |
| the broad gate (full suite, repository-wide lint and typecheck) at the phase's last commit | the orchestrator, contract rule 2 |
| closed `agentic mutate` at `ead72190` beside the run after the change, which `frame/plan.md` *Phases* asks (S2, S3) | executed 2026-12-15 in round 1's probe, by the proofer at the orchestrator's request: in `git clone --no-local` clones at `ead72190` and at `3dfb7531`, `bin/agentic mutate skills/verify/scripts/mutation_check.py` with the three pairs `_wait(proc, timeout)` → `_wait(proc, None)` in `run_cases`, `return proc.wait(timeout=timeout)` → `return proc.wait()`, and `run_cases(... timeout=timeout)` → `timeout=None` in `batch_run`, `--tests` the ten cases in scope of `tests/skills/test_mutation_check.py` and `tests/skills/test_revert_check.py`, `--timeout 400`: `3 mutants, 3 red, 0 SURVIVED` at both trees (223.0 s and 218.8 s); the module is the same file at both. At `3dfb7531` breaks 1 and 3 fail more cases than at the base, the cases that now assert the bound each run was handed (*Scope* item 3). The command with its pairs written out stands in the proofer's hand-back, and its outputs under the orchestrator's scratchpad, `1797303093-mutation-check-cases-wait-two-seconds/proofer-probe/`. |

## Not done

Nothing within reach was left out. The limits of G6 and G9 at 10 s or more, the 5-second polls, the cases at 0 s and -1 s and the 1-s case of `tests/skills/test_revert_check.py` stay as `frame/design.md` *Scope* Out names them.
