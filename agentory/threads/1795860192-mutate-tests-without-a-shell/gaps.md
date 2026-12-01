# Closing memo: 1795860192-mutate-tests-without-a-shell

## Not verified

| Item | Who must answer |
|---|---|
| closed The broad gate: the full suite, the repository-wide lint and the format check | answered: this work item's `trail/gate.md`, written by `agentic gate --record` only on a passing run, records the `Broad gate` command's run at `9451f62b` against `596c79a6`; its pull request #1679's `lint` and `pytest` checks passed at the commit that merged |
| closed The refusal on a Windows runner, where a backslash is no escape; the cases drive both readings from this machine, and the `windows-latest` leg runs them there | answered: the `tests` workflow's `pytest (ubuntu-latest, 3.12)` leg and its four `pytest (windows-latest, 3.12)` legs passed at #1679, and at every later pull request into the release branch, #1717 among them (read) |

## Not done

`$( )`, backticks and `$VAR` are not refused, as `frame/design.md` *Scope* states under *Out*.
