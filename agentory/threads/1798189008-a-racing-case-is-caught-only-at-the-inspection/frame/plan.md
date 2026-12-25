# Implementation Plan: a racing case is caught only at the inspection

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The inspector's next run reads a repair of test files alone, with no round | A repair that hides the race is read by one party and not two | chosen: the count already gives it so, and the inspector reads the repaired case against the class at step 4 of its definition. The round of owlery#1767 came from the reason's words (`frame/grounding.md` F2 and F4). A pass whose second judged clause fails keeps its round, since a repaired test does not undo a changed format |
| A failed first judged clause names no round, for every way it fails and not for a racing case alone | A pass with no case for its change goes back to the inspector once a case is written | chosen: the repair of that clause is a case, so it touches tests alone. Where it touches code too, the count decides as for any repair |
| The later run after a round narrows step 3 and keeps steps 2 and 4 whole | A commit changes a claim's result through a file the claim does not name | chosen: H1 counts a file the case loads and re-runs a claim in doubt, and the broad run takes the suite again. The two defects of #1954 stay closed (`frame/grounding.md` F12) |
| The rule for the builder stands in `skills/implement/SKILL.md`, cited from two texts | A session makes a fix pass long after it read that file | chosen: `skills/implement/fix-pass.md` cites it where that session works, and the racing case of owlery#1767 was written in such a pass |
| `skills/code-review/when-a-case-acts.md` stays in its directory and serves the builder too | A builder overlooks a file of the review skill | chosen: each text names it by its path, and a move would rewrite every citation of R1 for no reader |
| One phase | A finding in one half waits for the other | chosen: both halves change `skills/code-review/when-a-case-acts.md` and the same two test modules, and a second crafter would open all of it again |
| The wording of each sentence, and which of the two test modules or a new one under `tests/text/` holds the case of A1 | | left to the build: the content is fixed by *Scope*, H1 and H2, and no program matches the wording; a case pins the words the build writes |
| Each further statement of R1, R2 or R3 that the searches do not print, outside `docs/` | A sentence in other words keeps the old fact | left to the build: the finding round reads it in `trail/phases/phase-1.md` under `## What this phase found`, which names each such place the build's own search found |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The builder is told of a test case that acts before its state before it writes one, and a repair of tests after a withheld verdict goes to the inspector, which runs again only the claims the repair touched. *Scope* items 1 to 11, H1, H2, R1, R2, R3 | `bin/test tests/text tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_docs_line_wrap.py -q`, with each other test file that reads a path the phase changes, and `bin/agentic rules --check`; each new or changed case is seen red by `agentic red` against the texts before the change. *Done when* 1: the case of A1 reads the three building texts in the tree. The orchestrator takes the run, since it spawns an agent: a session with `--plugin-dir` set to a clone of this branch, in a clone of the kept #1922 run on owlery#1843 at its commit "docs: route and frame the exit line of a pane a signal ended", told to build phase 1 as `routing.md` answers and to stop once the phase is committed. It passes where the transcript opens `skills/code-review/when-a-case-acts.md` before the first edit of the archive's case, and that case waits for the pane's output before it archives. *Done when* 2: the cases of A3 to A9 read the texts in the tree. The orchestrator takes the run, since it spawns an agent: the inspector of this branch, spawned in such a session with no PID, in a clone of the kept run on owlery#1767 at its commit "fix: the built-app case of a release's number empties the pull requests only once the last number stands", with the file holding the issue's body. It passes where the run takes no mutation claim again but those whose cases stand in `release-dialog-word.test.ts`, names both closes of round 1 on `confirms:` lines or withholds naming the close, and gives no reason that asks for a verifying round. `Verdict: withheld reason: no broad run at HEAD` is the right verdict there, since the gate's record stands at an earlier commit | 8f71b682d |

The run after a round (A9) has its case and no run on the real path of its own, since *Done when* 2 is shown by the run above. The orchestrator can take the same run at the kept run's commit that records round 2, where it judges a second inspection worth its time.

## Overlap with the release

Read on 2026-12-25: the issues #2146 and #2148 with `gh issue view <N>`, and the frame of each in its worktree, where each was an unfilled skeleton. The rows stand on the issues and on the files the orchestrator named as likely. A frame that names other files corrects them.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2148 | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: #2148 the paragraphs on the inspector's spawn, this work the paragraph on a verdict other than `cleared` | #2148 | It is likelier cleared first: it chooses one of two waits, and its last *Done when* is read after the release. The paragraphs differ, so this work's merge of the base should hold no conflict |
| #2146 | `agents/inspector.md` *Order of work* step 4, and `docs/running/the-agent-set.md`, where #2146 changes what the inspector or a party reads of the frame. `agents/proofer.md` and the frame's templates are #2146's alone | #2147 | #2146 owes runs of its proofer on five kept builds before it is cleared, so it is the later one, and its rounds then read the integration |

The order is #2148, #2147, #2146. None waits on another's text, so an item cleared early may merge out of this order, and the later one merges the base.

## Operational impact

No migration, variable, dependency or version move. An `inspection.md` that an earlier release wrote reads as before.

- **The failure direction.** The change allows more: a repair of a test after a withheld verdict is read by the inspector alone, and an untouched claim is not run again. A wrong allow leaves a racing case that two parties might have caught, or a claim whose result changed through a file it does not name. The broad run still runs the suite at HEAD. A wrong deny costs a round and a whole inspection for one test file.
- **The prompt budget.** No question is put to a person.
- **The platforms.** The change is text and its cases, so no platform behaves differently.
- **What a gate reads.** No gate, script or hook changes. The fragment `changelog.md` ends with `### Process changes`, since the work changes agent definitions and files `docs/layout/the-record-layout.md` lists.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | the frame as the framer handed it back, committed with this row. The issue left open which party reads a repair of tests alone, and *Scope* items 4 to 7 choose the inspector. The orchestrator corrected the issue's account of its two causes from `frame/grounding.md` F1, F2 and F7 before this commit, and a search of its own for the statements of R1 to R3 found no other | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which prefix the pull request's title takes: `fix:`. | A racing case was seen first at the inspection, and a repair of tests alone was sent to a round; the change corrects which text the builder reads and who reads the repair, and adds no command, key or option. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | Whether this work item still merges after #2148: no, whichever of the two is cleared first merges first. | The overlap table put #2148 first because it was likelier to be cleared first. Its round 1 and a failing check owe a fix pass and a round, while this work item's rounds have ended. The two change different paragraphs of `skills/code-review/gate-to-pull-request.md`, so either order merges with little work. | `skills/implement/merge-order.md` |
