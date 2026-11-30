# Inspection: 1795849901-number-read-at-cut

The audit reads HEAD `3ac16b858` of `feat/1671-number-read-at-cut` against
the base `release/v0.43.0`. `git rev-parse --verify --quiet` resolves only
`origin/release/v0.43.0` of the three names it is given, to `cd1af6f7c`
(executed). The reference is #1671's body, read with
`gh issue view 1671` on 2026-11-30, and the tree. The
issue has no comment. `trail/gate.md` names the run `53e56ede1 against
cd1af6f7c`. `53e56ede1` is an ancestor of HEAD, and
`git log --ignore-submodules=none --no-merges --name-only 53e56ede1..HEAD ^cd1af6f7c`
lists `3ac16b858` alone, which changes only
`agentory/threads/1795849901-number-read-at-cut/trail/gate.md` (executed).
`bin/agentic pr-body agentory/threads/1795849901-number-read-at-cut --body <scratch>/pr-body.md --base cd1af6f7c --check`
exited 0 (executed). The seen-red re-runs ran in a `git clone --no-local` at
HEAD under `<scratchpad>/1795849901-number-read-at-cut/inspector/at-base/`,
with the changed code restored there from `cd1af6f7c`. The tree under
audit was not changed except for this file. No `agentory/parity.json` is
declared, and `routing.md` answers `open the pull request`, so no parity
comparison is owed. Both language keys are English, so no `pr.<lang>.md`
stands.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The changed release check reads `0.43.0` as the next minor of `0.42.1` and exits 0 | `gaps.md:11`, `frame/design.md:29` (G19), `frame/plan.md:124-132` | `BASE=cd1af6f7c HEAD_SHA=HEAD REPO=MichaelYcJo/AgenticSeal python3 -I .github/scripts/release_completeness_check.py` at HEAD | holds: exit 0, `number read: 0.43.0, the next minor of 0.42.1, from 3 feat: subject(s)`, `plugin.json: 0.42.1 at the base, 0.43.0 at the head`, `D` and `L` none (executed) |
| Phase 1's new cases were red against the old scripts: the no-milestone case on the milestone read, the label script on `assert [] == ['merged: next']` and on `still reached the tracker`, the closer on `merged: next survived the close`, the step file on `0 steps of hygiene.yml open with ...` | `trail/phases/phase-1.md` *Every new case was seen red* | in the at-base clone with `release_completeness_check.py`, `label_merged_on_release_branch.py`, `close_issues_on_release.py`, `hygiene.yml` and `lib/closing.py` restored from `cd1af6f7c`: `HEAD_BRANCH=release/v1.2.3 bin/test <the no-milestone case> <the closer's merged-next case> tests/github/test_label_merged_on_release_branch.py tests/text/test_the_release_check_runs_from_its_step.py -q -p no:xdist` | holds: `19 failed, 11 passed`. Each failing line is the one the record names, the first being `unexpected command: ('gh', 'api', '--paginate', 'repos/example/repo/milestones?state=all&per_page=100')` (executed) |
| `test_refuses_any_spelling_but_feat_as_a_minor` was shown red with its one guard, `startswith(FEAT)`, replaced by a search for the word | `trail/phases/phase-1.md`, the paragraph on the two `test_refuses_` cases | in the at-base clone with HEAD's code, line 235 of `release_completeness_check.py#number_read` edited to `"feat" in s.lower()`, then the case run alone | holds: each of its three parameters fails on `assert '0.9.0' == '0.8.2'`, the patch the guard keeps. The guard is restored at HEAD (executed) |
| Phase 2's changed cases were red against the old note and mark: `41 failed, 103 passed`, 28 of them on the milestone read, and the label case of `theme_of` on `'The notes come.' == 'Purpose: the notes come.'` | `trail/phases/phase-2.md` *Every changed case was seen red* | in the at-base clone with `publish_release_note.py` and `release_mark.py` restored from `cd1af6f7c`: `bin/test tests/github/test_publish_release_note.py tests/github/test_release_mark.py -q -p no:xdist` | holds: `41 failed, 103 passed`, 28 lines of the milestone read, and the `theme_of` line as named (executed) |
| Phase 3's changed cases were red against the surfaces before the edit: `7 failed, 128 passed`, the seventh being the timer's refusal on `the timer's cost went` | `trail/phases/phase-3.md` *Every changed case was seen red* | in the at-base clone with `CONTRIBUTING.md`, the pull request template, both READMEs, `hygiene.yml` and `skills/commit-pr-convention/SKILL.md` restored from `cd1af6f7c`, the four behaviour files of the record run; then, with HEAD's surfaces, `tests/behaviour/test_release_hygiene.py#refusal`'s pinned sentence put back to the base's words and that file run | holds: `6 failed, 129 passed` with the surfaces restored, each a case the record names. The seventh pins words of the module's own `refusal` helper, which no restored surface holds, and fails with that sentence put back, on `the timer's cost went` (`1 failed, 33 passed`) (executed) |
| The moved step file and every changed case pass at HEAD | `trail/phases/phase-3.md` *The step's test file moved in `ccd4fd68`* | `bin/test` over the five changed `tests/github/` files, `tests/text/test_the_release_check_runs_from_its_step.py` and the four changed behaviour files, `-q`, at HEAD | holds: `399 passed` (executed) |
| Phase 2's and phase 3's searches print nothing at HEAD, and phase 1's prints only the `milestone_titles` line | `frame/plan.md:73-75`, `frame/design.md:28` (G18), round 3 finding 2's close block | the three *Verified by* searches as the cells write them, at HEAD | holds: phase 2 exit 0, phase 3 exit 0, phase 1 one line `> .github/scripts/publish_release_note.py:    `milestone_titles` states. ...` (executed) |
| Phase 1's cell "prints nothing", the doubt the spawn named | `frame/plan.md:73` | phase 1's folded search at its Status commit, `git grep ... 0203c27a -- . ':!agentory/threads'` with the `0203c27a:` prefix removed, against HEAD's `frame/keep-1.txt`; and phase 2's at `8ad177a7` the same way | holds: both exit 0 and print nothing (executed). `frame/keep-1.txt` is unchanged since `0203c27a` (executed). See *The parties* for how the cell reads |
| G18: at `9d7a8fe2`, phase 3's folded search prints 56 lines opening `<` and 3 opening `>` | `frame/design.md:28` | phase 3's search at `9d7a8fe2`, prefix removed, against HEAD's `frame/keep-3.txt`, counted with `grep -c` | holds: 56 and 3 (executed) |
| No keep file holds a line under `agentory/threads/` | round 3 finding 2's close block | `grep -c '^agentory/threads/'` over the three keep files | holds: 0, 0, 0 (executed) |
| `gaps.md` row 5 is closed and the memo reads `5 open · 1 closed` | round 3 finding 1's close block | `bin/agentic unverified agentory/threads/1795849901-number-read-at-cut` | holds: exit 0, `5 open · 1 closed · 0 unreadable` (executed) |
| *Removes*: the milestone reading, `M` arms and warning, the head-name skip and `HEAD_BRANCH`, the patch refusal, `version_of`/`milestone_title`/`RELEASE_BRANCH` of the label script, `milestone_description`/`MILESTONE_TITLE`/`PURPOSE_LABEL`, the base and head names of the note, the removed cases and the marker `a-release-is-judged-under-its-two-names`, and the one-open-branch sentence of `CONTRIBUTING.md` | `frame/design.md` *Removes*, `changelog.md` *Removed* | `git grep -n -E` for each removed name over the tree outside `agentory/` and `docs/`; `git grep -n -E '\-\-base|\-\-head'` over the note and the mark; `grep -n` of `CONTRIBUTING.md` for the sentence and `release/v` | holds: nothing of the removed units stands. `publish_release_note.py#version_of` is the tag reader, not the label script's. `RELEASE_BRANCH` in `tests/behaviour/test_the_contributor_has_a_procedure.py` is the refusal pattern *Kept lines of the searches* keeps. The note's one `--base` is `--base main` (executed) |
| *Removes*, last row: the `docs/releasing/` sections land through `## Rule changes` at the settle | `frame/design.md:632` | `git diff --stat 1d1c819a HEAD -- docs`; the `## Rule changes` hunks of `git diff 1d1c819a..HEAD -- <dir>` | holds as a row whose removal lands at the settle: `docs/` and `## Rule changes` are unchanged since round 3 placed every operation of every unsettled design on the merged `docs/` with no problem (`trail/rounds/round-3.md:115`, read) (executed) |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | A release takes its number at the cut from the `feat:` subjects and `plugin.json`, work collects on `release/next` labelled `merged: next`, the note reads the tag's range, contributors base on `release/next`, and `docs/releasing/` changes through `## Rule changes` | #1671's four changes and its list of readers, each given a verdict in *Readers of the number*. The hotfix route goes by Q2's answer (a), the owner's. The milestones `release: 0.41.1` and `0.42.0`, which *Done when* asks to rename, shipped under their numbers and are closed on the tracker (`gh api .../milestones`, executed). `frame/questions.md` gives that ground, and the later renames are the orchestrator's acts after the merge (`frame/plan.md` *Operational impact*) | none. On 2026-11-30 the tracker holds the open milestones `release: 0.44.0` and `release: 0.45.0` (executed). These are releases not yet cut, so the after-merge act of *Operational impact* that renames each such milestone by its goal reaches them |
| the build | The diff of `cd1af6f7c...HEAD` changes the readers *Scope* items 1 to 12 name. The phase records state three departures each | the design's *Scope* and *Removes* and the changelog (the claims above). `routing.md`'s `Implementation` row reads `crafter`, and each of plan phases 1 to 3, whose Status cells hold `0203c27a`, `8ad177a7` and `ccd4fd68`, has its `trail/phases/phase-N.md` | none |
| the last round | Round 3 (`target: 1d1c819a`) finds the merge's resolution to be `plugin.json`'s version line alone. It raises three `should` findings, each closed by a `fixed` block, and no round follows | the tree: the closes, read below | none |
| the changelog | `### Changed`, `### Removed` and one `### Process changes` row for `skills/implement/orchestration.md` | the diff hunks of `hygiene.yml`, `skills/commit-pr-convention/SKILL.md`, `skills/implement/orchestration.md` and the scripts (read), and the claims above | none |
| the orchestrator's part of the pull request body | `Closes #1671`, with quotes of Q2, its answer, and the prefix judgment with its grounds | `pr.md`, and every quote stands in the file it names (`--check` exit 0). Each quote holds against the issue's title prefix `feat:` and the frame | none |
| the routing grounds | Planning by the framer, Implementation by the crafter, the review chain, Automation yes, open the pull request | the diff: release workflows, their scripts, the contribution guide and the tests, as the Implementation row says. The base is the release branch for the minor carrying #1671, and this item carries the move | none |

**The closes no round read.** These are round 3's three `fixed` findings,
each located in this work item's records.

- **Finding 1, `fixed 4e2e2e48`.** `gaps.md:11` now opens with `closed`
  and states the run at `98bf50d8` in the past tense. Its second cell
  names the runs that closed it, and my run above repeats them.
  `frame/plan.md` *Operational impact* now names no phase-3 confirmation
  that never happened. It cites G19, which holds. Both say what the
  finding asked (read, executed).
- **Finding 2, `fixed 9296bde6`.** The three cells use
  `-- . ':!agentory/threads'`, the keep files hold no `agentory/threads/`
  line, and the design's row says why no search reads one. S12 at
  `frame/design.md:199` holds at HEAD (executed).
  `git grep -n -F` of the old pathspec finds three lines:
  `frame/design.md:26` (G16, run at `9d7a8fe2`), `:28` (G18, which names
  it as replaced) and `trail/phases/phase-3.md:90` (a command that phase
  ran). Each states its own moment (executed).
  `git grep -n -i -E "another work item's directory|32 lines"` over the
  records outside the rounds finds nothing (executed). Both searches are
  samples under rules 12 and 19.
- **Finding 3, `fixed 9296bde6`.** The row now names the sentence by
  *Orchestrator: how the work is routed* and its words. The sentence
  stands at `skills/implement/orchestration.md:411`, with that heading the
  nearest `##` above it (executed).

**The doubt on `frame/plan.md:73`.** At HEAD, phase 1's cell does not print
nothing: it prints the one `>` line. Even so, the cell's words hold.
`skills/implement/SKILL.md` defines `frame/keep-<N>.txt` as "the lines,
and the paths, the search of phase `<N>` prints at that phase's close".
`skills/verify/SKILL.md` *An absence claim is only as good as the search
behind it* says those lines are the lines the design keeps "and the lines
a later phase changes or removes". So a cell's "prints nothing" is a claim
of its phase's close, the commit its Status cell names. At `0203c27a` the
cell as folded prints nothing (executed). At HEAD the one `>` line is the
`milestone_titles` docstring line. `frame/design.md` *Kept lines of the
searches* names that line as kept by phase 1 and removed by phase 2 under
*Scope* item 5. Phase 2's record and G18 state that phase 1's search now
prints it. This is no disagreement.

**Not verified here.** The full suite, the lint and the format check are
the orchestrator's, recorded as passed at `53e56ede1` in `trail/gate.md`.
I ran none of them, under rule 2. `gaps.md` rows 1 to 4 and 6 stay open,
each with its named answerer. They cover the real workflow runs and
`release/next` on the remote, and no run here reached them.

```iadd
target: 3ac16b858 against cd1af6f7c
Verdict: cleared
```
