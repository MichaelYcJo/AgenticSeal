# Closing memo: 1796016328-stops-only-for-what-leaves-the-machine

## Not verified

| Item | Who must answer |
|---|---|
| closed The broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | answered: this work item's `trail/gate.md`, written by `agentic gate --record` only on a passing run, records the `Broad gate` command's run at `5c9146f4b` against `fdab25567`; its pull request #1706's `lint` and `pytest` checks passed at the commit that merged |
| closed The hook on Linux and Windows. Phase 1 ran on macOS alone, and no leg starts the command's `py -3` half | answered: the `tests` workflow's `pytest (ubuntu-latest, 3.12)` leg and its four `pytest (windows-latest, 3.12)` legs passed at #1706, which run the hook's cases (read). The `py -3` half of the hook's command is started by no leg; it would decide whether the hook starts on a Windows machine with no `python3`, and no issue, failed run or design rests on it |
| closed The second paragraph of `docs/running/the-run.md` *The run*, on acts that leave the machine, acts that destroy what the run did not make, and secrets (design S7 and S8). No case holds it | a measurement no record asks for: the answer would decide whether a case should hold the paragraph; the rule stands in `docs/running/the-run.md` *The run* for review to read, and no issue, failed run or design rests on it |

## Not done

nothing
