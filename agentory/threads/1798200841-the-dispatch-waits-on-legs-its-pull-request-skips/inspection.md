# Inspection: 1798200841-the-dispatch-waits-on-legs-its-pull-request-skips

Each red run and each mutation ran in a clone of the branch at the audited commit, and the clone's `git status --porcelain` printed nothing before and after them.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The case of the dispatch's skip is red against the old script | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/trail/phases/phase-1.md`, seen red, first command | `agentic red --from 17474b956 --tests "bin/test tests/github/test_broad_gate_job.py -q -k accepts_a_skipped_pytest_wide_on_a_dispatch" .github/scripts/broad_gate_job.py` | holds: both parameters fail on `pytest-wide: skipped`, and pass at HEAD |
| The input, the `if` and the step's `env` are red against the old workflow | `phase-1.md`, seen red, second command | `agentic red --from 17474b956 --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k 'asks_for_the_two_wide_legs or runs_ubuntu_3_12 or one_job_of_one_name'" .github/workflows/test.yml` | holds: 3 failed, and pass at HEAD |
| The case of the documents is red against the old `CONTRIBUTING.md` | `phase-1.md`, seen red, third command | `agentic red --from 17474b956 --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q -k name_the_input_beside" CONTRIBUTING.md` | holds: the parameter of that file fails |
| The same against the old release checklist | `phase-1.md`, seen red, fourth command | the same command with `docs/releasing/release-checklist.md` | holds: the parameter of that file fails |
| Nine breaks of the gate script are each noticed | `phase-1.md`, first mutation claim | `agentic mutate .github/scripts/broad_gate_job.py` with the nine pairs recorded there, `--tests "bin/test tests/github/test_broad_gate_job.py -q -x -p no:xdist"` | holds: 9 mutants, 9 red |
| The base test and the event test are each held by the case named for it | `phase-1.md`, second mutation claim | the two recorded commands, with `-k whatever_else` and `-k any_other_event` | holds: both red, each on the exit code of the named case |
| Six breaks of the workflow's seams are each noticed | `phase-1.md`, third mutation claim | `agentic mutate .github/workflows/test.yml` with the six recorded pairs | holds: 6 mutants, 6 red |
| The case of the pytest line is red against the old workflow | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/trail/phases/phase-2.md`, seen red | `agentic red --from 17474b956 --tests "bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -q -x -p no:xdist -k hands_the_split" .github/workflows/test.yml` | holds: fails on the missing `--dist worksteal` expression |
| Four breaks of the `--dist` expression are each noticed | `phase-2.md`, first mutation claim | `agentic mutate .github/workflows/test.yml` with the four recorded pairs | holds: 4 mutants, 4 red |
| The repaired case still holds the refusal of a filesystem's root | `phase-2.md`, second mutation claim | `agentic mutate lib/machine_paths.py` with the recorded pair, `--tests "bin/test tests/skills/test_pr_body.py -q -x -p no:xdist -k home_directory_it_does_not_read_and_reads_the_worktrees"` | holds: red on the line naming the home directory as not read |
| Run 51785955854 failed one case, on git's read of the global config | `phase-2.md`, the paragraph on that run | `gh run view 51785955854 --log-failed` | holds: `git init` ended with exit 128 and `fatal: unable to access '//.config/git/config': Invalid argument`, in group 3 |
| First judged clause for `3a3115688`, the repair no round read: the change is what stops the failure | the commit's message | `git init` under a home whose `.config/git/config` git cannot open, a link to itself, without and with `GIT_CONFIG_GLOBAL=/dev/null` | holds: exit 128 with the same `unable to access` message without it, exit 0 with it, and `git worktree list` exits 0 too. The case is not skipped on Windows, and its shards passed in the three runs after the repair. The Windows error itself was not reproduced here |
| Second judged clause for `3a3115688`: no format another program reads is altered | the commit's diff | `git show 3a3115688` | holds: one docstring and one environment variable of one case |
| The three counted runs and what they measured | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/frame/plan.md` *Judgments of the run*, last row | the `gh api` command of *The three runs* on runs 51785238944, 51787060819 and 51787875072, and on 51785955854 | holds: group 4 took 259, 233 and 242 s against 275, 287 and 255 s for the slowest other group, and 255 s against 278 s in the failed run |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Direction 1: a dispatch skips `pytest-wide` unless an input asks, and the gate accepts that skip on that event alone | `.github/workflows/test.yml#pytest-wide`, the input `wide`, and `.github/scripts/broad_gate_job.py#failing` | holds, with one exception the diff adds: a dispatch at a branch under `release/` runs both legs without the input, and the gate refuses their skip there. It is no departure. The issue's title speaks of legs the pull request never runs, and the pull request of such a branch goes into `main` and runs them. A dispatch's `broad gate` is listed on its commit, and the `main` ruleset requires that check by name, so a light dispatch there would put a passed check on the head the second *Done when* item protects |
| Direction 2: the Windows shards run with `--dist worksteal` | `.github/workflows/test.yml`, the pytest line, and the log of run 51788558409 | holds: each Windows shard ran with the option, and the ubuntu leg without it |
| Done when 1: a dispatch without the input skips `pytest-wide` with the broad gate passed, and one with it runs both legs | runs 51785238944, 51787875072 and 51788558409 without the input, 51787060819 with it | holds: `pytest-wide` skipped and `broad gate` passed in the first three; macOS and ubuntu 3.14 ran and passed in the fourth |
| Done when 2: a pull request into `main` and a push to `main` run both legs, and the broad gate fails there where they did not pass | the `if` of `pytest-wide`, `failing`, and the cases `test_refuses_a_skipped_pytest_wide_on_any_other_event` and `test_a_pull_request_into_a_release_branch_runs_ubuntu_3_12_and_windows` | holds by the condition and the cases. No run on either event has read the new condition yet: row 4 of `gaps.md` leaves that to the release pull request |
| Done when 3: group 4 stands within 60 s of the next slowest shard in three consecutive runs | the jobs of each dispatched run of the branch, and the branch's list of `tests` runs | holds. The three counted runs have the failed run 51785955854 between them, so they are not consecutive in the plain sense. The item does not rest on leaving that run out: 51787060819, 51787875072 and 51788558409 are the branch's last three runs with none between them, all passed, and group 4 took 54, 13 and 44 s less than the slowest other group. In all five runs of the branch group 4 was never the slowest, and stood 13 to 54 s from the slowest |
| Done when 4: each document that says where the two legs run says the new rule | `CONTRIBUTING.md` *Running the checks*, `docs/releasing/release-checklist.md` *The release pull request*, `docs/releasing/branch-and-release.md`, and a search of the tree for the legs' names and for `dispatch`, a sample | holds: the three state the rule and the exception for `release/`. What the search leaves standing, `.github/PULL_REQUEST_TEMPLATE.md` among it, speaks of pull requests and stays true |
| The removal: the run of `pytest-wide` on a dispatch that does not ask | the same search | holds: no sentence outside the work items' records still says a dispatch runs every leg |
| The release note | `changelog.md` against HEAD and the issue | holds: each sentence agrees with the condition, the script, the pytest line and `CONTRIBUTING.md` |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/frame/design.md` *Removes* | It says nine of the newest 600 runs were red only for macOS taken by no runner; the issue says ten of the last 600. Which is right was not counted, and nothing in the change rests on it |

```aicd
target: 4fa126251367aa6dca388659d81078f0755713a2 against 17474b9565e6c342dbf8175023aaf6b1c17be708
Verdict: cleared
```
