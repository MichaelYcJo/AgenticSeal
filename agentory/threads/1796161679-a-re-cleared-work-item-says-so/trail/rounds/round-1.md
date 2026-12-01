# Review round 1: 1796161679-a-re-cleared-work-item-says-so

```iadd
target: b576bf9a3 against 806484e08
```

The round reviewed the branch's range `806484e08..b576bf9a3` in a `git clone --no-local` of the branch worktree at `b576bf9a3`, under the round's scratch directory. It read the changes to `skills/verify/scripts/stamp.py`, `tests/skills/test_stamp.py` and `skills/code-review/gate-to-pull-request.md`. It also read the work item's records at the target, with the frame as the folds at `098e187da`, `ead60dd7d`, `59aa4e417` and `6a8009305` left it. This is the first round, so no fact is carried from an earlier record, and every coordinate below was opened at the target. No `agentory/parity.json` stands, and `agentory/config.json` has no `File length` key. The crafter's account in `trail/phases/phase-1.md` and `trail/phases/phase-2.md`, the module's docstrings and the commit messages were read as claims and checked against the code.

## Findings

### 1. A re-clear at a commit the work item's branch does not hold draws a `CLEARED AGAIN` note naming that branch at that commit

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/stamp.py:1507-1521`, `skills/verify/scripts/stamp.py:1462-1470`, `tests/skills/test_stamp.py:1724-1916`, `tests/skills/test_stamp.py:2543-2564`, `tests/skills/test_stamp.py:2730-2760`, `agentory/threads/1796161679-a-re-cleared-work-item-says-so/changelog.md:3`, `agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/design.md:30`, `agentory/threads/1796161679-a-re-cleared-work-item-says-so/frame/design.md:65`
evidence: executed `bin/test tests/skills/test_tmp_off_branch_note.py -q -s -p no:xdist` (the probe below), `git grep -n 'inspection_text("cccdddd"\|inspection_text("eeefff0"\|inspection_text(spelling' -- tests/skills/test_stamp.py`; read `skills/verify/scripts/stamp.py:988-998`, `skills/verify/scripts/stamp.py:1462-1470`, `skills/verify/scripts/stamp.py:1507-1535`, `docs/checks/the-stamp.md:25-30`, `docs/checks/the-stamp.md:63-73`
```

Why it matters: `queue_for_written_inspection` asks whether a stamp stands, and where one does, it returns before it reads whether the work item's branch holds the audited commit (`skills/verify/scripts/stamp.py:1507-1521`). The ancestry check at `:1529-1535` is reached only where no stamp stands. So where a stamp stands at A and the newest block reads `cleared` at a commit X that the branch named in `routing.md` does not hold, `_queue_note` writes a note for X. The note carries that branch, and `--stop` draws it under the label `CLEARED AGAIN <branch> @ X`. Before this change the same input returned `[]` and queued nothing, so the note is new behaviour.

The probe showed it in local mode. A first `cleared` at a real commit that `feat/x` does not hold printed `NOT_ON_BRANCH`, "the work item is not cleared on feat/x, since its inspection.md names 62cbd0d, which feat/x does not hold", and queued nothing. After a stamp at `c8b19ee`, a `cleared` at another off-branch commit `9f8ac1d` printed "its stamp is drawn already, at c8b19ee, and this inspection cleared it again at 9f8ac1d; a note that it cleared again is queued in ...". The note's label read `CLEARED AGAIN feat/x @ 9f8ac1d against 0cc788e · 1799000000-an-item`, and no refusal record was written.

The policy says that commit is not cleared on the branch. `docs/checks/the-stamp.md:28-30` reads "a `cleared` whose audited commit is not an ancestor of the branch the work item's `routing.md` names queues nothing". The `NOT_ON_BRANCH` comment at `skills/verify/scripts/stamp.py:990-993` says that in local mode this line "is the only place the wrong row is seen". The note now tells the person that the work item cleared again on `feat/x` at a commit `feat/x` does not hold. A stale row after a push and a rebase is the case `docs/checks/the-stamp.md:63-82` spends a rule on, and it produces exactly this input.

The account presents this as deliberate. The docstring says "Where any of the first three counts a stamp, the line is `said_stamped`'s and no stamp is queued, whatever the branch says; the branch is read for the note's label alone" (`:1466-1468`). `trail/phases/phase-2.md` says "the note needs no branch". The frame does not ground it. *Scope* item 3 (`frame/design.md:30`) and the first `## Rule changes` item's `to:` (`frame/design.md:65`) queue a note wherever the newest commit is not the stamped head, and neither one weighs the branch. After the settle, that `to:` text would stand in the same section as the "queues nothing" clause above, and the two would contradict each other.

The cases pin the defect instead of catching it. Every case that expects a note clears again at a made-up SHA (`cccdddd`, `eeefff0`, or a forty-character spelling of `cccdddd`) that no branch of the fixture holds, while `routing.md` names `feat/x`. The `git grep` above printed them at `tests/skills/test_stamp.py:1513`, `:1730`, `:1748`, `:1798`, `:1837`, `:1869`, `:1874`, `:1886`, `:1888`, `:1902`, `:1913`, `:2549` and `:2748`. The grep is a sample under contract rules 12 and 19, since a case that names the commit another way escapes it. `:1513` is `Test_cleared_before` and queues no note. Each of the others that expects a note needs a commit on `feat/x` once the fix lands, such as one more commit on the branch made in the case. One new case should pin that a stamped work item re-cleared at a commit its standing branch does not hold queues no note, using `off_branch_commit` (`tests/skills/test_stamp.py:1613`).

The statements the fix reaches are the code and docstring at `skills/verify/scripts/stamp.py:1462-1470` and `:1507-1521`, the cases above, and the sentence of `changelog.md:3` that opens "Where the newest block audited another commit, the line also names that commit, and the command writes one note for it". *Scope* item 3 and the `## Rule changes` `to:` text belong to the framer, who has to fold the branch condition into them. A work item that names no branch, or a branch the clone no longer holds, keeps its note as now, since nothing can check ancestry there, and `test_a_note_names_no_branch_where_the_work_item_names_none` keeps pinning it.

```python
    head = stamped_head(chain, common, top, rel, ident, earlier)
    if head is not None:
        line = said_stamped(ident, head, target)
        if head != NO_HEAD and not _same_head(head, target):
            ref = f"refs/heads/{branch}" if branch else ""
            off_branch = (
                ref
                and _git(common, "rev-parse", "--verify", "-q", ref) is not None
                and not _gitcmd().is_ancestor(common, target, ref)
            )
            if off_branch:
                # NAME NOT IN TREE: NOTE_OFF_BRANCH, a line tail of the build's
                # wording, e.g. "; no note was queued, since {branch} does not
                # hold that commit; a new inspection at the head of {branch}
                # leaves one"
                line += NOTE_OFF_BRANCH.format(branch=branch)
            else:
                line += _queue_note(
                    common,
                    now,
                    ident=ident,
                    head=head,
                    target=target,
                    base=base,
                    branch=branch,
                    item=item,
                )
        return [line]
```

Precondition: `common` is the clone's git common dir, as the ancestry check at `:1530` already assumes. `is_ancestor` exits non-zero for a commit the clone does not hold, so a made-up SHA reads as off the branch, which matches what a first `cleared` already does.

```iadd
verdict: fixed 6e4b9c855
answer: Built to the folded frame, `frame/design.md` Scope item 3 and S13, with the guard the finding gave under the name `_off_branch` and the line tail `NOTE_OFF_BRANCH`. Where the clone holds the branch `routing.md` names and the branch does not hold the newest audited commit, no note is queued, no refusal record is written, and the line ends "no note was queued, since <branch> does not hold that commit; a new inspection at the head of <branch> leaves one". A work item that names no branch, or a branch the clone no longer holds, keeps its note. The fix adds a guard and replaces no mechanism, so it owes no list of replaced code. The paths into the unit are held by a case each: off the branch `test_a_re_clear_off_the_branch_queues_no_note_and_records_no_refusal` (it also queues the note over a commit the branch holds), no branch `test_a_note_names_no_branch_where_the_work_item_names_none`, a gone branch `test_a_note_is_queued_where_the_clone_no_longer_holds_the_branch`, and a made-up commit reads as off the branch as for a first `cleared`, which the first of those cases covers with `off_branch_commit`. The cases that re-cleared at a made-up SHA now re-clear at a commit made on `feat/x` with `on_branch_commit`, and the `whole` parameter takes the forty-character spelling from `git rev-parse`. Seen red: `agentic mutate` over `skills/verify/scripts/stamp.py` with the guard's `if _off_branch(...)` made `if False`, the no-branch return made `True`, the gone-branch return made `True`, and the ancestry test inverted; each came back red on the case named for it, and none survived. The statements the finding named are corrected: the `queue_for_written_inspection` docstring, the module docstring, `_queue_note`'s docstring, `changelog.md` and the sentence of `trail/phases/phase-2.md` that said the note needs no branch (commit `f391e1fbf`). The evidence command `git grep -n 'inspection_text("cccdddd"\|inspection_text("eeefff0"\|inspection_text(spelling' -- tests/skills/test_stamp.py` still prints three lines at HEAD: `:1523` is `Test_cleared_before`, which queues no note; `:1898` is the second run of the S6 case over a commit the branch holds, in a short or whole spelling; `:1974` is the no-branch case, whose `routing.md` is removed, so nothing can check the commit. The read of the range `b576bf9a3..f391e1fbf` was made at `f391e1fbf` with `agentic range agentory/threads/1796161679-a-re-cleared-work-item-says-so --from b576bf9a3 --out <scratch>/crafter-2/range-fix1.txt`, which printed `agentic range: b576bf9a39741821e8b6f29a06f39d5f38793584..f391e1fbf9361a9a6c8fb61937d001ccb78e67e2`, `wrote: …/range-fix1.txt, 1227 lines` and `bound: 40 lines, printed hunks cut at it: 5`. A `git grep -n -i "needs no branch\|label alone\|whatever the branch\|wherever the head\|the note's branch" -- skills tests agentory/threads/1796161679-a-re-cleared-work-item-says-so` printed one line of `trail/phases/phase-2.md` (the note's branch is the `Branch` row, which stays true) and the finding's own text; that list is a sample and does not reach a sentence that states the rule in other words. Executed: the phase-boundary set, `tests/skills/test_stamp.py`, `tests/skills/test_agentic.py`, `tests/skills/test_broad_gate.py`, `tests/lib/test_console.py`, `tests/lib/test_optin.py`, `tests/github/test_release_mark.py`, `tests/test_censuses.py`, `tests/text` and `tests/behaviour`, 2211 passed and 12 skipped on macOS; the broad gate and the CI legs are the orchestrator's.
```

## Confirmations

What matched: H1 holds word for word. Each of the three lines opens `agentic: `, names the work item's id and says its stamp is drawn already (`skills/verify/scripts/stamp.py:1006-1023`). `STAMPED_SAME` says where the head is the audited commit, and `STAMPED_NO_HEAD` names no head (`:1333-1341`). `NOTE_QUEUED` names the note's file and `agentic stamp --from <file>` in `QUEUED`'s form, and `NOTE_BEFORE` says the note is queued already (`:1010-1015`). The cases spell each line out (`tests/skills/test_stamp.py` helpers `stamped_again`, `stamped_again_noted`, `stamped_same`, `stamped_no_head`). Read, and the cases executed.

What matched: H2 holds. `_queue_note` writes `tree`, `base`, `from`, `branch`, `pr`, `item`, `rows` and the `note` key, names the file `<ns>-<id>-<target>.json` with the newest audited commit as `<target>`, and holds a row `stamped` naming the stamped head (`skills/verify/scripts/stamp.py:1355-1376`). `drawings`, `admitted` and `drawn_from` draw a note with no disc (`:1617-1623`, `:707`, `:1771`). The case at `tests/skills/test_stamp.py:1826` asserts that the note's keys exceed the stamp's by `note` alone. Read and executed.

What matched: the two `chosen` rows of `frame/plan.md` *Alternatives considered* hold. The note and the head's reading stand in `skills/verify/scripts/stamp.py` beside `already_queued` and `cleared_before`, and no module was added (*Scope* item 5). The stamp's disc is drawn once: the stamp's own file is unchanged by a re-clear (`tests/skills/test_stamp.py:1826`, which compares its bytes). Read.

What matched: *Scope* item 2's order and heads. `stamped_head` asks the values file, then the earliest earlier block not recorded refused, then the oldest counting version of HEAD's history (`skills/verify/scripts/stamp.py:1300-1324`, `:1207-1216`). `already_queued` reads past a note to the oldest file that is not one (`:1113-1128`). Read, and S1, S2, S3, S5, S6, S7, S8 and S12 each have a case that the round ran.

What matched: the cases can fail. `tests/skills/test_stamp.py` at the target, run against `skills/verify/scripts/stamp.py` as it stands at the base `806484e08`, gave 42 failed and 190 passed. Every new case and every case the diff rewrote appears among the 42. The phases' `seen red` counts (24 at phase 1's base, 25 at phase 2's) were taken against other trees and were not re-run. The phases' `agentic mutate` runs were not re-run either. Executed.

What matched: *Scope* item 6. The edit to `skills/code-review/gate-to-pull-request.md` touches only the paragraph opening **The stamp is drawn for you at the end of the turn in which the inspector's report arrives, and you never draw one** (`:272-279`). Its sentences say what the current *Scope* item 6, as folded at `6a8009305`, asks: no line naming `agentic stamp --from` means no stamp or note was queued, and a stamped-already line is quoted as it stands. Read.

What matched: the phase 2 departure was folded. *Scope* item 3 no longer says the drawing changes "by one rule" (`frame/design.md:30`), and the `CLEARED AGAIN` label and title row the build added follow from the first row of *Alternatives considered*. Read.

What matched: `agentic layout --pairs` pairs the new `Test_main` case `test_inspection_leaves_a_note_a_second_clear_and_stop_draws_it_once` with three existing `--stop` cases, because each calls `main(["--stop"])`. The new case also runs `--inspection` twice and draws a note, which none of the three does, so it covers what its group does not. Executed.

What matched: `gaps.md` is new in this range, so the diff removes no `## Not verified` row. Its open rows name the orchestrator (the broad run, and the Windows and `pytest-wide` legs) and the person (how the harness shows the note), and the plan's *Verified by* cells give the real-path runs to the build. The build recorded them as executed in `trail/phases/phase-1.md` and `trail/phases/phase-2.md`. The round did not re-run them. Read.

What matched: `pr.md` holds the `Closes` line, quotes and the attribution line. The title-prefix quote is the `Judgment` cell then the `Grounds` cell, and Q1 is quoted as the `Question` cell then the `Default until answered` cell, as `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* asks. Each quote's words stand in the file it names. No `pr.<lang>.md` is owed, since both language keys read `English`. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the repository-wide `ruff check`, `ruff format --check` and the full suite, labelled `unverified` here | `agentory/config.json` `Broad gate` | the orchestrator, through its broad run |
| The CI legs of the stamp's files, Windows and `pytest-wide` | `gaps.md` `## Not verified` | the orchestrator, through its broad run |
| How the harness shows the note after the stamp on a screen | `gaps.md` `## Not verified` | the person |
| Whether a work item that names no branch, or a branch the clone no longer holds, should print a line | `frame/questions.md` Q1 | a person |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_stamp.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q` at `b576bf9a3` | exit 0, 239 passed |
| `git checkout 806484e08 -- skills/verify/scripts/stamp.py`, then `bin/test tests/skills/test_stamp.py -q`, then the file restored to `b576bf9a3` | exit 1, 42 failed and 190 passed: every new or rewritten case fails against the base code |
| `bin/test tests/skills/test_tmp_off_branch_note.py -q -s -p no:xdist`, a probe on the `local` fixture: a first `cleared` at `off_branch_commit`, then a stamp and a re-clear at another `off_branch_commit` | 2 passed. The first printed `NOT_ON_BRANCH` and queued nothing. The re-clear printed `STAMPED_AGAIN` with `NOTE_QUEUED`, queued a note labelled `CLEARED AGAIN feat/x @ 9f8ac1d against 0cc788e · 1799000000-an-item`, and wrote no refusal record. The probe file was removed after its one run |
| `bin/agentic layout --pairs` | exit 0; the `Test_main` pairs named under *Confirmations* |
| `uvx ruff check` and `uvx ruff format --check` over `skills/verify/scripts/stamp.py` and `tests/skills/test_stamp.py` | exit 0 each |
| `python3 skills/code-review/scripts/chain_check.py --baseline 806484e08 --root <the branch worktree> --worktree`, before this record | exit 0; no notice at a line of `frame/design.md` and no `File length` line |
