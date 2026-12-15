# Closing memo: 1797303093-mutation-check-cases-wait-two-seconds

## Not verified

| Item | Who must answer |
|---|---|
| the cases in scope on a slow or loaded CI runner (Windows legs under `-n auto`): the build ran them on macOS only, with a 3-second start-up delay standing in for a slow runner | the orchestrator, who takes the broad gate; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* is where it takes the run |
| the broad gate (full suite, repository-wide lint and typecheck) at the phase's last commit | the orchestrator, contract rule 2 |
| `agentic mutate` at `ead72190`, which `frame/plan.md` *Phases* asks beside the run after the change | the orchestrator, who may take it in a round's probe |

## Not done

Nothing within reach was left out. The limits of G6 and G9 at 10 s or more, the 5-second polls, the cases at 0 s and -1 s and the 1-s case of `tests/skills/test_revert_check.py` stay as `frame/design.md` *Scope* Out names them.
