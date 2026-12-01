# Closing memo: 1795841828-settle-only-release-note

## Not verified

| Item | Who must answer |
|---|---|
| closed The full suite, the repository-wide lint and the format check at the branch's head, the `Broad gate` command of `agentory/config.json` | answered: this work item's `trail/gate.md`, written by `agentic gate --record` only on a passing run, records the `Broad gate` command's run at `e529e21a` against `e31f6361`; its pull request #1667's `lint` and `pytest` checks passed at the commit that merged |
| closed The settle-only path's `gh release create` and the `mark` job's header replacement at a real tag. The cases stub `create` and the two new readers, and the dry run of `frame/design.md` S6 stops at `release_exists`, so no run here created a note or marked one (`frame/questions.md` Q1) | a measurement no record asks for: no release of settles alone has shipped since this work merged: each tag from `v0.41.0` to `v0.43.0` carried changelog fragments. The answer would decide whether such a release's note and mark publish without a hand edit; no issue, failed run or design rests on it, and that release's own publish run, which `docs/releasing/release-checklist.md` *After the merge* reads, takes it |

## Not done

The docstring of `skills/code-review/scripts/chain_check.py#settled` names `retired` as the predicate's caller and does not name `.github/scripts/publish_release_note.py#settles`. It was left as it stands. The policy sentence that names both askers is rule change 4 of `frame/design.md`, which the settle writes into `docs/checks/the-fold.md`. A list of callers in a docstring is one that a later caller makes false without editing it (contract rule 19).
