# Implementation Plan: the 19 Test_records cases run the check in process (#1792)

## Technical context

The tree as read at `8a037eb76`.

- `tests/skills/test_chain_check.py` *the small pass the inspection confirms (#1725)*: `entry`, `small_pass`, `confirming` and `Test_records`, whose cases G3 of `frame/design.md` reads; *check*, the module's in-process call, and the fixtures G10 reads; and `Test_module`, where the probe stands (G7).
- `tests/conftest.py` *chain_check_run*, *commit_everything* and *git_out*, and the removal of every `GITHUB_` variable at import (G10).
- `skills/code-review/scripts/chain_check.py` *main* and *records*, and `lib/gitcmd.py`, which starts each `git` (G11). Neither changes.
- `tests/lib/test_small_change.py`, its module docstring (G12).
- `.github/workflows/test.yml`, the pytest line every leg runs and the `durations` job's `test-durations` union (G8). It does not change.
- The runs of #1605 that G1 reads, and the probe on macOS that G4 and G5 read.

## Alternatives considered

Rows D1 to D8 are decisions with the alternatives dropped beside them. Rows L1 to L3 are left to the build.

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. The probe times each part by wall clock in the case: the build, a run through `entry`, and a call of `chain.main` in the process with `subprocess.run` wrapped to time and count the check's `git` processes; one untimed run through `entry` under `GIT_TRACE2_EVENT` counts the process run's `git` processes (H1) | The in-process call stands for the process run's `git` processes, which holds only where both start the same ones | chosen: the wrapped call times each `git` from the caller's side, the cost of starting it included, and the traced count shows the two runs start the same processes, as G4 showed on macOS. The interpreter's part is then the process run less the in-process run of the same state, which no trace of git can give |
| `GIT_TRACE2_PERF` as the timer of the `git` processes | git's trace starts its clock inside the process, so it leaves out what starting the process costs: 0.119 s of 0.66 s on macOS (G5), and the share that the workflow's comment puts at 60 ms a spawn on Windows | rejected |
| A `git` shim on `PATH` that times each call | The shim is a process of its own in front of each `git`, so it adds a start to every call it times, and the case's helpers and the check reach `git` by different routes on Windows | rejected |
| D2. Two cases keep the check's entry point: `test_accepts_a_small_pass_the_inspection_confirms` and `test_refuses_a_commit_after_the_last_record_where_the_tail_is_not_small` (H4) | A defect only a process shows, in the stream setup under `__main__` or the exit through `sys.exit(main())`, is caught by those two alone | chosen: they are one exit 0 and one exit 1 of the arm #1725 added, each in one process run, and after the change no other case of the module runs the check as CI runs it over a branch it judges (G6). Every other part of the cases' path runs in the process too (G11) |
| All 19 cases keep `entry` | The class keeps costing 81.0 s to 87.6 s on Windows (G1) for 21 process starts, of which two hold what only a process holds | rejected |
| No case keeps `entry` | No case of the module runs the check's entry point over a judged branch (G6), and the promises #1725's frame ran on the real path lose that run | rejected |
| The refusing case kept on `entry` is `test_refuses_a_rejected_finding_of_the_last_record_as_before` | It holds a refusal that stood before #1725, so it carries no part of the arm #1725 added through the process | rejected |
| The refusing case kept on `entry` is `test_prints_the_owed_confirmation_on_a_draft_and_as_a_notice_inspecting` | It runs two processes, the class's dearest case at 7.51 s in #1605's reading, and a draft's exit 0 adds no exit code A11 lacks | rejected |
| D3. The probe is a case of `Test_module` in `tests/skills/test_chain_check.py`, and its report is the reason of its `pytest.skip`, which every leg's summary prints whole (G8) | The case runs on every leg of the dispatch and on the build's machine, and a later leg's pytest could print skips otherwise | chosen: no file but the module changes, and `--no-fold-skipped` is the flag the workflow carries so a leg's log answers a question deferred to it. A7 holds a run whose log lacks the line |
| An upload step in `.github/workflows/test.yml` for a file the probe writes | The workflow and the case of `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` that counts the `pytest` job's upload steps change and change back, as #1605's phase 1 and 2 had to | rejected |
| A class of its own for the probe | The layout check refuses a `Test_<name>` that names no definition of the target (G7) | rejected |
| A module of its own for the probe | A second file whose `TARGET` is the check is refused for its name, and a file with no `TARGET` stands in `tests/behaviour/` or `tests/text/` with a ground in words (`CONTRIBUTING.md` *The test layout*); the probe is one case that leaves in phase 2, not a subject | rejected |
| D4. One dispatch at phase 1's commit gives both the probe's line and the union before the change | The probe's case adds its seconds to one Windows shard of that run | chosen: phase 1 changes no case of `Test_records`, so that run's 19 entries are the cases before the change, read on the same day as the run after it. The two kept cases are in both runs on the same path, so the ratio of their sums after to before shows how far the two runs differ, beside the 17 moved cases' ratio (row A5) |
| A run at `8a037eb76` before phase 1, and a second for the probe | One more run of every leg, for a figure the run at phase 1's commit gives | rejected |
| Three runs before and three after, as #1605 took | Six runs of every leg. G1's spread over three runs, 81.0 s to 87.6 s, stands beside the reading, and the within-run ratio of D4 reads the drift between the two runs | rejected |
| D5. Phase 2 goes ahead whatever the reading of A1 shows, and waits for H2 because it removes the probe and writes the reading | A small interpreter's part, as G4 found on macOS, makes a small saving | chosen: the issue orders the change; the two cases of D2 keep what a process holds, so the change loses no pin (A3); and A1 states the predicted saving, so the owner reads a small one as a measured figure |
| Phase 2's scope set by the reading of A1 | The frame leaves the issue's request to a figure the build reads | rejected |
| D6. A moved case is held to what it pinned by mutations of the records arm: under each, the class at phase 2's commit fails the same cases as the class at `8a037eb76`, and each case fails under one or more (row A3) | Mutations the build picks can miss a guard a case names | chosen: contract rule 15 asks each case to be seen red, and a moved case's assertions read what the in-process call captured, so a capture that returned nothing would pass `chain.VERIFYING_ROUND not in out` and `chain.CONFIRMATION_OWED not in out`. The same failures on both sides show the move kept each pin. L2 leaves the mutations, and the proofer reads them |
| No case is seen red, since the assertions do not change | A moved case whose capture is empty passes its negative assertions | rejected |
| Each moved case seen red against the check before #1725 | It needs the tree before #1725 loaded in the process with its siblings, for what the mutations of D6 show on this tree | rejected |
| D7. The run after the change is a `workflow_dispatch` at the work item's HEAD once the last round leaves no finding open (H5) | A fix after it changes the cases it read, and the run is taken again | chosen: a dispatch runs as the run before it did (D4), and `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places runs on the real path after the rounds |
| The pull request's own `tests` run as the run after | It runs at a commit after the inspection, and its event differs from the run before | rejected |
| D8. Each case's state keeps its build through `small_pass` and `confirming` | The case's own `git` processes stay in each case's seconds | chosen: the issue names the process boundary; A1 gives the build's seconds on Windows, so a change to it, such as one `imported` call, can be opened on that figure. The owner left the module's other drafts in the records |
| The state built through `imported`, in this work | A change the issue does not ask for, sized on a figure this frame does not have | rejected |
| L1. The spelling of the keys of H1's object, and how the probe takes its medians | A reading that cannot find a figure in the line | left to the build: the orchestrator and phase 2 read the line, so phase 1 writes each key with what it holds in `trail/phases/phase-1.md` under `## What this phase found` |
| L2. The mutations of the records arm that row A3 runs | A mutation that kills no case, or a guard no mutation reaches | left to the build: the proofer reads them, so phase 2 writes each mutation, its command and the cases that failed at `8a037eb76` and at its commit in `trail/phases/phase-2.md` under `## What this phase found` |
| L3. Each further place outside the policy root that states how `Test_records` runs the check, beyond those G12 lists | A docstring left saying the cases run the check's entry point | left to the build: the proofer reads the change, so phase 2 names each further place it changes in `trail/phases/phase-2.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* item 1, its adding half; H1; the open row of H2 in `gaps.md` | `bin/test tests/skills/test_chain_check.py tests/behaviour tests/text -q`. On the real path, on the build's machine: `bin/test tests/skills/test_chain_check.py -q -rfEs --no-fold-skipped -k test_times_one_records_case_in_three_parts` prints one `SKIPPED` line whose reason opens with `records-split ` and holds each field of H1, both runs of each repetition exiting 0 and the two counts of the check's `git` processes equal. On the Windows leg, the run of *Scope* item 2 needs a platform the build's machine lacks, so the orchestrator takes it after the phase closes and before phase 2 is spawned, and closes H2 | |
| 2 | H1, H2 | *Scope* item 1, its removing half; *Scope* items 3, 4 and 5; H3, H4; the open row of H5 in `gaps.md` | `bin/test tests/skills/test_chain_check.py tests/lib/test_small_change.py tests/behaviour tests/text -q`. Row A3's mutation runs, each `bin/test tests/skills/test_chain_check.py -q -k Test_records` against the mutated check, with the class at `8a037eb76` and at the phase's commit. `git grep -n -e records-split -e test_times_one_records_case_in_three_parts -- . ':!agentory/threads/1796223381-test-records-cases-in-process'` prints nothing and exits 1, where at phase 1's commit it prints the probe's lines (G13). `git diff --name-only 8a037eb76 HEAD -- . ':!agentory/threads/1796223381-test-records-cases-in-process'` prints `tests/lib/test_small_change.py` and `tests/skills/test_chain_check.py` alone; where the release branch has been merged into this branch since, the merge base of `HEAD` and the release branch stands in place of `8a037eb76`. On the real path: rows A1 and A2 from the run H2 names, each figure quoted with the line or the command that printed it; row A4 by the suite command above, whose two cases of H4 run `chain_check.py` as a process. On the Windows leg, the run of *Scope* item 6 needs a platform the build's machine lacks, so the orchestrator takes it once the last round leaves no finding open, and closes H5 | |

## Overlap with the release

The spawn names #1786 and #1787 as the release's other items, and `gh issue list --milestone "release: 0.48.1"` printed the two beside #1792 on 2026-12-03. #1786 merged into the release branch as #1794 (`6183c7341`) and #1787 as #1795 (`9d407f185`), both before this branch was cut from `9d407f185`, and `git show --name-only` of each printed none of `tests/skills/test_chain_check.py`, `tests/lib/test_small_change.py`, `tests/conftest.py`, `skills/code-review/scripts/chain_check.py`, `lib/small_change.py` and `.github/workflows/test.yml`. So no open item of the release meets this work. This work item carries no version move: the release's version moves at its end, in a pull request of its own.

## Operational impact

No migration, environment variable, dependency or compatibility break, and no gate changes. Phase 1's commit carries the probe of *Scope* item 1, and phase 2 removes it, so the base receives changed cases and docstrings of `tests/skills/test_chain_check.py` and a changed docstring of `tests/lib/test_small_change.py` alone. The orchestrator pushes this branch and dispatches `tests` on it twice, for H2 and H5. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
