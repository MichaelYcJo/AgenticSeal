# Grounding: the release pull request passes without waiting on macOS (#2160)

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `docs/releasing/release-checklist.md` *The release pull request*, "the owner's one required act at a release is its merge" | The orchestrator reports the macOS leg to the owner and holds no merge on it: S4 to S7 |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | The rulesets require one name that stands for the legs, so a leg leaves the requirement by leaving what that job needs: `frame/plan.md` D1 |
| `docs/releasing/branch-and-release.md`, "Nothing reaches `main` but the release pull request from" | The push to `main` runs the tree the release pull request ran, so it can stand in for a leg that gave no result: S8 |

## Facts

| # | Fact |
|---|---|
| F1 | The `main` ruleset requires `lint`, `release` and `broad gate`, and the `release` ruleset the same three. No `pytest` leg is required. `executed`: `gh api repos/{owner}/{repo}/rulesets/<id>` for each ruleset |
| F2 | What produces the wait stands outside the repository: GitHub's hosted macOS runners start late or not at all. At the last three release pull requests the last job the gate would still need ended 6.5, 5.3 and 6.5 minutes after the run began, and the macOS leg ended 33, 17 and 11 minutes after it. The leg itself runs 6 to 7 minutes. The repository's own part is that the gate and the release table need the leg, which is what the issue asks to change. `executed`: `gh api repos/{owner}/{repo}/actions/runs/<run>/jobs?filter=all` for runs 51773525344, 51205856010 and 51056536182 |
| F3 | GitHub creates a job that `needs:` others only when they have ended. In run 51773525344 `broad gate` was created at 11:08:01Z, the second the macOS leg ended, and `lint` had ended at 10:53:12Z. `executed`: the same read |
| F4 | `gh pr checks <N> --required` lists the ruleset's three checks and no other, exits 0 where they passed, and the loop's `grep` finds `broad gate` in it. `executed` on #2153 and #2144 with `gh` 2.92.0, both merged, so the wait itself was not seen; `frame/plan.md`, phase 1, gives that run to the orchestrator |
| F5 | `agentic pr-wait` decides only on a read in which no listed check is pending and every `pull_request` run at the head has completed, so a macOS leg in any workflow on the pull request holds it. Read in `skills/code-review/scripts/pr_wait.py` |
| F6 | No text of the tree says how the release pull request is waited on: `docs/releasing/release-checklist.md` names no command for it. `executed`: `git grep -n pr-wait -- docs skills CONTRIBUTING.md agents` |
| F7 | A run's rerun of its failed jobs keeps the jobs that passed: in the second attempt of run 51773525344, `lint`, `division` and each passed leg keep the first attempt's times, and only the macOS leg and the two jobs that needed it ran. `executed`: the read of F2. So once no job needs the macOS leg, its rerun should start nothing else |
| F8 | The macOS leg also fails the push to `main`: the runs of the last two releases' merge commits, 51777681803 and 51229385111, are red, each for a macOS leg no runner took and the gate that needed it. `executed`: the jobs of both runs |
| F9 | H4's second block prints one line for the head of #2153, `completed` and `success`, and one for the merge commit after it, `completed` and `cancelled`. `executed` |
| F10 | A dispatched run uses the branch's own copy of `test.yml`, and `-f wide=true` runs `pytest-wide`, so a dispatch of this branch shows H1 and H2 on GitHub's runners before the pull request opens. Runs 51787060819 and 51787875072 of #2154's branch did so for its copy, as that work item's `gaps.md` records |
| F11 | `release_report.py` leaves out a job with no end time, and a leg with no counted job reads `no run found`. It finds a leg by the job's name and not by its id. Read in `.github/scripts/release_report.py` |
| F12 | No size limit binds the documents this work grows: the shell's bound of 30,000 bytes is held for files under `skills/` alone, and the ceiling of 25,000 tokens for a policy document stands well above the checklist's 25,604 bytes and the branch document's 32,255. Read in `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` and `agentory/config.json`; sizes `executed` with `wc -c` |
| F13 | GitHub starts no `pull_request` workflow while the pull request conflicts with its base. `executed`: a search of GitHub's documentation, *Events that trigger workflows*, on 2026-12-25. S12 stands on it |

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| macOS stays in `pytest-wide`, and `broad_gate_job.py` excuses it | The job's one result cannot say which of its two legs failed, and the gate still starts only once macOS has ended | It keeps the wait, and it would let an ubuntu 3.14 failure pass |
| A workflow file of its own for macOS | Its steps are a second copy, since a YAML alias does not cross files. No dispatch can start it before a release has put it on `main`, so nothing shows it working before the release pull request | It would let a watch of the whole `tests` run stand for the wait, which H3 gives without it |
| macOS on each push to `release/**` | Each merge into the release branch runs macOS. Its check lands on the same commit as the pull request's head, so a wait on every check is held as before | The issue names it as the other form. It costs a run per merge for a leg that has caught nothing alone, and it ends no wait |
| An option of `agentic pr-wait` that leaves named checks out | A shipped command gains an option and its cases for one pull request per release of this repository, and it must also tell a run held open by that leg from one with jobs still to come | `gh pr checks --required` reads the ruleset's own list, which is the fact the merge is held by |
| `agentic pr-wait` reads the required checks alone, everywhere | A failed check that no ruleset requires no longer stops the orchestrator's merge into a release branch | It weakens the gate of every repository for this one's release |
| `continue-on-error` on the macOS job | The run ends as `success` over a failed macOS leg, so a dispatch made to read macOS reads as passed | It hides the result the issue wants reported |
| The macOS leg stops running on the push to `main` | A release whose leg was not taken before the merge has no second reading | The leg costs nobody a wait there, and S8 reads it |
| The macOS row leaves the release table | The script and its cases change, and the first table still prints the row from the last tag's run | The row is right where the leg ended in time, and S10 says how to read it otherwise |
