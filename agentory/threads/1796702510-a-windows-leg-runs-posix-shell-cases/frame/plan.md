# Implementation Plan: a Windows leg runs the POSIX shell cases (#1880)

## Technical context

The tree as read at `6e9749ea3`.

- `tests/conftest.py`, which holds the probe the issue names and the shell probe the `bash` cases use: `frame/design.md` G3 and G5.
- `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py`, the probe's one caller, which reads contract rule 22's forms from `skills/agent-contract/SKILL.md` and runs them: G2 and G3.
- `.github/workflows/test.yml`, whose job `pytest` runs four Windows shards and whose `workflow_dispatch` the orchestrator uses for the Windows run: G1, G7 and G10.
- `tests/text/test_ci_gives_the_checks_what_they_need.py` and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, which hold the workflow's legs: G8.
- `CONTRIBUTING.md` *Running the checks*, where a contributor reads how to run the suite.
- CPython's `subprocess` on Windows and the runner's `PATH`, which rule out two ways of reaching Git Bash: G4 and G5.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The guarded cases call a POSIX shell by its own `-c`, named by H1's variable, which the Windows legs of `test.yml` set to the runner's Git Bash; where the named shell does not answer, the case fails (`frame/design.md` *Scope* items 1 to 4) | The value H1 gives is not where the runner keeps `bash.exe` (G6 reads `git.exe` there and no run read `bash.exe`): every guarded case fails on Windows, which the orchestrator's dispatched run shows before the broad run, and the builder corrects the value | chosen: it reaches Git Bash where G4 and G5 show `shell=True` and `PATH` do not, the workflow states which shell a leg runs the rows through, and a leg that names a wrong shell fails loudly instead of skipping, which is the defect #1880 reports |
| Set `COMSPEC` to Git Bash on the Windows legs, so that `shell=True` reaches it and the cases stay as they are | Python starts `<COMSPEC> /c "<row>"`, and bash reads `/c` as a script path (G4): the probe answers nothing and the five cases still skip | rejected |
| The probe looks up `bash` or `sh` on `PATH` on Windows | On the runner `bash` on `PATH` is the WSL launcher with no distribution (G5): the probe skips the cases as it does now, and nothing on the leg says they were meant to run | rejected |
| The probe derives Git Bash from the location of the `git` it runs, with no variable | A `git` that is not Git for Windows, or a layout that moves, gives no shell, and the cases skip with no line of the workflow saying a leg meant to run them, so no case can hold the leg to it (S5) | rejected |
| A fifth Windows job that runs only the guarded module | The leg pays a Windows job's fixed cost on every run for five cases the four shards can run (G7 leaves each shard more than half its budget), and a fifth Windows entry of `pytest` changes the leg list G8's case holds | rejected |
| Record why no leg runs the cases, the issue's second answer | The runner has Git for Windows (G6), so the reason would be cost alone, and contract rule 22's forms stay unrun on Windows, which leaves the row G13 re-homed open | rejected |
| Also run the six cases that call `bash` by name (G9) through H1's variable | Each of the six has never run under Git Bash, and a red one costs this release item a repair outside what the issue and the owner's comment (G13) ask; their cause is a different call, `bash` by name on `PATH`, and H1 lets a later item take them in by the same variable | rejected |
| The probe keeps asking `shell=True` where H1's variable is unset (`frame/design.md` *Scope* item 1, S4) | A Windows machine with neither the variable nor a POSIX `COMSPEC` skips the cases as it does now; `CONTRIBUTING.md` *Running the checks* tells a contributor there what to set | chosen: the premise that keeps the structure holds, checked: on Linux and macOS `shell=True` is `/bin/sh` (S2), so what the cases measure there is unchanged, and the citation in `skills/verify/scripts/gate_key.py` that names this probe holds as it stands (G11) |
| Replace the `shell=True` path: the cases always run a named shell, `/bin/sh` where none is named | On Linux and macOS the run is the same, and the citation in `skills/verify/scripts/gate_key.py`, which names the probe as the place a `COMSPEC` shell is asked, goes false and is owed an edit in a script whose subject is the gate | rejected |
| The probe's new behaviour stays in `tests/conftest.py`, which holds the platform probes the suite's cases share (`frame/design.md` *Scope* item 1) | The file grows by the reading of one variable | chosen: which shell a case's row runs through is the subject the probe already answers, so the work adds no new subject, and one place keeps answering it |
| The variable's reading in a test module of its own | Two places answer which shell runs a case's row, the probe of `tests/conftest.py` for `shell=True` and the new module for the variable, and a later case can ask one and not the other | rejected |
| The Windows run is the orchestrator's dispatch of `test.yml` on the pushed branch, and no row of `questions.md` asks a person for it | The dispatch is not taken: phase 1's *Verified by* cell names it, and `gaps.md` keeps its row open until the orchestrator closes it | chosen: `skills/implement/SKILL.md` *3. The SDD file set* gives `a person` a run that needs a platform no machine of the run has, and the dispatch reaches the runner's Windows legs (G10), as `skills/code-review/orchestration.md` *Where the work's risk is platform-specific, run the other platforms before the broad run* has the orchestrator take it |
| Where `test.yml` sets H1's variable: a value of each Windows matrix entry, the job's `env` or the pytest step's `env` | A matrix value adds the path to each Windows leg's job name, which no reader keys on | left to the build: no other person, program or later phase breaks on either way. `.github/scripts/release_report.py` reads a leg's operating system and Python from its job name whatever values follow them, no ruleset requires a `pytest` leg's name (G12), the cases G8 lists hold neither an entry's keys nor an `env`, and the case of *Scope* item 4 is built in the same phase |
| The form of the paths the guarded module fills contract rule 22's placeholders with under a named shell, such as `C:/...` or a quoted `C:\...` | An unquoted `C:\...` reaches git as another path, since bash removes its backslashes (executed: `bash -c 'echo C:\Users\x'` prints `C:Usersx`), and the case fails on its fill and not on the form | left to the build: the proofer stands on it, since whether a case runs the forms as an agent's shell on Windows reads them is the proofer's to judge; the builder writes what it took in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The Windows legs run the five cases of contract rule 22's forms through Git Bash, a wrong shell fails the case instead of skipping it, and the suite refuses a Windows leg that drops the shell. `frame/design.md` *Scope* items 1 to 5, H1; item 6 where Q1 brings it | `bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/test_conftest.py -q`; `bin/test tests/text/test_ci_gives_the_checks_what_they_need.py tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/test_workflows.py -q`; `bin/test tests/test_censuses.py -q`; and `bin/test` on the file of *Scope* item 4's case where it stands in none of these. Runs on the real path: S2 by the first command on the build's machine, with real git and `/bin/sh`; S3, S4 and S5 by their cases, each seen red as the scenario's cell states; S1 needs Windows, which the build's machine lacks, so the orchestrator takes it as the dispatch of `.github/workflows/test.yml` on the pushed branch and reads each Windows shard's log for the five cases, as `skills/code-review/orchestration.md` *Where the work's risk is platform-specific, run the other platforms before the broad run* states | `84694a75a` |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1883 | Contract rule 22 in `skills/agent-contract/SKILL.md`. #1883's issue asks a change to the clone of contract rule 22. The guarded cases read the rule's body, its status sentence and its fenced forms, and this work runs them on Windows. Where Q1 brings a repair of a form (*Scope* item 6), both change the rule. Read 2026-12-08: #1883's branch holds its routing commit `e542d3640` and no committed frame | #1880 | This work's diff is the smaller and stands outside the contract unless Q1 brings a repair, so it is likelier to be cleared first. Once it merges, #1883's own CI and its dispatched run run the rule's forms on Windows, so a defect #1883's edit brings to them is found in #1883's rounds, where its edit is the change under review |

The other items the spawn names, #1884, #1885, #1888, #1886 and #1879, were read on 2026-12-08 by their issues, and #1886's and #1879's by their committed frames: none changes `.github/workflows/test.yml`, `tests/conftest.py`, the guarded module, `CONTRIBUTING.md` *Running the checks* or contract rule 22, and none reads what this work changes.

## Operational impact

- A new environment variable, `AGENTIC_TEST_POSIX_SHELL` (`frame/design.md` H1), read by the suite alone. The Windows legs of `test.yml` set it. A contributor on Windows sets it to run the cases that need a POSIX shell, and without it those cases skip as before.
- The Windows shards run five more cases (G7 reads each shard at most 5 min 7 s against its 10-minute budget).
- Failure direction: the Windows legs fail more. A leg fails where the named shell does not answer, or where contract rule 22's forms fail under Git Bash. That is the cheaper mistake here, since a silent skip is the defect #1880 reports, and no ruleset requires a `pytest` leg (G12).
- Prompt budget: none. The change asks no person anything.
- Platforms not tested by the build: Windows. The orchestrator's dispatched run takes the Windows legs before the broad run.
- What it reads: the change is to the suite and a CI leg, not to a gate, and reads no form of the plugin's records.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | What did the reading of the frame against the issue at the spawn propose? 0 proposals: 0 agreed, 0 agreed with a change, 0 rejected. | the frame as committed at `2cf9419f1` | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-08 | Which prefix the pull request's title takes: `test:`. The five cases that run contract rule 22's forms skipped on every Windows shard, and the work makes the Windows legs of the repository's own suite run them through Git Bash; it changes `.github/workflows/test.yml`, the suite's fixture and its cases, and the line of `CONTRIBUTING.md` that tells a contributor how to run them, and nothing a user of the plugin meets. | `changelog.md`; `git diff --stat 2cf9419f1 HEAD` changes `.github/workflows/test.yml`, `CONTRIBUTING.md`, `tests/conftest.py` and three test files outside the records | `skills/commit-pr-convention/SKILL.md` *Commit messages*, the prefix table |
