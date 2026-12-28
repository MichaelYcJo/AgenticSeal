# Grounding: 1798421235-a-left-out-case-reaches-the-issue-too-late

*The kept run* is the run of owlery#1767 with 0.69.6 that #2188 reports. Its records are the work item `agentory/threads/1798310492-a-release-number-can-be-given-again-until-its-step/` of the clone the run was kept in, and `<kept>` is that clone. *The kept frame* is the frame as the clone's commit "chore: frame issue #1767, a release's number given again until its step" holds it.

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate only on a fact it reads exactly. `frame/plan.md` D1 and D2 stand on it |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A mechanism is judged by what it does when it is wrong and by what it removes. `frame/plan.md` D1 and *Operational impact* answer it |
| `agents/inspector.md` *Job* | An exception counts where it stands in the item and its time is before the branch's first commit outside `agentory/`. H5's limit, the start of the build, is never later than that commit |
| `docs/running/the-agent-set.md` *What each party writes, and when* | The framer rejects no case decided as built, and one exchange bounds the proposals alone. H4 gives a row to fill the same place |

## Facts

- **F1. What produces #2189's symptom.** `skills/implement/frame-reading.md` *Each case left out is decided before the build* gives the time limit for the decision in its first sentence, and has the orchestrator "also" rewrite the item, with no limit and no word on what a later exception costs. The limit stands in `agents/inspector.md` alone.
- **F2. The kept run's order.** `executed`, `git -C <kept> log --reverse --format='%h %cI %s'` over the run's commits: the frame's commit is of 2026-12-27T03:48:56+09:00 and holds both rows already `deferred`, and the first commit outside `agentory/` is of 03:58:37+09:00. The kept `inspection.md` dates the exception 04:22 and says that the issue's item states none, since it stood under the issue.
- **F3. What produces #2190's symptom.** `executed`, `git -C <kept> show <the frame's commit>:<item>/frame/design.md`: neither row of the table says what the base gives. The second says that the new code takes a second number and does not say that the base refuses one. Its grounds are that only a move back to an earlier build leads there, which is the exception of the third bar and not of the first.
- **F4. The base's result could have been read.** The kept `trail/rounds/round-1.md` *Probes* gives it: the base answered that a release takes one word. The kept frame's *R1* already quotes the line of the base that refuses it.
- **F5. No script reads the table.** `executed`, `git grep -l -E "Cases left out|What the tree gives in it" -- '*.py' '*.json' '*.yml' '*.sh' evals lib hooks skills .github ':!agentory/threads'` prints five documents under `skills/` and one test. The test, `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, pins the template's header as one string and two sentences that count the cells by their ordinals.
- **F6. The exception is prose with no form.** No text gives its spelling, and it stands in an issue body, reached through `gh`, or in a file whose place only the session's prompt names.
- **F7. The preflight runs after the build.** `skills/code-review/preflight.md` places it once no round is to follow, when an exception can no longer be in time.
- **F8. The limits the tree holds.** `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` holds a supporting file under `skills/` to 30,000 bytes. `executed`, `wc -c` at the commit read: `skills/implement/framing.md` 23,547 and `skills/implement/frame-reading.md` 11,302. `docs/running/the-agent-set.md` holds 34,428 bytes under a ceiling of 25,000 tokens. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of 15 words two files share.
- **F9. #2176 weighed the deferral's place.** The work item `1798276100-a-frames-as-today-passes-a-regression`, read at `v0.69.5`, dropped the inspector opening the *Decision* cell, and an exception that counts whenever it was written. Neither is argued again here.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The preflight compares the exception's time with the branch's first commit outside `agentory/` | It refuses when the time can no longer be met, and reads a sentence as an exception by guessing | F6, F7. It would save the inspection that withholds and not the late exception, and the inspector already reads the same fact |
| A hook on the first build spawn that refuses while a cell reads `deferred` and the item holds no exception | A deferral that departs from no item owes none, so a correct spawn is refused | Whether a case departs from an item is a judgment. A session that builds itself makes no such spawn, as in the kept run |
| GitHub's edit history of the body, read for an edit before the build | An edit in time that wrote something else passes, and a session with no tracker has no history | The time is exact and the meaning of the edit is not |
| A second time in the *Decision* cell, for the exception | The orchestrator writes a time for a write it did not make | It is an agent's word on the act that was missed. H5's order gives the cell that meaning with no field |
| The *Decision* cell first, then the exception | A run that stops between them leaves a cell that reads `deferred` with nothing in the issue | It is the state of F2. The other order leaves a row that reads `open`, which is decided again |
| The orchestrator opens `agents/inspector.md` at this step | It reads a whole definition for one sentence | The section says what a later exception costs |
| The inspector takes a later exception | A verdict or a finding brings the exception that clears it | #2189 asks that the rule stays |
| The base's result inside the cell on what the built work gives | A row that gives one of the two looks filled | F3: the row that caused the issue was full and silent on the base. A cell of its own is seen empty |
| The column at the table's end, before *Decision* | The two results that are compared stand three cells apart | The ordinals change either way |
| A check that refuses an empty cell | A cell with a wrong or an unshown result passes, and the check needs the table's form read | The orchestrator opens every row anyway before it decides |
| The orchestrator or the round runs each row at both versions | Each left-out case costs a run | The issue asks for a decision without a run, and the round's rule stands |
| A missing base result as a proposal of the reading | The framer rejects it and the row cannot be decided | The issue has the framer fill it |
| A finding for a row deferred with no base result | A frame of an earlier release brings findings on its form | The round judges what the case gives |
