# Phase 1: 1796339288-a-version-only-pull-request-runs-no-suite

## What this phase found

The frame held. No departure from `frame/design.md` or `frame/plan.md`, and no gap of the frame was filled.

**Choices left to the build.**

- **L1, how the module reads the paths: `git diff` on the merge ref.** The job checks out at depth 2 and the module runs `git diff --name-only --no-renames -z HEAD^1 HEAD`. On a `pull_request` run's merge ref, `HEAD^1` is the base's tip, so the diff is the pull request's own changes and a later commit on the base is no part of it. `--no-renames` makes a rename list both its paths, which *User scenarios & acceptance* S10 asks for. The REST list needs a token scope on the job and a second path to the same answer, and `git` is already what `lib/gitcmd.py` runs for every script. Judged against `frame/plan.md` L1 and `lib/gitcmd.py`'s statement that it is the one place a script starts git.
- **L2, names.** The job id is `version-only`, its check name is `version move only`, which does not match the `pytest (...)` pattern `release_report.py` reads a leg by, and its output is `skip`, holding `true` or `false`. `pytest` reads `needs.version-only.outputs.skip != 'true'`, so an empty output, from a skipped or failed job, runs the legs. Judged against `frame/plan.md` L2 and `frame/design.md` G8.
- **The job declares `permissions: contents: read`.** It reads the checkout and nothing else, so the token holds no scope it does not use. Judged against `frame/plan.md` L1, which asks that a scope the read uses is declared on the job.

**Conditions as written.** `version-only` runs on `github.event_name == 'pull_request' && startsWith(github.base_ref, 'release/') && github.event.pull_request.changed_files == 1`. `pytest` has `needs: version-only` and `!cancelled() && needs.version-only.outputs.skip != 'true'`. `durations` has `!cancelled() && needs.pytest.result != 'skipped'`, because with `!cancelled()` alone it would run after a skipped `pytest` and `durations_union.py` would refuse the empty part set. `release-report` needs `pytest` and `durations`, and runs only where the base is `main`, where both run, so it needed no change.

**What the cases showed.** The mutation run over `.github/scripts/version_only.py` left two mutants alive on its first pass, and each was a case the first draft lacked. Removing `--no-renames` survived because the rename case moved a file onto a version file that the base also held, which `git` reports as a modification and a deletion, two paths with or without the flag. The case now removes the version file in a base commit first. Changing the default base from `HEAD^1` to `HEAD` survived because every case named `--base`, though the workflow names none. Two cases now merge a branch with `--no-ff` and run with no option.

**The census of places that state the old condition (`frame/plan.md` L3).** Method: the two searches of `frame/design.md` G10, then a search of each name the change carries. A sample, by contract rule 12, and the part it did not reach is `docs/`, which this work changes by no edit. At HEAD:

- `git grep -n -i "on every run\|every run but" -- . ':!agentory/threads'` printed `.github/scripts/close_issues_on_release.py` and `.github/scripts/durations_union.py`, `.github/workflows/test.yml`, `CONTRIBUTING.md`, and the other scripts' own lines about other runs. Each line that states the condition was rewritten, and `test.yml`'s comment over `pytest-wide` (a pull request into `release/*` skips it) is still true.
- `git grep -n -i "no .if.\|unless the run was cancelled\|!cancelled()" -- . ':!agentory/threads'` printed `test.yml`'s comment above `durations`, which is rewritten, and the `!cancelled()` conditions of `publish-release.yml` and of the cases that read it, which state other jobs.
- `git grep -n "pytest-wide" -- docs skills README.md CONTRIBUTING.md templates` printed one line under `docs/`, `docs/releasing/branch-and-release.md`, which says no `pytest` job is a required check, and that stays true.
- `docs/releasing/release-checklist.md` *The release pull request* does not yet say that the moved version's legs are read once there. The frame's `## Rule changes` operation names that edit, and only the settle applies it, so this phase leaves it.

**One frame sentence that reads two ways, which this phase does not write.** `frame/plan.md` A9's verdict cell says `chosen: left as ${{ !cancelled() }}, it runs on a run whose legs were skipped and goes red`. Its approach cell says `durations` runs only where `pytest` ran, and `test.yml` does that. The verdict cell describes the condition A9 rejects. The orchestrator folds it.

**The run on the real path.** None was taken here. `frame/questions.md` Q1's default (a) holds: the orchestrator reads *Done when* 2 on this item's pull request, *Done when* 1 on the release's version-move pull request and *Done when* 3 on the release pull request. `gaps.md` `## Not verified` names each.
