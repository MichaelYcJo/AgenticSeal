# Implementation Plan: 1795946400-clean-base-merge-keeps-inspection

## Technical context

The tree as read at `95488e92`.

The work changes one script's interface and one rule of the guidance, and states three rule changes for the settle. It builds on readers that already stand and that it does not change:

- `skills/code-review/scripts/chain_check.py#follows` (lines 1007 to 1033) reads the branch's own commits, so the inspection arm reads a work item as cleared across a merge of the base (`frame/design.md` G3). `tests/skills/test_chain_check.py` `test_reads_the_branchs_own_commits_across_a_merge_of_the_base` pins it.
- `skills/code-review/scripts/pr_body.py#_cleared_at_head` (lines 631 to 669) asks the same question through `follows`, against the base it is given or, with none, against the base the inspection's `target:` line names (line 660). `#main` (lines 1277 to 1330) gives it none. That is where the issue's symptom stands in this repository (G4).
- `skills/verify/scripts/broad_gate.py#resolve_base` (lines 534 to 582) is the one reading of a `--base` spelling as CI reads it (G13).
- `git show --remerge-diff --ignore-submodules=none --format= --name-only <merge>`, the orchestrator's command in `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, names what a merge's resolution changed (G7, G8).

The repository has one suite, `bin/test`, which runs the test files it is given, or all of them (`CONTRIBUTING.md`, the block of commands above the paragraph opening **A contributor names a module**). Its tree-wide files stand in `tests/text/` and `tests/behaviour/` (`CONTRIBUTING.md` *What a contribution is asked for*). The test files that read a path a phase changes were listed with `git grep -l -e <path> -- tests` at `95488e92` (`executed`). Each *Verified by* cell below names those files outside the two tree-wide directories.

The chosen approach's failure scenario, six months on: a merge whose resolution changed nothing, and that the orchestrator read correctly, brings a base commit that makes a sentence of this work's records false. An example is a record that cites a section the base renamed. No round reads that sentence, because a clean merge owes none (#1684), and now no inspector reads it either. The pull request then lands with a stale citation in its records. That costs a reader at the settle, which reads the records against the code (`skills/settle/SKILL.md`). No shipped file reaches the base unread: the base's files were cleared in their own pull requests, this work's files in this one, and the stale sentence is in the work item's record, which the settle removes. The other failure is an orchestrator that misreads the command's listing and skips an inspector owed after a resolution. No script holds that, as no script holds the round today (A2), and the `Judgments of the run` row for the merge names the paths the command printed, so a later reader can repeat the reading.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The guidance owes the inspector after a merge past the verdict only where `git show --remerge-diff` names a path other than `trail/gate.md` and `inspection.md`, or does not read the merge; `agentic pr-body` gains `--base`, resolved as `agentic gate --base` is, so the mark reads the base the check reads; the inspector's step 2 passes the same base | The six-month failure above | Chosen. It removes the inspection #1689 names, keeps the inspector wherever a resolution changed a path, and makes the local body agree with the check's (G4) |
| A2. Replace the structure: the inspection arm, and with it the mark, reads each merge after the cleared commit with `--remerge-diff` and lapses where it names a path outside the closing records, so the check holds the issue's second *Done when* line and a case pins it | `--remerge-diff` arrived in git 2.36 (G17), so `lib/gitcmd.py#OLDEST` and `README.md`'s floor rise from 2.30 to 2.36 for every user of the scripts, in a patch release. On a `pull_request` event the check's HEAD is GitHub's own test merge, whose first parent is the base. The arm would have to skip it by its parent order, or read it on the premise that GitHub's merge equals git's: G8 shows git's own engine gives such a merge an empty listing, and no open pull request in this repository holds a merge ref to read GitHub's. A merge of more than two parents prints a warning on stdout and exits 0 (G8), which an arm would have to name as not read. Against that cost, no resolution in this repository's records has slipped past the guidance: one inspection followed a merge, and it cleared (G9) | Rejected. The premise that keeps the structure, that a merge's resolution is read by the orchestrator with git's own command, holds at `95488e92` (G7), and the round after a resolution already stands on that premise (#1684). Should a later count find a resolution the guidance let through, A2 is what it weighs, with the floor's cost |
| A3. The issue's wording: a path whose content at HEAD equals the base's does not lapse the inspection, and one whose content differs from both the cleared commit's and the base's does | A file both sides changed in separate hunks, merged by git with no hand, differs from both sides, so the inspection lapses with nothing resolved. A conflict resolved to the base's side equals the base's content and does not lapse it, though it drops the work's cleared change (G8) | Rejected in favour of git's own reading, which names the second case and not the first |
| A4. Keep the paragraph of G6: `agentic pr-body` and the inspector after every merge past the verdict | Every merge into the release branch costs each other open item an inspection, which on this repository's record found nothing (G9), and the issue's cost stays | Rejected |
| A5. Drop the inspector after a clean merge and leave `agentic pr-body` as it is | The body the orchestrator writes after the merge carries no mark, since the mark reads the inspection's own base, and the pull request check's body arm refuses it on the mark's line (G4). The only repair is the inspector's re-run, the cost A1 removes | Rejected |
| A6. `agentic pr-body` with no `--base` reads the base from the merges themselves: each merge's second parent after the cleared commit counts as the base | A merge of any branch other than the base would be read as the base, and its commits would pass unread. That is a guess from the shape of history, where a script holds only what it reads exactly (`skills/core/SKILL.md` *The rule a mechanism is kept against*) | Rejected |
| A7. `agentic pr-body` reads the base from `gh pr view --json baseRefName` | No answer before the pull request opens, nor where `gh` cannot reach the host, and a network read in a command that writes a file from the records | Rejected. The orchestrator names the base, as it does for `agentic gate` |
| A8. Replace the structure the other way: bind the inspection to the pull request's diff, `git diff <base>...HEAD` outside the records, and not to a commit | After a clean merge the diff's text moves, as hunk offsets and context lines, while what it changes is the same, so a script that compares texts answers "these differ" where the meaning is the same, which `skills/core/SKILL.md` *The first value* names the worst result | Rejected. The premise that keeps the commit-bound inspection, that the check reads the branch's own commits, holds at `95488e92` and is pinned (G3) |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | `frame/design.md` *Scope* items 1 and 2, and the command spellings of items 4 and 5 with their pins | `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/lib/test_closing.py tests/evals/test_rule_cases.py tests/text tests/behaviour -q` passes; *Scope* item 2's case shown red as that item states, with how it was shown in the phase record; `uvx ruff check` and `uvx ruff format --check` over `pr_body.py` and `tests/skills/test_pr_body.py` || c4ed8bdd |
| 2 | `frame/design.md` *Scope* items 3 and 6, the paragraph of item 4, and the re-run sentence of item 5 | `bin/test tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/test_censuses.py tests/github/test_release_mark.py tests/text tests/behaviour -q` passes; the proofer reads the rewritten paragraphs against D2 (`read` at review) || 635b783b |

## Overlap with the release

The spawn names #1690 (`fix/1690-hook-reads-its-own-worktree`, read at `0167cd11` on 2026-11-29) and #1688 (`fix/1688-routing-for-a-persons-eye`, read at `d21b9d92` on 2026-11-29), and neither meets this work: neither changes a file this work changes, nor a rule, a check or a fact that this work's change reads (`frame/design.md` G19). The item that carries the version move merges first, as `skills/implement/merge-order.md` states, and this plan orders this work against neither item.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| none | | | |

## Operational impact

`agentic pr-body` gains an optional `--base <base>`. A call without it behaves as before. No migration, environment variable or dependency is added, and the git floor does not move. This pull request does not carry the release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-29 | Which prefix the pull request's title takes: `fix:`. | `pr_body.py#_cleared_at_head`'s docstring said it asks as `chain_check.py#inspection` asks, and after a clean merge of a moved base it did not, so the mark fell from the body the pull request's check composes with it; the guidance's re-inspection after such a merge repaired that by hand. | `skills/commit-pr-convention/SKILL.md`, its prefix table |
| 2026-11-29 | Whether the pull request closes #1689: yes, `Closes #1689`. | The issue's first *Done when* line holds in the inspection arm and the new case of `tests/skills/test_pr_body.py` holds it for the body; its second line is held by the rewritten paragraph of `skills/code-review/orchestration.md`, as #1684 held a merge's resolution in guidance; its third line names another repository's script and copies, and this repository's check carries no copy. | `skills/core/SKILL.md` *The rule a mechanism is kept against*, the sentence on a script holding a gate only on a fact it reads exactly |
