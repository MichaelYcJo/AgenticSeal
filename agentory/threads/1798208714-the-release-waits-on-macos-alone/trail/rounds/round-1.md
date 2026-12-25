# Review round 1: 1798208714-the-release-waits-on-macos-alone

```aicd
target: 5b96c6690709fd1a366f18f0e7b63653873f4845 against fbbe725fc69be986b9405e32aa3031bff1d22781
```

## Findings

### 1. The release's wait exits 0 on a required check that was cancelled, and the checklist reads that exit as a pass

```aicd
severity: should
kind: unforeseen defect
location: `docs/releasing/release-checklist.md:211`, `docs/releasing/release-checklist.md:220`, `tests/text/test_ci_gives_the_checks_what_they_need.py:586`
evidence: executed `python3 test_tmp_gh_replay.py`, the first row of `## Probes`; executed `git grep -n -F -e '--required --watch' HEAD`; read `skills/code-review/scripts/pr_wait.py:112`
```

Why it matters: the checklist says that the watch "exits 0 where each required check passed and non-zero where one failed", and the orchestrator hands the pull request over "once the required checks have passed". A cancelled check is neither. `gh` 2.92.0 puts it in a bucket of its own, and `gh pr checks --required --watch` exits 0 on it. The probe replayed GitHub's answer for #2153 with the conclusion of `release` changed: `CANCELLED` gave exit 0, and `FAILURE` gave exit 1.

GitHub cancels a job that no runner took, which is the event this issue is about, and that can happen to the `release` job of `hygiene.yml` or to `broad gate` itself. A cancelled `lint` is not affected, since `broad gate` then fails. The orchestrator would tell the owner that the required checks passed while the ruleset should refuse the merge. `agentic pr-wait` does not have this defect: `skills/code-review/scripts/pr_wait.py:112` names this exit of `--watch` as the reason it never runs `--watch`. So the change replaces a wait that caught the case with one that does not.

The search prints the command in the checklist, in `WAIT_COMMANDS` of the test file and in H3 of `frame/design.md`. It is a sample: S3 of the frame states the exit codes in other words, and the frame follows by the orchestrator. The fix keeps the loop and the watch and adds one read after them. The probe ran that read: it printed nothing where each check passed, `release cancel` on the cancelled check and `release fail` on the failed one. "Three commands" becomes "four commands", and `WAIT_COMMANDS` takes the new line.

```markdown
gh pr checks <N> --required --watch
gh pr checks <N> --required --json name,bucket --jq '.[] | select(.bucket != "pass") | [.name, .bucket] | @tsv'

[and in the paragraph below the block, in place of the sentence that opens "The watch exits 0":]
The required checks have passed where the last command exits 0 and prints
nothing. It names each required check that did not pass. The watch's own exit
code is not that answer, because it is 0 on a check that was cancelled, as
GitHub cancels a job no runner took. A cancelled check is answered by a rerun
of the failed jobs of its run, and the commands are run again.
```

```aicd
verdict: fixed b5a35cdf7
answer: H3 takes a fourth command after the watch, `gh pr checks <N> --required --json name,bucket` filtered to every bucket but `pass`, and the paragraph says the required checks have passed where it exits 0 and prints nothing and that a cancelled check is answered by a rerun. The watch's exit code decided each result of a required check: passed (kept, the read prints nothing), failed (kept, the read names it), still pending (kept, the watch waits), cancelled (dropped, it read as a pass and is the defect), skipped (dropped, the read names it; no required job of these three is meant to skip on this pull request). `WAIT_COMMANDS` and the pinned sentences hold them; `agentic red` against b066a7421 was red, and `agentic mutate` with the fourth line or a pinned sentence taken out was red each time (33 mutants, none survived, the run shared with findings 2 and 3). The command ran read only against #2153, printed nothing and exited 0; the failed and cancelled results rest on the round's probe. The evidence search still prints the watch line in the checklist, in `WAIT_COMMANDS` and in H3 of `frame/design.md`, each now followed by the fourth command, and this record's own lines, which state the round's reading.
```

### 2. After the merge, a macOS leg that still waits, or that failed for a reason outside the code, has no act

```aicd
severity: should
kind: frame gap
location: `docs/releasing/release-checklist.md:425`, `tests/text/test_ci_gives_the_checks_what_they_need.py:623`
evidence: read `docs/releasing/release-checklist.md:425`, `docs/releasing/release-checklist.md:245`; executed `gh api 'repos/{owner}/{repo}/commits/b0cc1e15e76fff237903134c2e3f8341c4f9fc07/check-runs?per_page=100'` with the checklist's `--jq`
```

Why it matters: the section before the merge gives one act for each of its four states. The box after the merge does not. Two states reach its end with nothing to do:

- **The leg of the push waits or runs.** This is the usual path of the release the issue describes. The owner merges while the leg at the pull request's head waits, the box sends the orchestrator to the merge commit, and the push has just queued its own macOS leg there. The box names a failing case, a leg not taken and a leg past its time, and says nothing of a leg that has not reported. One orchestrator ticks the box, another waits, and a third reruns a run that GitHub refuses to rerun before it ends. At the last release the leg of the push was cancelled 15 minutes after the merge, so a read right after the merge would have met this state.
- **The leg at the pull request's head failed for a reason the code did not cause**, such as a download that broke, and its one rerun failed too or had not ended. The box moves on to the merge commit only "where that leg did not pass or fail", so the leg of the push is not read, although it may hold the only result of the suite. The owner is not told that no macOS run read the release.

S8 and S9 of `frame/design.md` decide neither state. The build took the box to the end the frame gave, and the reader who breaks on it is the orchestrator that works the list down. The build's other fill, a leg of the push that ran past its time, is right: H4 reads that leg and one no runner took alike, as no result of the suite, and S7 treats the two alike before the merge.

```text
The choice the frame leaves open, for a leg read after the merge:

1. A leg of the push that waits or runs. Either the box stays open and is read
   again when that run has ended, or the orchestrator tells the owner that macOS
   has not reported and names who reads it later. The first costs a bounded
   wait: GitHub ended the legs it had no runner for after 15 minutes in the runs
   read here, and `timeout-minutes` ends one that runs. Nothing is held by it,
   since the release is out.
2. A leg that failed with no failing case the release's code caused, at the pull
   request's head or at the merge commit. It holds no result about the release,
   as a leg not taken holds none. So the head's leg would send the reader on to
   the merge commit, and the push's leg would take the one rerun and then the
   sentence to the owner.

The answer reaches the box, the sentences the case pins for *After the merge*,
and S8 and S9.
```

```aicd
verdict: fixed b5a35cdf7
answer: The box of *After the merge* now follows S8 and S9: the leg of the push is read where the head's leg neither passed nor failed on a case the code caused, the box stays open while it waits or runs, and a leg of the push with no reading (not taken, past its time, or failed for a reason outside the code) takes one rerun and then the sentence to the owner. It also says a pass at either commit ends the read, so each result has one act; no row states that sentence. The pinned sentences for the section were seen red against b066a7421 and each one taken out alone. `trail/phases/phase-1.md` quotes the box as "was not taken either, or ran past its time", which was so at its commit; the box at HEAD reads as above.
```

### 3. A pull request whose `mergeable` is not computed yet passes the read that guards the endless loop

```aicd
severity: should
kind: unforeseen defect
location: `docs/releasing/release-checklist.md:215`, `tests/text/test_ci_gives_the_checks_what_they_need.py:601`
evidence: executed `gh pr view 2153 --json headRefOid,mergeable,mergeCommit`; executed `git grep -n -F -e 'mergeable` does not read' HEAD`; read `skills/code-review/scripts/pr_wait.py:74`
```

Why it matters: the read before the loop is what keeps the loop from running on a pull request that conflicts with `main`, where `broad gate` is never listed. It passes on any value but `CONFLICTING`. GitHub also answers `UNKNOWN` while it computes the value, and the likely moment for that is right after the pull request opens, which is when this read is made. An `UNKNOWN` that becomes `CONFLICTING` lets the loop start, and the loop has no bound and prints nothing, so the release waits for a check that never comes. S12 of the frame promises that the conflict is resolved first. A conflict with `main` is rare here, since `release/next` holds what `main` holds, and the fix costs one clause.

The search prints the sentence in the checklist, in the test file and in H3 of `frame/design.md`. It is a sample of the fact's statements.

```markdown
Read what the first prints before the others run: `headRefOid` is the commit
`origin/release/next` holds, and `mergeable` reads `MERGEABLE`. Where it reads
`UNKNOWN`, GitHub has not computed it yet, and the first command is run again.
```

```aicd
verdict: fixed b5a35cdf7
answer: The checklist asks that `mergeable` read `MERGEABLE` and runs the first command again while it reads `UNKNOWN`; the pinned sentences follow and were seen red. The evidence search for "mergeable` does not read" prints only this record's own line. `gh pr view 2153` read `UNKNOWN` on a merged pull request at this pass, so the value does occur.
```

## Confirmations

What matched: whether the change does what the issue asks. The owner's answer stands in the issue's comment. `broad-gate` and `release-report` in `.github/workflows/test.yml` do not need `pytest-macos`, and neither does any other job, so a macOS leg that waits, runs, passed, failed, timed out, was cancelled or was not taken does not change or delay the gate. The other legs were answered for each result a job can have: `success` passes, and `failure`, `cancelled`, `abandoned`, an empty value and a `skipped` with no reason fail, for `lint`, `pytest` and `pytest-wide`, in `.github/scripts/broad_gate_job.py#failing`. `skipped` passes only for `pytest` on a version move and for `pytest-wide` into a release branch or on a dispatch that did not ask, and none of these is a pull request into `main`. Before the merge the checklist gives one act for a leg that passed, waits or runs, failed, or ended with no result. After it, finding 2 names the two states that have none.

What matched: whether what worked before still works. `pytest-macos` has the condition, name, runner, time limit and steps of `pytest-wide`, so the release table still reads its minutes by name. A leg with no end time is left out by `leg_minutes` of `.github/scripts/release_report.py`, as before. A push to an open pull request still cancels the older run. A dispatch with `wide=true` still runs the leg, and the run's own conclusion still holds it. What the wait lost against `agentic pr-wait` is finding 1.

What matched: whether the tests protect the change. Each of the seams the diff touches was broken in the clone and a case failed: the gate without `pytest-wide` in its needs, the release table with `pytest-macos` in its needs, the gate's `PYTEST_WIDE` read from `pytest-macos`, a macOS entry put back in `pytest-wide`, and a changed condition of `pytest-macos`. The refusal of `pytest-macos` in the gate's own needs is the build's claim, and its replaced text is that seam.

The correction the build made outside R1 is right: `tests/text/test_a_declaring_repository_takes_no_broad_run.py:245` pins the sentence of `docs/releasing/branch-and-release.md` that R1 has rewritten.

## Nits

| What differs | Location |
|---|---|
| R1 rewrites the sentence on a `pytest` leg no hosted runner took and has no row for `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, the case that pins it and that the build changed | `agentory/threads/1798208714-the-release-waits-on-macos-alone/frame/design.md` *R1 Which job runs macOS, and that the gate judges it* |
| S9 names only a leg of the push that was not taken and a rerun that is not taken, and the box also covers a leg past its time and a rerun with no result | `agentory/threads/1798208714-the-release-waits-on-macos-alone/frame/design.md` *User scenarios & acceptance* |
| The second block, H4, breaks its line with a backslash, and the checklist breaks it inside the quotes; both are the same command | `agentory/threads/1798208714-the-release-waits-on-macos-alone/frame/design.md` *Data & interfaces* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the loop and the watch hold after a rerun of a required leg. Until the rerun lists its own `broad gate`, GitHub may still list the failed one of the attempt before, and the watch would then end at once as a failure. It would be a false failure and never a false pass | `docs/releasing/release-checklist.md:210` | the orchestrator, at the first rerun of a required leg on an open pull request |
| Whether `broad gate` ends while the macOS leg still waits, on GitHub's runners. In the dispatched run 51800984837 on the target, `broad gate` was created at 14:43:40Z with the macOS leg still queued, so it did not wait. Its result was not in at this round's last read | `gaps.md` row 1 | the orchestrator, from that run |
| Whether the wait holds until `broad gate` is listed on an open pull request | `gaps.md` row 2 | the orchestrator, by its run before the preflight |
| The broad gate: the full suite, the repository-wide lint and the typecheck, `unverified` as the build labels it | `gaps.md` row 4 | the broad run |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_gh_replay.py`, a script that replays over a local socket what GitHub answered for #2153, with one check's conclusion changed, to `gh pr checks 2153 --required --watch` and to the read finding 1 proposes | unchanged: watch exit 0, the read prints nothing. `release` as `CANCELLED`: watch exit 0, the read prints `release cancel`. `release` as `FAILURE`: watch exit 1, the read prints `release fail` |
| `gh pr checks 2153 --required --json name,bucket` | exit 0, and the list is `broad gate`, `release` and `lint`, each `pass` |
| The checklist's macOS command at the head of #2153, at its merge commit and at the target | one line each: `completed success`, `completed cancelled`, and `queued` with an empty conclusion |
| `git diff --stat` between the head of #2153 and its merge commit | no line, so the push to `main` ran the same tree |
| `bin/agentic mutate` on `.github/workflows/test.yml`, with `bin/test tests/text/test_ci_gives_the_checks_what_they_need.py tests/github/test_broad_gate_job.py tests/github/test_release_report.py tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py -q -n 0`, five breaks of the seams the third `What matched:` line names | baseline passed, and each of the five was red. The three on the needs and the gate's environment failed `test_broad_gate_is_one_job_of_one_name_that_runs_on_every_run`, the one on the release table's needs also `test_the_tests_workflow_prints_the_table_only_into_main_after_the_suite`. The macOS entry and the condition failed `test_a_pull_request_into_a_release_branch_runs_ubuntu_3_12_and_windows` |
| A sixth change in the first run of that call, `continue-on-error: true` added to `pytest-macos` | survived. The diff holds no such line and the leg's own check would still show its conclusion, so this is no seam of the diff and no finding |
| Case left out: the owner merges while the leg runs | read to its end at the box of *After the merge*: finding 2 |
| Case left out: no runner takes the leg at any of its tries | the box ends with the owner told that no macOS run read the release, which the owner's answer on the issue accepts |
