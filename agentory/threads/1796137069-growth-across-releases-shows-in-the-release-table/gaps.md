# Closing memo: 1796137069-growth-across-releases-shows-in-the-release-table

## Not verified

| Item | Who must answer |
|---|---|
| closed the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | answered: `agentic gate` passed at `3c7f08010` against `cbebc186c`, the run block of `trail/gate.md`, which the gate appends only after a passing run of the `Broad gate` key of `agentory/config.json` (`uvx ruff check .`, `uvx ruff format --check .` and the whole suite) |
| closed The `release-report` job's own run on a pull request into `main`: whether its summary shows the fifth column against the tag `frame/design.md` H2 names, beside the change against the last tag. The job runs only on a pull request into `main`, on GitHub's runner, which the build's machine lacks; phase 1 ran the step's lines in a clone instead (`trail/phases/phase-1.md`) | answered: the `release-report` job of 0.46.0's release pull request #1761 (run 46735514822, SUCCESS at `806484e08`, read with `gh run view 46735514822 --job 142971188871 --log`) checked out `v0.45.1` and, four tags back as H2 names, `v0.43.0` at `4711c308`, and ran `release_report.py` with `--older` into the step summary; #1761's body reads the fifth column of that table under *Since v0.43.0, the fifth column's rows that grew most* |

## Not done

nothing
