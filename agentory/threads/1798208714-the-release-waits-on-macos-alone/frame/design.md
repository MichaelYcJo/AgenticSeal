# Design: the release pull request passes without waiting on macOS (#2160)

The tree as read at `fbbe725fc`.

## Scope

A **leg** is one job that runs the whole suite, or a shard of it, on one operating system at one Python version. The **gate** is the check `broad gate` of `.github/workflows/test.yml`, which the rulesets require. **Not taken** says of the macOS leg that GitHub gave it no runner and cancelled it.

In:

1. **The workflow.** In `.github/workflows/test.yml`, the macOS entry leaves the job `pytest-wide` for a job of its own, `pytest-macos` (H1). `pytest-wide` keeps ubuntu at Python 3.14. No job names `pytest-macos` in its `needs:`, so neither the gate nor the release table waits for it (H2).
2. **How the release waits.** `docs/releasing/release-checklist.md` *The release pull request* states the wait the release pull request takes today without a text: on the required checks, with the two commands of H3, and not with `agentic pr-wait` or an unfiltered `gh pr checks --watch`, each of which reads every check and so waits for macOS.
3. **Who reads the macOS leg, and what follows.** The same section states the reading before the merge (H4, S4 to S7), and *After the merge* gains a box for the leg that had not passed by then (S8, S9).
4. **The release table.** The checklist says when the macOS row's *Now* cell is empty (S10). `.github/scripts/release_report.py` keeps its code, and its docstring says that a leg still running reads `no run found`.
5. **The documents and comments** that state the old facts: the `rewritten` rows of R1 and R2, and `## Rule changes`.
6. **The cases** of `tests/text/test_ci_gives_the_checks_what_they_need.py` that hold which job runs which leg and what the gate needs, and a new case that reads the checklist for H3 and H4.
7. **`changelog.md`**, with a `### Changed` entry and a `### Process changes` table.

Out:

- **`agentic pr-wait` and `agentic pr-merge`.** They ship to every repository and read every check there on purpose. No pull request into a release branch runs a macOS leg, and `agentic pr-merge` refuses the default branch, so the release pull request is the one place the wait differs (`frame/plan.md` D3).
- **What `.github/scripts/broad_gate_job.py` decides.** It judges the result of `pytest-wide`, which no longer holds macOS. Only its docstring changes.
- **The rulesets.** They require `lint`, `release` and `broad gate`, and no leg by name (`frame/grounding.md` F1).
- **When a dispatch runs the two legs.** #2154 set it, and `pytest-macos` takes the condition of `pytest-wide` unchanged.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "the macOS result is still reported before the merge where a runner took it" | A runner took the leg, and the owner merges before it ended | The owner merges knowing that the leg was still running (S5), and its result is read after the merge (S8) | Waiting for the leg is what the issue removes |
| "a defect only macOS shows could then reach a release with no check holding it back" | No runner takes the leg at the pull request, at its one rerun, or at the push to `main` and its one rerun | The release ships with no macOS reading. The owner is told so (S9) | The owner accepted this on 2026-12-25, in the issue's comment |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The gate does not wait | Given a pull request into `main`, when `lint`, `pytest` and `pytest-wide` have succeeded and the macOS leg waits, runs, failed or was not taken, then `broad gate` passes | the case that reads the `needs:` of the gate; the orchestrator's dispatched run (`frame/plan.md`, phase 1) |
| S2 The other legs still hold | On the same pull request, `broad gate` fails where `lint`, a leg of `pytest` or ubuntu at Python 3.14 failed, was cancelled, was not taken or was skipped | the existing cases of `tests/github/test_broad_gate_job.py`; the case that reads which legs `pytest-wide` holds |
| S3 The release's wait ends at the required checks | Given the open release pull request, when the orchestrator runs H3, then it ends once `lint`, `release` and `broad gate` have concluded, whatever the macOS leg does. Each of them passed where the last command of H3 exits 0 and prints nothing, and it names each that did not, a cancelled one among them, which the watch's own exit code reads as no failure. A cancelled one is answered by a rerun of the failed jobs of its run, and H3 is run again. The release table does not wait for the leg either | the case that reads the checklist; the case that reads the `needs:` of `release-report`; the runs of `frame/plan.md`, phase 1 |
| S4 The leg passed before the hand-over | The orchestrator tells the owner that macOS passed | the case that reads the checklist |
| S5 The leg waits or runs at the hand-over | The orchestrator hands the pull request over, says that macOS has not reported, and waits for nothing | the same case |
| S6 The leg failed before the merge | The orchestrator reads the log. A failing case the release's code caused is named to the owner at once and is fixed by a pull request into `release/next`, as a defect of ubuntu 3.14 is. No check holds the merge, which stays the owner's. A failure the code did not cause is rerun once | the same case |
| S7 The leg ended before the merge with no result, not taken or past its time | The orchestrator reruns it once, does not wait for the rerun, and says at the hand-over that macOS has not reported | the same case |
| S8 The leg had not passed at the merge | After the merge, the orchestrator reads the leg at the release pull request's head, and where that one neither passed nor failed on a case the code caused, the leg of the push to `main`, which runs the same tree. Where that leg waits or runs, the box stays open and the leg is read again once its run has ended, and nothing is held by it. A failing case the code caused, at either commit, is an issue for the next release, and the owner is told | the case that reads *After the merge* |
| S9 The leg of the push ended with no reading of the release: not taken, past its time, or failed for a reason the code did not cause | The orchestrator reruns it once and reads it once that run has ended. Where the rerun gives no reading either, it tells the owner that no macOS run read the release | the same case |
| S10 The table is drawn before the leg ends | The macOS row's *Now* cell reads `no run found`, as it does today for a leg with no end time, and the leg's minutes stand on its own check | the existing cases of `tests/github/test_release_report.py`; the case that reads the checklist |
| S11 A push to the open release pull request | The run of the older head is cancelled, macOS among it, as today. H3 is started again once the pull request's head is the pushed commit | the existing case of the concurrency group; the case that reads the checklist |
| S12 The pull request conflicts with `main` | GitHub starts no run for it, so `broad gate` is never listed. The orchestrator reads `mergeable` before the loop of H3, reads it again while it is `UNKNOWN`, and resolves a conflict first | the case that reads the checklist |
| S13 A dispatch, and a pull request into a release branch | Each runs macOS where it did before: with `-f wide=true`, or at a branch under `release/`. A dispatch without them, and a pull request into a release branch, skip it. The gate of a dispatch that asked passes without the macOS leg, and the run's own conclusion still holds it | the case that compares the `if` of `pytest-macos` with that of `pytest-wide`; the orchestrator's dispatched run |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The job `pytest-macos` of `test.yml`: one matrix entry, `os: macos-latest`, `python: "3.12"`, `timeout: 10`, and the `if`, `name`, `runs-on`, `timeout-minutes`, `fail-fast` and steps of `pytest-wide`, the steps through the same YAML alias. Its check is therefore named `pytest (macos-latest, 3.12, 10)`, as today | GitHub; `.github/scripts/release_report.py`, by the name; the orchestrator, by H4 |
| H2 | `broad-gate` keeps `needs: [version-only, lint, pytest, pytest-wide]`, and `release-report` keeps `needs: [pytest, pytest-wide, durations]`. Neither names `pytest-macos`, and no job does | GitHub, and the cases that compare the lists |
| H3 | The wait at the release pull request `<N>`: the first block below. `gh pr view` is read first: `headRefOid` is the commit `origin/release/next` holds, and `mergeable` reads `MERGEABLE`; where it reads `UNKNOWN`, GitHub has not computed it, and the read is made again | the orchestrator |
| H4 | The reading of the macOS leg at a commit: the second block below. It prints the leg's status, conclusion and address. `completed` with `success` is a pass, `completed` with `failure` is a leg that ran and failed, `completed` with any other conclusion, `cancelled` and `timed_out` among them, gives no result of the suite, and any other status is a leg that has not reported. The rerun is `gh run rerun <run> --failed`, `<run>` standing in the address, and GitHub takes it only once the run has ended | the orchestrator, before the merge at the pull request's head and after it at that head and at the merge commit |

```bash
gh pr view <N> --json headRefOid,mergeable
until gh pr checks <N> --required --json name --jq '.[].name' | grep -qx 'broad gate'; do sleep 20; done
gh pr checks <N> --required --watch
gh pr checks <N> --required --json name,bucket --jq '.[] | select(.bucket != "pass") | [.name, .bucket] | @tsv'
```

```bash
gh api 'repos/{owner}/{repo}/commits/<commit>/check-runs?per_page=100' --jq '.check_runs[]
  | select(.name | startswith("pytest (macos"))
  | [.status, .conclusion, .html_url] | @tsv'
```

The loop stands before the watch because GitHub lists `broad gate` only once the jobs it needs have ended, so a watch started earlier can end with `lint` and `release` alone (`frame/grounding.md` F3).

## Rule changes

| Rule | Document |
|---|---|
| The release pull request waits on its required checks, by H3, and never on the macOS leg | `docs/releasing/release-checklist.md` *The release pull request* |
| The orchestrator reads the macOS leg once the required checks have passed and tells the owner its state at the hand-over; what follows from each state is S4 to S7 | `docs/releasing/release-checklist.md` *The release pull request* |
| A defect that only the macOS leg meets is fixed by a pull request into `release/next` where the leg reported before the merge, and is an issue for the next release where it reported after | `docs/releasing/release-checklist.md` *The release pull request* |
| The macOS row of the release table reads `no run found` where the leg had not ended when the table was drawn, and the table waits for no macOS leg | `docs/releasing/release-checklist.md` *The release pull request* |
| A macOS leg that had not passed at the merge is read after it, as S8 and S9 give | `docs/releasing/release-checklist.md` *After the merge* |
| The `broad gate` job does not judge the macOS leg, which runs in a job of its own that no ruleset and no job waits for, by the owner's decision of 2026-12-25 on #2160; a macOS leg no runner took leaves the gate as it is, and every other leg no runner took still fails it | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* |

## Statements of a rewritten fact

### R1 Which job runs macOS, and that the gate judges it

*Scope* items 1 to 3.

```
git grep -n -i -E 'macos[- ]leg|macOS and|and macOS|macOS at|macOS as|macOS in|pytest[-_]wide|WIDE_(IF|LEGS|INPUT|NAME)|two (wide )?legs|(both|those) legs|every leg\b' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
```

| Statement | The build |
|---|---|
| `.github/workflows/test.yml`, the comment at the trigger, "The dispatch skips `pytest-wide` below" | rewritten to name both jobs |
| `.github/workflows/test.yml`, the comment above `version-only`, "and runs every leg on that same tree, among them the ubuntu 3.14 and macOS legs" | stands: the release pull request's run starts both |
| `.github/workflows/test.yml`, the comment in the matrix of `pytest`, "`pytest-wide` below runs it on macOS at the floor" | rewritten |
| `.github/workflows/test.yml`, the comment above `pytest-wide`, "The legs a pull request into `release/*` does not run", and its macOS entry with the comment "macOS runs as one job" | rewritten: the entry and its comment move to `pytest-macos`, whose comment says that nothing waits for it and why |
| `.github/workflows/test.yml`, the comment above `broad-gate`, "The one check that holds the broad gate on a pull request's head" | rewritten to say that the gate does not judge macOS |
| `.github/workflows/test.yml`, the comment above `release-report`, "After every leg of `pytest` and `pytest-wide` and the union" | rewritten to say that the table does not wait for macOS |
| `.github/workflows/test.yml`, the `description` of the input `wide`, and its other lines the search prints | stands: the input still runs both legs, and the rest name `pytest-wide` as an id |
| `.github/scripts/broad_gate_job.py`, the docstring, "`true` where it asked for the two legs" and "The run passes exactly where `lint` succeeded" | rewritten to say that the macOS leg is no result this script reads |
| `CONTRIBUTING.md` *Running the checks*, "`pytest-wide`, the suite on macOS at the floor and on ubuntu at Python 3.14" and "`broad gate`, one check of one name with no matrix value that passes where lint and every leg that ran passed" | rewritten |
| `CONTRIBUTING.md` *Running the checks*, "A dispatch runs macOS and Python 3.14 when asked." | stands: S13 |
| `CONTRIBUTING.md`, "macOS and Python 3.14 run on the release pull request", in the paragraph on when a pull request opens and in *What a contribution is asked for*; `.github/PULL_REQUEST_TEMPLATE.md`, the same words; `CONTRIBUTING.md` *Running the checks*, "whose tree the release pull request runs again on every leg" | stands: both legs still run there |
| `docs/releasing/release-checklist.md` *The release pull request*, "A defect that only the ubuntu 3.14 or the macOS leg meets" | rewritten |
| `docs/releasing/release-checklist.md` *The release pull request*, "what no pull request into `release/next` runs answers once" and "A dispatch of `tests` runs neither the ubuntu 3.14 nor the macOS leg" | stands: neither says what the merge waits for |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, "Neither `pytest` job, `pytest` nor `pytest-wide`, is required by its own names" and "The `broad gate` job stands for both under one name" | rewritten |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, "except where no hosted runner took the `lint` job or a `pytest` leg" | rewritten to except the macOS leg, though the search did not print it |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, the comment "The legs each job runs", `WIDE_LEGS`, and the case that opens "#1516. A pull request into `release/*` runs ubuntu at Python 3.12", with its table of legs by job | rewritten: the table holds three jobs |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, the docstring that opens "#2067 H1, H3" and `BROAD_GATE_NEEDS` | rewritten: the case also refuses `pytest-macos` in any job's `needs:` |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, `test_every_pytest_leg_has_a_timeout_and_the_job_reads_it`, "`pytest-wide`'s macOS entry", the comments on `WIDE_IF` and `WIDE_INPUT`, and the docstring that opens "#2154 H1, H2" | rewritten where the words place macOS in `pytest-wide` |
| `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, the pin on "a `pytest` leg" of the sentence of `docs/releasing/branch-and-release.md` above | rewritten with that sentence, though the search did not print it |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, the docstring that opens "#2154, the issue's fourth line" and its other lines the search prints | stands: each names an id, a constant or the two legs of a dispatch |
| `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`, the docstring that opens "`CONTRIBUTING.md` *Running the checks* says CI runs the suite on" | rewritten |
| `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, "`pytest-wide`'s macOS entry (#1516)" | rewritten |
| `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, its other lines the search prints; `tests/github/test_broad_gate_job.py`; `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py`, the `needs` it compares | stands: each names `pytest-wide` as a job whose steps or result it reads, which it stays |
| `templates/setup/config.md` *Test runner*, the search's line there, and the lines in `lib/machine_paths.py`, `ruff.toml`, `skills/verify/scripts/session_cost.py`, `tests/censuses.py`, `tests/github/test_close_issues_on_release.py`, `tests/requirements.txt` and `tests/test_run_tests.py` | stands: none says which job runs macOS or what the gate judges |

### R2 When the release table reads a leg as having no run

*Scope* item 4.

```
git grep -n -i -E 'no run found' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'
```

| Statement | The build |
|---|---|
| `.github/scripts/release_report.py`, the docstring, "`no run found` where the file is absent, empty or holds no such job" | rewritten to say no such job that has ended |
| `.github/workflows/test.yml`, the comment above `release-report`, "the table reads that leg as no run found" | rewritten beside R1's row for the same comment |
| `.github/scripts/release_report.py`, `NO_RUN`, and the lines of `tests/github/test_release_report.py` | stands: the word and what the code does with it are unchanged |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The gate's and the release table's wait on the macOS leg | `.github/workflows/test.yml#pytest-wide`, its macOS entry | The entry moves to `pytest-macos`. The issue counts no failure that macOS alone caught in the last 600 runs, and ten runs red only because no runner took it. The owner decided it on 2026-12-25. The orchestrator's reading (H4) holds what the gate held |

Framed 2026-12-25 by framer, before the build.
