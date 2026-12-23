# Implementation Plan: the Windows shards divide by one durations file

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. One job restores the file and hands it to the shards as an artifact (`frame/design.md` *Scope* items 1 and 2, H1) | `division` or the artifact fails, and the Windows shards are red until a rerun | chosen: it takes away what produces the state (`frame/grounding.md` F1), in both of its instances, a second run's save and a rerun of one shard (F2). Its failure is a red check and never a pass over missing cases |
| A2. `broad-gate` does not need `durations` | A later change divides the shards two ways again, and `broad gate` passes | chosen: `durations` does not see a case that is only missing (F3), so the need would promise more than it holds. The cases of S1 to S3 hold the wiring instead |
| A3. A shard that cannot download the file fails, and never divides by count on its own | An outage of the artifact service turns the Windows leg red | chosen: one shard that falls back while the others hold the file is the defect again. A shard already fails today where its part cannot be uploaded, so the leg gains no new kind of dependency |
| A4. Where nothing was restored, the artifact holds `{}` | none | chosen: `pytest-split` reads it as no file (F4), and an artifact that is always there keeps "no cache" apart from "the download failed" |
| A5. The artifact's name carries no attempt number (H1) | A rerun of the whole run overwrites the file while a shard reads it | chosen: a rerun shard must find the first attempt's file, and in a whole rerun the shards wait for `division` |
| A6. The `pytest` job as a whole waits for `division`, its ubuntu leg too | The ubuntu leg starts later by one short job (F8) | chosen: a `needs:` stands on a job and not on a matrix entry, and moving the shards to a job of their own would change the legs' names, which the release table reads |
| A7. The job stands in `.github/workflows/test.yml` | none | chosen: the file wires the suite's jobs together, and an artifact and a `needs:` reach the jobs of one run |
| How `division` is wired to `version-only`, whether it runs on a version move, its `timeout-minutes`, and the shell of the step that writes `{}` | none | left to the build: no leg reads the file on a version move, and S1, S4 and S5 hold on either way |
| How the cases are cut and named, and the wording of the comments and the documents | none | left to the build: no person, program or later phase reads them by their spelling |
| Each further statement of R1, R2 or R3 that the searches of `frame/design.md` do not match | A sentence left standing says a shard restores the cache | left to the build: the proofer of the first round stands on it, and reads in `trail/phases/phase-1.md` under `## What this phase found` each such place the build found and rewrote |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The four Windows shards of a run divide the suite by one file, which one job restores and hands them, in the first attempt and in every rerun, so no case falls between them under a passing `broad gate`. *Scope* items 1 to 4; H1, H2; R1, R2, R3, R4 | The suites: `bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/behaviour/test_every_run_step_runs_through_the_stop.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text tests/github tests/test_workflows.py -q`, and the command of the `Fast checks` key. Each new case is shown red first. The promise "a case in the tree holds it": the cases of S1 to S4 read `.github/workflows/test.yml` in the tree. The promise "cannot leave a case that no Windows shard ran under a passing `broad gate`": the orchestrator's run, because it needs Windows runners. It dispatches `tests` on the branch and waits for it to end. Then the log of `division` names the one cache restored, no shard's log holds `Cache restored from key`, and the four shards' cases add up to the ubuntu 3.12 leg's and to the entries `durations` reports. By then the run has saved a cache of its own, so it reruns one Windows shard with `gh run rerun <run> --job <id>`, `<id>` being that job's `databaseId`. Before this work that shard would restore the new cache (`frame/grounding.md` F2). In attempt 2 it runs as many cases as in attempt 1, and `durations` reports the same entries. That is the state of *Done when*, a cache saved between one shard's start and another's, with no timing to hit | c746af283 |

## Overlap with the release

The spawn names no other open work item of the release, and the issue orders this work against none. The open pull request #2121, read on 2026-12-23, changes one file under `docs/experiments/` and meets nothing of this work.

## Operational impact

- No migration, no new dependency, no new environment variable, no new secret, and no change to a workflow's permissions. Caches saved before this work stay readable, and older branches read the ones saved after it.
- Each run that runs the suite gains one short ubuntu job, which its Windows shards and its ubuntu 3.12 leg wait for.
- This work item does not carry the release's version move.
- `CONTRIBUTING.md` *What a change to a gate must carry*:
  - Failure direction: `broad gate` blocks more. Where the file cannot be handed over, the Windows shards fail, and a rerun answers it. That is the cheaper mistake, since the other one is a merge over cases that never ran.
  - Prompt budget: no question is put to a person.
  - Platform: the build's machine has no Windows, so the orchestrator's dispatched run is what shows the shards.
  - What it removes: the shards' own restore, and the cross-system flag it needed, as `frame/design.md` `## Removes` says.
  - What it reads: no gate reads anything new. `broad gate` reads the `pytest` job's result as before.
- The pull request's title takes `fix:`.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-23 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | the frame as the framer handed it back, committed with this row. The issue left the choice between its two options open, and the orchestrator folded the frame's A1, A2 and A3 and the rerun of `frame/grounding.md` F2 and F3 into its body before this commit | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-23 | Which prefix the pull request's title takes: `fix:`. | The workflow let `broad gate` pass over cases no Windows shard ran, and the change takes away what produced that state; it adds no command, key or option a user of the plugin sees. | `skills/commit-pr-convention/SKILL.md` |
