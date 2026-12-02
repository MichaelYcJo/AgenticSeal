# Phase 1: 1796199286-where-the-windows-seconds-of-two-modules-go

## What this phase found

### How the aid is loaded, and where a run puts its record (L1)

Phase 2 removes each item of this list. Four files changed.

- `tests/phase_clock.py`, new: the aid, a pytest plugin.
- `tests/conftest.py`: after `import pytest`, `if os.environ.get("PHASE_CLOCK_OUT"): pytest_plugins = ["phase_clock"]`, three lines with a comment. The variable names the file the aid writes. Where it is unset or empty the aid is not imported and no case sees it.
- `.github/workflows/test.yml`, the `pytest` job's steps, which `pytest-wide` shares through the YAML alias: a comment and an `env:` key on the step that runs `pytest tests/`, setting `PHASE_CLOCK_OUT` to `<runner temp>/phase-clock.jsonl` where the event is `workflow_dispatch` and `matrix.store` is set, which is a Windows shard and nothing else, and to the empty string everywhere else. A new step after the upload of the shard's part, `if: always() && github.event_name == 'workflow_dispatch' && matrix.store != ''`, uploads that file as the artifact `phase-clock-${{ strategy.job-index }}`, `retention-days: 90`, `overwrite: true`, `if-no-files-found: error`. The pytest line itself and the other steps are unchanged, and a pull request or a push run loads nothing and uploads nothing.
- `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, `test_the_upload_step_runs_always_and_only_where_store_is_set`: the case asserted that the `pytest` job holds one upload step, which the aid's step made two. The case now leaves out an upload whose name starts with `phase-clock-` and asserts about the part's upload as before. This file is not among those the frame says the wiring may change, so it is a departure, and phase 2 reverts it with the rest. Without that revert, A7's list of changed files outside the work item's directory would name this file.

The aid is in the pytest line's session, which is how the Windows leg runs it: `pytest tests/ -q -n auto ... --splits 4 --group N --store-durations --clean-durations`. `pytest_plugins` in `tests/conftest.py` is read by the controller and by each xdist worker, which import the conftest.

The record, `phase-clock.jsonl`: JSON Lines, one object for each report of a setup, call or teardown phase, in the order the controller received them. The controller writes it, so one file holds every worker's cases. Fields:

| Field | Holds |
|---|---|
| `nodeid` | the case's node id |
| `when` | `setup`, `call` or `teardown` |
| `worker` | the xdist worker's id, such as `gw3`, or `main` where there is none |
| `start`, `stop`, `duration` | the report's own, in epoch seconds and seconds |
| `outcome` | the report's outcome |
| `children` | `{program: count}` of the processes the phase started through `subprocess.Popen`; the program is the base name of the first word of the command, lowercased and without `.exe` |
| `fixtures` | for a setup, a list in build order of `{name, scope, seconds, children}`; empty for the other two phases |

A fixture's `seconds` leave out the fixtures it requests as arguments, and a fixture already built for its scope on that worker runs no hook, so it appears in the setup that built it and in no later one. `children` of a fixture counts the processes its own function started. A process started by `os.system`, `os.spawn*`, `os.fork` or asyncio is counted nowhere. A phase's `children` is not the sum of its fixtures': it also holds what the setup's other code started, outside any fixture's function.

The record leaves the runner as the artifact `phase-clock-<N>`, N the `strategy.job-index` of the Windows entry, 1 to 4 with the ubuntu entry at 0. Each artifact holds the one file `phase-clock.jsonl`. `gaps.md` `## Not verified` holds the command that downloads them.

### The frame, judged

- Every handover and `chosen` row was kept as stated. H1 states the record's fields; the aid records each, and adds the child processes of each fixture (`fixtures[].children`). That addition is a gap of the frame filled: A1 asks for the child processes of each share by program, a share is a kind of fixture, and a count for the phase alone cannot say how many of a setup's processes a build started and how many a copy did. The reader is phase 2, which sums them by H3's shares.
- G12 held: `git grep -n phase_clock` printed nothing at `7a86a7be3`.
- G7 held for the versions used here, and held beyond what it states for xdist 3.6.1 and for pytest 9.2.0 with pytest-xdist and pytest-split 0.11.0.
- `tests/requirements.txt` names `pytest` and `pytest-xdist` with no version, so a Windows run takes the newest of each at the time it runs. This machine's `bin/test` uses pytest 9.1.1 and pytest-xdist 3.8.0 in `.venv`, and the framer's probe used 8.3.4 and 3.6.1. The aid was run under three combinations: `.venv` as it stands, 8.3.4 with 3.6.1 and 0.11.0, and 9.2.0 with the newest pytest-xdist and 0.11.0.
- `tests/phase_clock.py` has no `TARGET` and no test file, as G11 says, and `tests/censuses.py` and the layout check read it without a finding.

### Seen red, and the check on the real path

The aid has no case of its own in the tree (`gaps.md` `## Not done` says why), so the claims below are of a probe and of runs, not of a suite case.

- **Real path, executed.** `PHASE_CLOCK_OUT=<file> bin/test tests/skills/test_settle.py -q --durations=0 --durations-min=0` printed `189 passed`. The record holds 567 lines, three for each of the 189 cases. A script read the record and the printed table: for each of the table's 567 `<seconds> <phase> <node id>` lines, the record holds the same phase of the same case, and the record's `duration` printed to two decimals equals the table's seconds; 0 lines differed and 0 were missing. Every line holds the nine fields, every fixture entry the four, and no non-setup line lists a fixture.
- **As the leg loads it, executed on this machine** under 8.3.4 with xdist 3.6.1 and 0.11.0, and under 9.2.0, each as `pytest tests/skills/test_settle.py -q -n auto --durations=0 --durations-min=0 -rfEs --no-fold-skipped --splits 4 --group <N> --store-durations --clean-durations`: groups 1 and 2 printed 48 passed each, and the same comparison found 0 differences over 144 lines. Under 8.3.4 the record's three phases of each case, summed, equal the case's entry in the `.test_durations` the shard wrote (the largest difference was 0.0), which is the equality H3's total and G4 rest on. Twelve workers (`gw0` to `gw11`) wrote into one file under `-n auto`.
- **A probe with known values**, executed: a module of `test_tmp_clock.py` with a module-scoped fixture that sleeps 0.3 s and starts two `git` processes, one of them through a shell string; a function-scoped fixture that requests it, sleeps 0.1 s and starts one; a fixture that requests another by `getfixturevalue` inside its function; and a case that sleeps 0.2 s and starts three. The record gave each fixture its own seconds to within 0.1 s, left the module-scoped fixture out of the second case's setup, gave the call three `git` processes, kept the setup's and the call's counts apart, and wrote one line for each phase of each case at `-n 1`. The probe also checks the program name for `C:\Program Files\Git\cmd\Git.EXE`, a bare uppercase `GIT status`, an empty command, and a quoted path with a space.
- **Mutation, executed**, `agentic mutate tests/phase_clock.py` over the probe, committed first. The first call's eight mutants all went red: a double count of a child, the `.exe` strip removed, the controller-only guard of the writer changed so a worker also writes, the reset of the phase's counts removed, the subtraction of an inner fixture's time removed, a fixture's own children left uncounted, the setup-only fixture list inverted, and a fixture's seconds taken with its inner fixtures. The second call's one mutant, the quoted-program reading replaced by `split()[0]`, went red.
- **Narrow set, executed.** `bin/test tests/behaviour tests/text tests/skills/test_deferral_check.py tests/test_workflows.py tests/test_conftest.py tests/test_censuses.py tests/test_run_tests.py -q`: 1442 passed and 16 skipped, 2 failed. One failure is the departure above, and it passes after the edit (the case file ran with `tests/test_workflows.py` and `tests/text/test_ci_gives_the_checks_what_they_need.py`: 34 passed, 1 skipped). The other, `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, fails until `gaps.md` stands, and the first phase writes it (`skills/implement/SKILL.md` *4. The closing memo*). `ruff check` and `ruff format --check` over the three Python files passed. `actionlint` over `.github/workflows/test.yml` reports only `property "split" / "store" is not defined` notes for the shared steps of `pytest-wide`, which the pytest line and the existing upload step also draw.

### What the next party needs

- A shard that crashes before pytest's session starts writes no record, and the upload step then fails the job by `if-no-files-found: error`; the part's own upload fails alike.
- The wiring cannot be shown on Windows from this machine: `runner.temp` as an environment value, the `-n auto` worker count on a Windows runner, and Popen's behaviour for a `git.exe` there. `gaps.md` `## Not verified` names who takes the runs.
- Phase 2 removes: `tests/phase_clock.py`; the three lines of `tests/conftest.py`; the `env:` key, the comment above it, and the upload step of `.github/workflows/test.yml`; and the edit to `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`.

### The closing read of the range

The read ran at `be683effb`, HEAD after the last build commit. The command was `agentic range agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go --from eb9aadf06 --out <scratch>/range.txt`. It printed `agentic range: eb9aadf0658bf1208d6a9f00d452e25a99753abc..be683effb546c3e9e824283c177c5bb23c901d20`, `wrote: <scratch>/range.txt, 657 lines`, `bound: 40 lines, printed hunks cut at it: 1` and `not printed: .../changelog.md, absent`. The one cut hunk is the first hunk of `.github/workflows/test.yml`. The file was read to its last line: the hunks of `test.yml`, `plan.md`, `gaps.md`, this record, the behaviour case, `tests/conftest.py` and `tests/phase_clock.py`, then `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md` and `gaps.md` whole.

- **Correction made by the read:** none to code or to a file this phase writes. HEAD contradicted no statement in `gaps.md`, this record or the Status cell.
- **Frame statements HEAD contradicts, named and not folded:** `frame/plan.md` *Operational impact*, *Platforms not tested*, says the three runs run the aid "on every leg the dispatch runs". The wiring loads it on the four Windows shards of a `workflow_dispatch` run alone, so the ubuntu and macOS legs load nothing. The same section's sentence that the wiring "may change `.github/workflows/test.yml` and `tests/conftest.py`" leaves out the behaviour case named in the departure above. Each sentence says what the work does, and a reader holds it against HEAD.
- **Statements the read leaves standing:** `frame/design.md` *Scope* Out says the aid "may load on every leg", which is permission, and the wiring uses less of it. `gaps.md` says the aid was run on this machine over `tests/skills/test_settle.py` and never over `pytest tests/`, which the runs in this record show.
- **Sample, not whole:** `git grep -n "PHASE_CLOCK_OUT\|phase_clock" -- . ':!agentory/threads'` found only the aid, its conftest lines and its workflow lines. `git grep -n "upload-artifact" -- tests docs CONTRIBUTING.md skills` found only the case edited above. The sample stops at those words, so a sentence about the `pytest` job's steps that uses neither is not reached.
