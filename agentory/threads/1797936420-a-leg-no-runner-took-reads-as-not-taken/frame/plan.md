# Implementation Plan: a leg no hosted runner took is reported as not taken

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The broad gate job reports the state in a line of its own, and the orchestrator reruns the run once. No workflow retries (`frame/design.md` *Scope* items 1 and 2) | A run no orchestrator waits on, such as a push to `main`, stays red until a person reruns it | chosen: the producer, GitHub's runner capacity, stands outside the repository (`frame/grounding.md` F2), so the fix is of the symptom, and one rerun passed each of the six times it was taken (F3). The party that waits on the run can rerun it with what it holds, while a retry by the workflow needs `actions: write` or does not turn the run green (F7, F8) |
| A2. H1 rests on the result `abandoned`, and nothing but the wording of a line rests on it | GitHub renames the value, and the line reads the new value bare, as it reads any unknown value today | chosen: the value came with the state in six of six logs and with no other state in the ten others (F4), but it is undocumented (F5). The exit code does not depend on it, since every result but a pass already fails the job |
| A3. The orchestrator decides on the job's `conclusion`, `runner_id` and `steps` (H2), before it opens a log | A job cancelled while queued reads the same and gets one needless rerun | chosen: the three values are exact, stand in every repository's API, and are the ones the plugin already reads for this state (F10). The needless rerun costs minutes and hides nothing |
| A4. The rerun for want of a runner is one for each dispatched run, or for each pushed HEAD at the pull request, and does not use up the one rerun of a failure the diff does not reach (S3, S5) | A run is rerun twice, once for each cause | chosen: a shortage that outlasts two waits of about 15 minutes is not answered by a third, and the paragraph already lets the inspector go on then. A leg that never ran has shown no failure, so its first failure is a first one |
| A5. The shipped texts state the reading and the rerun, and this repository's own line stands in its script, its workflow, `CONTRIBUTING.md` and its policy (*Scope* items 1, 4 and 5) | A user's orchestrator looks for a line its CI never prints | chosen: the skills ship to repositories with other workflows |
| A6. H1's wording for a person is added to the existing line `<job>: <result>` and does not replace it | none | chosen: the cases that read the line's opening keep reading it, and GitHub's own value stays visible beside its meaning |
| The wording of the rewritten paragraph and of the exit 1 row, whether item 2's paragraph is cut in two, and which of the texts' pinned phrases stay | Neither breaks: the cases that match the wording are written in the same phase | left to the build: no other person, program or later phase reads the wording by its spelling, and S2 to S8 with H2 fix what it says |
| How the script tells `abandoned` from other results in code, and which existing case is extended or which new one is added | none | left to the build: H1 and S1 fix the output, and only the phase's own cases read the code |
| Each further statement outside the policy root of R1, R2 or R3 that the searches of `frame/design.md` do not match | A sentence left standing contradicts the new one | left to the build: the proofer of the first round stands on it, and reads in `trail/phases/phase-1.md` under `## What this phase found` each such place the build found and rewrote |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A leg that no hosted runner took is named as not taken by the broad gate job, which stays red, and the orchestrator tells the state from the run's jobs without opening a log and reruns the run once. *Scope* items 1 to 6; H1, H2; R1, R2, R3 | The suites: `bin/test tests/github/test_broad_gate_job.py tests/text -q`; `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`; and the command of the `Fast checks` key. Each new case is shown red first. The promise "reported by the broad gate job as not taken": the script run as the workflow's step runs it, `python3 lib/stop_commands.py python3 .github/scripts/broad_gate_job.py`, with the environment the log of run 51014542719 holds, `LINT=success PYTEST=success PYTEST_WIDE=abandoned VERSION_SKIP= BASE_REF=`, exits 1 and prints H1. No party can make GitHub run out of runners, and the one hop this run leaves out, GitHub handing the value to the step, is shown by six logs and is not changed (`frame/grounding.md` F4). The promise "the orchestrator's CI step names which": the cases read the two skill files in the tree, and H2's command, typed as `skills/code-review/orchestration.md` gives it, on run 51026759541 lists the macOS leg with `cancelled`, 0 and 0 beside `broad gate`. Where that run was rerun since, the same command with `/attempts/1` after the run's id reads it. That is a read of GitHub and starts nothing | 2a16e1d4d |

## Overlap with the release

Read on 2026-12-22, from each issue by `gh issue view <N>` and from each frame file as it stood uncommitted in its worktree.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2133, what fills the orchestrator's context; its frame was still the empty template | No file is known to meet. Its issue measures first, and a rule it might then change could stand in `skills/code-review/orchestration.md` or `skills/code-review/gate-to-pull-request.md`, which *Scope* items 2 and 3 change | #2135 | This diff is small and its place is known. #2133 waits on a measure and on the owner's choice, so it is likelier to be cleared later and to write beside this text |

#2134, the core keeps room under the hook's cap, was read too and meets nothing of this work. Its frame changes `skills/core/SKILL.md` and `skills/settle/SKILL.md`, and this work changes neither and adds no sentence to the core. The two merge in either order.

## Operational impact

- No migration, no new dependency, no new environment variable, no new secret, and no change to a workflow's permissions.
- This work item does not carry the release's version move.
- `CONTRIBUTING.md` *What a change to a gate must carry*:
  - Failure direction: the `broad gate` check blocks and allows exactly what it did, since only a line it prints changes. A job read wrongly as one no runner took costs one rerun, and the check still holds the merge.
  - Prompt budget: no question is put to a person.
  - Platform: nobody can bring about a runner shortage, so the state was read from GitHub's records of eleven runs between 2026-12-01 and 2026-12-22 and not from a run of this branch.
  - What it removes: nothing, as `frame/design.md` `## Removes` says.
  - What it reads: the job reads each needed job's result as GitHub hands it to the step, and prints a value it does not know as it stands. The orchestrator judges the run from its jobs' list, H2.
- The pull request's title takes `fix:`. The texts told the orchestrator what to make of a job no runner took and gave it no way to tell one without a log, and the job printed the state as a bare word. The work adds no command, key or option, so the release keeps a patch number.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | the frame as the framer handed it back, committed with this row. The issue's *Asked* and *Done when* left the choice between a retry and a report open, and the orchestrator folded the frame's A1 and A3 into its body before this commit | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-22 | Which prefix the pull request's title takes: `fix:`. | The orchestrator was told that a job no runner took names no defect and had no way to tell one without a log, and the broad gate job printed the state as a bare word; the change corrects how an existing state is read and adds no command, key or option. | `skills/commit-pr-convention/SKILL.md` |
