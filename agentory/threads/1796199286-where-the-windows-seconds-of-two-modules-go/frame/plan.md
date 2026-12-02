# Implementation Plan: where the Windows seconds of two test modules go (#1605)

## Technical context

The tree as read at `7a86a7be3`.

- `.github/workflows/test.yml`, the `pytest` job's Windows entries, the `durations` job and the pin of pytest-split. What the Windows leg runs, uploads and keeps is G8 of `frame/design.md`, and what pytest-split 0.11.0 stores for a case is G4.
- `tests/conftest.py`, the section under the comment `a slow case is named`. Its reading of a setup as a module's cost is G9.
- `tests/skills/test_chain_check.py` and `tests/skills/test_settle.py`, the two modules the reading reads. How their fixtures are scoped is G10.
- `CONTRIBUTING.md` *The test layout*, the threshold's paragraph, which D5 keeps.
- `skills/verify/scripts/test_layout.py`, whose check needs no test file for the aid (G11).
- The runs the issue names and the run at this base's code: G1 to G3 and G5 to G6.

## Alternatives considered

Rows D1 to D9 are decisions with the alternatives dropped beside them. Rows L1 to L3 are left to the build.

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. A measuring aid in a module of its own, `tests/phase_clock.py`, that records H1 through a hook wrapper on each fixture's setup and each case's report, loaded on the Windows leg for the runs of *Scope* item 2, and removed with its wiring by phase 2 | The reading's numbers rest on code that is gone from the tree at the pull request. A round that doubts one has to read the aid at phase 1's commit, and a second measurement has to bring the aid back | chosen: the aid times each fixture apart from the fixtures it requests, and its timings reach the controller under xdist (G7). Phase 1's Status cell names the commit that holds it, so a round reads it there, and `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps nothing that has caught nothing |
| A lasting aid behind a `workflow_dispatch` input, so a later contributor can take the same reading | The workflow and the conftest carry a mechanism with no record of a catch, which every later edit of either reads around | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against*. A later reading can restore the aid from phase 1's commit |
| The outputs the leg already writes: the `test-durations` union and each job's `--durations=50` table | A job prints 50 phases, the 50th at 1.63 s to 1.73 s (G6), so most phases of the modules' 511 cases at this base are never printed, and no output splits a setup into builds and copies | rejected |
| A temporary `--durations=0`, with a setup's builds told apart from its copies by which case ran first on each worker | A case's setup can hold one build, several or none beside its copy (G10), so the split would be a guess from the order of the cases | rejected: the fixture hook of D1 measures it |
| The measurement taken on macOS, where the build runs | The question is the Windows leg's seconds, and the price of one child process differs by platform as the comment over the pytest line of `.github/workflows/test.yml` states | rejected |
| D2. Two crafter phases with the orchestrator's runs between them: phase 1 builds the aid, the orchestrator pushes and dispatches the runs and records them as H2 states, and phase 2 writes the reading and removes the aid | The runs are taken before any round, where `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places the orchestrator's runs after the rounds | chosen: the runs are phase 2's input, so they cannot wait for the rounds. Pushing the work item's branch and a workflow run on it are the run's own acts (`docs/running/the-run.md` *The run*), and the crafter takes neither (contract rule 6) |
| One crafter phase that builds the aid, waits for the runs and writes the reading | The crafter cannot push the branch or dispatch a run (contract rule 6), so the phase cannot close | rejected |
| The orchestrator writes the reading after phase 1 | `routing.md` answers `Implementation` with `crafter`, and the reading is the build | rejected |
| D3. Three runs, all at the commit H2 names | Three runs cost three runs of every leg | chosen: in #1603's three runs the module's total read 159.8 s, 113.5 s and 121.9 s (issue #1605), so one run cannot tell a share from the leg's spread. The reading gives each run and the median |
| One run | A share read off one run can be the spread | rejected |
| D4. A module's total is its cases' seconds summed in a run's union, and the shares are those H3 defines over the same run | The total holds a build once for each worker that ran the module's cases, so it moves with how the split spreads the module | chosen: it is the issue's count (G2) and the threshold's (G9 and `CONTRIBUTING.md` *The test layout*). The reading counts the builds per worker, so the spread shows in the builds' share |
| A module's total as the wall clock its workers spent while running it | The workers run several modules at once, so no clock belongs to one module, and the issue's figures are not of that kind | rejected |
| D5. The threshold of `CONTRIBUTING.md` *The test layout* keeps reading the `test-durations` artifact, and its sentence stays as it reads | A module can cross 60 s through builds repeated on several workers, where its cases' own work is small | chosen: the artifact holds every phase of every case (G4), and the `--durations=50` table holds at most 50 phases of a job (G6), so only the artifact sums a module. A build repeated on each worker is seconds the leg spends, which `tests/conftest.py` counts as the module's cost (G9). Where the reading finds builds large, its recommendation answers that share (*Scope* item 4) |
| The threshold reads the `--durations` table | The table cannot sum a module (G6) | rejected |
| The threshold reads the `call` phases alone | The builds and copies a module spends drop out of its figure, and a module whose cost is its fixtures never reaches the threshold | rejected |
| D6. The facts of H4 go into the comment of `.github/workflows/test.yml` on the Windows entries' `store` | The comment is read by a person and pinned by no case, so a later change to pytest-split can leave it wrong | chosen: the pin of pytest-split stands in the same file, where a change of the pin meets the comment, and the issue's misreading of the two outputs (G5) is the reader this serves |
| The facts go into `CONTRIBUTING.md` *The test layout*, beside the threshold | The threshold's reader needs only the artifact, and a fact of the pinned dependency would stand away from the pin | rejected |
| No sentence is added | The next reader of the two outputs meets the same disagreement the issue reported | rejected |
| D7. A share is large where it is a fifth or more of its module's total in the median run | A share just under a fifth that a cheap change would cut goes without a recommendation | chosen: the issue leaves "large" open, and a fixed cut lets the round check the reading's list. The reading may recommend a smaller share too |
| D8. The reading drafts an issue for each recommended change (H5), and opening the issues waits for the person (Q1 of `frame/questions.md`) | The changes wait until the owner opens them | chosen: no document orders the run to open an issue for a recommendation, so it is an act that waits (`docs/running/the-run.md` *The run*). `agentory/follow-up.md` is for a repository with no tracker, and this one has a tracker |
| The orchestrator opens the issues | The run takes an act that leaves the machine and that no document orders of it | rejected |
| D9. The reading stands in `trail/phases/phase-2.md`, and the per-case record stays in the runs' outputs for 90 days | A reader after 90 days finds the reading and not every case's figures | chosen: the record names every case of the suite, and each party that opens the phase record would pay for it. The reading holds the shares, the builds and the slowest cases (row A1), and the commands that reproduce it |
| A table of every case's phases in the record | Every later reader of the phase record pays for some 500 rows of the two modules | rejected |
| L1. How the aid is loaded on the Windows leg's jobs, how its record leaves the runner, and the record's spelling and file | A record phase 2 cannot find or parse, or a wiring phase 2 does not know to remove, which A7 would then name | left to the build: phase 2 and the orchestrator read the record, so phase 1 writes in `trail/phases/phase-1.md` under `## What this phase found` how the aid is loaded, each file and step it changed to load it, the record's spelling, and where a run puts it. Phase 2 removes what that record names |
| L2. The structure of the aid's code | None outside the aid's own record, which H1 fixes | left to the build: phase 2 removes the module whole, so no person, program or later phase reads its structure |
| L3. The commands that compute the reading from the runs' outputs | A number no reader can reproduce stands as a claim nobody opened | left to the build: the proofer and the inspector rerun them, so phase 2 quotes each in `trail/phases/phase-2.md` under `## What this phase found` beside the numbers it printed |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* item 1, its adding half; H1 | `bin/test <each test file the phase changed and each test file that reads a path it changed> tests/behaviour tests/text -q`. On the real path, on the build's machine: `bin/test tests/skills/test_settle.py -q --durations=0 --durations-min=0` with the aid loaded as the Windows leg loads it, where the aid's record holds each field of H1 and its seconds for each phase of each case equal the table pytest prints, to the table's two decimals. On the Windows leg, the three runs of *Scope* item 2: they need a platform the build's machine lacks, so the orchestrator takes them after the phase closes and before phase 2 is spawned, and records them as H2 states | 8057000d2 |
| 2 | H1, H2 | *Scope* item 1, its removing half; *Scope* items 3, 4 and 5; H3, H4, H5 | `bin/test <each test file the phase changed and each test file that reads a path it changed> tests/behaviour tests/text -q`. `git grep -n phase_clock -- . ':!agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go'` prints nothing. `git diff --name-only 7a86a7be3 HEAD -- . ':!agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go'` prints `.github/workflows/test.yml` alone, and `git diff 7a86a7be3 HEAD -- .github/workflows/test.yml` changes comment lines alone; where the release branch has been merged into the work item's branch since, the merge base of `HEAD` and the release branch stands in place of `7a86a7be3`. On the real path, for each *Done when* item of the issue: each number of the reading is printed by a command `trail/phases/phase-2.md` quotes, run over the runs H2 names as `gh run download <run id>` writes their outputs, and no output is edited by hand | 5a7dd7cc5 |

## Overlap with the release

The spawn names #1751 and #1605 as the release's items, and `gh issue list --milestone "release: 0.48.0"` printed the two on 2026-12-02. #1751's pull request #1788 merged into the release branch as `7a86a7be3`, the commit this branch is cut from, so no open item of the release meets this work.

## Operational impact

No migration, environment variable, dependency or compatibility break. Phase 1's commits carry the aid of *Scope* item 1, the wiring that loads it in `.github/workflows/test.yml` and `tests/conftest.py`, and the change to `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` that leaves the aid's upload out of the case that counts the `pytest` job's upload steps. Phase 2 removes the aid and its wiring and reverts that case, so the base receives the comment of *Scope* item 5 alone.

What `CONTRIBUTING.md` *What a change to a gate must carry* asks of the change to `.github/workflows/test.yml`:

- **Failure direction:** none. The change is a comment, and every job, step and command of the workflow runs as it ran at `7a86a7be3`.
- **Prompt budget:** none. The change puts no question in front of a person.
- **Platforms not tested:** the three runs of *Scope* item 2 load the aid on the four Windows shards of each `workflow_dispatch` run alone, and their ubuntu and macOS legs load nothing. The comment changes no leg.
- **What it reads:** the workflow reads nothing new.
- **What it removes:** `## Removes` of `frame/design.md`.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What did the orchestrator's reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | The reading read the frame at `2f8f4d4b8` against the issue's three *Done when* lines and its two explanations. It weighed one candidate and sent none. Q1 left to a person whether the drafted issues open, and `docs/running/the-run.md` *The run* counts among the run's own writes an issue that a leftover finding opens, which a recommendation of the reading is not. D2's runs before the rounds are an input of phase 2 and were weighed as the frame's judgment | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-02 | Which of phase 1's findings does the frame take before phase 2? Two, in one fold. First, phase 1 filled a gap of the frame: H1 asks child process counts for each phase alone, A1 asks them for each share, and a phase's count cannot split a build from a copy within one setup, so the aid records `fixtures[].children` beside each fixture's seconds, which phase 2 reads. Second, *Operational impact* says the wiring may change `.github/workflows/test.yml` and `tests/conftest.py` and that the runs load the aid on every leg the dispatch runs; the build also changed `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, whose case counts the `pytest` job's upload steps, and loads the aid on the four Windows shards of a `workflow_dispatch` run alone, so phase 2 reverts that file with the rest and A7's list of changed files stays `.github/workflows/test.yml` alone | Phase 1's record `trail/phases/phase-1.md` at `a3b9b9304` and its hand-back | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The framer writes a decision's fold** |
