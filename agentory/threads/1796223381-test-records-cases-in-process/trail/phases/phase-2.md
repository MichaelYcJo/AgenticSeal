# Phase 2: 1796223381-test-records-cases-in-process

## What this phase found

**The frame held.** Before the build the phase opened the Windows row of `gaps.md` and checked it against the line it quotes: the median of the five `process_s` is 1.177 s, of the five `inproc_s` 1.091 s, of the five `inproc_git_s` 1.087 s, of the five `build_s` 0.684 s, and the union's 62.31 is the sum of 54.30 and 8.02 to two decimals. No `chosen` row and no handover was built other than as stated, and the branch below the threshold builds one: the probe's removal.

**D5's branch.** The predicted saving is 19 x 0.086 = 1.63 s (A1, below), which is under D5's 6.60 s, so the phase takes the branch of *Scope* item 7. It removed the probe (`git revert --no-commit 0ce56f356`, committed as `bdca2f769`), converted no case and changed no docstring. The saving also stands below the issue's ceiling of 66.4 s by a factor of about 40, a figure the issue states and the phase did not open.

**A1, what one case's seconds are made of on Windows.** Read from the `records-split` line of run 46913564942, the Windows job's whole line as `gaps.md` quotes it, at `a4fc04f16`, attempt 1. Seconds, by repetition 0 to 4 (the process run first in 0, 2 and 4, the in-process call first in 1 and 3), then the median. The two derived columns are the phase's arithmetic over the line's keys, executed with `python3 -I`.

| Part | Rep 0 | Rep 1 | Rep 2 | Rep 3 | Rep 4 | Median |
|---|---|---|---|---|---|---|
| Build, `build_s` | 0.988 | 0.684 | 0.642 | 1.024 | 0.678 | 0.684 |
| Process run, `process_s` | 1.183 | 1.159 | 1.157 | 1.177 | 1.211 | 1.177 |
| In-process run, `inproc_s` | 1.100 | 1.086 | 1.089 | 1.091 | 1.099 | 1.091 |
| The check's `git`, `inproc_git_s` | 1.096 | 1.082 | 1.085 | 1.087 | 1.095 | 1.087 |
| The check's own work, `inproc_s` less `inproc_git_s` | 0.0039 | 0.0038 | 0.0038 | 0.0039 | 0.0039 | 0.0039 |
| The interpreter's part, `process_s` less `inproc_s` | 0.083 | 0.073 | 0.068 | 0.086 | 0.113 | 0.083 |

The counts are the same in each repetition: `build_gits` 14, `inproc_gits` 38 and `process_gits` 38, and each of `process_exit`, `inproc_exit` and `process_traced_exit` is 0, so the line is a reading by A7. `bare_python_s` is 0.018 s. The interpreter's part as the difference of the two medians is 0.086 s, and as the median of the five differences 0.083 s; the five differences span 0.068 s to 0.113 s. The order of the runs does not separate them on Windows, as it did on macOS (`trail/phases/phase-1.md`): the process run first gives 0.083, 0.068 and 0.113, and the in-process call first gives 0.073 and 0.086.

The predicted saving is 19 x 0.086 = 1.63 s by the difference of the medians, 19 x 0.083 = 1.57 s by the median of the differences, and 19 x 0.113 = 2.14 s at the dearest repetition. Each is below 6.60 s, so the branch does not turn on which reading is taken.

Where one case's seconds go, in the median repetition: the check's 38 `git` processes take 1.087 s, 28.6 ms each, and are 92 % of the process run's 1.177 s; the build's 14 `git` processes take 0.684 s, 48.8 ms each; the interpreter's start, the stream setup and the exit through `sys.exit` take 0.086 s; the check's own Python takes 0.004 s. The interpreter's part is 7 % of the process run, so the process boundary is not where the Windows seconds are.

**A2, the cost before the change.** The union of `test-durations` of the same run, by H5's command, printed `19 62.31 54.30 8.02` (entries, sum, the 17 cases of *Scope* item 4, the two cases H4 keeps), as `gaps.md` quotes the orchestrator's read; the phase did not run the command, since the artifact is the orchestrator's download (read). Beside G1's three runs, whose sums are 81.0 s, 83.8 s and 87.6 s, this union is 18.7 s to 25.3 s lower, a swing of 11 to 15 times the 1.63 s the conversion predicts. The two kept cases sum 8.02 s here against 5.4 s to 7.9 s in G1's runs. The runs differ by more than the saving, which is the reason D5 gives for building nothing the issue's last check could not show.

**The follow-up draft (H6).** Q1 of `frame/questions.md` runs on its default, so the draft stands here and no issue is opened.

Title: `perf: the 19 Test_records cases of test_chain_check.py spend 1.1 s of 1.2 s a check run in 38 git processes, and 0.7 s building their state in 14`

Body, written as the issue would carry it:

- Where: `tests/skills/test_chain_check.py`, class `Test_records`, 19 cases; `skills/code-review/scripts/chain_check.py` *records*, which starts the check's `git`; `tests/conftest.py` *commit_everything* and *git_out*, which start the build's.
- The measurement: #1792's probe on the Windows leg, run 46913564942 at `a4fc04f16`, medians of five repetitions of the state of `test_accepts_a_small_pass_the_inspection_confirms`. One check run is 1.177 s, of which the check's 38 `git` processes are 1.087 s (28.6 ms each), the interpreter's part 0.086 s and the check's own Python 0.004 s. The state's build is 0.684 s over 14 `git` processes (48.8 ms each). The conversion of the cases to a call of `main` in the test process, which #1792 asked for, predicts 19 x 0.086 = 1.63 s of a union of 62.31 s, below the 6.60 s spread of three earlier unions, so #1792 did not build it.
- The processes: the 38 are 14 `diff-tree`, 6 `show`, 5 `rev-parse`, 4 `merge-base`, 3 `ls-tree`, 3 `rev-list`, 1 `diff`, 1 `cat-file` and 1 `log` (G5 of `frame/design.md`, counted on macOS; the Windows line's 38 equals that count, and the mix on Windows was not read).
- The change proposed for the larger part, the check's `git`: the records arm hands the 14 `diff-tree` calls to one `git diff-tree --stdin` and the `show` and `cat-file` reads to one `git cat-file --batch`, which leaves about 38 less 14 less 7 plus 2 = 19 processes where the commits are known before the first call. At the median cost of a process the arm's `git` falls from 1.087 s to about 0.54 s, 0.55 s a run, which over the 21 process runs one pass of the class starts is about 11.5 s. This is a change to a gate (`skills/code-review/scripts/chain_check.py`), so the issue states that it must leave each refusal and each verdict as they stand and names the cases of `Test_records` and `Test_main` as its check. The figures after it are the phase's estimate from the median per-process cost, not a measurement.
- The smaller part, the build: 14 `git` processes of the state through `small_pass` and `confirming`; building it through `imported` is the alternative D8 of `frame/plan.md` left open, and its saving is the build's 0.684 s less what `imported` costs, which no run has read.
- What shows the saving: the command of H5 of `frame/design.md` over `.test_durations` of a `workflow_dispatch` of `tests` at the change's commit, set beside this union's 62.31 s, `19 62.31 54.30 8.02`, and G1's three sums; a saving under the spread of those runs is not shown by the command, so the issue asks for the probe's line beside it.

**L2 and L3.** L2 (the mutations of the records arm) and row A3 name moved cases, and none moved, so no mutation is run and none is written. L3 (further places that state how `Test_records` runs the check) finds none to change, since the class and the docstrings of *Scope* item 5 keep what they say while `entry` stays the path of all 19 cases.

**No case is seen red, and no mutation is run.** The phase adds no behaviour: it removes a case that asserted nothing. A rename or a removal is proved by the cases the tree already has (`skills/verify/SKILL.md` *The narrow command still has to be able to fail*), and the proof here is the suite below and the empty diff against the base (A8).

**The removal search and the diff against the base (A6, A8).** `git grep -n -e records-split -e test_times_one_records_case_in_three_parts -- . ':!agentory/threads/1796223381-test-records-cases-in-process'` printed nothing and exited 1 (executed, at `bdca2f769`). `git diff --name-only 8a037eb76 -- . ':!agentory/threads/1796223381-test-records-cases-in-process'` printed nothing and exited 0, so the work's change outside its own directory is empty (row A8), and `tests/skills/test_chain_check.py` is at the base's bytes.

**The suite command of the phase.** `bin/test tests/skills/test_chain_check.py tests/behaviour tests/text -q` exited 0 and printed `1378 passed, 16 skipped, 1 warning`, one skip fewer than phase 1's 17, which is the probe's `pytest.skip`. `uvx ruff check` and `uvx ruff format --check` over `tests/skills/test_chain_check.py` each exited 0 (executed, at `bdca2f769`). The one warning is a citation near-miss in `skills/code-review/SKILL.md`, a file this work does not touch.

**What the pull request reads.** `Part of #1792`, by `frame/plan.md` *Operational impact*, because the issue's second step is not built and its last check has no change to read. No run after the change is taken, and the work ships nothing a release note states, so the phase writes no `changelog.md`.
