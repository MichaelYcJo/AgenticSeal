# Review round 2: 1796339290-the-plugin-commands-start-in-the-eval-sandbox

```iadd
target: 9a6b04ca8, fixes d4ebe9c3d..9a6b04ca8
```

This is a verifying round. Its range is the three commits after round 1's target: the record of round 1 at `332c0ecd8`, the framer's fold at `3a59966fc`, the crafter's fix pass at `bfc375175` and the closes at `9a6b04ca8`. The range holds no merge of the base. The code it changes is `evals/scripts/noninferiority.py` (`refuse_home_python`, the module docstring), `tests/evals/test_noninferiority.py` (two cases of `Test_refuse_home_python`) and one sentence of `evals/README.md`. No `agentory/parity.json` is declared.

Carried from round 1 and not established again: `agentic layout --pairs` printed no pair naming `noninferiority`; the CI legs on ubuntu and Windows and Q1 stay where round 1 put them. Every verdict below was reached at this round's target.

The frame was read whole at the target against issue #1816. The issue asks for a shim or a refusal before anything is spent, and its *Done when* allows a refusal before the first session. A1 chooses the refusal, and the fold's A14 widens it to an interpreter the operating system cannot start, which also stops before anything is spent. The issue says the refusal names "the library". A9 has the message name the base prefix instead, and the message says the sandbox refuses an interpreter's library from under the home directory. A9's grounds (G2) say why the prefix names what the sandbox refuses in both layouts, so the round reads it as the issue's request met, not as a departure.

## Findings

None. Each of round 1's three closes holds, and the fix diff raises nothing new.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `refuse_home_python` wraps the start of the interpreter in `try` at `evals/scripts/noninferiority.py:231`. An `OSError` prints the interpreter, the error and the advice, and exits 2 (`:239` to `:241`), as H1, S3 and A14 of the folded frame state. The class is every error the kernel gives for a file `shutil.which` found but cannot start. Each is an `OSError`: `ENOEXEC` for a file with no `#!` line, `ENOENT` for a `#!` line naming a missing file, and `EACCES`. The one `except OSError` covers them all. `SystemExit` raised `from error` ends the process with no traceback. The round took the real path from its clone at the target, with no `claude` on PATH (executed). A `python3` file with no `#!` line exited 2 with `cannot start: [Errno 8] Exec format error`. A `python3` whose `#!` line names a missing file exited 2 with `[Errno 2] No such file or directory`. Neither run wrote `side.json` or `side.raw/`, and neither printed a traceback. The new case `test_refuses_an_interpreter_the_operating_system_cannot_start` can fail. With `except OSError` changed to `except ZeroDivisionError`, it failed on the `OSError` raised out of the unit, and no other case of the class failed for that change (executed). The other statements of the fact were searched with the `git grep` in *Probes*. They print the module docstring (`:46`, `:47`), the function's docstring (`:216`, `:217`), the message (`:240`), `evals/README.md:19`, S3, H1, A14, A15, the phase row and `changelog.md:3`, and each says the interpreter may fail to start. The search is a sample of words.

```iadd
confirms: round-1#2
```
What holds: `test_refuses_a_prefix_under_a_home_directory_reached_through_a_link` at `tests/evals/test_noninferiority.py:612` holds the home directory's link resolution at `evals/scripts/noninferiority.py:250`. With `:250` changed to `home = os.path.expanduser("~")`, the case failed with `DID NOT RAISE SystemExit`, which is the refusal not reached. That is the line the case names. It passes against the code at the target (executed).

```iadd
confirms: round-1#3
```
What holds: `frame/plan.md` *Operational impact* (`:53` to `:70`) now states the failure direction, why a wrong refusal is the cheaper mistake, and the prompt budget. It also covers the case `CONTRIBUTING.md` *What a change to a gate must carry* calls an outage: a Mac whose only interpreter at the floor lies under the home directory. `agentic pr-body` copies that section, and it copies `gaps.md` `## Not verified`, which names the platforms not tested (read `skills/code-review/scripts/pr_body.py:24`, `:291`). The guide's *What it reads* item asks about a gate that reads a form of lines. This refusal reads an interpreter's exit code and a path, so the item has nothing to answer here. A1's verdict now points to *Operational impact* and states the direction nowhere else.

What matched: S1 and S2 on the real path, which round 1 could not take. From the round's clone at the target, with no `claude` on PATH, a `python3` linked to G4's uv-managed interpreter exited 2. The message named its base prefix under the home directory, and neither `side.json` nor `side.raw/` stood afterwards. A `python3` linked to Homebrew's `python3.12` exited 2 with `claude is not on PATH`, which is S2 (executed).

What matched: the module's cases at the target, 181 passed (executed, `bin/test tests/evals/test_noninferiority.py -q`), as the fix pass's close states.

What matched: the two new cases read against their group. Each holds a branch or a call no other case of `Test_refuse_home_python` reaches. Before the fix, the class had no case for the `except` branch and none that set `HOME` through a link. Each was shown red above by changing only the guard it names (executed).

What matched: `changelog.md:3`, H1 and S3 state what `refuse_home_python` does at the target, for each of H1's conditions. The phase row of `frame/plan.md:38` says the fix pass builds A14, which is the commit `bfc375175` (read).

A note outside the findings: for a `#!` line that names a missing file, the operating system's error names the `python3` file itself, which exists (`[Errno 2] No such file or directory: '…/python3'`). A11 leaves the wording to the build, and the advice that follows still says what to put first on `PATH`.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether starting the side's `python3` outside the sandbox can put a question in front of a person. On a Mac with no Command Line Tools, `/usr/bin/python3` is Xcode's stub, which asks to install them. This machine has Xcode, so the round could not run it | `agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/frame/plan.md:69`, `evals/scripts/noninferiority.py:232` | the orchestrator |
| Whether a session resolves `python3` from the PATH `run` hands it, and whether the sandbox loads an interpreter whose prefix lies outside the home directory | `frame/questions.md` Q1, `gaps.md` row 1 | a measurement, which the repository owner decides whether to take |
| The two new cases on the ubuntu and Windows legs | `tests/evals/test_noninferiority.py:612`, `:628` | CI at the pull request, read by the orchestrator |
| `ruff check` and `ruff format --check` of the two changed Python files. `ruff` is not installed for this shell, so the round ran neither | `evals/scripts/noninferiority.py`, `tests/evals/test_noninferiority.py` | the orchestrator, in the broad gate |
| The suite as a whole, the lint and the format check: `unverified`, since no agent runs the broad gate | `agentory/config.json` `Broad gate` | the orchestrator |

The round leaves nothing open. What comes due is the orchestrator's runs on the real path, then its broad run, then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/evals/test_noninferiority.py -q` in the round's clone at `9a6b04ca8` | exit 0, 181 passed |
| `bin/test tests/evals/test_noninferiority.py -q -p no:xdist -k Test_refuse_home_python`, with `except OSError` changed to `except ZeroDivisionError` and `home = os.path.realpath(os.path.expanduser("~"))` changed to `home = os.path.expanduser("~")` | exit 1, 2 failed, 7 passed: the case for an interpreter that cannot start failed on `OSError: [Errno 8] Exec format error`, and the case for a home directory reached through a link failed on `DID NOT RAISE SystemExit`; both changes were taken back and the clone's status read clean |
| `env PATH=<scratch>/noshebang:/usr/bin:/bin /opt/homebrew/bin/python3.12 evals/scripts/noninferiority.py run --agent framer --tree <clone> --out <scratch>/noshebang-side.json`, `python3` there a text file with no `#!` line | exit 2, `cannot start: [Errno 8] Exec format error` and the advice; no traceback, no `side.json`, no `side.raw/` |
| the same with `python3` a file whose `#!` line names `/nonexistent/interpreter` | exit 2, `cannot start: [Errno 2] No such file or directory` and the advice; no traceback, nothing written |
| the same with `python3` linked to G4's uv-managed `python3.12` | exit 2, the message names the prefix under the home directory; nothing written |
| the same with `python3` linked to `/opt/homebrew/bin/python3.12` | exit 2, `claude is not on PATH` |
| `git grep -n -F -e 'cannot answer' -e 'cannot print' -e 'exits nonzero when asked' -e 'cannot start' -- evals agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox tests/evals ':!agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/trail'` at `9a6b04ca8` | the lines named under the confirmation of round-1#1, each of them consistent with the code |
