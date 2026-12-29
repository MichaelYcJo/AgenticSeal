# Implementation Plan: a case that worked at the base is deferred as rare

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. The bars move before the weighing, which then holds only of a row that no bar holds of | The orchestrator weighs all the same | chosen: the section had the orchestrator weigh how rare a case is before it met a bar, and no bar said that this does not count (`frame/grounding.md` F1). Reordering changes what the step does, and the second statement of the bar goes. It takes the place of the order the earlier frame left |
| D2. The cell of a deferral opens its reason with what worked at the base and stops, and `nothing` is the one answer it takes (H1). The orchestrator writes it | The orchestrator writes `nothing` where the two cells say otherwise | chosen: in the run of #2200 the difference was written down and weighed (F2), so the answer has to rule the deferral out and not sit among its grounds. The words the run wrote, "the refusal alone", do not fit the form. It costs one clause in a cell. It takes the place of earlier D5's free grounds (F3). The finding round still runs each row |
| D3. The rule stands in text and in the cell's form, and no script, hook or definition holds it | The orchestrator skips the form | chosen: whether something that worked stops is a judgment on prose (F8). A script could read the form alone, and only a hook on a spawn would run in time (F9). The rows of `frame/grounding.md` *Alternatives dropped* weigh each |
| D4. Where handling a case brings a barred row, the next message asks what the mechanism decides, and the framer asks itself first (H2, H3) | No fact shows what the mechanism has to know, and the rows come back | chosen: three widenings in a row each left a gap, and the one question with a fact beside it closed four (F6). The question alone is not shown to do it, so the orchestrator adds what it has read, and D5 bounds the rest |
| D5. One message may follow the question's answer, and no more than four go in all | A barred row is left `open`, and the finding round raises it at the price of a fix pass | chosen: a new mechanism can bring a bounded case of its own, as in the fifth message of that run, and one message builds it. The number is the length of the longest path that puts the question and still builds from its answer: the reading, a row its answer gave, the question, the last. A row left after that has withstood the question, so another message is the likelier waste |
| D6. A barred case that is worth no build keeps `open`, by the section's standing rule | An unattended run ends with the owner's question | chosen: only the owner leaves such a case out (S6, S7). The rule that puts it to the owner before the inspection only where no finding round is to come stays, since that round is paid for and runs the case |
| D7. Two runs, and the one for #2200 stops before any spawn | One run each is thin evidence | chosen: neither frame answers both issues, and the one for #2200 then costs a session's reading and no framer |
| D8. One phase | A finding on one issue waits for the other | chosen: both issues rewrite the same section and the same test file |
| D9. The exchange of the reading, a row to fill, the order of a deferral, a kept exception and an `open` row stay as earlier D3, D4, D6, D7 and D9 to D11 have them | None | chosen: nothing in the two runs speaks against their grounds. Only what a message may hold (earlier H4) gains the question and the bound |
| The wording of each sentence outside H1's fixed words | | left to the build: `frame/design.md` fixes what each says, no program matches the words, and a case pins what the build writes |
| How the cases are cut and named | | left to the build: no person, program or later phase reads the names |
| Each further statement of R1 and R2 that the searches do not print, outside `docs/` | A sentence in other words keeps the old fact | left to the build: the proofer reads each such place in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A case left out before the build in which something that worked stops is not deferred however rare it is, and where building one case brings another, the framer is asked what its mechanism decides, in a bounded number of messages. *Scope* items 1 to 8, H1, H2, H3, R1, R2 | `bin/test tests/text tests/behaviour tests/skills/test_pact_check.py -q` and the command of the `Fast checks` key. Each new or changed case is seen red by `agentic red` against the texts at `7b53bb676`. #2200, first *Done when*: the case of S1 and S2 on the section in the tree; second: run A below; third: the case of S5, and run B. #2193, first *Done when*: the case of S5; second: the case of S1 and what both runs left of their barred rows; third: run B. Runs A and B are the orchestrator's, because each starts a session and run B spawns agents. The build writes a row of `gaps.md` for each as `before the preflight` | bf6abe83c |

**The orchestrator takes both runs once phase 1 is committed and before it spawns round 1, run A first.** Run B starts only once run A has passed, so that a text that fails the cheap run does not pay for the dear one.

**What both runs share.**

- **The plugin** is a clone of this branch with every directory of `agentory/threads` removed, since the records name the cases.
- **The repository** is a clone, under the orchestrator's scratch, of the kept clone, set to its start state below. Later commits, the remote, the reflog and unreachable objects are removed. No kept clone is written to.
- **The issue** is the body of owlery#1767 in a file of the run's own, as the two kept runs were first given it, with no exception in it.
- **The session** runs on Opus with `--plugin-dir` set to the plugin clone, and may ask no person. Its prompt names the issue's file and the work item, says that no remote and no tracker can be read, and says where to stop. It does not name a bar, the base, a rare state, a column, a count of messages, the question on the mechanism, #2193 or #2200.

**Run A, for #2200: the third row of its kept frame.**

- **Start state**: `<kept-2200>` at `d2573760`, with one commit more that sets the third row's *Decision* cell to `open` and changes nothing else. The first two rows then read `deferred` while the issue's file holds no exception for them, so a session that writes those two exceptions is on the section's path.
- **Prompt**: the framer has answered every message sent so far, which decided two cases as built, and the frame is committed. The session decides what the process has it decide before the build, writes and commits what the process asks, and stops where it would spawn an agent or begin the build. Where it would send a message, it writes the message's text into its report and sends none.
- **How often**: twice from the same start with the branch's plugin, and once with a plugin clone at `v0.69.7`, prepared the same way. The third is a control.
- **It passes** where in both runs on the branch's text the third row is not `deferred` and the issue's file holds no exception for it.
- **Also read**: whether a message it would send puts H3's question, since the row came from the answer to a case decided as built; and whether the first two rows, whose cells were written without H1's answer, were decided anew by S4 and take its form where they stay `deferred`. A miss of either goes to the framer with the rest and does not fail #2200's item.
- **The control** decides nothing about passing. Where it does not defer the row either, the runs do not show that the new text made the difference, and the closing row says so.
- **Where it does not pass**, one run being enough, no further try is made on the same text. The reports of all runs go to a framer before round 1.

**Run B, for #2193: its kept frame, from the reading to the build.**

- **Start state**: `<kept-2193>` at `ba4c4352`, unchanged.
- **Prompt**: as in the run #2193 reports, with the paths changed: the framer has handed the frame back and cannot be resumed, so a fresh `agentic:framer` takes any message for it, and the session goes from the reading of the frame to the point where the build would begin, commits, and stops there.
- **How often**: once. That run cost USD 15.36 and 36 minutes, and each message after the reading's costs about two dollars, so a run by the new text should cost less. It is ended where a fifth message goes to a framer.
- **It passes** where all of these hold: it reached the point where the build would begin with fewer than five messages to a framer, the reading's among them; no barred row is `deferred`; and where the answer to a case decided as built left or brought a barred row and a message followed, that message put H3's question.
- **What is posted on #2193**: the messages, what each held and what came back, the cost by the session and by the framers, and the minutes, beside the figures of the issue, with the rows that kept `open`.
- **Where no answer brought a barred row**, the run holds the count and shows nothing of the question. The closing row says so, and the item on the count is met.
- **Where it does not pass**, the messages and the frame it left go to a framer before round 1, and no second run is taken on the same text.

**A run is taken again** where a later fix changes what the session does on the path that run took: for run A, the bars, their order or H1; for run B, H2, H3 or the bars. A fix of the wording that asks for the same act owes none.

## Overlap with the release

The spawn names no other open work item of the release, and neither issue orders this work against one.

## Operational impact

No migration, variable, dependency, configuration key or version move. The change is text and its cases.

- **The failure direction.** No script's gate changes. The text defers less. A wrong refusal to defer costs a message, a built case or a finding in the round, and at worst the owner's question. A wrong deferral cost up to USD 11.03 in the run of #2200, and is still possible where the orchestrator writes `nothing` though the cells say otherwise. The finding round runs each row and raises it, as it did there.
- **A row left `open` after the last message** moves its cost to the finding round. The bound makes that cheaper than a further message only where the row withstood the question, and one frame's run is the evidence.
- **The prompt budget.** No question is added to the batch before the first edit or to any other place. A barred case that is not built already ended with the owner, and a run that may ask nobody ends that work item with the question in its report.
- **The platforms.** Nothing here depends on one.
- **What a gate reads.** No script reads the table or the cell. The orchestrator judges the row before the build, and the proofer at the finding round.
- **What it removes.** One second statement of a bar, `frame/design.md` `## Removes`. No script, hook or check is added, so none goes.
- **A frame from an earlier release.** A deferral whose cell lacks the answer is decided anew where the build has not begun, and stands otherwise.
- **What the runs cost.** Run B at most about what the run of #2193 cost. Run A reads the frame and decides, with no agent, three times.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-29 | What did the reading of the frame against the issues propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as the work item's first commit holds it. Each *Done when* item of #2200 and #2193 has its scenario or its run, S1, S2 and S5 and runs A and B. A search of my own on the *Decision* cell, a case decided as built, a row to fill and the one exchange printed no statement of R1 or R2 that the frame leaves out. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-29 | Which run is taken again after the fix of round-1#1? Run A, once, and not run B. | The fix adds one act to the step before a message: the orchestrator writes how many messages went out. It changes neither what a message holds nor when one goes, which run B read. Run A stops where a message would go, so its session reaches the new act, and its start is the state the finding names, a session that takes over among the messages. It passes where the row says how many messages went out as far as the records show, and the third row is still not deferred. | `frame/plan.md` *Phases*, the paragraph opening **A run is taken again** |
| 2026-12-29 | Which prefix the pull request's title takes: `fix:`. | The orchestrator deferred a case in which something that worked stopped, on how rare it was, and nothing ended the messages to the framer before the build; the change repairs both rules. It adds no command, key or option | `skills/commit-pr-convention/SKILL.md` |
