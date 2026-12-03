# Implementation Plan: a version-only pull request into a release branch runs no suite (#1822)

## Technical context

The tree as read at `3a52c5710`.

- `.github/workflows/test.yml`: the `lint`, `pytest`, `pytest-wide`, `durations` and `release-report` jobs and their conditions (`frame/design.md` *Grounding* G4, G5).
- `.github/scripts/`: the home of the workflows' Python scripts, each with its cases under `tests/github/`. `.github/scripts/durations_union.py` refuses a union with a part missing (G4). `.github/scripts/release_report.py` reads leg minutes by job name (G8).
- `tests/text/test_ci_gives_the_checks_what_they_need.py` and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, which pin the conditions the work changes (G9), and the tree-wide checks a commit meets (G11).
- `CONTRIBUTING.md` *Running the checks*, which lists CI's jobs (G10).
- The rulesets, which require `lint` and `release` alone (G2), and the version-only pull requests the skip is for (G1).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. A job in `test.yml` that runs only on a `pull_request` run whose base starts with `release/` and whose payload counts one changed file, and reads the pull request's changed paths. `pytest` needs it and runs unless it reported a skip, and `durations` runs only where `pytest` ran (*Scope* item 2) | A pull request whose payload count is stale runs every leg, which costs what every run costs today (S7). A pull request into a release branch that changes one file waits for the job before its legs start | chosen: it skips on the exact list of paths and on a base under `release/` alone, as the issue asks. Every failure of its own runs the legs. A run whose payload counts more than one changed file pays no job and no wait |
| A2. Move `lint` to a workflow of its own, and give `test.yml`'s `pull_request` trigger `paths-ignore: ['.claude-plugin/plugin.json']`, so GitHub starts no `tests` run for such a pull request | A path filter cannot read the base, so a pull request into `main` that changes `plugin.json` alone would run no suite either, against the issue's ask that every other run stay. The required `lint` would move out of the file that `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* names, and every case reading `lint` in `test.yml` would move with it | rejected: this is the alternative that replaces the structure, one workflow holding `lint` and the suite. Keeping it stands on G2: the rulesets require `lint` by name, and a job-level skip keeps it reporting from the file the policy names |
| A3. `paths-ignore` on `test.yml`'s trigger with `lint` left in it | `lint` never reports on a version-only pull request, and both rulesets require it (G2), so the pull request cannot merge | rejected |
| A4. A first step in each `pytest` leg that ends the leg when the diff is `plugin.json` alone | Five runners still start, the Windows shards each paying a job's fixed cost, and the issue counts those jobs | rejected |
| A5. A condition on `pytest` that reads the payload's `changed_files == 1` alone | A one-file pull request into a release branch that changes a skill or a script runs no suite | rejected |
| A6. The job of A1 on every pull request into a release branch, with no count in its condition | Every run of every work item's pull request waits for a runner, a checkout and the diff before its legs start, to save one run per release | rejected |
| A7. The judgment in a module of its own, `.github/scripts/version_only.py`, which the job runs (*Scope* item 1) | None found: the workflows already run their scripts from `.github/scripts/`, each with cases under `tests/github/` | chosen: a case runs the judgment on each list of *User scenarios & acceptance* directly |
| A8. The judgment written as shell inside the new job's `run:` step | No case runs it without cutting the shell out of the YAML, so the lists of S3, S9 and S10 are held by reading alone | rejected |
| A9. `durations` runs only where `pytest` ran | None found | chosen: left as `${{ !cancelled() }}`, it runs on a run whose legs were skipped and goes red with no part to union (G4) |
| A10. `durations_union.py` accepts zero parts and writes nothing | It weakens the union's rule that it is the whole suite or nothing, to answer a run in which no suite ran | rejected |
| A11. Where the new job cannot read the list, it ends red and every leg runs (S6) | A version-only pull request whose read failed runs the suite, as today | chosen: a silent fallback would hide a broken job, and the version-only pull request would run the suite every release with no line saying why. No ruleset requires the job (G2), so its red blocks nothing |
| A12. One `pytest` job whose matrix a job computes per run, in place of the `pytest` and `pytest-wide` pair | The legs would stand in no file, so the cases that read each job's legs from `test.yml` (G9) and the comments that argue each leg could read nothing | rejected: the pair exists because a job's `if` cannot read the matrix (`test.yml`'s comment over the `pytest` matrix), which still holds, and A1 needs no matrix |
| L1. How item 1's module reads the changed paths: `git diff` on the checked-out merge ref, or the REST API's list of the pull request's files | Neither breaks a reader | left to the build: each gives the pull request's changed paths, a failure of either runs the legs (S6), and the module's cases are this phase's. A token scope the read uses is declared on the job, as `release-report` declares its own |
| L2. The new job's id and check name, and the name and value of the output that `pytest` and `durations` read | Neither breaks a reader | left to the build: one phase writes the job, the conditions that read it, its mention in `CONTRIBUTING.md` and the cases. No ruleset requires it (G2). `release_report.py` reads only the names of its `pytest` leg pattern (G8), so the build gives the job a name outside that pattern |
| L3. Each further place outside `docs/` that states that `pytest` runs, or that the durations union is measured, on every run, beyond those G10's search printed | A sentence left stating the old condition | left to the build: the proofer stands on the build's list, and reads it in `trail/phases/phase-1.md` under `## What this phase found`. A further place under `docs/` is a gap of the frame, which only an operation of `## Rule changes` changes |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 4 | The suite: `bin/test <each touched case file> -q`, among them item 1's module's case file, the file of the case reading `test.yml`, `tests/text/test_ci_gives_the_checks_what_they_need.py`, `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` and `tests/behaviour/test_every_run_step_runs_through_the_stop.py`; `bin/agentic layout --check` for a new case file's `TARGET`; `uvx ruff check` and `uvx ruff format --check` on the touched Python files. Each *Done when* item is what `test.yml` states, so the case reading `.github/workflows/test.yml` in the tree holds each, with no copy of the file. What GitHub Actions does under the file needs a platform the build's machine lacks, so the orchestrator takes each run with `gh pr checks <number>`: *Done when* 2 on this item's own pull request, whose diff changes `test.yml` and other paths, where every `pytest` leg and `durations` run; *Done when* 1 on the release's version-move pull request, where `lint`, `release` and the new job run and no `pytest` leg runs; *Done when* 3 on the release pull request into `main`, where every leg runs. `frame/questions.md` Q1 holds when these runs can be taken | 113f3d3aa |

## Overlap with the release

The spawn names #1804, #1816, #1685 and #1730, and #1598 after #1730. On 2026-12-04, #1804's branch held its frame and build at `f373343de`, which change `.github/scripts/publish_release_note.py`, `.github/scripts/release_mark.py` and their cases under `tests/github/`. #1816's, #1685's and #1730's branches held their `routing.md` alone, and their issues name `evals/scripts/noninferiority.py`, one paragraph of `skills/implement/orchestration.md`, and `agentic pr-body` or the chain check. #1598's issue names inline section cuts under `tests/`, and its own search, `git grep -n -E '\.split\("## |\.split\(heading|text\.split\(f?"#' -- 'tests/*.py'`, run at `3a52c5710`, printed no line in a file this work changes. None changes `.github/workflows/test.yml`, `CONTRIBUTING.md`, `.github/scripts/durations_union.py`, `docs/releasing/release-checklist.md` or the cases *Scope* item 3 names, and none adds a check that reads what this work adds, so none meets this work. The release's version-move pull request is no work item: it is the first pull request the new condition applies to (*Done when* 1).

## Operational impact

No migration, environment variable or dependency. The answers `CONTRIBUTING.md` *What a change to a gate must carry* asks of a CI step:

- **Failure direction.** The change makes CI run less. A wrong skip would be a pull request into a release branch whose diff holds more than `.claude-plugin/plugin.json` and runs no suite. The module skips on the exact one-path list alone, and every failure to read the list runs the legs (S6, S7). Even after a wrong skip, the release pull request's `tests` run reads the tree on every leg. A wrong run, legs on a version-only pull request, costs what every such pull request costs today.
- **Prompt budget.** None: the change puts no question to a person.
- **Platforms not tested.** GitHub Actions' handling of a skipped or failed `needs:` job (G7) and the payload's `changed_files` (G6) cannot run on the build's machine. They are read on the runs of `frame/plan.md` *Phases*.
- **What it reads.** The pull request's changed paths, a list a command or the API prints exactly. It reads no form of the plugin, so it names no line as not read, and no agent judges a meaning for it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | What the reading of the frame at the spawn proposed: 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The orchestrator read `frame/design.md` and `frame/plan.md` at `b4047db0c` against the issue's decisions and its *Done when*, and found no departure, no weaker promise, no fact stated twice and no gap to send to the framer. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-04 | Which prefix the pull request's title takes: `perf:`. | A version-only pull request into a release branch ran five `pytest` legs whose tree the release pull request reads again, and the change stops that duplicate run without changing what any check decides on the release. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
