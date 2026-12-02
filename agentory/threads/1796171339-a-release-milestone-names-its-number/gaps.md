# Closing memo: a release milestone names its number (#1769)

## Not verified

| Item | Who must answer |
|---|---|
| The `release` job's `GITHUB_TOKEN`, with `issues: read`, lists the repository's open milestones on GitHub's runner. No machine of the build holds that token, and the step runs on a release pull request alone (`frame/design.md` G15). A refusal costs one `milestone not read:` line (S5, executed through the fake tracker), and the job is not held. | the orchestrator, from the `release` job's log of the release pull request that ships this work, which closes `frame/questions.md` Q3 (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The broad gate: the full suite, the repository-wide lint and the format check at HEAD. This phase ran `ruff check` and `ruff format --check` over its six Python files, and `bin/test` over the files named in `trail/phases/phase-1.md`, and no more. | the orchestrator, after the review rounds settle |

## Not done

Nothing of phase 1's scope is left. Phase 2 owns the citation of
`docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built*, which `.github/scripts/release_milestone.py`
cannot cite before the section stands (`trail/phases/phase-1.md`).
