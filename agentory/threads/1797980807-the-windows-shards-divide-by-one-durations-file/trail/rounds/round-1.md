# Review round 1: 1797980807-the-windows-shards-divide-by-one-durations-file

```aicd
target: a6b19e9a8 against 734510895
```

## Findings

None.

## Confirmations

What matched: the change does what the issue asks. `division` is the only job of `.github/workflows/test.yml` that restores a cache. Each entry with a `split` downloads the artifact it uploads, under a name with no attempt number, so a rerun of one shard reads the first attempt's file. A shard that cannot download it stops before its pytest line, and `.github/scripts/broad_gate_job.py#failing` fails on any `pytest` result but `success` and a version move's skip. The four cases that hold the wiring read the workflow in the tree. The run on Windows runners is the first row of `## Not judged`.

What matched: what worked before still works. The version-move skip, the legs' names, the steps `pytest-wide` shares, the save's key and prefix, and the `durations` job's condition and check of the parts are unchanged. Its pattern `test-durations-*` does not match `division-durations`. With no cached file, `{}` gives the same division as no file (the second row of `## Probes`).

What matched: the tests protect the change. The breaks of `## Probes` were each seen red, beside the breaks the build claims in `trail/phases/phase-1.md`.

The further statements of R1 to R3 that `trail/phases/phase-1.md` names were read at the target, with a search for `restor`, `shard`, `durations` and `runner` across the tree outside the work items' records. No sentence was found that still has a shard restore the cache. The search is a sample. The gap the build filled on `docs/releasing/branch-and-release.md` is answered at the target by the `## Rule changes` row and R4 of `frame/design.md`, and the sentence written there says what that row says.

Seen, and no finding:

- The docstring of `tests/text/test_a_declaring_repository_takes_no_broad_run.py#test_the_policy_says_what_answers_a_leg_no_runner_took` says that where no runner took a job the log names it as not taken. That is not so of `division`. The sentence the case pins names `lint` and a `pytest` leg and stays true, and no party reads the docstring at a step.
- A rerun of one shard later than 7 days after the first attempt fails at the download, since the artifact has expired and `division` is not rerun with it. A rerun of the whole run answers it. H1 fixes the 7 days and S3 the failure, and the shards' parts already expired at the same age.

Carried from `frame/grounding.md` and not established again: F5 on the cache's version, F6 on what a rerun runs, and the logs behind F1 to F3.

## Nits

| What differs | Location |
|---|---|
| "Where no cache is there, the file is empty": the file holds an empty JSON object, as H1 of `frame/design.md` says, and "holds no case" would be true | `agentory/threads/1797980807-the-windows-shards-divide-by-one-durations-file/changelog.md` *Fixed* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| That the four shards divide by one file on Windows runners, in the first attempt and in a rerun of one shard | `agentory/threads/1797980807-the-windows-shards-divide-by-one-durations-file/gaps.md` row 1 | the orchestrator, by the dispatched run and the rerun phase 1's *Verified by* cell names |
| That GitHub starts the `pytest` job, and does not skip it, where no runner took `division`, so that the log reads `pytest: failure`. Where it were skipped, `broad gate` would still be red and the rerun would still answer it, and only the quoted log line would differ | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | the orchestrator, from the first run in which no runner takes `division` |
| The case that runs the `division` job's script through Git Bash | `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py#test_the_division_job_hands_over_an_empty_object_where_nothing_was_restored` | the orchestrator, from the Windows shards of the dispatched run |
| The full suite at the head, `unverified` | the target | the orchestrator, by the broad run |

## Probes

| Command | Result |
|---|---|
| `agentic mutate .github/workflows/test.yml`, five breaks: the shards' download step removed; `.test_durations` removed on the pytest line; `division` uploading another path; `division` not running on a pull request; a matrix on `division`. `--tests 'bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/github tests/test_workflows.py -q'` | 5 red. `test_one_job_restores_the_file_and_each_split_shard_downloads_it` failed on each but the third, and `test_a_shard_rerun_alone_finds_the_first_attempts_file` on the third |
| `test_tmp_split.py`, run with `pytest-split==0.11.0`: 20 cases in four groups with `--store-durations --clean-durations`, with `{}`, with no file, with one file in every group, and with another file in group 2 alone | passed: `{}` and no file gave the same groups; `{}` and one file each ran 20 cases, 20 distinct; the differing file ran 17 cases, 15 distinct, which is the issue's defect; each group wrote exactly its own cases |
