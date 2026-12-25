# Design: a dispatch runs the legs its pull request runs, and a Windows shard shares its cases evenly (#2154)

The tree as read at `7d05d32ad`.

## Scope

In:

1. `.github/workflows/test.yml`: the input of `workflow_dispatch` (H1), the condition of `pytest-wide` (H2) and the environment of the `broad gate` step (H3).
2. `.github/scripts/broad_gate_job.py`: the one further skip it accepts (H3), its docstring, and its passing line, which today says that whatever was skipped was a version move. The line says instead that each check passed or was skipped as the event allows.
3. `.github/workflows/test.yml`: the pytest line of the shared steps hands the Windows shards `--dist worksteal` (H4).
4. The documents and comments that state either fact: the `rewritten` rows of R1 and R2, and `## Rule changes`. `CONTRIBUTING.md` *Running the checks* is where the input is explained: what it is, the command `gh workflow run test.yml --ref <branch> -f wide=true`, and when the orchestrator passes it. It passes it where an open row of the work item's `gaps.md` waits on macOS or Python 3.14, or where one of the two legs failed on the branch's last run that ran them. In every other case the dispatch goes without it.
5. The cases of `tests/github/test_broad_gate_job.py`, `tests/text/test_ci_gives_the_checks_what_they_need.py` and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`.

Out:

- `skills/code-review/orchestration.md`. It ships to every repository, and the input is this repository's own. It already sends the orchestrator to the workflow's file at the dispatch, where H1's description says what the input is for.
- `bin/test` and the publish workflow's pytest line. Neither divides the suite into shards, and the issue asks for the Windows shards.
- The macOS leg of the release pull request, which is #2160, and one leg for a head that changes records alone, which is #2161.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "A dispatch without the input ends with `pytest-wide` skipped" | A dispatch at a branch whose name starts with `release/` | Both legs run, and the gate refuses their skip | That branch is the head of the release pull request into `main`. GitHub keeps checks by commit, so a dispatch there that skipped the legs would put a passed `broad gate` on the commit whose own run has to hold them, against the issue's second *Done when* item (`frame/grounding.md` F4) |
| "the broad gate fails there where they did not pass" | A pull request into `main` from a branch not under `release/`, whose head commit was also dispatched without the input | The pull request's own `broad gate` fails, and a passed check of the same name from the dispatch stands on the same commit. `agentic pr-wait` reads both and refuses. How the `main` ruleset reads two checks of one name was not measured | A pull request into `main` is a release, and `frame/grounding.md` F4 shows that releases come from `release/` branches |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 A dispatch without the input | Given a work item's branch, when `test.yml` is dispatched with no input, then `pytest-wide` is skipped, `pytest` runs its five legs, and `broad gate` passes where `lint` and `pytest` passed | the case that reads the `if` in `test.yml`; a case of the script with the event `workflow_dispatch`, the input `false` and an empty input; the orchestrator's run (`frame/plan.md`, phase 1) |
| S2 A dispatch with the input | Given the same branch, when it is dispatched with `-f wide=true`, then both legs of `pytest-wide` run. `broad gate` passes only where they succeeded, and a skip of them fails it | the same case of the `if`; a case of the script for the skip; the orchestrator's run |
| S3 A pull request into `main`, and a push to `main` | Both legs run. `broad gate` fails where either failed, was cancelled, was taken by no runner or was skipped, and its line names `pytest-wide` | cases of the script for a skip under the event `pull_request` with the base `main` and under `push`. The first real run is a later act (phase 1) |
| S4 A pull request into a release branch | As today: `pytest-wide` is skipped and the gate passes, whatever the other variables hold | the existing case of the version move, and a case with `pytest` passed |
| S5 A dispatch at a branch under `release/` | Both legs run without the input, and a skip fails the gate | the case of the `if`; a case of the script with `REF_NAME` `release/next` |
| S6 A dispatch whose `pytest` or `lint` did not succeed | The gate fails as today. `pytest-wide` alone is excused | a case of the script with the event `workflow_dispatch` and `pytest` skipped, and one with `lint` failed |
| S7 The environment holds none of the new variables | A skipped `pytest-wide` fails the gate unless the base is a release branch | the existing case of a skip on a pull request into `main`, which sets none of them |
| S8 A Windows shard | Given a shard of the `pytest` job, when it runs, then pytest gets `--dist worksteal` beside its split and its store. The ubuntu legs and `pytest-wide` get no `--dist`, and each leg's job name is as it was | the case that reads the pytest line; `test_every_leg_has_a_job_name_the_release_report_reads` |
| S9 The shards' times | In three consecutive runs, the job of group 4 takes at most 60 s longer than the slowest of the other three groups | the orchestrator's three runs (phase 2) |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The input `wide` of `on.workflow_dispatch.inputs` in `test.yml`: `type: boolean`, `required: false`, `default: false`. Its `description` says that it also runs macOS and ubuntu at Python 3.14, which a pull request into a release branch skips. It is given as `-f wide=true` | the orchestrator, or a person who dispatches the workflow |
| H2 | The `if` of `pytest-wide`: `${{ !startsWith(github.base_ref, 'release/') && (github.event_name != 'workflow_dispatch' \|\| inputs.wide \|\| startsWith(github.ref_name, 'release/')) }}`, the backslashes being this table's alone | GitHub, and the case that compares the string |
| H3 | Three more variables of the `broad gate` step, beside today's: `EVENT_NAME: ${{ github.event_name }}`, `WIDE: ${{ inputs.wide }}`, `REF_NAME: ${{ github.ref_name }}`. The script takes a `pytest-wide` of `skipped` as holding the gate where `BASE_REF` starts with `release/`, as today, or where `EVENT_NAME` is `workflow_dispatch`, `WIDE` is not `true` and `REF_NAME` does not start with `release/`. A variable that is absent reads as empty. No other result and no other job is excused by them. The exit codes and the form of the line that names a job stay | `.github/scripts/broad_gate_job.py`; through its exit code, the check `broad gate` |
| H4 | The pytest line of the shared steps holds `${{ matrix.split && '--dist worksteal' }}` directly before `${{ matrix.split }} ${{ matrix.store }}`, which stay its end. A leg with no `split` gets an empty string there | pytest on each leg, and the case that reads the line |

## Rule changes

| Rule | Document |
|---|---|
| A dispatch of `tests` runs neither the ubuntu 3.14 nor the macOS leg unless its input asks for them or its branch is under `release/`, so the release pull request is where those legs first read a release's code | `docs/releasing/release-checklist.md` *The release pull request* |
| The `broad gate` job passes on a skipped `pytest-wide` on a pull request into a release branch, and on a dispatch at another branch that did not ask for it, and on no other run | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* |

## Statements of a rewritten fact

### R1 On which runs `pytest-wide` runs, and which skip of it the gate accepts

*Scope* items 1 and 2.

```
git grep -n -i -E 'pytest[-_]wide|WIDE_IF|every leg|macos leg|dispatch run|and Python 3\.14|every run but|a dispatch\b|release pull request (runs|is where)' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `.github/workflows/test.yml`, the comment in the matrix of `pytest`, "The legs are split by a pull request's base" | rewritten |
| `.github/workflows/test.yml`, the comment above `pytest-wide`, "The legs a pull request into `release/*` does not run" | rewritten |
| `.github/workflows/test.yml`, the comment above `broad-gate`, "`.github/scripts/broad_gate_job.py` judges the results" | rewritten |
| `.github/workflows/test.yml`, the comment at the trigger, "A pushed branch measured without a pull request (#841)" | rewritten to name the input, though the search did not print it |
| `.github/workflows/test.yml`, the comments above `version-only`, `pytest`, `durations` and `release-report` | stands: each speaks of the `pytest` job, of the release pull request or of its table |
| `.github/scripts/broad_gate_job.py`, the docstring, "this script judges the results of the jobs it needs" and "The run passes exactly where `lint` succeeded" | rewritten |
| `CONTRIBUTING.md` *Running the checks*, "`pytest-wide`, the suite on macOS at the floor" | rewritten |
| `CONTRIBUTING.md` *Running the checks*, "`broad gate`, one check of one name with no matrix value" | rewritten |
| `CONTRIBUTING.md`, "macOS and Python 3.14 run on the release pull request", in the paragraph on when a pull request opens and in *What a contribution is asked for*; `.github/PULL_REQUEST_TEMPLATE.md`, the same words | stands: each tells a contributor what the contribution's own pull request runs |
| `docs/releasing/release-checklist.md` *The release pull request*, "what no pull request into `release/next` runs answers once" | rewritten |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, "The `broad gate` job stands for both under one name" | rewritten |
| `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, "after the pass runs every leg again", and the case that pins it in `tests/text/test_ci_is_dispatched_before_the_inspector.py` | stands: the leg that failed runs again, since *Scope* item 4 has the next dispatch pass the input where a leg of `pytest-wide` failed |
| `tests/github/test_broad_gate_job.py`, the docstring's S3 and S4 | rewritten |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, the comment "The legs each job runs", `WIDE_IF`, `BROAD_GATE_ENV`, and the docstring that opens "#1516. A pull request into `release/*` runs ubuntu" | rewritten |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, the docstring that opens "#1822 S1 to S7", "a push and a dispatch pay nothing for it and run every leg" | rewritten |
| `.github/scripts/version_only.py` and `tests/github/test_version_only.py`, "the release pull request into `main` runs every leg" | stands: that pull request does |
| The other lines the search prints | stands: each names a leg's steps, entries, needs or an unrelated use of the words, and none says on which run the two legs run |

### R2 How a leg hands its cases to its workers

*Scope* item 3.

```
git grep -n -i -E 'n auto|matrix\.(split|store)|worksteal' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `.github/workflows/test.yml`, the pytest line of the shared steps, "`pytest tests/ -q -n auto --durations=50`" | rewritten |
| `.github/workflows/test.yml`, the comment above that line, "`split` is empty on ubuntu, so each ubuntu leg runs the whole suite" | rewritten to say what `--dist worksteal` is for and why it stands in no matrix entry |
| `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, `test_the_pytest_line_hands_the_split_to_pytest` | rewritten: it also holds H4 |
| `CONTRIBUTING.md` *Running the checks*, "Windows in four shards that `pytest-split` divides" | rewritten to name the option, though the search did not print it |
| `CONTRIBUTING.md` *Running the checks*, "Both forms run under `-n auto`"; `docs/running/the-broad-gate.md`, `bin/test`, `tests/run_tests.py`, `tests/requirements.txt` and `tests/test_run_tests.py`, each on `-n auto`; `.github/workflows/publish-release.yml`, its pytest line | stands: `-n auto` stays on every leg, and none names how cases are handed out |
| The other lines the search prints | stands: each is about a leg's file of durations or an unrelated word |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The run of `pytest-wide` on a dispatch that does not ask for it, at a branch not under `release/` | `.github/workflows/test.yml#pytest-wide` | The release pull request runs both legs, and so does the push to `main`. In the newest 600 runs, no run had a test fail on one of the two legs that did not also fail on ubuntu 3.12 or Windows, and nine runs were red for macOS taken by no runner and no failed test (`frame/grounding.md` F2) |

Framed 2026-12-25 by framer, before the build.
