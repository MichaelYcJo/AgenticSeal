# Phase 1: 1796223381-test-records-cases-in-process

## What this phase found

**The frame held.** Each path, definition and coordinate that the phase stood on was opened at HEAD before the build: `Test_module`, the module's `check`, `entry`, `small_pass`, `confirming`, the `ready` fixture, `_branch_template`, and `lib/gitcmd.py` starting each `git` through `subprocess.run`. No `chosen` row and no handover was built other than as stated.

**L1, the spelling of H1's keys and how the medians are taken** (left to the build; the orchestrator and phase 2 read the line). The line is `records-split ` and one JSON object written by `json.dumps(report, sort_keys=True)`, so the keys print in alphabetical order. The object holds:

| Key | Holds |
|---|---|
| `platform` | `sys.platform` |
| `python` | `platform.python_version()` |
| `bare_python_s` | seconds of one `python -c pass`, taken once after the five repetitions |
| `reps` | a list of five objects, in the order run |
| `median` | one number per key listed below, over the five repetitions, by `statistics.median` |

A repetition holds `build_s`, the seconds of `small_pass` and `confirming`; `build_gits`, the `subprocess.run` calls the build makes; `process_s` and `process_exit`, the run through `entry`; `inproc_s` and `inproc_exit`, the call of `chain.main` through the module's `check`; `inproc_gits` and `inproc_git_s`, the `subprocess.run` calls inside that call and the seconds spent in them; `process_gits`, the count of files `GIT_TRACE2_EVENT` wrote over one more run through `entry` outside the timed runs; and `process_traced_exit`, that run's exit code. `process_traced_exit` is a key H1 does not name: it lets the reader see that the traced run exited 0 before it trusts `process_gits`. The order of the two timed runs alternates, the process run first in the repetition 0 and then in each even one. `median` holds `build_s`, `build_gits`, `process_s`, `inproc_s`, `inproc_gits`, `inproc_git_s` and `process_gits`. It holds no median of the exit codes, which a reader checks in `reps`.

**What counts a `git` process.** The probe replaces `subprocess.run` for the span of each timed call, and `lib/gitcmd.py` and `tests/conftest.py` `git` both start `git` through that attribute, so the count and the seconds are those of the calls made from the caller's side. A call of the build that starts anything but `git` would be counted too; the build starts none.

**The run on the build's machine** (macOS, Python 3.12.11, `-p no:xdist`): the line printed `build_gits` 14, `inproc_gits` 38 and `process_gits` 38, so both runs start the same processes, as G4 found. Every `process_exit`, `inproc_exit` and `process_traced_exit` is 0. The medians are `build_s` 0.294, `process_s` 0.697, `inproc_s` 0.706 and `inproc_git_s` 0.700, and `bare_python_s` is 0.016. Two runs on this machine gave medians within 0.005 s of each other, and this paragraph and the next quote the second, the run whose output the phase's *Verified by* names.

**The second timed run is the slower one on macOS.** In the repetitions where the process run went first (0, 2, 4), `process_s` is 0.697, 0.672 and 0.674 and `inproc_s` is 0.711, 0.720 and 0.706. Where the call in the process went first (1, 3), `inproc_s` is 0.657 and 0.656 and `process_s` is 0.735 and 0.732. So whichever run comes second is slower by 0.01 s to 0.08 s, which is of the size of the interpreter's part G4 measured (0.05 s), and the median of the process less the in-process figure over all five (0.697 less 0.706, which is negative) mixes the two orders. Phase 2 reads A1's interpreter part per order as well as by the median. The alternation H1 asks for is what makes this visible; the probe does not change for it.

**No case is seen red, and no mutation is run.** The probe adds a measurement and asserts nothing: it ends in `pytest.skip` whatever the exit codes are, and each exit code and each count stands in the report for A7 to read. A case that asserts nothing has no guard to delete, so contract rule 15's red and `agentic mutate` have nothing to break. What stands in their place is a run: the phase's command on the build's machine printed the `SKIPPED` line of H1 and exited 0.

**The real-path run on the build's machine.** `bin/test tests/skills/test_chain_check.py -q -rfEs --no-fold-skipped -k test_times_one_records_case_in_three_parts -p no:xdist` exited 0 and printed one `SKIPPED tests/skills/test_chain_check.py::Test_module::test_times_one_records_case_in_three_parts - Skipped: records-split {...}` line. The `-p no:xdist` flag is the builder's; the workflow's leg runs `-n auto`, where the probe's seconds can differ from a run with one worker, and that is what the leg's own line shows.

**The suite command of the phase.** `bin/test tests/skills/test_chain_check.py tests/behaviour tests/text -q` printed 1377 passed and 17 skipped, with one failure before this record's `gaps.md` stood: `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks each directory that holds a `frame/` for a `gaps.md`. The first phase writes `gaps.md` as it closes, and the case is the one its docstring says runs at every phase boundary; it passes once `gaps.md` stands. The same command run again after `gaps.md` was written printed 1378 passed and 17 skipped, exit 0.
