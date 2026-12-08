# Phase 1: 1796702510-a-windows-leg-runs-posix-shell-cases

## What this phase found

**The frame held against the tree.** Its coordinates were read at HEAD `016e2a61d`: `tests/conftest.py#posix_row_shell_or_skip` and `POSIX_ROW_PROBE` stand as G3 says, the guarded module is the probe's one caller (`git grep -n 'posix_row_shell_or_skip'` in `tests/` and `skills/` prints `tests/conftest.py`, the module and the docstring in `skills/verify/scripts/gate_key.py`), and G8's two cases read no entry key and no `env`. No `chosen` row and no handover was left unkept. Scope item 6 and Q1 are not reached: no Windows run was available to this build.

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- *Where `test.yml` sets H1's variable.* Taken: a `posix_shell` key on each of the four Windows entries of `pytest`, and `AGENTIC_TEST_POSIX_SHELL: ${{ matrix.posix_shell }}` in the `env` of the pytest step. The step is inside `pytest-steps`, so `pytest-wide`'s legs carry the same `env`, empty because their entries have no `posix_shell`; an empty variable is an unset one (H1, S4). Reader: the proofer, and the one case that reads it (`tests/text/test_ci_gives_the_checks_what_they_need.py#test_every_windows_leg_that_runs_the_suite_names_its_posix_shell`). Why not a matrix value read by the job's `env`: a step's `env` keeps the variable beside the line that runs the suite, and the alias shares it. The job name of a Windows shard gains the path, as the plan's row says; `.github/scripts/release_report.py` reads the operating system and Python from it whatever follows, and no ruleset requires a `pytest` leg (G12). Not read by a run here: the job name a Windows shard now reports on GitHub.
- *The form of the paths the guarded module fills placeholders with.* Taken: `pathlib.PurePath(path).as_posix()`, so `C:\Users\x` is written `C:/Users/x`, which Git Bash passes on and Windows git reads. Where the shell is a POSIX one the call is the identity. Reader: the proofer. The fill is applied on every platform, so the case on Linux and macOS cannot tell it from the old fill; it is read, not executed, as the fix for the unquoted backslash path (`bash -c 'echo C:\Users\x'` prints `C:Usersx`, as the plan's row states). Whether it holds under Git Bash on the runner is Q1's run.

**Gaps of the frame filled.**

- `posix_row_shell_or_skip` returns the runner of a command (`run(command, **kwargs)`), where the frame says only that the probe "hands the guarded cases that shell". The runner is a function of `tests/conftest.py` and has no other reader than the guarded fixture, so no person, program or later phase breaks on the shape. Reader: the proofer.
- The probe's two `subprocess.run` calls take the caller's keyword arguments, which `tests/censuses.py`'s encoding census refuses (`encoding: subprocess.run(), splat in posix_row_shell_or_skip.run`). I put `# exempt from encoding: the caller's kwargs name it, as for subprocess.run` on the line above each. The census is correct about the call and the callers do name `encoding="utf-8"`, so the exemption states a fact, and I bent no code to it (contract rule 18). Reader: the proofer.

**Seen red (contract rule 15), by `agentic mutate` run at `81ff7346a` and `84694a75a` with `-p no:xdist -k posix_row_shell` in `tests/test_conftest.py` and `-k posix_shell` in the workflow case.**

- S3 (a named shell that does not start or does not answer fails and does not skip). Mutant `named = ""` made the probe ignore the variable, which is what the probe of `6e9749ea3` does: red. The two `if named:` guards of the `pytest.fail` calls each replaced by `if False:`: the first run left both mutants alive, since a `pytest.skip` inside `pytest.raises(pytest.fail.Exception)` leaves the test skipped and the run exits 0. That showed the case pinned nothing of the guard it names. The next commit (`84694a75a`) asserts `raised.type is pytest.fail.Exception`, and both mutants then ran red.
- S4 (unset or empty keeps `shell=True`). `shell=True` replaced by `shell=False`: red. The case that drives the probe with a stand-in `subprocess.run` that answers like `cmd.exe` and expects the skip reason was green against the probe of `6e9749ea3` by design: S4 states that behaviour is kept, so the case pins it and was not shown red against it.
- The named shell runs through its own `-c`: `[named, "-c", command]` replaced by `[named, command]`: red.
- S5 (a Windows leg without the variable is refused). The `posix_shell` key taken off the second Windows entry of `test.yml`: red. The step's `env` key renamed: red.

Not shown red: the guarded module's change to forward-slash paths and to the runner it is handed. On macOS the change to the paths is the identity, so no mutant of it can be red here. The module's five cases ran green on macOS through `/bin/sh` (S2).

**Census for the rename-free parts.** None of the units is only renamed or moved.

**The Windows run (S1) and Q1 were not taken.** The build's machine is macOS. Their row stands in `gaps.md` `## Not verified`, and Q1 of `frame/questions.md` stays open.
