# Implementation Plan: a dispatch runs the legs its pull request runs, and a Windows shard shares its cases evenly (#2154)

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. A dispatch skips `pytest-wide` unless the input `wide` asks for it (H1, H2) | A defect that only macOS or Python 3.14 shows is met at the release pull request | chosen: the issue accepts that, and a feature pull request meets it there today |
| D2. The gate reads the event, the input and the branch, and accepts the skip only where the workflow's own condition gives it (H3) | The condition and the script drift apart, and a dispatch without the input fails | chosen: the wrong deny shows on the next dispatch, while a script that took any skip would pass a run that lost its legs |
| D3. A dispatch at a branch under `release/` runs both legs and may not skip them | A person who dispatches `release/next` waits for macOS | chosen: `frame/grounding.md` F4. The orchestrator dispatches work items' branches and never that one |
| D4. `CONTRIBUTING.md` says when the orchestrator passes the input, and H1's description says what it does | An orchestrator that opens neither leaves a macOS row of `gaps.md` open | chosen: the dispatch step already opens the workflow's file, and an open row stops no work silently |
| D5. The Windows shards take `--dist worksteal` in the pytest line, by the entry's `split` (H4) | A case that passes only after another one in the same worker fails | chosen: `frame/grounding.md` F3 and F5. Such a failure is a defect of the case, and a fix pass repairs the case and keeps the option |
| The names inside `.github/scripts/broad_gate_job.py`, and how `failing` takes the three values | none | left to the build: only that script and its cases read them |
| The wording of the input's description, of the script's passing line and of the document sentences, where the frame quotes none | none | left to the build: the frame states what each says, and no program reads the words |
| Each further statement of R1 or R2 outside the policy root that the searches did not print | A sentence in other words stays on the old fact | left to the build: the proofer stands on it, and reads what was found in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A dispatched run no longer waits for macOS and Python 3.14 unless it asks for them, and the broad gate accepts that skip and no other new one. *Scope* items 1, 2 and 5, and item 4 for R1 and `## Rule changes`; H1, H2, H3; R1. The build takes no judgment the frame does not name. | `bin/test tests/github/test_broad_gate_job.py tests/text/test_ci_gives_the_checks_what_they_need.py -q`, then `bin/test tests/text tests/behaviour -q`, then the `Fast checks` command of `agentory/config.json`. The case for S1's skip is seen red against the old script. Each new case that expects a refusal passes there, so it is seen red with the one condition it names taken out. Promise 1, a dispatch with and without the input: the orchestrator's, since it needs GitHub's runners; the three runs of phase 2 hold it. Promise 2, a pull request into `main` and a push to `main`: before the merge, the case that reads the `if` in `test.yml` and the cases of S3 hold the rule. The later act that first applies it is the `tests` run of the release pull request, read by the orchestrator that opens that pull request. Promise 4, the documents: a case that reads `CONTRIBUTING.md` and `docs/releasing/release-checklist.md` in the tree for the input's name beside the two legs, seen red with the sentence taken out | eb155de16 |
| 2 | nothing | The four Windows shards end close to each other, since a worker that runs out of cases takes waiting ones from a busy worker, which keeps the case it runs and one waiting. *Scope* items 3 and 5, and item 4 for R2; H4; R2. The build also writes `changelog.md`, a `### Changed` entry for both phases and a `### Process changes` table for the dispatch. The build takes no judgment the frame does not name. | `bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/text/test_ci_gives_the_checks_what_they_need.py -q`, then `bin/test tests/text tests/behaviour -q`, then the `Fast checks` command. The case of S8 is seen red against the old line. Promise 3, group 4 within 60 s in three consecutive runs: the orchestrator's, since it needs Windows runners, as *The three runs* below states | df527cc34 |

### The three runs

The orchestrator takes them after phase 2 closes and before it spawns the
inspector, beside the review rounds. They are the first three dispatches of
the branch from then on in which all four Windows shards succeeded, each
started once the one before has completed. The first is the dispatch owed at
the build's close, with no input. The second passes `-f wide=true`. The third
passes none, so the newest run at HEAD is of the kind that gates the
inspector. A dispatch that a fix pass owes takes the next place in the three.

- Promise 1 holds where the first and the third list `pytest-wide` as skipped
  and `broad gate` as passed, and the second lists both of its legs with a
  runner. Where no runner took macOS in the second, the ubuntu 3.14 leg and
  the macOS job's own entry show that both were asked for.
- Promise 3 holds where, in each of the three, group 4 took at most 60 s
  longer than the slowest of the other groups, read with:

```
gh api 'repos/{owner}/{repo}/actions/runs/<run>/jobs?per_page=100' --jq '.jobs[] | select(.name | contains("windows")) | [.name, ((.completed_at | fromdate) - (.started_at | fromdate))] | @tsv'
```

Q1 of `frame/questions.md` says what a miss leads to.

## Overlap with the release

Read on 2026-12-25: #2145's frame and its built branch, and the issues of
#2155, #2156, #2157, #2158 and #2159, none of which had a frame committed.
#2157 and #2159 change other files. #2155, #2156 and #2158 change the
orchestrator's and the agents' texts, which this work leaves as they are.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2145 | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, in different paragraphs | #2145 | Its three phases were built when this frame was drawn, so it is likelier to be cleared first. The paragraphs do not touch, so the later merge of the base should need no hand |

## Operational impact

- **Failure direction.** The gate allows one thing more: a dispatched run that did not ask for `pytest-wide` passes without it. The wrong allow is a defect that only macOS or Python 3.14 shows, which reaches the release branch and is met at the release pull request. The wrong deny, today's, holds every inspection on a macOS runner.
- **Prompt budget.** None: no question goes to a person.
- **What it reads.** The event's name, the input's value and the branch's name, each as GitHub hands it, compared exactly. A result it does not know fails the gate and is named, as today. No text is judged.
- **Platforms not tested.** The build's machine runs no Windows shard. The three dispatched runs do, and the second also runs macOS and ubuntu at Python 3.14.
- **For whoever dispatches `test.yml`.** The two legs now need `-f wide=true`, except at a branch under `release/`.
- No migration, no new environment variable outside the job's own step and no new dependency. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. S1 and S2 hold the issue's first *Done when* item, S3 the second, S9 the third and phase 1's promise 4 the fourth. D3 narrows the first item for a branch under `release/`, and it stands, since a light dispatch there would put a passed `broad gate` on the release pull request's head, against the second item. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `perf:`. | The run before the inspection ends sooner, and no shipped command or key changes: the input belongs to this repository's own workflow. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What phase 2 delivers is stated as what work stealing does. | xdist's `worksteal` leaves a busy worker the case it runs and one waiting, so a slow module's last cases can stay on one worker. | the installed `xdist/scheduler/worksteal.py`, `MIN_PENDING` |
| 2026-12-25 | Which runs are the three of *The three runs*, and what did they measure? Runs 51785238944, 51787060819 and 51787875072. Group 4 took 259, 233 and 242 s, and the slowest of the other groups 275, 287 and 255 s, so group 4 was the slowest in none. | Run 51785955854 stands between the first and the second and does not count, since a case of group 3 failed there (`trail/phases/phase-2.md`); group 4 took 255 s in it and the slowest other group 278 s. The first and third runs skipped `pytest-wide` with `broad gate` passed, and the second ran both of its legs. | *The three runs* of this plan |
