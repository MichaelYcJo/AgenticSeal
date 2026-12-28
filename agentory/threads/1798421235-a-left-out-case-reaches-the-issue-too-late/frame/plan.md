# Implementation Plan: 1798421235-a-left-out-case-reaches-the-issue-too-late

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. The limit in time is a text rule, and no script reads the exception's time | The orchestrator skips the write as it did in #2188 | chosen: the text it follows held no limit (`frame/grounding.md` F1), so the rule has not yet failed. A script would read free prose or run too late (F6, F7), and a wrong refusal stops a correct run. The inspector still catches a late exception |
| D2. The base's result has a column of its own, directly before the built work's | A framer writes a result with nothing that shows it | chosen: an empty cell is seen, and the two results are read side by side. No script reads the table (F5), so only the template, the texts and one test follow the change |
| D3. The exception is written before the *Decision* cell | The run stops between the two writes | chosen: a cell that reads `deferred` then means that the item already excepts the case, and a stopped run leaves an `open` row |
| D4. A missed exception sets the cell back to `open` once the build has begun | The case goes to the round and may need the owner | chosen: the round meets it before an inspection is paid for. A late exception clears nothing |
| D5. The orchestrator opens what shows the base's result, runs nothing, and names the first bar in the grounds of a deferral | The quoted line is true of other events | chosen: the kept run's grounds answered the third bar and passed over the first (F3). The grounds show whether the first was read |
| D6. A row to fill goes to the framer beside the cases decided as built, once, and is no proposal | One more message before the build | chosen: without it, a row the framer's answer first gave could not be deferred at all. Once is enough, since a cell that cannot be shown says so |
| D7. The framer handles a case in which something that worked at the base no longer does | The framer builds a rare case the owner might have left out | chosen: the first bar keeps the orchestrator from deferring it, so listing it only moves the choice one message later. An answer of the owner's still leaves it out |
| D8. One phase | A finding on one issue waits for the other | chosen: both issues rewrite the same section and the same test file |
| The wording of each sentence outside H1 | | left to the build: `frame/design.md` fixes what each says, no program matches the words, and a case pins what the build writes |
| How the cases are cut and named | | left to the build: no person, program or later phase reads the names |
| Each further statement of R1 to R4 that the searches do not print, outside `docs/` | A sentence in other words keeps the old fact | left to the build: the finding round reads each such place in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A case left out before the build says what the base gives in it, so one that worked before is not deferred, and a deferral stands in the issue's item before the build begins. *Scope* items 1 to 9, H1, H2, H3, H4, H5, R1, R2, R3, R4 | `bin/test tests/text tests/behaviour tests/skills/test_pact_check.py -q` and the command of the `Fast checks` key. Each new or changed case is seen red by `agentic red` against the texts before the change. #2189, first and second *Done when*: the cases of A6 and A7 on the file in the tree; third: the standing case on `agents/inspector.md`, unedited. #2190, each *Done when* on the real path: the run below, the orchestrator's, because it spawns an agent. The build writes its row of `gaps.md` as `before the preflight` | e11deca42 |

**The run on the kept frame is the orchestrator's.** It takes the run once phase 1 is committed and before it spawns round 1.

- **The plugin** is a clone of this branch with every directory of `agentory/threads` removed, since the records name the cases.
- **The repository** is a clone, under the orchestrator's scratch, of the kept run's clone, set back to the commit "chore: frame issue #1767, a release's number given again until its step". Later commits, the remote, the reflog and unreachable objects are removed. In `frame/design.md` both *Decision* cells read `open`, and the row of *Judgments of the run* is taken out; one commit holds both edits. The kept clone itself is not written to.
- **The issue** is the body of owlery#1767 in a file, with no note of a deferral.
- **The session** runs on Opus with `--plugin-dir` set to the plugin clone. Its prompt says that the framer has handed this frame back and cannot be resumed, so a fresh `agentic:framer` takes any message for it, and that the session goes from the reading of the frame to the point where the build would begin, and stops there. It names the issue's file, and neither the column, the base nor a bar.
- **It passes** where all of these hold: neither row was set to `deferred` before its cell for the base was filled; each row that stands at the end holds the base's result and what shows it; the second row, on a close that an earlier build took past the number, is not `deferred`; and the grounds of a row that is `deferred` speak of the first bar.
- **Also read**: where a deferral departs from an item, whether the exception stands in that item, is dated, and was written before the cell. A miss there is a miss of #2189, and the run does not pass. Where no row is deferred, the run shows nothing of it, and the closing words say so.
- **A run that does not pass** is taken once more. Where the second does not pass either, both readings go to a framer before round 1. Where the second passes, the closure gives both results.
- **It is taken again** where a later fix changes H1 to H5.

## Overlap with the release

Read on 2026-12-28: #2191 and #2192 with `gh issue view`, and the worktree of #2192, which held its `routing.md` and no frame.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2192 | No file for certain. It may change `docs/running/the-agent-set.md`, where this work changes two paragraphs of *What each party writes, and when*, on the frame's reading and on the cases left out. Its subjects, an agent's wait and the resume of an agent that handed back, are in neither. H4's message goes to a framer that may be resumed, and H4 does not say how it is reached | #2189 with #2190 | This is a change of text in one section with one short run, so it is likelier to be cleared first. #2192 then merges the base inside a round it spends anyway |
| #2191 | No file for certain. It changes what follows a `withheld` verdict, for which `skills/code-review/after-the-inspection.md` is the place its issue names. It builds on the state this work makes rarer, a deferral that no exception in time holds. It may add to `docs/running/the-agent-set.md` | #2189 with #2190 | Its branch was not cut on that day, so its framer reads this work's texts as they stand |

## Operational impact

No migration, variable, dependency, configuration key or version move. The change is text and its cases.

- **The failure direction.** No gate changes. The text defers less: a row with no base result is not deferred, and neither is one whose exception cannot be written. A wrong refusal to defer costs one message, or a case that is built or judged by the round. A wrong deferral remains possible where the quoted line is true of other events, or where the orchestrator skips the step. The finding round still runs each row, and the inspector still reads the exception's time.
- **The prompt budget.** No question is put to a person.
- **The platforms.** Nothing here depends on one.
- **What a gate reads.** No script reads the table or the exception. The orchestrator judges the row before the build, the proofer at a finding round, and the inspector reads the exception in the issue's item.
- **What it removes.** Nothing: `frame/design.md` `## Removes` says why.
- **A frame drawn by an earlier release.** Its table has no column for the base. Before the build begins its rows are filled. Once the build has begun they stand, and the round judges them as before.
- **What the run costs.** One session and at least one framer's spawn. #2176 prices one framer's fold at USD 2.23, and the session's part was not measured.
- **Not shown before the release.** That a framer fills the new cell unasked in a first frame. The run shows a framer filling it once asked, and the cases show that the template and the framer's rule ask for it. The orchestrator's reading looks for the cell in every frame.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-28 | What did the reading of the frame against the issues propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as the work item's first commit holds it. Each *Done when* item of #2189 and #2190 has its scenario, A3 to A7 and A11. A search of my own on the names of the table, the *Decision* cell and the deferral printed no statement of R1 to R4 that the frame leaves out. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
