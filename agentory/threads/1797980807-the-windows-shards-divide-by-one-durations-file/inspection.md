# Inspection: 1797980807-the-windows-shards-divide-by-one-durations-file

`<scratch>` is the inspector's scratch directory, and the two clones in it stand at 4ccb85f44.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new cases and the changed pins are red against the code before the change | `agentory/threads/1797980807-the-windows-shards-divide-by-one-durations-file/trail/phases/phase-1.md` *What this phase found*, the `agentic red` block | in a clone with `.github/workflows/test.yml` and `.github/scripts/durations_union.py` as 734510895 holds them, then in one at HEAD: `bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/github/test_durations_union.py -q -p no:xdist` | holds: at the base's code 8 failed, the four new cases, the rewritten save-and-restore case, the `needs` pin and the refusal's wording among them; at HEAD 48 passed, 1 skipped. Neither clone's status changed |
| Eleven breaks of `.github/workflows/test.yml` are each red | `trail/phases/phase-1.md`, the first `agentic mutate` block | each break applied alone in the clone, then `bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -q -p no:xdist` | holds: 11 red, each failing the case that names the broken guard |
| An attempt number in the artifact's name, and a name inside `test-durations-*`, are red in the S2 case | `trail/phases/phase-1.md`, the second `agentic mutate` block | the same, with `-k rerun_alone` | holds: 2 red |
| `pytest` without its status function is red in the S3 case | `trail/phases/phase-1.md`, the third `agentic mutate` block | the same, with `-k cannot_download` | holds: red |
| The refusal's old wording is red | `trail/phases/phase-1.md`, the fourth `agentic mutate` block | the wording put back in the clone, then `bin/test tests/github/test_durations_union.py -q -p no:xdist` | holds: the `duplicate` row fails |
| The layout and rules checks pass | `trail/phases/phase-1.md`, the `Fast checks` run | `bin/agentic layout --check tests`, `bin/agentic rules --check` | holds: both exit 0. The two `ruff` commands of the key are in the broad gate and were not run |
| An empty object divides as no file does, one file drops no case, and a different file in one shard does | `trail/rounds/round-1.md` *Probes* row 2, and the docstring of `test_the_division_job_hands_over_an_empty_object_where_nothing_was_restored` | 20 cases in four groups with `pytest-split==0.11.0 --store-durations --clean-durations`, in `<scratch>/split` | holds: `{}` and no file gave the same groups, 20 run and 20 distinct; one file, 20 and 20; another file in group 2 alone, 24 run and 17 distinct |
| In attempt 1 `division` alone restored a cache, and the four Windows shards divided by its one artifact | `gaps.md` row 1 | `gh api repos/<owner>/<repo>/actions/jobs/<id>/logs` for `division`, the four shards, the ubuntu 3.12 leg and `durations` of run 51197273813; `gh run download 51197273813` | holds: only `division` logs `Cache restored from key: test-durations-51093119306-1`; each shard downloaded artifact 17606640742 with one digest; 4975, 573, 1526 and 2572 cases add up to 9646, as many as the ubuntu 3.12 leg's 9612 passed and 34 skipped |
| Shard 1 rerun alone ran the same cases by the same file | `gaps.md` row 1 | the logs of the attempt 2 shard and `durations` jobs, and the parts downloaded after it | holds: the same artifact and digest, 4903 passed and 72 skipped both times; the four parts hold 9646 ids, 9646 distinct, as the union does |
| The case that runs the `division` job's script ran on Windows | `gaps.md` row 3 | the downloaded part of shard 1, and that shard's log | holds: the part prices both parameters of the case, and the log's list of skipped cases does not name it |
| Removed: the shards' own restore of the cache | `frame/design.md` *Removes* row 1 | `git grep -n -i -E 'restor' -- .github CONTRIBUTING.md docs/releasing tests/behaviour/test_the_windows* tests/github` | holds: the one `actions/cache/restore` step stands in `division`, and no sentence found has a shard restore the cache in the present. A sample |
| Removed: `enableCrossOsArchive`, its sentence and its assertions | `frame/design.md` *Removes* row 2 | `git grep -n -i -e enableCrossOsArchive -e cross-system -- . ':!agentory/threads'` | holds: no line |
| Removed: the assertions that a split shard restores the cache | `frame/design.md` *Removes* row 3 | `git grep -n and_each_split_shard_restores_it -- . ':!agentory/threads'`, and the rewritten case read | holds: no line; the case now joins `durations` and `division` |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Decided: one job restores the cache once and hands the file to the four shards as an artifact, in the first attempt and in a rerun | `.github/workflows/test.yml#jobs.division`, and the download step of `jobs.pytest` | holds: the artifact `division-durations` carries no attempt number, so a shard rerun alone downloads the first attempt's file |
| Decided: a shard that cannot get the file fails and does not divide on its own | the download step of `jobs.pytest`, with no `continue-on-error`, before the pytest line; the status function in the job's `if:` | holds |
| Decided: `broad-gate` does not need `durations` | `.github/workflows/test.yml#jobs.broad-gate`, `needs: [version-only, lint, pytest, pytest-wide]` | holds: unchanged |
| Done when: two runs on one branch, one saving its cache while the other's shards start, cannot leave a case that no Windows shard ran under a passing `broad gate` | the only restore of a cache is in `division`, which every shard waits for; `.github/scripts/broad_gate_job.py#failing` refuses a failed `pytest` | holds: no shard reads the cache, so a save between two shards' starts reaches none of them |
| Done when: a case in the tree holds it | `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py#test_one_job_restores_the_file_and_each_split_shard_downloads_it` | holds: red where a shard restores a cache or does not wait for `division` |

## Notes

No note.

```aicd
target: 4ccb85f44b8a819b26dd661fd17ab6f62113ba2c against 734510895495ed04f0624263eba34705d7f8e7ed
Verdict: cleared
```
