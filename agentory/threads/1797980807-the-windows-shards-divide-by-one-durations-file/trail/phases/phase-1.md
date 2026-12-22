# Phase 1: 1797980807-the-windows-shards-divide-by-one-durations-file

## What this phase found

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- Wiring of `division` to `version-only`: it takes the same `needs: version-only` and `if:` as `pytest`, so a version move runs neither. `timeout-minutes` is 5. The step that writes `{}` is one shell line with no checkout and no `if:`, and it carries the `stop_commands` exemption because it prints nothing. Read by the proofer.
- The cases: four new ones for S1 to S4 and the save-and-restore case rewritten, under a new name. The S4 case runs the job's own script through `tests/conftest.py#posix_row_shell_or_skip`.
- A further statement of R1 to R3 that the frame's searches do not match: `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* said a red required check is answered by a commit except where no runner took `lint` or a `pytest` leg. A `division` no runner took is one more case: the shards fail at their download, `broad gate` prints `pytest: failure`, and a rerun answers it.

Gap of the frame, filled: that document is in the policy root and no row of `frame/design.md` `## Rule changes` names it. The build added one sentence on `division` after the pinned one, which `tests/text/test_a_declaring_repository_takes_no_broad_run.py#test_the_policy_says_what_answers_a_leg_no_runner_took` holds unchanged. Read by the proofer.

Also rewritten, found by the read and not by the searches: the docstring of `tests/text/test_ci_gives_the_checks_what_they_need.py#test_version_only_runs_only_where_a_skip_is_possible_and_passes_its_answer_on`, which named `pytest` as the one reader of the `skip` output.

The new cases and the changed pins were seen red against the code before the change:

```
agentic red --from 031053d7d --tests "bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/github/test_durations_union.py -q -p no:xdist" .github/workflows/test.yml .github/scripts/durations_union.py
agentic red: red (exit 1 with the paths as 031053d7d holds them, exit 0 at HEAD d977b88e0; 0 of 2 paths did not stand at 031053d7d, and 0 files of HEAD's were taken out; 3.8s)
```

Each seam was broken and seen red. The seams are `pytest`'s `needs:` on `division`, the artifact name the two jobs share, and the cache prefix between `durations` and `division`; the other breaks are the guards of the new cases.

```
agentic mutate .github/workflows/test.yml \
  --replace 'needs: [version-only, division]' 'needs: [version-only]' \
  --replace '- if: matrix.split != '"'"''"'"'' '- if: matrix.split != '"'"''"'"' && success()' \
  --replace 'uses: actions/download-artifact@v4
        with:
          name: division' 'uses: actions/download-artifact@v4
        continue-on-error: true
        with:
          name: division' \
  --replace 'name: division-durations
      # `--durations' 'name: division-durations
          path: parts
      # `--durations' \
  --replace '- if: matrix.split != '"'"''"'"'' '- uses: actions/cache/restore@v4
      - if: matrix.split != '"'"''"'"'' \
  --replace 'overwrite: true
          retention-days: 7

  # Runs' 'overwrite: false
          retention-days: 7

  # Runs' \
  --replace '[ -f .test_durations ] || echo' echo \
  --replace 'echo '"'"'{}'"'"' > .test_durations' true \
  --replace '  division:
    needs: version-only
    if: ${{ !cancelled() && needs.version-only.outputs.skip != '"'"'true'"'"' }}
' '  division:
    needs: version-only
' \
  --replace 'restore-keys: test-durations-' 'restore-keys: test-union-' \
  --replace '}-${{ github.run_attempt }}' '}' \
  --tests 'bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -x -q -p no:xdist'
agentic mutate: 11 mutants, 11 red, 0 SURVIVED, 0 with no verdict (11.4s)
```

Under `-x` the S1 case stops first on a break of the upload name or of `pytest`'s status function, so those guards of S2 and S3 were run alone. The S2 case saw the two renames (`division-durations-${{ github.run_attempt }}`, `test-durations-division`) red:

```
agentic mutate .github/workflows/test.yml --replace 'name: division-durations
          path: .test_durations' 'name: division-durations-${{ github.run_attempt }}
          path: .test_durations' --replace 'name: division-durations
          path: .test_durations' 'name: test-durations-division
          path: .test_durations' --tests 'bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -q -p no:xdist -k rerun_alone'
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.8s)
```

The S3 case saw the dropped status function red:

```
agentic mutate .github/workflows/test.yml --replace "    needs: [version-only, division]
    if: \${{ !cancelled() && needs.version-only.outputs.skip != 'true' }}" "    needs: [version-only, division]
    if: \${{ needs.version-only.outputs.skip != 'true' }}" --tests 'bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -q -p no:xdist -k cannot_download'
red: the cases failed against the mutation (exit 1) (0.9s)
```

The refusal's new wording was seen red with the old wording back:

```
agentic mutate .github/scripts/durations_union.py --replace "was handed, uploaded" "restored, uploaded" --tests "bin/test tests/github/test_durations_union.py -q -p no:xdist"
red: the cases failed against the mutation (exit 1) (1.3s)
```

The suites of the phase's *Verified by* cell and the `Fast checks` command ran at c746af283's tree and exited 0:

```
bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py tests/behaviour/test_every_run_step_runs_through_the_stop.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text tests/github tests/test_workflows.py -q
1474 passed, 1 skipped, 1 warning in 32.05s
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 242 check lines in 81 rule files hold.
```

Account of the search. Facts: each Windows shard restores the file from the cache; `pytest` waits for `version-only` alone and CI's job list; the cache's cross-system flag; the name of the save-and-restore case; what answers a job no runner took.

```
git grep -n -i -E 'shard.{0,60}restor|restor.{0,60}(shard|cache|split|union|divid|before)|restore-keys|cache holds|actions/cache' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E 'needs: version-only|get\("needs"\) == "version-only"|CI runs these jobs' -- . ':!agentory/threads'
git grep -n -i -E 'cross-system|CrossOsArchive' -- . ':!agentory/threads'
git grep -n -E 'and_each_split_shard_restores_it' -- . ':!agentory/threads'
git grep -n -i -E 'took the .lint. job|no hosted runner took' -- . ':!agentory/threads'
```

- `.github/workflows/test.yml`, `needs: version-only` and the new assertion on it in the Windows-leg cases: they are `division`'s own need.
- `tests/text/test_a_declaring_repository_takes_no_broad_run.py`, the pinned exception sentence and its docstring: they stay true of `lint` and a `pytest` leg.
- Each other line the searches print is one the build wrote for `division`, one `frame/design.md` R1 marks `stands`, or one about another cache or restore.
