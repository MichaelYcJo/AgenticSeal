# Review round 3: 1796339290-the-plugin-commands-start-in-the-eval-sandbox

```iadd
target: 5dafea1d2, fixes 9a6b04ca8..5dafea1d2
```

This is a verifying round. Its range is the five commits after round 2's target: the record of round 2 with *Judgments of the run* row 3 and `pr.md` at `6dda6e2a1`, the broad gate at `4653019b4`, the withheld inspection at `12fb63dfe`, the crafter's code fix at `5a8f8aca2`, and the orchestrator's rewrite of row 3 with the edit of `inspection.md` at `5dafea1d2`. The range holds no merge of the base. No `agentory/parity.json` is declared, and `agentory/config.json` holds no `File length` key.

Round 2 closed no finding, so no `confirms:`, `regression:` or `reopens:` line is owed. The source of the fix is the inspection's `withheld` verdict (`inspection.md:38`). It found that a `python3` which exits 0 and prints nothing gave `refuse_home_python` an empty prefix. `os.path.realpath("")` is the working directory, so from a working directory outside the home directory the refusal let that interpreter through. Row 3 said it was refused.

Carried from rounds 1 and 2 and not established again: `agentic layout --pairs` printed no pair naming `noninferiority`; Q1 and the CI legs stay where round 1 put them. Every verdict below was reached at this round's target.

The orchestrator's account was read as a claim. It says the fix "refuses an answer that is not an absolute path before any `realpath`"; `evals/scripts/noninferiority.py:250` does that, as the confirmations below show. It also says `5dafea1d2` replaced "a real home path" at `inspection.md:18`. The line held `/Users/` followed by the placeholder `user` in angle brackets, not a real path. `tests/censuses.py:1041` allows only `/Users/x/`, so the census would have refused it all the same, and nothing a reader does turns on the difference.

## Findings

None. The fix closes the inspection's case, its new case is red without the guard and catches the mutant that tests emptiness alone, and each statement of what the refusal reads agrees with the code at the target.

## Confirmations

What matched: the guard at `evals/scripts/noninferiority.py:250` to `:255` refuses an answer that is not an absolute path before either `realpath` call, with exit 2 and a message naming the interpreter, what it printed and the advice. The inspection's case on the real path, taken from the round's clone at the target with no `claude` on PATH (executed): a `python3` script that exits 0 and prints nothing exited 2 with `printed '' when asked for its base prefix`, and wrote neither `side.json` nor `side.raw/`. The clone lies outside the home directory, which is the working directory the inspection found let through. A `python3` that prints `relative/prefix` exited 2 the same way. A `python3` linked to Homebrew's `python3.12` still reached `claude is not on PATH`, so S2 holds.

What matched: `test_refuses_an_interpreter_whose_answer_is_no_absolute_path` at `tests/evals/test_noninferiority.py:653` can fail, and fails on the guard it names (executed). With the guard disabled, both of its parameters failed on `DID NOT RAISE SystemExit` and the other 9 cases of `Test_refuse_home_python` passed. With `if not os.path.isabs(prefix)` changed to `if not prefix`, the `relative/prefix` parameter alone failed. So the second parameter pins absoluteness and not only emptiness. The case sets the working directory to `tmp_path`, which lies outside the fake home directory, so the empty parameter takes the path the inspection found and does not pass by accident. Read against its group, it holds a branch no other case of the class reaches. It fakes `shutil.which` and `subprocess.run` and sets `HOME`, so it reads nothing of the host (S6, read).

What matched: each sentence that states what the refusal reads agrees with the code at the target (read). They are the module docstring (`evals/scripts/noninferiority.py:46` to `:48`), the function's docstring (`:216` to `:217`), `evals/README.md:19`, `changelog.md:3` and `frame/plan.md:78`, row 3 of *Judgments of the run*. Row 3 now says a stub that runs no Python cannot start, exits nonzero or prints no absolute path, and that the refusal reads each as exit 2. The code does so at `:239`, `:242` and `:250`, and the real-path run above holds the third. The search `git grep -n -i -e 'cannot print' -e 'cannot answer' -e 'print its prefix' -e 'prints no' -e 'absolute path'` over `evals`, `tests/evals` and the work item printed these lines and no other statement of the refusal (executed). It is a sample of words.

What matched: H1, S3 and A14 of the frame name no answer that is not an absolute path, and the code refuses one. The round reads this as the builder's choice under `skills/code-review/SKILL.md` *A choice the frame leaves is judged as code*. H1's readers are the person and the orchestrator, and the orchestrator reads exit 2 as nothing ran. The new branch exits 2 before `call_eval` and writes nothing, so neither reader acts differently. Round 1 named a frame gap for an interpreter that cannot start because that choice ended in exit 1, which broke the orchestrator's reading. This choice does not. H1's message clause names "the interpreter's path and its base prefix", and the new message names the path and what the interpreter printed as its prefix. A14 states an interpreter the operating system cannot start, which the fix did not touch.

What matched: the two docstrings now list "prints no absolute path" where they said "cannot print". An interpreter that exits nonzero is refused at `:242` before its output is read. That is covered by "prints no absolute path" in every case but one: an interpreter that prints an absolute prefix and then exits nonzero. Such an interpreter is refused, and neither docstring names it apart. `evals/README.md:19` ("cannot … answer") and `changelog.md:3` ("exits nonzero when asked") name it. No reader acts on the difference, since the exit is 2 and the message names the exit code, so the round opens no finding.

What matched: a working interpreter can print a base prefix that is not absolute. With `PYTHONHOME` set to a relative path, Homebrew's `python3.12` exited 0 and printed `3.12` (executed). The refusal now stops such a side with exit 2 and a message that quotes `'3.12'`. Before the fix, that prefix was resolved against the working directory of `run`. The session's working directory differs, and a relative `PYTHONHOME` resolves against it, so that interpreter's standard library would not be found there either. The refusal fails toward stopping, and the message shows what was printed. The round reads this as no finding.

What matched: Linux and Windows. `refuse_home_python` returns at `:220` off `darwin` before the new guard, so the guard adds nothing there (read). On those CI legs the new case patches `NI.sys.platform` to `darwin` and runs under the platform's own `os.path`. `ntpath.isabs` also returns false for `""` and `relative/prefix`, and the asserted message holds no separator (read; the legs did not run here, see *Not judged*).

What matched: the class of the inspection's defect is a value that is not absolute reaching `os.path.realpath`, which resolves it against the working directory. The unit has two such calls (`:256` and `:257`). The prefix is guarded now. The home directory comes from `os.path.expanduser("~")`, which returns `HOME` as set. An empty `HOME` gives `/`, which refuses every interpreter, and a relative `HOME` is a state no login on macOS produces. Neither line is in the fix diff, so the round names the second member here and opens no finding (read).

What matched: the module's cases at the target, 183 passed (executed, `bin/test tests/evals/test_noninferiority.py -q`). `ruff check` and `ruff format --check` of the two changed Python files passed (executed, through `uvx`). The module docstring's line at `:47` now runs to 105 characters. `ruff.toml` selects no line-length rule and the formatter does not reflow a docstring, so no check reads it.

What matched: `frame/plan.md` row 3 and `pr.md`, the orchestrator's records since round 2. `pr.md` quotes row 2 of *Judgments of the run*, which the range does not change, and the quotes match `frame/plan.md:77` (read). `gaps.md` is unchanged in the range, and its row for the CI legs covers the new case by its wording "the new cases" (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The new case on the ubuntu and Windows legs of `.github/workflows/test.yml` | `tests/evals/test_noninferiority.py:653` | CI at the pull request, read by the orchestrator |
| What Xcode's `/usr/bin/python3` stub prints and exits with on a Mac with no Command Line Tools, which row 3 reads as one of the three refused answers. This machine has the tools | `agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox/frame/plan.md:78` | the orchestrator, who wrote row 3 |
| Whether a session resolves `python3` from the PATH `run` hands it, and whether the sandbox loads an interpreter whose prefix lies outside the home directory | `frame/questions.md` Q1, `gaps.md` row 1 | a measurement, which the repository owner decides whether to take |
| The broad gate at the target: `unverified`. `trail/gate.md` names its run at `6dda6e2a1`, and `5a8f8aca2` changes code after it, so no broad run covers this target | `agentory/config.json` `Broad gate` | the orchestrator |

The round leaves nothing open. What comes due is the orchestrator's runs on the real path, then its broad run at this target, then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/evals/test_noninferiority.py -q` in the round's clone at `5dafea1d2` | exit 0, 183 passed |
| `bin/test tests/evals/test_noninferiority.py -q -p no:xdist -k Test_refuse_home_python`, with the guard at `:250` disabled | exit 1, 2 failed, 9 passed: both parameters of the new case failed on `DID NOT RAISE SystemExit` |
| the same, with `if not os.path.isabs(prefix)` changed to `if not prefix` | exit 1, 1 failed, 10 passed: the `relative/prefix` parameter failed on `DID NOT RAISE SystemExit`; the change was taken back and the clone's status read clean |
| `env PATH=<scratch>/empty:/usr/bin:/bin /opt/homebrew/bin/python3.12 evals/scripts/noninferiority.py run --agent framer --tree <clone> --out <scratch>/empty-side.json` from the clone, `python3` there a script `#!/bin/sh` then `exit 0` | exit 2, `printed '' when asked for its base prefix` and the advice; no `empty-side.json`, no `empty-side.raw/` |
| the same with `python3` a script that prints `relative/prefix` | exit 2, `printed 'relative/prefix' when asked for its base prefix` and the advice |
| the same with `python3` linked to `/opt/homebrew/bin/python3.12` | exit 2, `claude is not on PATH` |
| `/opt/homebrew/bin/python3.12 -c 'import sys; print(sys.base_prefix)'` with `PYTHONHOME=3.12`, run from the parent directory of its own base prefix | exit 0, printed `3.12` |
| `uvx ruff check` and `uvx ruff format --check` of `evals/scripts/noninferiority.py` and `tests/evals/test_noninferiority.py` | exit 0 for each |
| `git grep -n -i -e 'cannot print' -e 'cannot answer' -e 'print its prefix' -e 'prints no' -e 'absolute path' -- evals tests/evals agentory/threads/1796339290-the-plugin-commands-start-in-the-eval-sandbox` at `5dafea1d2` | `evals/README.md:19`, `evals/scripts/noninferiority.py:47` and `:217`, `changelog.md:3`, `frame/plan.md:78`, S3, the inspection's and round 1's quotes of the old wording, and lines that do not state the refusal |
