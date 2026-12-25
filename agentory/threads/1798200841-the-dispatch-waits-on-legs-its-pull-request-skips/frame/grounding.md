# Grounding: a dispatch runs the legs its pull request runs, and a Windows shard shares its cases evenly (#2154)

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | The rulesets require the check `broad gate` by name, so its name stays and the new skip is judged inside its script |
| `docs/releasing/release-checklist.md` *The release pull request* | The release pull request answers for the ubuntu 3.14 and macOS legs, which is what lets a dispatch skip them |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The answers in `frame/plan.md` *Operational impact* and the catch record in `## Removes` |

## Facts

- **F1 What holds a dispatched run past its Windows shards.** The wait is macOS queued for a runner and then run. Of ten successful dispatches since 2026-12-22 read from their job lists, nine had a leg of `pytest-wide` end after the last Windows shard, by 49 to 1,635 s; in the tenth both ended before it. Run 51769136125 had macOS created at 10:17:03Z and started at 10:27:07Z, its last shard ended at 10:23:32Z, and its broad gate ended at 10:32:27Z. The queue is GitHub's, but the workflow asks for the leg on a dispatch, and that is what the work changes. `executed`: `gh api 'repos/MichaelYcJo/AgenticSeal/actions/runs/<run>/jobs?per_page=100'`.
- **F2 What the two legs caught.** Of the newest 600 runs of `test.yml`, 50 failed. In each of them where a test failed on macOS or ubuntu 3.14, it also failed on ubuntu 3.12 or a Windows shard. In nine, macOS was taken by no runner and no test failed, and in one of the nine the `durations` job was red as well. The issue counts ten. `executed`: `gh run list --workflow test.yml --limit 600`, then the job list of each failed run with `filter=all`.
- **F3 What makes group 4 the slowest shard.** pytest's own workers, not the division. In run 51769136125 the shards measured 576, 815, 432 and 569 s of cases, and their jobs took 194, 272, 157 and 358 s. Group 4 opens with 301 s of cases of `tests/skills/test_run_path.py`, and xdist's `load` hands them to one worker. xdist 3.9.0's own two scheduler classes, driven over the four measured parts with four workers and with no fixture sharing or start-up in the model, end after 146, 221, 111 and 301 s under `load`, and after 145, 207, 109 and 147 s under `worksteal`. In 21 successful runs since 2026-12-22, group 4 stood -25 to 204 s from the next slowest shard, 89 s on average. The issue says 130 s over twelve runs. `executed`: `gh run download 51769136125`, a probe over its parts, and the job lists.
- **F4 A check stands on a commit, whatever event ran it.** The commit of a dispatched run lists that run's `broad gate`, made by the same app (15368) as a pull request's. The release pull request #2153 lists a check of a `push` run at its head beside its own. The rulesets require `broad gate` by its name at the head. Of the last 100 pull requests into `main`, the head branch started with `release/` in all but 8, which were probe branches of #1181. `executed`: `gh api repos/{owner}/{repo}/commits/<the commit of run 51769136125>/check-runs`, `gh pr checks 2153 --json name,event,workflow`, `gh api repos/{owner}/{repo}/rulesets/<id>`, `gh pr list --base main --state all --limit 100`. How a ruleset reads two checks of one name with different results is `unverified`; H2 and H3 keep a release branch out of that state, so nothing waits on the answer.
- **F5 The leg's job name leaves no room for the option.** A Windows leg takes its name from its matrix values, and `tests/text/test_ci_gives_the_checks_what_they_need.py` refuses a name past 100 characters. `--dist worksteal` in an entry, as a key of its own or inside `split`, would pass that.
- **F6 `-n auto` keeps a `--dist` the command line gives.** xdist sets `load` only where `dist` is still `no` (xdist 3.9.0, `plugin.py`). `tests/requirements.txt` pins no version of xdist.
- **F7 Which version of the workflow a dispatch reads.** That GitHub takes the inputs from the file at the dispatched ref, so that `-f wide=true` works on this branch before it merges, is `unverified`. The orchestrator's first dispatch with the input answers it: GitHub refuses an input it does not know.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Keep the two legs on every dispatch | Each inspection waits on a macOS runner for legs the pull request skips | F1 and F2: the wait is minutes, and no defect is on record that they alone caught |
| Run the two legs on a dispatch, and leave them out of what `broad gate` needs | The run still does not complete until macOS ends, and `gh run watch` waits for the run | It moves no minute |
| Accept any skip of `pytest-wide` on a dispatch | A dispatch that asked for the legs and did not get them passes, and so does one at the release pull request's head | F4 |
| Have `skills/code-review/orchestration.md` say when to pass the input | A repository whose workflow has no such input reads a rule about it | The rule is this repository's, and its contribution guide holds it |
| A file or a label that says which work items need macOS | One more thing to keep in step | The memo's rows already say it |
| `--dist worksteal` in the Windows entries of the matrix | The job's name passes 100 characters, and the release table reads no Windows leg | F5 |
| `--dist worksteal` on every leg | A leg that no measurement showed uneven changes too | The issue asks for the Windows shards |
| `--dist loadfile` or `loadscope` | The cases of `tests/skills/test_run_path.py` stay on one worker | It keeps what F3 names as the cause |
| Another split of the groups, or a fifth shard | The shards' cases are even, and one worker still holds a module | F3 |
