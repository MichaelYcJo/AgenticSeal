# Closing memo: 1796171340-the-gate-quote-keeps-the-refusal

## Not verified

| Item | Who must answer |
|---|---|
| closed the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator's `agentic gate --record` at `1beb932fe`, 6226 passed and 11 skipped, chain exit 0; its run block stands in `trail/gate.md` |
| closed the `tests` workflow's legs on Linux and Windows for the new cases. The build ran them on macOS alone | answered: pull request #1773's `tests` run at `ab506dd77`, read with `gh pr view 1773 --json statusCheckRollup` on 2026-12-06: `pytest (ubuntu-latest, 3.12, 5)` and the four `pytest (windows-latest, 3.12, --splits 4 ...)` shards SUCCESS |

## Not done

**A run that exits 2 with a declared work item prints none of the notices its arms gathered before it stopped.** At `25c8efa25` it printed none either, and `frame/plan.md` *Alternatives considered* leaves the choice to the build. The gate's quote holds the exit 2's reason whichever notices follow it, so printing them would add lines no reader asked for.
