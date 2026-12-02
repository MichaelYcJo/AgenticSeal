# Closing memo: every workflow command is escaped (#1740)

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate over HEAD: the full suite, the repository-wide lint and format check, on each leg of CI. This run's `ruff` and `bin/test` covered the files the phase changed, and the files that read a path it changed, on one machine. | the orchestrator, by the broad run (contract rule 2); cited as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The Windows and `pytest-wide` legs of the suite. The cases of `tests/github/test_rules_notices.py` and the hygiene step's cases run `bash` or a path holding `:`, which the case skips under `os.name == "nt"` where it must; no run was made on a Windows machine. | the orchestrator, through the broad run (`frame/plan.md` *Phases*, phase 1 *Verified by*) |
| That GitHub's runner reads the escaped lines as annotations whose shown text is the original value: the five escapes of `frame/design.md` H1 are the runner's documented unescape, which this run reproduces by string and has not seen on a runner. | the orchestrator, at the first run of the pull request's `hygiene` checks, where the claims, release and `rules_notices.py` steps print the lines |
| S6 where a module `rules.py` loads is absent: the case holds a tree whose policy index cannot be read, and reads `lib/sibling.py`'s sentence at exit 2 from its docstring, which the step's `|| true` passes. | the proofer, by reading `.github/scripts/rules_notices.py` against `lib/sibling.py` |

## Not done

- The plain lines a program in a step prints from a value, such as the version step's `echo "$ships"`, the claims check's two list lines and the release check's `feat: subject: <subject>` line, are not escaped: a line break in such a value followed by `::` is read by the runner as a command. `frame/design.md` *Scope* item 8 leaves that class out, GitHub's `::stop-commands::` is the mechanism that answers it, and a follow-up issue is the orchestrator's to file. It is not in `agentory/follow-up.md`, which holds a narrow list.
- The release check's traceback on a `plugin.json` version that is not `X.Y.Z` (`frame/design.md` *Grounding* G5), a defect that escapes nothing.
