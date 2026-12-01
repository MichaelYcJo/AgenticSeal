# Closing memo: 1795849901-number-read-at-cut

## Not verified

| Item | Who must answer |
|---|---|
| closed The full suite, the repository-wide lint and the format check at the branch's head, the `Broad gate` command of `agentory/config.json` | answered: this work item's `trail/gate.md`, written by `agentic gate --record` only on a passing run, records the `Broad gate` command's run at `53e56ede1` against `cd1af6f7c`; its pull request #1698's `lint` and `pytest` checks passed at the commit that merged |
| closed The changed step of `.github/workflows/hygiene.yml` on a real `pull_request` run: `git show` of `plugin.json` at `origin/main` and at the head the event names, and `gh issue list --label "merged: next"` with the job's read-only token. The cases stub every `git` and `gh` call, and the phase 1 probe read `git` alone, in this clone | answered: hygiene run 46343620117 on the 0.43.0 release pull request #1699, a `pull_request` run with the job's token, printed `version: 0.42.1 -> 0.43.0`, `number read: 0.43.0, the next minor of 0.42.1, from 1 feat: subject(s)` and `L (carrying 'merged: next'): none` (read) |
| closed The label workflow's run on a real push to `release/next`, which creates `merged: next` with its description on the tracker, and the close-issues run that takes it off at a real release. No run here reached the tracker | a measurement no record asks for: the first half is answered: label run 46345698924 on the first push to `release/next`, at `4711c308`, passed, and `gh label list` shows `merged: next` with its description. The second half, the close-issues run taking the label off, is first met at 0.44.0's release, since no issue carried the label when 0.43.0 shipped. The answer would decide whether a later release check reads a stale label, which that check then fails and names; no issue, failed run or design rests on it |
| closed The publish workflow's reads at a real tag: `gh pr list --base main --state merged --limit 100` for the release pull request and one `gh pr view` per pull request the range names, under the workflow's `permissions: contents: write` token, in the `publish` job and again in the `mark` job. The cases stub every `gh` call, and the phase 2 probe ran the reads with a person's token against `v0.40.1` and `v0.41.0` | answered: publish run 46345500850 at `v0.43.0` passed its `publish` and `mark` jobs; the note's summary lists #1698 under *Features* and its theme is the first sentence of #1699's body, so both reads ran under the workflow's token (read) |
| closed That `0.43.0`, the version phase 3 moved `.claude-plugin/plugin.json` to, is the number the release's subjects read. At `98bf50d8`, `git show origin/main:.claude-plugin/plugin.json` read `0.41.0`, and the check exited 1 with the line `the head moves plugin.json to 0.43.0, and the subjects read 0.42.0` (executed) | closed at `1d1c819a`, the merge of `main` at `cd1af6f7c`, whose `plugin.json` reads `0.42.1`: `BASE=cd1af6f7c HEAD_SHA=HEAD REPO=MichaelYcJo/AgenticSeal python3 -I .github/scripts/release_completeness_check.py` printed `number read: 0.43.0, the next minor of 0.42.1, from 3 feat: subject(s)` and `plugin.json: 0.42.1 at the base, 0.43.0 at the head`, and exited 0, run by the orchestrator, by round 3, by the framer at `1749df6f` (`frame/design.md` G19) and by the fix pass of round 3 at `9296bde6` (executed) |
| closed That `release/next`, which `CONTRIBUTING.md`, the pull request template, both READMEs and the version step's refusal name as a contribution's base, exists on the remote. `git ls-remote --heads origin release/next` printed nothing at `98bf50d8` (executed) | answered: `git ls-remote --heads origin release/next` prints `63414482` (executed) |

## Not done

The release check's step test is no longer left under a name that states a
milestone. `frame/design.md` *Scope* item 11 moves it to
`tests/text/test_the_release_check_runs_from_its_step.py`, and phase 3
built the move, so nothing of it stays undone.

The fixture workflow `FIXTURE_WORKFLOW` of `tests/skills/test_broad_gate.py`
keeps the old step name, `the milestone this release claims is the work it
carries, and a patch carries no feat`. It is an example workflow the case
writes into a fixture repository to show that the broad gate reads no
workflow, and nothing reads the name from this repository's `hygiene.yml`.
