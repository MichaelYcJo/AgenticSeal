# Closing memo: 1797303090-the-gate-fails-on-format-after-a-hand-back

## Not verified

| Item | Who must answer |
|---|---|
| closed Run (c) of phase 1's *Verified by* cell, on the real path: a crafter spawned by a session whose plugin directory is a clone of this branch, on a fix pass of a work item of this repository, names in its hand-back the run of H2 `executed`, and the broad run's two `ruff` commands and `tests/behaviour/test_this_repository_passes_its_own_checks.py` pass after that hand-back | executed 2026-12-15 by the orchestrator: one `claude -p` session (Claude Code, `--model claude-opus-5-5 --permission-mode auto`, the installed plugin disabled, session `b986cf2b`), whose plugin directory was a `git clone --no-local` of the branch at `6d8783b6`, in a second clone of it, spawned one `agentic:crafter` in the background on a fix pass over a probe round 4 the orchestrator committed in that clone alone, with one `should` finding that asked a case for this repository's own `Fast checks` value; the spawn prompt named no check to run. The crafter committed `16e36eb6` and its hand-back names `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, run over the tree after the commit, `executed`, exit 0. In that clone after the hand-back, `uvx ruff check .` and `uvx ruff format --check .` each exit 0 and `uv run --no-project tests/run_tests.py tests/behaviour/test_this_repository_passes_its_own_checks.py -q` gives 5 passed. |
| closed The suite over `tests/text` and `tests/behaviour` whole, the repository-wide lint and the typecheck | answered: the broad run of `agentic gate --record` at `716e44a7` against `a64479f1`, the run block of this work item's `trail/gate.md` with no `on-base:` and no `on-base-by-hand:` line, which the gate appends only on a run that passed; this work item's `inspection.md` reads `cleared`, and #1990's checks passed before its merge `c6ce8f4f` (settle of 0.60.1 to 0.61.0) |
| closed The phase's cases on Linux and Windows: every run of this phase was on one macOS machine | answered: the `tests` workflow of #1990 passed its `pytest (ubuntu-latest, 3.12, 5)` leg and its four `windows-latest` shards before the merge `c6ce8f4f`, as `gh pr checks 1990` read on 2026-12-16 (settle of 0.60.1 to 0.61.0) |

## Not done

- The search for further places that state that the run over the tree is the broad gate's alone was a sample (`trail/phases/phase-1.md` names its method). A sentence that states it in words the search did not meet is not found by it; the part it did not reach is read by the proofer of the round.
- No eval case was written: `frame/design.md` G7 says a changed suite of `evals/behaviour/<agent>/` stales every recorded baseline.
