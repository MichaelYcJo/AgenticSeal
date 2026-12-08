# Design: a Windows leg runs the POSIX shell cases (#1880)

## Grounding

The tree as read at `6e9749ea3`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/code-review/orchestration.md` *Where the work's risk is platform-specific, run the other platforms before the broad run* | The run of S1 on Windows is the orchestrator's: it pushes the branch and dispatches `.github/workflows/test.yml`, which declares `workflow_dispatch`, before the broad run. Phase 1's *Verified by* cell gives it that run, and `frame/plan.md` *Alternatives considered* holds why no row of `questions.md` asks a person for it. |
| `skills/implement/SKILL.md` *3. The SDD file set* | The value `a person` covers a run on the real path that needs a platform no machine of the run has. The dispatched run reaches the runner's Windows legs (G10), so the Windows run is no person's row. |
| `docs/releasing/branch-and-release.md` *Both rulesets require the `lint` job of `.github/workflows/test.yml` and the `release` job of `.github/workflows/hygiene.yml` to pass at the commit that merges.* | No ruleset requires a `pytest` leg by its name (G12), so where `test.yml` sets H1's variable is left to the build (`frame/plan.md` *Alternatives considered*). |
| `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes* | The forms the guarded cases run are contract rule 22's, read from the contract in the tree. A form that fails under Git Bash is a defect of contract rule 22 that this work's leg finds (*Scope* item 6, Q1). |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The work adds a setting to a CI leg and a case that holds it, so `## Removes` says why nothing goes, and `frame/plan.md` *Operational impact* names the failure direction and the platform the build does not test. |

- **G1** (executed): `gh run view 47952615937 --json headSha,event,jobs` reads a `workflow_dispatch` run at `ece788e82`. `gh run view --job <id> --log` for its four Windows shards lists the five cases of `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` as `SKIPPED ... shell=True here is not a POSIX shell`, all in group 1, and no case of another module skips with that reason.
- **G2** (executed): `grep -rn 'posix_row_shell_or_skip\|POSIX_ROW_PROBE' --include='*.py' --include='*.md' --include='*.yml' .` from the worktree's top level at `6e9749ea3` prints `tests/conftest.py`, the module of G1, the docstring in `skills/verify/scripts/gate_key.py` that cites the probe, and this work item's `routing.md`. The module of G1 is the probe's one caller. *Scope* items 1 and 2 change the first two, G11 holds the third as it stands, and the fourth is this work item's record.
- **G3** (read, structural assumption): `tests/conftest.py` holds the probe the issue names. It runs `echo one; echo $(echo two)` through `subprocess.run(..., shell=True)` and skips where the answer is not `one` and `two`. The module of G1 fills each placeholder of contract rule 22's forms and passes the string to `subprocess.run(..., shell=True)`, and its fixture calls the probe before it builds the repositories. The guarded cases reach a shell through `shell=True` alone.
- **G4** (executed, structural assumption): CPython's `subprocess` on Windows builds the command line as `<COMSPEC> /c "<args>"` (`python3 -c "import subprocess,inspect; ..."` printed the source). In the scratch directory, `bash /c 'echo one; echo $(echo two)'` exits 127 with `bash: /c: No such file or directory`: bash reads `/c` as the path of a script and not as its `-c`. A `COMSPEC` that names Git Bash therefore does not make `shell=True` a POSIX shell, and a case reaches Git Bash only by calling it with its own `-c`.
- **G5** (read and executed, structural assumption): the docstring of the shell probe in `tests/conftest.py` states that on a `windows-latest` runner `bash` on `PATH` resolves to `C:/Windows/System32/bash.exe`, the WSL launcher with no distribution installed. The logs of G1 list the four cases of `tests/behaviour/test_update_reads_the_config_directory_in_use.py` as `SKIPPED ... bash: exited 1 -- not a shell here`. A lookup of `bash` on `PATH` does not reach Git Bash on the runner.
- **G6** (executed): the log of G1's group 1 shows the checkout step running `"C:\Program Files\Git\bin\git.exe"`, so the runner's Git for Windows stands at `C:\Program Files\Git`. That `bash.exe` stands beside that `git.exe` is read by no run here. The orchestrator's dispatched run answers it, since a named shell that does not answer fails the case (S3).
- **G7** (executed): `gh run view 47952615937 --json jobs` reads the four Windows shards at 5 min 7 s, 4 min 29 s, 2 min 48 s and 2 min 15 s, each against the `timeout` of 10 minutes its matrix entry gives. The five cases add their time to the shards that run them.
- **G8** (read): `tests/text/test_ci_gives_the_checks_what_they_need.py` and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` hold `test.yml`'s legs as `(os, python)` pairs per job, `include:` as the matrix's only key, `store` on the Windows entries alone, the pytest line ending in the split and store expressions, and `pytest-wide`'s steps equal to `pytest`'s. Neither holds the keys of an entry or a job's `env`. The phase's commit keeps each of these.
- **G9** (executed): the logs of G1 list three other families of Windows skips that need a shell. Six cases skip because `bash` on `PATH` is not a shell (G5): four of `tests/behaviour/test_update_reads_the_config_directory_in_use.py`, one of `tests/evals/test_rule_cases.py` and one of `tests/behaviour/test_first_setup_asks_once.py`. Four cases of `tests/skills/test_mutation_check.py`, `tests/skills/test_deferral_check.py`, `tests/skills/test_pact_check.py` and `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py` skip on Windows because they run a POSIX wrapper of `bin/` whose `.cmd` twin is what Windows runs. One case of `tests/lib/test_routing.py` skips because its stub `git` is a sh script.
- **G10** (executed): `.github/workflows/test.yml` declares `workflow_dispatch` (read). `git show v0.52.0:agentory/threads/1796686613-old-code-runs-without-git-stash/gaps.md` shows #1868's orchestrator closing its Linux legs through `gh workflow run test.yml --ref <branch>`, run 47952615937, whose Windows shards are G1's.
- **G11** (read): the docstring in `skills/verify/scripts/gate_key.py` names the probe of G3 as existing for a Windows machine whose `COMSPEC` names a POSIX shell. *Scope* item 1 keeps the `shell=True` probe where H1's variable is unset, so the citation holds as it stands. Whether a `COMSPEC` naming a shell runs the gate's rows (G4) is outside this work (*Scope*, out).
- **G12** (executed): `gh api repos/:owner/:repo/rulesets/<id>` for both rulesets reads `lint` and `release` as the required checks, and no `pytest` leg.
- **G13** (read): issue #1880's one comment, by the owner on 2026-12-08, re-homes #1868's `gaps.md` row on the Windows run of contract rule 22's forms here, and states that #1863's Windows row is not re-homed, since its cases skip for reasons other than a POSIX shell.

## Scope

In:

1. `tests/conftest.py`: the probe of G3 reads H1's variable. Where the variable is set, the probe asks the named shell through its own `-c` and hands the guarded cases that shell. Where it is unset or empty, the probe asks `shell=True` and skips as it does at `6e9749ea3`. S1, S3 and S4 give the results. The probe's docstring states both ways.
2. `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py`: each form of contract rule 22 runs through the shell item 1 hands the case, filled with paths that shell reads as the absolute paths contract rule 22 names.
3. `.github/workflows/test.yml`: each Windows leg of the job `pytest` sets H1's variable to the value H1 gives, with a comment beside it saying why. The legs of both jobs stay as G8 lists them.
4. A case of the suite holds that every Windows leg of a job that runs the suite sets H1's variable (S5).
5. `CONTRIBUTING.md` *Running the checks*: one sentence telling a contributor on Windows to set H1's variable to Git Bash's `bash.exe` to run the cases that need a POSIX shell, and that those cases skip without it.
6. Where the orchestrator's dispatched run shows a guarded case red on Windows because a form as contract rule 22 writes it fails under Git Bash (Q1), the repair is this work item's, reached through a fold that names the unit. No case is made green by a setting of its own that an agent's shell on Windows would not have.

The cases run under `pytest-xdist`, each in its own `tmp_path`, and the variable is only read, so a concurrent run adds no case. An interrupted case leaves its files under its own `tmp_path` alone.

Out:

- The six cases G9 lists that call `bash` by name: the issue and the owner's comment (G13) ask for the probe's cases, and `frame/plan.md` *Alternatives considered* holds why they are not taken in.
- The four cases G9 lists that run a POSIX wrapper of `bin/`: their skip reasons state that the `.cmd` twin is what Windows runs.
- #1863's Windows cases, which G13 leaves out.
- The gate's own shell, and the reading of `COMSPEC` in `skills/verify/scripts/gate_key.py` (G11): what the broad gate runs is not what the guarded cases run.
- The version: `routing.md` *Why this way* leaves it to the release's own pull request.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The Windows legs run the five cases | Given a run of `test.yml` at the branch's head, when the four Windows shards run, then none of the five cases of G1 is listed `SKIPPED`, and each passes. | The orchestrator's dispatched run, read with `gh run view --job <id> --log` for each Windows shard, whose `-rfEs --no-fold-skipped` lists every skipped and failed case |
| S2 Linux and macOS are unchanged | Given H1's variable unset, when the five cases run on Linux or macOS, then they run through `shell=True` as at `6e9749ea3` and pass. | `bin/test` on the module on the build's machine, and the Linux and macOS legs of the dispatched run |
| S3 A named shell that is no POSIX shell fails the case | Given H1's variable names a program that does not start, or does not answer the probe with `one` and `two`, when a guarded case runs, then the case fails and does not skip, and its message names the variable and what the program answered. | A case that sets the variable to such a program, seen red against the probe of `6e9749ea3` |
| S4 An unset or empty variable keeps the probe of `6e9749ea3` | Given H1's variable unset or empty, when a guarded case runs, then the probe asks `shell=True`, and the case runs where it answers `one` and `two` and skips with the reason of `6e9749ea3` where it does not. | A case that drives the probe with the variable unset and with it empty |
| S5 A Windows leg without the variable is refused | Given a Windows leg of a job that runs the suite and does not set H1's variable, when the suite runs, then a case fails and names the leg. | The case of *Scope* item 4, seen red with the variable taken out of one Windows leg |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The environment variable `AGENTIC_TEST_POSIX_SHELL` holds the absolute path of a shell program that runs a command given as `<program> -c <command>`. Set and not empty, it is the shell the guarded cases run each row through, on any operating system, and a program that does not answer the probe fails the case (S3). Unset or empty, the cases use `shell=True` (S4). On the Windows legs of `.github/workflows/test.yml` its value is `C:\Program Files\Git\bin\bash.exe`, Git Bash of the runner's Git for Windows (G6). | The probe of `tests/conftest.py`; the Windows legs of `test.yml`, which set it; the case of *Scope* item 4, which reads it in `test.yml` by this name; a contributor on Windows, through `CONTRIBUTING.md` *Running the checks* |

## Rule changes

- nothing
  why: the work changes the suite, the workflow and `CONTRIBUTING.md`, and no document of `docs/` states how a CI leg reaches a shell or which cases a leg runs.

## Removes

- nothing
  why: the work adds a setting to the Windows legs and a case that holds it. No mechanism that stands runs the guarded cases on Windows, so none is replaced, and the `shell=True` probe stays for a machine where H1's variable is unset (S4).

Framed 2026-12-08 by framer, before the build.
