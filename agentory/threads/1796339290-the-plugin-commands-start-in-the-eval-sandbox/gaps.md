# Closing memo: the plugin's commands start in the eval sandbox (#1816)

## Not verified

| Item | Who must answer |
|---|---|
| closed That a session of `claude plugin eval` on macOS resolves `python3` from the PATH `run` hands it, and that the sandbox loads an interpreter whose prefix lies outside the home directory, such as Homebrew's (`frame/questions.md` Q1). No run of this item starts a session, so the refusal is verified against the interpreter's prefix and exit code and not against a session's own `python3` | a measurement no record asks for: it would decide whether H1's refusal reads the interpreter a macOS session of `claude plugin eval` runs; it needs a paid session the owner's standing view withholds; no open issue, failed run or other work item's rule rests on the answer, so nothing is opened |
| closed The new cases of `tests/evals/test_noninferiority.py` on the ubuntu and Windows legs of `.github/workflows/test.yml`; they ran here on macOS only, where the cases that need a `darwin` platform set it through `NI.sys.platform` | answered: pull request #1827's `tests` run at `f93f7605e`, read with `gh pr view 1827 --json statusCheckRollup` on 2026-12-06: `pytest (ubuntu-latest, 3.12, 5)` and the four `pytest (windows-latest, 3.12, --splits 4 ...)` shards SUCCESS |
| closed The broad gate (`Broad gate` of `agentory/config.json`: ruff check, ruff format check, the whole suite), which no agent runs | answered: `agentic gate` passed at `ce01300cf` against `54e07f6b3`, the run block of `trail/gate.md`, which the gate appends only after a passing run of the `Broad gate` key of `agentory/config.json` (`uvx ruff check .`, `uvx ruff format --check .` and the whole suite), the later of its two run blocks |

## Not done

Nothing.
