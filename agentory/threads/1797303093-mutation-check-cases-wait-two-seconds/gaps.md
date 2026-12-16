# Closing memo: 1797303093-mutation-check-cases-wait-two-seconds

## Not verified

| Item | Who must answer |
|---|---|
| closed the cases in scope on a slow or loaded CI runner (Windows legs under `-n auto`): the build ran them on macOS only, with a 3-second start-up delay standing in for a slow runner | answered: the `tests` workflow of #1993 passed its `pytest (ubuntu-latest, 3.12, 5)` leg and its four `windows-latest` shards before the merge `a6f3ef6a`, as `gh pr checks 1993` read on 2026-12-16; the release pull requests #1998, #2004 and #2011 ran the same cases on the same legs before v0.60.1, v0.60.2 and v0.61.0 reached `main` (settle of 0.60.1 to 0.61.0) |
| closed the broad gate (full suite, repository-wide lint and typecheck) at the phase's last commit | answered: the broad run of `agentic gate --record` at `9752ca55` against `a64479f1`, the run block of this work item's `trail/gate.md` with no `on-base:` and no `on-base-by-hand:` line, which the gate appends only on a run that passed; this work item's `inspection.md` reads `cleared`, and #1993's checks passed before its merge `a6f3ef6a` (settle of 0.60.1 to 0.61.0) |
| closed `agentic mutate` at `ead72190` beside the run after the change, which `frame/plan.md` *Phases* asks (S2, S3) | executed 2026-12-15 in round 1's probe, by the proofer at the orchestrator's request: in `git clone --no-local` clones at `ead72190` and at `3dfb7531`, `bin/agentic mutate skills/verify/scripts/mutation_check.py` with the three pairs `_wait(proc, timeout)` → `_wait(proc, None)` in `run_cases`, `return proc.wait(timeout=timeout)` → `return proc.wait()`, and `run_cases(... timeout=timeout)` → `timeout=None` in `batch_run`, `--tests` the ten cases in scope of `tests/skills/test_mutation_check.py` and `tests/skills/test_revert_check.py`, `--timeout 400`: `3 mutants, 3 red, 0 SURVIVED` at both trees (223.0 s and 218.8 s); the module is the same file at both. At `3dfb7531` breaks 1 and 3 fail more cases than at the base, the cases that now assert the bound each run was handed (*Scope* item 3). The command with its pairs written out stands in the proofer's hand-back, and its outputs under the orchestrator's scratchpad, `1797303093-mutation-check-cases-wait-two-seconds/proofer-probe/`. |

## Not done

Nothing within reach was left out. The limits of G6 and G9 at 10 s or more, the 5-second polls, the cases at 0 s and -1 s and the 1-s case of `tests/skills/test_revert_check.py` stay as `frame/design.md` *Scope* Out names them.
