# Review round 1: 1796702510-a-windows-leg-runs-posix-shell-cases

```iadd
target: 34e3873b5 against 23ece0501
```

The range is the branch's own commits after the base `origin/release/next` at `23ece0501`: the routing commit `6e9749ea3`, the frame `2cf9419f1`, the orchestrator's reading `016e2a61d`, and phase 1 at `81ff7346a`, `84694a75a` and `34e3873b5`. This is the first round, so no earlier record carries a coordinate or a fact, and every fact below was established at the target. The round worked in a `git clone --no-local` of the branch at `34e3873b5`, under the round's scratch directory.

## Findings

### 1. The probe's docstring now says a `COMSPEC` naming a POSIX shell cannot work, and twenty lines below still argues from a Windows machine where it does

```iadd
severity: should
kind: unforeseen defect
location: `tests/conftest.py:589-592`, `tests/conftest.py:609-611`
evidence: executed `git grep -n -F 'names a POSIX shell' -- tests skills templates .github` and `git grep -n -F 'whose `COMSPEC` is' -- tests skills templates .github` at the target; read `tests/conftest.py:578-618`, `skills/verify/scripts/gate_key.py:143-156`, `.github/workflows/test.yml:208-216`
```

Why it matters: the docstring of `posix_row_shell_or_skip` now holds two statements a reader has to choose between. The build added, at `tests/conftest.py:589-592`, "A `COMSPEC` that names a POSIX shell would not do: Python starts `<COMSPEC> /c "<command>"`, and bash reads `/c` as a script path." The paragraph the build kept, at `tests/conftest.py:609-611`, still argues that `skipif(os.name == "nt")` "drops the coverage on a Windows machine whose `COMSPEC` is a POSIX shell". The first sentence says that machine gets no coverage. The second says it does.

The fact behind the new sentence is narrower than the sentence. `frame/design.md` G4 executed `bash /c '...'` and found bash alone reads `/c` as a script path. The workflow comment the same commit wrote states it at that width: "`COMSPEC` set to bash would not reach one" (`.github/workflows/test.yml:210`). The docstring widens it to every POSIX shell.

The frame decided to keep this machine as a reader. The `chosen` row of `frame/plan.md` *Alternatives considered* that keeps `shell=True` where the variable is unset rests on "the citation in `skills/verify/scripts/gate_key.py` that names this probe holds as it stands (G11)". That citation, at `skills/verify/scripts/gate_key.py:150-151`, reads "a Windows machine can name a POSIX shell in `COMSPEC` (`tests/conftest.py#posix_row_shell_or_skip` exists for that machine)". The new sentence makes the probe's own docstring deny the machine the citation points to. An agent that next edits the probe or `cmd_exe_reads` reads the docstring and can conclude the `shell=True` branch on Windows serves nobody. It could then remove a path the frame chose to keep. Whether any POSIX shell accepts `/c` is outside this work (`frame/design.md` *Scope*, out), so the fix narrows the new sentence to what G4 measured and leaves the kept paragraph as it stands.

The two searches printed `tests/conftest.py:591` and `tests/conftest.py:610`. `gate_key.py:150` states the same machine in other words, "name a POSIX shell in `COMSPEC`", and holds as it stands once the docstring is narrowed. The searches run on the fact's words, so they are a sample by contract rules 12 and 19: a statement in other words escapes them, and `gate_key.py:150` was found by reading, not by the search.

```python
    variable and what the program answered. A leg that names a shell means
    to run the cases, and a skip there is the silent pass #1880 reports. The
    Windows legs of `.github/workflows/test.yml` set it to Git Bash. A
    `COMSPEC` that names bash would not do: Python starts
    `<COMSPEC> /c "<command>"`, and bash reads `/c` as a script path.
```

## Confirmations

What matched: *Scope* item 1 and H1 of `frame/design.md`. `tests/conftest.py:619-660` reads `AGENTIC_TEST_POSIX_SHELL` (named at `tests/conftest.py:575`, the name H1 gives). Set and not empty, the probe runs `[named, "-c", command]`. A start failure or a wrong answer calls `pytest.fail` and names the variable and what the program answered. Unset or empty, the probe runs `shell=True` and skips with the reason it gave at `6e9749ea3`. The probe returns the runner, which the guarded fixture hands to `Clone` (`tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:174-177`). Executed: the guarded module run with `AGENTIC_TEST_POSIX_SHELL=/bin/bash` passed its nine cases, and with `/usr/bin/false` errored the five fixture cases at setup with `AGENTIC_TEST_POSIX_SHELL='/usr/bin/false' is not a POSIX shell: 'echo one; echo $(echo two)' answered '' (exit 1, stderr '')`, so a wrong named shell fails the case and does not skip it (S3).

What matched: *Scope* item 2. `Clone.sh` runs each filled form through the runner the probe returned, and fills `<worktree>` and `<scratch>` with `pathlib.PurePath(...).as_posix()` (`tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:120-133`). The phase record's claim that the fill is the identity on POSIX holds by reading, so S2 is unchanged on Linux and macOS. Whether the fill and the forms pass under Git Bash is Q1, read in `## Not judged`.

What matched: *Scope* item 3, H1's value and the `left to the build` row on where `test.yml` sets the variable. The four Windows entries of `pytest` carry `posix_shell: 'C:\Program Files\Git\bin\bash.exe'`, and the pytest step's `env` sets `AGENTIC_TEST_POSIX_SHELL: ${{ matrix.posix_shell }}`, with a comment beside it saying why (`.github/workflows/test.yml:135-138`, `.github/workflows/test.yml:208-219`). The step stands in the `pytest-steps` anchor, so `pytest-wide`, whose entries are ubuntu and macOS (`.github/workflows/test.yml:249-255`), gets an empty value, which H1 reads as unset. The `pytest` job has no `name:`, so a Windows shard's job name now carries the path, as the phase record and `gaps.md` `## Not done` say. Read: `.github/scripts/release_report.py:93` matches it, since `(?:,.*)?\)` takes any trailing values and the path holds no `)`. The rulesets require no `pytest` leg (G12).

What matched: *Scope* item 4 and S5. `tests/text/test_ci_gives_the_checks_what_they_need.py:375-403` reads every job that runs the suite, requires each Windows entry to name Git Bash and the pytest step to hand it over by the variable's name, and its message names the job and the entry. The phase record says it was seen red with the key taken off one entry and with the step's `env` renamed. Reading shows both assertions fail in those cases.

What matched: *Scope* item 5. `CONTRIBUTING.md:99-102`, under *Running the checks*, tells a contributor on Windows to set the variable to Git Bash's `bash.exe`, and says the cases skip without it.

What matched: the `chosen` row that keeps the new behaviour in `tests/conftest.py`. The diff adds the variable's reading to `posix_row_shell_or_skip` and nowhere else. The guarded module only calls the runner it is handed, which is wiring.

What matched: the build's seen-red claims for S3, S4 and the `-c` call, read as claims. The `raised.type is pytest.fail.Exception` assertions in `tests/test_conftest.py:601-626` separate a fail from a skip, as the phase record says the second commit added them for. The phase record discloses that `test_an_unset_or_empty_variable_skips_where_shell_true_is_no_posix_shell` was not shown red, since S4 keeps the behaviour it pins. Read: the case's `pytest.raises(pytest.skip.Exception)` fails wherever the probe raises no skip, so it can fail. The S4 case that records the call (`tests/test_conftest.py:636-650`) goes red where an empty value is taken for a named shell, since the recorded call then is not `(POSIX_ROW_PROBE, True)`.

What matched: the two `# exempt from encoding:` lines (`tests/conftest.py:623`, `tests/conftest.py:629`) use the form the encoding census itself prints (`tests/censuses.py:613`), and every caller of the runner names `encoding="utf-8"`. Executed: `tests/test_censuses.py` passed.

What matched: the records a later step acts on. `routing.md`, *Scope*, the acceptance rows, *Data & interfaces*, `## Rule changes`, `## Removes`, the `chosen` and `left to the build` rows, *Phases*, *Overlap with the release*, *Operational impact*, *Judgments of the run*, Q1 of `frame/questions.md`, the `gaps.md` rows and `changelog.md` agree with the code at the target. `## Removes` and *Operational impact* answer what `CONTRIBUTING.md` *What a change to a gate must carry* and `.github/PULL_REQUEST_TEMPLATE.md` ask of a change under `.github/workflows/`: the failure direction, the prompt budget, the platform not tested, what the change reads, and why nothing goes. The `gaps.md` row for S1 and Q1 names the orchestrator and the dispatch, as phase 1's *Verified by* cell gives the run, so the open row is no finding.

What matched: the new cases of `tests/test_conftest.py` are the first cases of `posix_row_shell_or_skip` in `tests/test_conftest.py`, so none repeats a case of its group.

## Not judged

| What | Location | Who answers |
|---|---|---|
| S1 and Q1: whether the five guarded cases run and pass on the four Windows shards through `C:\Program Files\Git\bin\bash.exe`. That includes whether `bash.exe` stands there (G6 read only `git.exe`), and whether Git Bash's argument conversion leaves the `:/` pathspec, the `GIT_INDEX_FILE=` assignment and the `C:/...` fill as Windows git needs them. Run 47985861797 was still running when this round was spawned, and the round did not wait on it | `.github/workflows/test.yml:135-138`, `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:120-133` | the orchestrator, by the dispatched run, as the `gaps.md` row states |
| Whether `test_a_named_shell_runs_each_row_through_its_own_dash_c` finds a working `sh` on the Windows runner's `PATH`, where it runs too | `tests/test_conftest.py:628-634` | the orchestrator, by the same dispatched run |
| The broad gate: the full suite, the repository-wide lint and the typecheck. The suite is `unverified` here, by contract rule 2 | the whole tree | the orchestrator |

Once the finding above is closed, what comes due is the orchestrator's: the dispatched Windows run on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/test_conftest.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/test_workflows.py tests/test_censuses.py -q -rs`, in the clone on macOS | exit 0: 342 passed, 1 skipped, the skip being the shard case that needs the whole suite collected |
| `AGENTIC_TEST_POSIX_SHELL=/bin/bash bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -rfEs -p no:xdist` | exit 0: 9 passed, the five fixture cases run through `/bin/bash -c` |
| `AGENTIC_TEST_POSIX_SHELL=/usr/bin/false bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -rfEs -p no:xdist` | exit 1: 4 passed and 5 errors at setup, each `Failed: AGENTIC_TEST_POSIX_SHELL='/usr/bin/false' is not a POSIX shell`, and no case skipped |
