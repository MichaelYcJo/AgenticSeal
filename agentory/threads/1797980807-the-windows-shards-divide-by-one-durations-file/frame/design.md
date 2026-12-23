# Design: the Windows shards divide by one durations file

The tree as read at `734510895`.

## Scope

The suite's Windows leg runs in four jobs, the shards, and `pytest-split` divides the suite between them by a file of each case's seconds. Today each shard restores that file from the cache on its own, so two shards can hold two files, and a case can fall between them.

In:

1. **One job restores the file, once for each run.** `.github/workflows/test.yml` gains the job `division`, which runs on ubuntu wherever the `pytest` job runs, restores the newest cached file and uploads it as H1. It is the only job of the workflow that restores a cache.
2. **The shards take the file from that job.** The `pytest` job waits for `division` beside `version-only`. Each entry with a `split` downloads H1 before its pytest line, where it restored the cache. The steps stay shared with `pytest-wide` through the YAML alias, and an entry with no `split` downloads nothing.
3. **The cases.** `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` holds S1 to S4 on the workflow file in the tree. `tests/text/test_ci_gives_the_checks_what_they_need.py` holds the changed `needs:` of the `pytest` job and keeps its other pins.
4. **The texts that say a shard restores the file, and the policy sentence on a job no runner took**, as R1 to R4 list them.

Out:

- **`broad-gate` needing `durations`.** With one file it would catch nothing, and without one it misses part of the state (`frame/grounding.md` F3).
- **The `broad gate` job and its script.** A failed `division` reaches them as a failed `pytest` (S3).
- **What saves the cache.** The `durations` job goes on saving each run's union (H2). Its `needs:`, its `if:` and its check of the parts do not change.
- **How `pytest-split` divides**, the count of shards, and the legs' timeouts.
- **Runs that already passed.** The two reruns of `frame/grounding.md` F3 are not run again.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 Another run saves its cache while this run's shards start | Given two runs on one branch; when one saves its cache at any moment of the other; then the four shards of the other divide by the same file, each case runs in exactly one of them, and a passing `broad gate` stands on all of them | A case reading the workflow in the tree: one job restores a cache, it has no matrix, `pytest` needs it, no step of `pytest` restores one, and each entry with a `split` downloads H1 before its pytest line |
| S2 A shard is rerun | Given a run whose shard is rerun alone, with `gh run rerun <run> --failed` or `--job`, after the first attempt saved its cache; then the rerun shard divides by the file the first attempt's shards had. `division` passed, so it is not rerun. Where the whole run is rerun, `division` runs again first, replaces H1, and all four shards take the new file | The same case, which holds that H1's name carries no attempt and that its upload overwrites; and the orchestrator's run of phase 1 |
| S3 The file cannot be handed over | Given `division` failed, was cancelled or got no runner, or H1 has expired or cannot be downloaded; then each Windows shard that runs fails before its pytest line, and `broad gate` is red. No shard falls back to a cache or to a division by count. The legs with no split run as they do today | A case holding that the download step's only condition is that the entry has a `split`, that it carries no `continue-on-error`, and that `pytest` keeps its `if:` |
| S4 No cache is there | Given no cache matches, it was evicted, or the cache service answers nothing; then `division` passes and uploads the empty object of H1, all four shards divide by count, and no case is dropped | A case holding that `division` writes the empty object where no file was restored |
| S5 A version move | Given a pull request on which `version-only` reports a skip; then no leg runs and `broad gate` passes, as today | The cases of `tests/text/test_ci_gives_the_checks_what_they_need.py` on `version-only`, `pytest` and `broad-gate` |
| S6 Older builds | Given a branch cut before this work; then its shards still restore a cache that a run with this work saved, and `division` restores one that an older run saved | H2, and `frame/grounding.md` F5 |

## User flow

The work changes no flow a user follows: it changes how this repository's own CI jobs hand each other a file.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The artifact `division-durations` of a run, holding one file, `.test_durations`: a JSON object of node ids and seconds, the newest cached union or `{}` where none was restored. The name carries no attempt number and does not open with `test-durations-`, the pattern by which the `durations` job downloads the shards' parts. The upload includes hidden files, fails where the file is absent, overwrites, and keeps the artifact 7 days, as the parts are kept. The job that uploads it has the id `division`, no `name:` and no matrix | Each Windows shard, in every attempt of the run; the orchestrator, in the run of phase 1 |
| H2 | The cache, unchanged: the path `.test_durations`, and the key `test-durations-<run id>-<attempt>`, restored by the prefix `test-durations-` | The `division` job of a later run, and the shards of a branch cut before this work |

## Rule changes

| Rule | Document |
|---|---|
| A red `broad gate` whose cause is that no hosted runner took the `division` job is answered by a rerun of the failed jobs, and its log names `pytest: failure` and no job as not taken | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* |

## Statements of a rewritten fact

### R1 Each Windows shard restores the file from the cache

*Scope* items 1 and 2.

```
git grep -n -i -E 'shard.{0,60}restor|restor.{0,60}(shard|cache|split|union|divid|before)|restore-keys|cache holds|actions/cache' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `.github/workflows/test.yml`, "each case's duration, read from the `.test_durations` the shard restored from the cache" with "where no file was restored every case is priced alike" | rewritten |
| `.github/workflows/test.yml`, "The union the `durations` job below saved on the newest run", with the step under it | rewritten: the step moves to `division`, and the comment with it |
| `.github/workflows/test.yml`, "anywhere else `.test_durations` is the union the shard restored" | rewritten |
| `.github/workflows/test.yml`, the step that uses `actions/cache/save@v4` | stands: H2 |
| `.github/scripts/durations_union.py`, "saves it to the cache every split shard restores before it divides" | rewritten |
| `.github/scripts/durations_union.py`, "uploads no part or the union it restored, whole" | rewritten |
| `.github/scripts/durations_union.py`, "A count split, where no shard restored a union, widens the spread." | rewritten |
| `.github/scripts/durations_union.py`, the refusal "a part holding the whole suite is the union the shard restored" | rewritten |
| `.gitignore`, "The durations union CI restores from its cache or a download writes" | stands: CI still restores it, in `division` |
| `CONTRIBUTING.md`, "shards that `pytest-split` divides by the durations union the cache holds" | rewritten |
| `CONTRIBUTING.md`, "The durations union lives in `actions/cache`, never in the tree" | stands |
| `CONTRIBUTING.md`, "each Windows shard restores the newest such key before it divides" | rewritten |
| `CONTRIBUTING.md`, "a restored or downloaded copy is never committed. Where no cache matches, or the cache was evicted, every shard splits by count" | stands: S4 keeps it true |
| `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, the module docstring's "read from the `.test_durations` the shard restored from the cache", "the file is absent and `pytest-split` divides by count", "one that is the union the shard restored" and "each split shard restores the newest key that shares its prefix" | rewritten |
| the same file, the case on the upload step, "the file is the union the shard restored" | rewritten |
| the same file, the case on the save and the restore | rewritten, as `## Removes` gives it |
| the same file, "The one of STEPS that uses `actions/cache/<action>`." | stands |
| `tests/github/test_durations_union.py`, "the shards restore (#931, #1486)", "union a shard restored" and the pin "suite is the union the shard restored" | rewritten |
| `docs/running/what-a-script-gates.md`, `skills/verify/agentic-mutate.md`, `skills/verify/scripts/mutation_check.py`, `tests/skills/test_mutation_check.py`, `tests/skills/test_rules.py` and `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py` | stands: none is about the durations file |

### R2 What the `pytest` job waits for, and which jobs CI runs

*Scope* items 1 and 2.

```
git grep -n -E 'needs: version-only|get\("needs"\) == "version-only"|CI runs these jobs' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `.github/workflows/test.yml`, "needs: version-only" of the `pytest` job | rewritten |
| `CONTRIBUTING.md`, "CI runs these jobs" | rewritten: `division` joins the list |
| `tests/text/test_ci_gives_the_checks_what_they_need.py`, `release.get("needs") == "version-only"` | rewritten |

### R3 The cross-system flag of the cache

*Scope* item 2: no Windows job restores the cache any more.

```
git grep -n -i -E 'cross-system|CrossOsArchive' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `.github/workflows/test.yml`, "so the cross-system flag is set on both sides" | removed: the `## Removes` row of the flag |
| `.github/workflows/test.yml`, `enableCrossOsArchive: true` of the restore and of the save | removed: the same row |
| `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py`, the module docstring's "one cross-system flag", the case's "the cross-system flag", and its two assertions on `enableCrossOsArchive` | removed: the same row |

### R4 What answers a required check that is red for want of a runner

The `## Rule changes` row.

```
git grep -n -i -E 'took the .lint. job|no hosted runner took' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, "that is red is answered by the commit that turns it green, except where no hosted runner took the `lint` job or a `pytest` leg" | stands: it stays true of those jobs, and the build adds the sentence on `division` after it |
| `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, the case that pins that sentence | stands: the sentence does not change |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The shards' own restore of the cache | `.github/workflows/test.yml#jobs.pytest.steps`, the step that uses `actions/cache/restore@v4` | The `division` job. This is the step that let two shards hold two files |
| The flag `enableCrossOsArchive` on the restore and the save, the sentence on it, and its assertions | `.github/workflows/test.yml#jobs.pytest.steps`, `.github/workflows/test.yml#jobs.durations.steps`, and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py#test_a_run_that_is_no_pull_request_saves_the_union_and_each_split_shard_restores_it` | Both sides of the cache now run on ubuntu, where the flag changes nothing, and S6 holds without it (`frame/grounding.md` F5) |
| The assertions that a split shard restores the cache before its pytest line | `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py#test_a_run_that_is_no_pull_request_saves_the_union_and_each_split_shard_restores_it` | The case of S1 holds that each split shard has the file before its pytest line. That the save and the restore share one path and one prefix stays held, between `durations` and `division`, and so do the assertions on the save's condition, its key per attempt and the union's retention |

Framed 2026-12-23 by framer, before the build.
