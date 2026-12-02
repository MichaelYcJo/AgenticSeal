# Closing memo: every workflow command is escaped (#1740)

## Not verified

| Item | Who must answer |
|---|---|
| closed the broad gate over HEAD: the full suite, the repository-wide lint and format check. This run's `ruff` and `bin/test` covered the files the phase changed, and the files that read a path it changed, on one machine. | the orchestrator's `agentic gate --record` at `192125133` on macOS, after round 1 and its fix pass: 6242 passed and 11 skipped, chain exit 0; its run block stands in `trail/gate.md`. The other legs of CI stay with the row below |
| The Windows and `pytest-wide` legs of the suite. The hygiene step's cases run `bash` and a path holding `:`, and are skipped under `os.name == "nt"`, and so is the `:` half of S5 in `tests/github/test_rules_notices.py`, because NTFS reads `docs/c:d.md` as a stream of `docs/c` and the tree holds no such document there; the `,` half runs on every platform. | the orchestrator, through the broad run (`frame/plan.md` *Phases*, phase 1 *Verified by*) |
| That GitHub's runner reads the escaped lines as annotations whose shown text is the original value: the five escapes of `frame/design.md` H1 are the runner's documented unescape, which this run reproduces by string and has not seen on a runner. | the orchestrator, at the first run of the pull request's `hygiene` checks, where the claims, release and `rules_notices.py` steps print the lines |
| closed S6 where a module that `rules.py` loads is absent: the case holds a tree whose policy index cannot be read, and the absent-module path is read, not run, as `lib/sibling.py`'s sentence at exit 2, which the step passes by its `or true` | round 1's proofer, which ran it: with any of `lib/console.py`, `lib/optin.py`, `fold_check.py` or `rules.py` absent, stdout is empty, `lib/sibling.py`'s sentence naming the file goes to stderr and the module exits 2; with `lib/sibling.py` absent it exits 1 on `ModuleNotFoundError`; the step exits 0 in all five (`trail/rounds/round-1.md:51`) |

## Not done

- The plain lines a program in a step prints from a value, such as the version step's `echo "$ships"`, the claims check's two list lines and the release check's `feat: subject: <subject>` line, are not escaped: a line break in such a value followed by `::` is read by the runner as a command. `frame/design.md` *Scope* item 8 leaves that class out, GitHub's `::stop-commands::` is the mechanism that answers it, and a follow-up issue is the orchestrator's to file. It is not in `agentory/follow-up.md`, which holds a narrow list.
- The release check's traceback on a `plugin.json` version that is not `X.Y.Z` (`frame/design.md` *Grounding* G5), a defect that escapes nothing.
