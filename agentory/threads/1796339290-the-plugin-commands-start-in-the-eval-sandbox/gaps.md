# Closing memo: the plugin's commands start in the eval sandbox (#1816)

## Not verified

| Item | Who must answer |
|---|---|
| That a session of `claude plugin eval` on macOS resolves `python3` from the PATH `run` hands it, and that the sandbox loads an interpreter whose prefix lies outside the home directory, such as Homebrew's (`frame/questions.md` Q1). No run of this item starts a session, so the refusal is verified against the interpreter's prefix and exit code and not against a session's own `python3` | a measurement: one paid `noninferiority.py run` session on macOS, which the repository owner's standing view of 2026-12-02 withholds, so the repository owner decides whether to take it |
| The new cases of `tests/evals/test_noninferiority.py` on the ubuntu and Windows legs of `.github/workflows/test.yml`; they ran here on macOS only, where the cases that need a `darwin` platform set it through `NI.sys.platform` | CI at the pull request, read by the orchestrator |
| The broad gate (`Broad gate` of `agentory/config.json`: ruff check, ruff format check, the whole suite), which no agent runs | the orchestrator |

## Not done

Nothing.
