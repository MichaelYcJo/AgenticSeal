# Implementation Plan: the release pull request passes without waiting on macOS (#2160)

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. macOS runs in a job of its own in `test.yml` that no job needs (H1, H2) | A defect only macOS shows no longer turns the gate red | chosen: the owner decided it on 2026-12-25. One job's result cannot tell its two legs apart, so the leg has to leave the job. In the same file it keeps the shared steps, the condition of #2154 and a dispatch that shows it before the merge |
| D2. The release waits on the required checks, once `broad gate` is listed (H3) | A push lands between the read of the head and the watch, and the watch answers for the older head | chosen: the ruleset holds the merge at the real head whatever the watch said, so the cost is one more wait |
| D3. `agentic pr-wait` stays as it is, and the checklist says not to use it at the release pull request | An orchestrator uses it out of habit and waits for macOS | chosen: the cost is today's wait at one pull request per release, against a change of a command every repository runs |
| D4. The orchestrator reads the leg and tells the owner at the hand-over; a failed leg is answered by a fix into `release/next` (H4, S4 to S7) | The owner merges over a failure they were told of | chosen: a check that ran and failed is a real reading, and the merge is the owner's act. The orchestrator already opens this pull request and reads its table |
| D5. A leg that had not passed at the merge is read after it, with the push to `main` as the second reading (S8, S9) | Nobody reads the leg after the merge | chosen: *After the merge* is a list the orchestrator already works down |
| D6. The wait is a change of the producer the repository owns, the gate's need of the leg, and no wait, retry or longer limit is added. The one rerun of S7 and S9 answers a leg GitHub gave no runner (`frame/grounding.md` F2) | The rerun is not taken either | chosen: the shortage stands outside the repository, and nothing waits for the rerun |
| The wording of the comments, of the documents' sentences and of `changelog.md`, where the frame quotes none | none | left to the build: the frame states what each says, and no program reads the words |
| The names of the new case and of the constants in the test files, and whether H3 and H4 are held by one case or several | none | left to the build: only the test files read them |
| Each further statement of R1 or R2 outside the policy root that the searches did not print | A sentence in other words stays on the old fact | left to the build: the proofer stands on it, and reads what was found in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The release pull request passes once every leg but macOS has, macOS runs beside it, and the checklist says who reads its result and what they do. *Scope* items 1 to 7; H1, H2, H3, H4; R1, R2. The build takes no judgment the frame does not name. | `bin/test tests/text/test_ci_gives_the_checks_what_they_need.py tests/github/test_broad_gate_job.py tests/github/test_release_report.py -q`, then `bin/test tests/text tests/behaviour -q`, then the `Fast checks` command of `agentory/config.json`. The case of the legs by job is seen red against the old workflow. The refusal of `pytest-macos` in a `needs:` is seen red with the job added to the gate's list. The case that reads the checklist is seen red with each sentence it pins taken out. The issue's second *Done when* item, its half on the gate: the dispatched run of *The runs before the pull request* below, the orchestrator's, since it needs GitHub's runners. Its half on the wait, H3: the orchestrator's run of the commands there. Both halves on a pull request into `main`, with the macOS result reported before the merge: before the merge of this work, the cases that read `test.yml` and the checklist in the tree hold the rule. The later act that first applies it is the release pull request opened after this work merges, taken by the orchestrator that opens it, as *What the release pull request shows* states. The first *Done when* item is the owner's answer, which the issue holds. | 83e1058a8 |

### The runs before the pull request

The orchestrator takes both.

- **The gate.** The dispatch owed at the build's close passes `-f wide=true`. The run lists `pytest (macos-latest, 3.12, 10)` beside `pytest (ubuntu-latest, 3.14, 5)`. The gate does not wait for macOS where `broad gate` was created when the last of `lint`, `pytest` and `pytest-wide` ended, and the macOS leg ended later or was not taken. Where macOS happened to end first, the run shows only that the job runs, and the case of the `needs:` holds the rest. `gh api 'repos/{owner}/{repo}/actions/runs/<run>/jobs?per_page=100'` gives each job's `created_at` and `completed_at`.
- **The wait.** H3's block runs against another open pull request of this repository into `release/next`, started right after it opens. The `release` ruleset requires the same three checks (`frame/grounding.md` F1), so the loop has to hold until `broad gate` is listed and the watch has to end at its result.

### What the release pull request shows

The orchestrator that opens the first release pull request after this work reads
from it that `broad gate` passed with the macOS leg outside its needs, that H3
ended there without waiting on the leg, and that the leg's state was told to the
owner before the merge.

The same run answers the open row of `gaps.md` in
`agentory/threads/1798200841-the-dispatch-waits-on-legs-its-pull-request-skips/`
on a pull request into `main` and a push to `main`. That row says that both legs
run and that a skip of them fails the gate. This work leaves the first part, and
of the second it leaves ubuntu 3.14 alone, so the orchestrator closes the row on
that reading.

## Overlap with the release

Read on 2026-12-25, the frame and the branch of each: none of #2156 and #2158 meets this work, so the three merge in any order. #2156 changes `skills/code-review/`, `skills/implement/` and `docs/running/the-run.md`, and reads a dispatched run by its conclusion, which a dispatch with `wide` keeps macOS in. #2158 changes the core, the contract, `agents/inspector.md` and documents under `docs/` that this work does not touch. #2154, whose condition this work copies, stands on the base.

## Operational impact

- **Failure direction.** The gate allows one thing more: it passes where the macOS leg failed, was cancelled, was not taken or has not ended. The wrong allow is a defect only macOS shows, which can ship in a release and is then read after the merge. The wrong deny, today's, held releases for a runner and turned `broad gate` red on the push to `main`; the conclusion of that push's whole run still counts the macOS leg. The owner chose the first on 2026-12-25.
- **Prompt budget.** None: the orchestrator's report on macOS joins the hand-over the owner already gets, and asks nothing.
- **What it reads.** The gate reads the results it read before, less macOS. The orchestrator judges a failed macOS leg from its log.
- **Platforms not tested.** Windows and ubuntu are read by the dispatched run. macOS is read there where a runner takes the leg.
- **What it removes.** `frame/design.md` `## Removes`. No mechanism is added: the job is the leg that ran before.
- No migration, no new environment variable and no new dependency. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame at the spawn propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading was of the frame in the commit that carries this row. The owner's comment on the issue holds the first *Done when* item; S1 to S3 hold the half of the second on the wait, and S4 to S9 the half on the report. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `perf:`. | The release pull request passes sooner and the leg still runs. No command, key or option is added. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What becomes of a macOS leg read after the merge that waits, or that failed for a reason the code did not cause (finding 2 of round 1)? The box stays open until the push's run has ended, and such a failure counts as no reading, so it takes the one rerun and then the sentence to the owner. | The release is out, so the read holds nothing, and GitHub ends a leg it has no runner for after about 15 minutes. A failure outside the code says nothing about the release, as a leg not taken says nothing. | The owner's answer on #2160: the macOS result is still reported where a runner took it |
| 2026-12-25 | What the frame takes from findings 1 and 3 and the three nits of round 1? H3 gains the read that names each required check that did not pass and asks for `MERGEABLE`; S3, S9, S12, H4 and R1 follow. | `gh pr checks --watch` exits 0 on a cancelled check, which GitHub gives a job no runner took, and `mergeable` reads `UNKNOWN` right after a pull request opens. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
