# Closing memo: the path tells which questions were asked, what was chosen and what each step did (#1842)

## Not verified

| Item | Who must answer |
|---|---|
| Whether GitHub's page draws the section's Mermaid block as a readable flowchart, with each entity code shown as its character, each `<br>` taken as a line break and no node too wide: phase 1 ran the text of the block and no renderer | a person, as `frame/questions.md` Q1 states, on this work item's own pull request |
| The broad gate: the full suite, the repository-wide lint and the typecheck over the tree after phase 1 | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places the broad run |
| The phase's suites on Ubuntu and Windows: phase 1 ran them on macOS alone | the orchestrator, through the pull request's runs of `.github/workflows/test.yml` |

## Not done

nothing
