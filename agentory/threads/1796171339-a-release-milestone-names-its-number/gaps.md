# Closing memo: a release milestone names its number (#1769)

## Not verified

| Item | Who must answer |
|---|---|
| closed The `release` job's `GITHUB_TOKEN`, with `issues: read`, lists the repository's open milestones on GitHub's runner. No machine of the build holds that token, and the step runs on a release pull request alone (`frame/design.md` G15). A refusal costs one `milestone not read:` line (S5, executed through the fake tracker), and the job is not held. | answered: 0.47.0's release pull request #1779, whose hygiene `release` job (run 46790354392, at `d7b7d9c98`, read with `gh run view 46790354392 --log`) printed `milestone agrees: "release: 0.47.0" names the number read, 0.47.0`, so the token listed the open milestones on GitHub's runner |
| closed the broad gate: the full suite, the repository-wide lint and the format check at HEAD. Phase 1 ran `ruff check` and `ruff format --check` over its six Python files, and `bin/test` over the files named in `trail/phases/phase-1.md`. Phase 2 ran `ruff check` and `ruff format` over its test file and the module whose docstring it changed, and `bin/test` over `tests/text`, `tests/behaviour`, `tests/github/test_release_milestone.py` and `tests/github/test_release_completeness_check.py`, and no more. | the orchestrator's `agentic gate --record` at `3ecc86134`, after round 1 and its fix pass: 6254 passed and 11 skipped, chain exit 0; its run block stands in `trail/gate.md` |
| closed the release milestone on the tracker reads as `frame/design.md` H3 and H2 state: the open milestone `release: 0.47.0` was read with `gh api repos/MichaelYcJo/AgenticSeal/milestones/139`, its title matched H3, and its description was edited with `gh api -X PATCH repos/MichaelYcJo/AgenticSeal/milestones/139 -F description=@<file>` to H2's five parts in order, dropping the `Cut point:` paragraph (`frame/design.md` G14) | the orchestrator, on 2026-12-02 with the branch at `b64393ae7`; the `Order:` part cites each work item's `frame/plan.md` *Overlap with the release* for the merge order rather than restating it |
| closed An orchestrator holds out an issue whose prefix changes an open release milestone's number, and renames the milestone and writes the reason in one act (`frame/design.md` S13, `frame/questions.md` Q2). The case reads the rule in the tree, and no run on the real path met such an issue. | answered: milestone 146 (`gh api repos/MichaelYcJo/AgenticSeal/milestones/146`): #1787's pull request #1795 took `feat:` after the batch approved 0.48.1 from three `perf:` prefixes, the owner approved 0.49.0 on 2026-12-03, and the milestone was renamed from `release: 0.48.1` to `release: 0.49.0` with the reason in its description. The same description shows #1795 merged into the release branch before that approval, so the merge was not held as S13 has it |

## Not done

Nothing of the two phases' scope is left. The citation of
`docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built* stands in `.github/scripts/release_milestone.py`
since phase 2. No mutation run was owed in phase 2: no unit adds behaviour,
since the phase changes documents, a docstring and cases that read them.
