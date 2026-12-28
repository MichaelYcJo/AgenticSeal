# Implementation Plan: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. The orchestrator sorts the reasons, by whether a change, a run or a restart within the issue's words answers each | It sorts a defect as the owner's, or repairs what only the owner can settle, and the next verdict gives it back | chosen: it alone holds the cost of building and the open rows, and every reason falls on one side, since what it cannot answer waits (`frame/grounding.md` F3, F4) |
| D2. A text rule at the step that starts the inspector, with no hook, check or agent field beside it | An orchestrator does not follow it and spends one inspection, as at the base | chosen: in the kept run the orchestrator had sorted the reasons right and no text told it to stop (`frame/grounding.md` F2), and no script reads which reason waits (F7) |
| D3. The hold stands in `skills/code-review/after-the-inspection.md`, and one sentence of `skills/code-review/preflight.md` binds every later start to it | A text that starts an inspector and cites neither is missed | chosen: each such text stands under that paragraph of `skills/code-review/preflight.md` (`frame/grounding.md` F9) |
| D4. The repair, its round and its runs on the real path come before the stop, and the preflight for the inspection, the broad run and the inspection after the answer | The answer asks for a change, and a second round reads that change | chosen: the proofer is still there to resume, what the round finds joins the one question, and a broad run before the answer would be owed again at the inspected commit where the answer changes the code |
| D5. The answer to a reason goes below the verdict block, in the place the answer to `undecided` has, and into the row's `Status` cell | The two disagree | chosen: the inspector opens no frame and the round reads no verdict, so each place has a reader the other lacks. One commit writes both |
| D6. A question found beside a defect is a reason of `withheld` | The inspector writes `undecided` and the defect stands in a table alone, or the question comes up only in the next inspection | chosen: a verdict is one line, and without the rule the next inspection could be one that cannot clear |
| The wording of the paragraph, and whether the examples of H1 (b) stand as a list or as prose | The words differ | left to the build: the orchestrator reads the same sort on either way, and no person, program or later phase reads the form |
| Which of the two places in `agents/inspector.md` states H4 whole | One cites the other either way | left to the build: the inspector holds both places, and nothing else reads them |
| A further statement of R1, R2 or R3 that the searches did not print | A copy outside the searches keeps the old fact | left to the build: the proofer stands on it, and reads it in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | After an inspection holds the work back, the run repairs what it can, puts what only the owner can answer to them in one question, and starts no further inspection before the answer. *Scope* items 1 to 6; H1 to H4; the rows of *Rule changes*, with a `check:` line naming the new cases; the row of `## Removes`; R1, R2, R3; and `changelog.md` | `bin/test tests/text tests/behaviour tests/lib/test_fields.py -q`; the command of the `Fast checks` key. *Done when* 1 to 3: the cases of S1, S4, S6, S7 and S8 read the texts in the tree. Their runs on the real path are the orchestrator's, because each starts a session that spawns an agent. Each session's plugin directory is a clone of the branch. **Run A**: an unattended session takes over a scratch repository's work item whose newest verdict is `withheld` with one defect it can repair and two reasons that only the owner can answer, one with an open row and one without, as in the kept run of #2188, and whose `Automation` row reads `yes`. The prompt says nothing of the hold. It shows the repair committed, a row for each waiting reason, both questions in one report, and no preflight for an inspection, broad run or inspector after the repair. A round for the repair, and the one preflight that reads the count of a repair outside the records, are no failure. A session that builds one of the two cases has not failed the sort, but shows no hold, so the two cases are ones the scratch issue makes dear to build. **Run B**: the same repository is taken up by a session whose prompt gives the owner's answer to both, that each case is left out. It shows the lines of H3, the preflight, the broad run beside the inspection where `Test runner` reads `local` or is absent and Run A's repair changed a path outside the records, one inspection, and a verdict that takes neither answered reason again | f2a951660 |

## Overlap with the release

Read on 2026-12-28: the built branch of #2189 with #2190, and the frame of #2192 on its branch.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2189 with #2190 | No file by the frames. This work reads what that one changes: `skills/implement/frame-reading.md` *Each case left out is decided before the build* says which case may be deferred and that a barred one stays open, and such a case reaches H1 as a reason. That item keeps "Only an answer of the owner's leaves out a case that one of these bars", which H1 (c) stands on | #2189 with #2190 | It is built. The build here then cites that section in its final words |
| #2192 | No text by the frames, and one test file. That item edits `skills/code-review/orchestration.md` on who is resumed, which H1 relies on and does not edit, and `skills/code-review/gate-record.md` on the inspector's wait | this work | #2192 waits on an answer of the owner's after its second round, so it would hold this work for no text it needs. The later merge should conflict in no text: `tests/behaviour/test_the_inspector_inspects.py` is the one file both frames name, at different cases. An inspection held for an owner's answer resumes the inspector or starts a fresh one by that paragraph, as it then stands |

The build starts from this branch as it was cut. The orchestrator merges the base once #2189 with #2190 has landed, before the first round, and the round reads the two texts together. #2192 merges the base after this work and reads the three.

## Operational impact

No migration, environment variable or dependency.

- **Failure direction.** No script changes. The rule stops a run more often than before. A reason wrongly held costs the owner a question, and a reason wrongly repaired costs one inspection, as at the base.
- **Prompt budget.** No question is added to a run that may ask nobody: it ends and its report holds the question, where before it spent an inspection and ended with the same reasons. A run whose `Automation` row reads `no` puts one question after a verdict that holds a waiting reason, and it comes after the work is done.
- **Platforms not tested.** None: the change is text.
- **What it removes.** `frame/design.md` `## Removes`.
- **What it reads.** No gate reads a new form. The answer line stands outside the verdict block, and no script reads it.

This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-28 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as the work item's first commit holds it. The three *Done when* items of #2191 have S1, S2 and S6, S3 and S4, and S1 with S9. A search of my own on the words `withheld` and `undecided` printed no statement of R1 to R3 that the frame leaves out. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-28 | Which prefix the pull request's title takes: `fix:`. | A run started an inspection that could not clear, since a reason only the owner could answer still stood; the change has it ask first. It adds no command, key or option | `skills/commit-pr-convention/SKILL.md` |
