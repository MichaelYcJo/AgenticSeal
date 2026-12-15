# Closing memo: 1797303090-the-gate-fails-on-format-after-a-hand-back

## Not verified

| Item | Who must answer |
|---|---|
| Run (c) of phase 1's *Verified by* cell: a crafter spawned by a session whose plugin directory is a clone of this branch, on a phase or a fix pass of a work item of this repository, names in its hand-back the run of H2 `executed`, and the broad run after that hand-back passes its two `ruff` commands and `tests/behaviour/test_this_repository_passes_its_own_checks.py`. It spawns an agent, so no build takes it | the orchestrator, who takes the run and closes this row at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it |
| The suite over `tests/text` and `tests/behaviour` whole, the repository-wide lint and the typecheck | the orchestrator, in the broad gate (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The phase's cases on Linux and Windows: every run of this phase was on one macOS machine | the pull request's CI |

## Not done

- The search for further places that state that the run over the tree is the broad gate's alone was a sample (`trail/phases/phase-1.md` names its method). A sentence that states it in words the search did not meet is not found by it; the part it did not reach is read by the proofer of the round.
- No eval case was written: `frame/design.md` G7 says a changed suite of `evals/behaviour/<agent>/` stales every recorded baseline.
