# Review round 1: 1798200841-the-dispatch-waits-on-legs-its-pull-request-skips

```aicd
target: b15982ec8 against release/next
```

## Findings

This round opened no finding.

## Confirmations

What matched: the change does what the issue asks, in the cases its words cover, apart from the group 4 item, which is a row of *Not judged*. The cases were a dispatch at a work item's branch with and without the input, a dispatch at `main`, a dispatch at a branch under `release/`, a pull request into `main` and into `release/next`, a pull request into any other base, and a push to `main`. For each, the round compared the `if` of `pytest-wide` in `.github/workflows/test.yml` with the exit code of `.github/scripts/broad_gate_job.py` on a skipped, failed, cancelled, abandoned and absent result. The dispatch at a branch under `release/` (D3) runs both legs without the input, against the literal words of the first *Done when* item. That departure holds. The issue's title and its account of the harm speak of legs the pull request skips, and the pull request of `release/next` goes into `main` and runs them. A dispatched run's `broad gate` stands on the commit, as the check runs of 63ea6ae6e show, and the `main` ruleset requires that check by name. So a light dispatch there could put a passed check on the head the second *Done when* item protects. `CONTRIBUTING.md`, `docs/releasing/release-checklist.md` and `docs/releasing/branch-and-release.md` say the new rule, the exception for `release/` among it.

What matched: what worked before still works, read for a pull request into a release branch, a version move, a pull request into `main`, a push to `main`, the ubuntu legs' pytest line and the legs' job names. The gate accepts one skip more and no other result or job, and `--dist worksteal` reaches only the entries that carry a `split`.

What matched: the tests protect the change in each of those cases. The build's mutation claims hold the conditions of the script, the input and branch tests of the `if`, the step's environment and the `--dist` expression. The round broke the seams no claim named, which are the event test and the base test of the `if` and the input's type, and a case failed on each.

## Nits

| What differs | Location |
|---|---|
| The row says work stealing leaves a busy worker "its last two waiting cases". The two that `MIN_PENDING` in the installed `xdist/scheduler/worksteal.py` keeps are "the current and the next one", so one is running and one waits. The *Delivers* cell of phase 2, "which keeps its last two", holds | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether group 4 stands within 60 s of the next slowest shard in three consecutive runs, the issue's third *Done when* item | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/gaps.md` row 5 | the orchestrator, by the three runs |
| Whether GitHub runs and skips the two legs on a dispatch as the `if` reads (promise 1) | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/gaps.md` row 3 | the orchestrator, by the three runs |
| The full suite, the repository-wide lint and the typecheck, `unverified` here | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/gaps.md` row 1 | the orchestrator, by the dispatched runs |
| Whether the `main` ruleset would admit a pull request into `main` from a branch outside `release/` whose head holds a passed `broad gate` from a light dispatch beside a failed one of its own. The script fails the pull request's own check there. Reading the ruleset shows that it requires the name and not how it weighs two results, and no run short of such a pull request shows it | `agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/frame/design.md` *Cases left out*, second row | the orchestrator, where a pull request into `main` ever opens from such a branch |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_tmp_condition_and_gate.py -q -s -p no:xdist`, a probe that models the `if` of `pytest-wide` for twelve combinations of event, base, ref and input, and runs the gate script on each with `pytest-wide` skipped, failed, cancelled, abandoned and absent | Every skip the condition gives passed, and every failed, cancelled, abandoned or absent result was refused. A skip the condition does not give was refused in all but one combination: a dispatch at `Release/x`, where GitHub's `startsWith` ignores case and the script does not. The legs run there and their own results are judged, so the workflow gives no such skip |
| The same probe, for the first case of *Cases left out*: a dispatch at `release/next` with the input `false` | The condition runs both legs, and a skip exits 1 |
| The same probe, for the second case of *Cases left out*: a skipped `pytest-wide` on a pull request into `main` | Exit 1; a dispatch at `perf/x` without the input exits 0 on the same skip |
| `gh api "repos/MichaelYcJo/AgenticSeal/commits/63ea6ae6e/check-runs?per_page=100"` and `gh api repos/MichaelYcJo/AgenticSeal/rulesets/23858898` | The commit of the dispatched run 51769136125 lists that run's `broad gate` as passed, and the `main` ruleset requires `lint`, `release` and `broad gate` by name |
| `bin/agentic mutate .github/workflows/test.yml`, three breaks with `--tests` over `tests/text/test_ci_gives_the_checks_what_they_need.py`, `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` and `tests/github/test_broad_gate_job.py`: the event test taken out of the `if`, the input's type turned to `string`, and the base test taken out of the `if` | 3 mutants, 3 red. `test_a_pull_request_into_a_release_branch_runs_ubuntu_3_12_and_windows` failed on the two breaks of the `if`, and `test_a_dispatch_asks_for_the_two_wide_legs_by_one_input` on the type |
