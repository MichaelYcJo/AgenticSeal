# Closing memo: a version-only pull request into a release branch runs no suite (#1822)

## Not verified

| Item | Who must answer |
|---|---|
| *Done when* 2 on the real path: this item's own pull request, whose diff changes `.github/workflows/test.yml` and other paths, skips the `version-only` job by its condition, since the payload counts more than one changed file, and runs the five `pytest` legs and `durations`. Read with `gh pr checks <number>`. This is also the run that answers `frame/design.md` G7, that a skipped `needs:` job lets `pytest` run through `!cancelled()`. | a person, `frame/questions.md` Q1, which stands open on its default (a) |
| *Done when* 1 on the real path: the release's version-move pull request into the release branch runs `lint`, `release` and `version-only`, and no `pytest` leg, no `durations` job and no failed job. Also answers `frame/design.md` G6, that the `pull_request` payload carries `changed_files`. | a person, `frame/questions.md` Q1, which stands open on its default (a) |
| *User scenarios & acceptance* S11 on the real path: the first `tests` run, after this item merges, of a pull request into the release branch that opened before the merge lists the `version-only` job, skipped by its condition where the payload counts more than one changed file. Read with `gh pr checks <number>`. | The orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* has it take the run and close the row |
| *Done when* 3 on the real path: the release pull request into `main` runs `version-only` as skipped by its condition, and every leg of `pytest`, `pytest-wide`, `durations` and `release-report`. | a person, `frame/questions.md` Q1, which stands open on its default (a) |
| The `version-only` job's `permissions: contents: read` and `fetch-depth: 2` on a runner: the cases drive the script over a local repository, and no case runs `actions/checkout` or a runner. | The orchestrator, from the run of *Done when* 1, the one run of the three on which `version-only` runs |

## Not done

Nothing within reach was left. `docs/releasing/release-checklist.md` *The release pull request* is not edited: the frame's `## Rule changes` operation edits it, and only the settle applies one.
