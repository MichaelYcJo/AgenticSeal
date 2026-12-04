# Design: a version-only pull request into a release branch runs no suite (#1822)

## Grounding

The tree as read at `3a52c5710`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/releasing/release-checklist.md` *The release pull request* | The release pull request into `main` opens once the version move has merged into the release branch, and its `tests` run reads the tree the release ships on every leg, ubuntu at 3.14 and macOS among them. That run is why a version-only pull request may run no `pytest` leg (*Scope* item 2), and the section's list of what that run answers once is the one `## Rule changes` edits. |
| `docs/releasing/branch-and-release.md` *Cutting a release* | The version moves in the last pull request into the release branch: the settle's where the release settles, otherwise one that moves the version alone. The second is the input the skip is for (S1). The first carries other paths and keeps every leg (S2). |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | Both rulesets require the `lint` job of `test.yml` and the `release` job of `hygiene.yml`, and neither `pytest` job. A skipped `pytest` leg blocks no merge, and `lint` has to keep reporting on every pull request, which rules out a filter that skips the whole workflow (`plan.md` *Alternatives considered*, A3). |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The new job is a CI step. `## Removes` names what it takes out with its catch record, and `plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and what the job reads. |

Facts the plan stands on. Each of G1 to G9 is a structural assumption of the plan.

- **G1, executed.** The version-only pull request changes one path. `gh pr list --state merged --search "plugin.json moves"` listed ten pull requests into `release/next`, #1713, #1736, #1744, #1753, #1760, #1766, #1777, #1783, #1811 and #1821. For each, `gh pr view <N> --json files` printed the one path `.claude-plugin/plugin.json`. Read on 2026-12-04.
- **G2, executed.** `gh api repos/MichaelYcJo/AgenticSeal/rulesets/<id>` for ruleset `main` (`~DEFAULT_BRANCH`) and ruleset `release` (`refs/heads/release/**/*`): each requires the checks `lint` and `release` and no other. Read on 2026-12-04.
- **G3, executed.** `gh pr checks <N>` for the ten pull requests of G1: on each, the five `pytest` legs and `durations` passed and `pytest-wide` was skipped. On #1821 the legs took from 1m51s (ubuntu) to 2m39s (a Windows shard), and `durations` 8s. This is the catch record `## Removes` cites.
- **G4, read.** `.github/workflows/test.yml`: the `pytest` job carries no `if`. `durations` carries `needs: pytest` and `if: ${{ !cancelled() }}`. `pytest-wide` carries `if: ${{ !startsWith(github.base_ref, 'release/') }}`. `release-report` runs only where `github.base_ref` is `main`. The docstring of `.github/scripts/durations_union.py` states that a missing part makes it write nothing and exit 2. So `durations`, left as it stands, would go red on a run whose `pytest` legs were skipped (`plan.md` A8).
- **G5, executed.** `gh pr checks 1821` lists the `pytest-wide` job as `skipping` on a pull request into `release/next`, and that pull request merged. A job that its `if` skips reports as skipped and holds no merge.
- **G6, executed and unverified.** `gh api repos/MichaelYcJo/AgenticSeal/pulls/1821 --jq .changed_files` printed `1`. That the `pull_request` event's payload carries the same `changed_files` field is GitHub's webhook schema, which this framing did not open: unverified. The orchestrator answers it from the version-move pull request's run (*User scenarios & acceptance* S1). A missing or stale value only runs every leg (S7).
- **G7, unverified.** GitHub Actions skips a job whose `needs:` job was skipped or failed, unless the job's `if` holds a status function such as `!cancelled()`. `durations` already relies on it (G4). The orchestrator answers it from this item's own pull request's run (S2), where the new job is skipped and every leg has to run.
- **G8, read.** `.github/scripts/release_report.py` reads a leg's minutes from each job whose name fully matches its pattern for a `pytest` leg, `pytest (<os>-…, <python>…)`, and passes over every other name.
- **G9, read.** Two cases pin what the work changes. `tests/text/test_ci_gives_the_checks_what_they_need.py` asserts that the `pytest` job carries no `if`, and the comment above its leg lists says `pytest` runs on every run. `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` asserts that `durations`' `if` is `${{ !cancelled() }}`.
- **G10, executed.** The places that state that `pytest` runs, or that the durations union is measured, on every run. `git grep -n -i "on every run\|every run but" -- . ':!agentory/threads'` and `git grep -n -i "every .tests. run\|every run measures" -- . ':!agentory/threads'` at `3a52c5710`. These lines state the fact: `.github/workflows/test.yml` (the comment over the `pytest` matrix), `CONTRIBUTING.md` *Running the checks* (the paragraph listing CI's jobs, and "Every `tests` run measures it"), `.github/scripts/durations_union.py` (its docstring, "measured on every run"), `tests/text/test_ci_gives_the_checks_what_they_need.py` (the comment above its leg lists) and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` (its docstring, "Every run measures the file as well"). *Scope* items 2 to 4 name each. The other lines printed state other runs: the cache saved on a run that is no pull request's, a seeded case, a script's own output, an evaluation's sides. No line under `docs/` printed. The search is a sample (contract rule 12), and `plan.md` L3 leaves each further place.
- **G11, read.** The tree-wide checks a commit of this work meets. `tests/behaviour/test_every_run_step_runs_through_the_stop.py` holds every `run:` step of a workflow to `lib/stop_commands.py` or to an exemption comment. `CONTRIBUTING.md` *The test layout* holds a new test file to its `TARGET` line, which `bin/agentic layout --check` reads. No size limit is met: `docs/releasing/release-checklist.md` is 24490 bytes (`wc -c`), far under `Document token ceiling` of `agentory/config.json`.

## Scope

In:

1. `.github/scripts/version_only.py`, a new module, judges whether a pull request's changed paths are exactly the one path `.claude-plugin/plugin.json`. The list it judges names each path the pull request's diff against its base adds, modifies or deletes, and both paths of a rename. It reports a skip for that one-path list and for no other list. Where it cannot read the list, it exits non-zero and reports no skip (S1, S3, S6, S9, S10).
2. `.github/workflows/test.yml` gains a job that runs item 1's module on a `pull_request` run whose base starts with `release/` and whose event payload counts one changed file, and on no other run. The `pytest` job needs it, and runs on every run but one on which that job reported a skip. Where the job was skipped or failed, `pytest` runs. `durations` runs only where `pytest` ran. `lint`, `pytest-wide`, `release-report`, the triggers and the concurrency group stay as they are (S1 to S8). Beside the new job, the file states why such a pull request runs no suite, and which run reads its tree: the release pull request into `main` opens after the version move merges, and its `tests` run reads the same tree on every leg, `tests/behaviour/test_release_hygiene.py`'s case on the version at or above the running one among them. The comment over the `pytest` matrix that says the job runs on every run is rewritten to the new condition (G10).
3. The cases. Item 1's module has cases for each list of *User scenarios & acceptance* (S1, S3, S9, S10) and for an unreadable list (S6). A case reading `.github/workflows/test.yml` in the tree holds item 2's wiring: the new job's condition, and the conditions of `pytest` and `durations`. The case of `tests/text/test_ci_gives_the_checks_what_they_need.py` that pins the `pytest` job to no `if`, and the comment above its leg lists, are rewritten to the new condition. So are the case of `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` that pins `durations`' `if`, and that file's docstring sentence "Every run measures the file as well" (G9, G10).
4. `CONTRIBUTING.md` *Running the checks*: the paragraph that lists CI's jobs names the new job and states `pytest`'s new condition, and "Every `tests` run measures it" is rewritten to the runs that run the Windows leg. The docstring of `.github/scripts/durations_union.py` that says the union is "measured on every run" is rewritten the same way (G10).

Out:

- `lint`, `pytest-wide`, `release-report` and `.github/workflows/hygiene.yml`. The issue asks that they stay, and `pytest-wide` already runs on no pull request into a release branch (G4).
- A pull request into `main`, a push and a dispatch run every leg as today, a pull request into `main` that changes `.claude-plugin/plugin.json` alone among them (S4, S5). The issue asks the skip for a base under `release/` alone.
- A pull request that moves the version together with any other path, the settle's among them, runs every leg (S2).
- The rulesets' required checks stay `lint` and `release` (G2).
- The `tests` workflow's events. A pull request whose base is changed with no push gets no new `tests` run today, for `pytest-wide` alike. The release pull request is opened against `main` and never retargeted from a release branch, so the version-only pull request never reaches `main` that way.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 version only | Given a pull request into a branch under `release/` whose diff changes `.claude-plugin/plugin.json` alone, when `tests` runs, then `lint` runs, the new job runs and reports a skip, no `pytest` leg runs, `pytest-wide` and `durations` are skipped, and no job of the run fails. `hygiene`'s `release` job runs as today. The issue's *Done when* 1. | Item 1's case for the one-path list; the case reading `test.yml`; on the real path, the release's version-move pull request's checks, read by the orchestrator (`plan.md` *Phases*) |
| S2 version and more | Given such a pull request whose diff changes `.claude-plugin/plugin.json` and any other path, when `tests` runs, then the five `pytest` legs and `durations` run as today. The issue's *Done when* 2. | Item 1's case for a two-path list; the case reading `test.yml`; on the real path, this item's own pull request's checks |
| S3 one other path | Given a pull request into a release branch whose diff changes one path other than `.claude-plugin/plugin.json`, when `tests` runs, then the new job reports no skip and every `pytest` leg and `durations` run. | Item 1's case |
| S4 into `main` | Given a pull request into `main`, the release pull request among them, when `tests` runs, then the new job does not run, and every leg of `pytest` and `pytest-wide`, `durations` and `release-report` run as today. The issue's *Done when* 3. | The case reading `test.yml`; on the real path, the release pull request's checks |
| S5 push and dispatch | Given a push to `main` or a dispatch, when `tests` runs, then the new job does not run and every leg runs as today. | The case reading `test.yml` |
| S6 the list cannot be read | Given a run on which the new job cannot read the changed paths, then that job ends red, which no ruleset requires (G2), and every `pytest` leg and `durations` run. | Item 1's case for an unreadable list; the case reading `test.yml` for the status function in `pytest`'s condition |
| S7 the payload's count is wrong | Given an event payload whose changed-file count is absent or above one while the diff is `.claude-plugin/plugin.json` alone, then the new job does not run and every leg runs. Given a count of one while the diff holds more paths, the job reads the list, reports no skip, and every leg runs. | The case reading `test.yml` for the first; item 1's case for the second |
| S8 a later push | Given a version-only pull request to which a later push adds another path, then that push's run runs every leg, and the concurrency group cancels the older run as today. | S2's cases, since each run judges its own list |
| S9 an empty diff | Given a pull request into a release branch whose diff changes no path, then no skip is reported and every leg runs. | Item 1's case |
| S10 a rename or a deletion | Given a diff that renames `.claude-plugin/plugin.json` or renames another file to it, the list holds both paths and no skip is reported. Given a diff that deletes `.claude-plugin/plugin.json` alone, a skip is reported, and the release pull request's run reads that tree on every leg. | Item 1's case |
| S11 older builds | Given a pull request into a release branch that opened before this work merged, its first `tests` run after the merge runs the workflow of its merge ref, which holds the new job, and no run before it applies the new condition. | GitHub's choice of workflow file, which no case can hold; the orchestrator reads it on the next run of any such pull request |

## Data & interfaces

The work has no handover. One phase builds every part, the cases included, and what a person reads, the comment in `test.yml` and the paragraph of `CONTRIBUTING.md`, is stated in *Scope* items 2 and 4.

## Rule changes

- change
  file: docs/releasing/release-checklist.md
  section: The release pull request
  from: answers once: the `tests` workflow's ubuntu 3.14 and macOS legs,
    `release-report`, and the `hygiene` workflow's version step and release
    check. A defect that only the ubuntu 3.14 or the macOS leg meets is fixed by
    a pull request into `release/next`,
  to: answers once: the `tests` workflow's ubuntu 3.14 and macOS legs, every
    `pytest` leg on the moved version, since a pull request into a release
    branch that changes `.claude-plugin/plugin.json` alone runs no `pytest`
    leg, `release-report`, and the `hygiene` workflow's version step and
    release check. A defect that only the ubuntu 3.14 or the macOS leg meets,
    or only the moved version meets, such as a loaded document that
    `tests/behaviour/test_release_hygiene.py` refuses for naming a version at
    or above the running one, is fixed by a pull request into `release/next`,

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The run of the five `pytest` legs and of `durations` on a pull request into a release branch whose diff changes `.claude-plugin/plugin.json` alone | `.github/workflows/test.yml` | The release pull request's `tests` run reads the same tree on every leg (*The release pull request* of the checklist, above). On the ten version-only pull requests of G3, every one of those legs and `durations` passed, so they caught nothing that run did not read again. On #1821 they cost five runner jobs of up to 2m39s each and an 8s union. The new job costs one ubuntu job on a one-file pull request into a release branch, and none elsewhere. |
| The pin that the `pytest` job carries no `if` | `tests/text/test_ci_gives_the_checks_what_they_need.py` | Replaced by the pin of `pytest`'s new condition, *Scope* item 3 |
| The pin that `durations`' `if` is `${{ !cancelled() }}` | `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` | Replaced by the pin of `durations`' new condition, *Scope* item 3 |

Framed 2026-12-04 by framer, before the build.
