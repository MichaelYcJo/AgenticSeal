# Closing memo: the path tells which questions were asked, what was chosen and what each step did (#1842)

## Not verified

| Item | Who must answer |
|---|---|
| Whether GitHub's page draws the section's Mermaid block as a readable flowchart, with each entity code shown as its character, each `<br>` taken as a line break and no node too wide: phases 1 and 2 ran the text of the block and no renderer, phase 2's block holding the questions with their answers on the edges that leave them and the judgments | a person, as `frame/questions.md` Q1 states, on this work item's own pull request |
| The broad gate: the full suite, the repository-wide lint and the typecheck over the tree after phase 2, the fix passes of rounds 1 and 2 and the repair the first inspection asks for | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places the broad run |
| The phases' suites on Ubuntu and Windows: phases 1 and 2, the fix passes of rounds 1 and 2 and the repair the first inspection asks for ran them on macOS alone, phase 2's `lib/record_history.py` and its git commands among them, and the scaffold case of `tests/evals/test_rule_cases.py`, which runs each scaffold under bash and is skipped where `conftest.shell_probe("bash")` names no bash | the orchestrator, through the pull request's runs of `.github/workflows/test.yml` |

## Not done

nothing
