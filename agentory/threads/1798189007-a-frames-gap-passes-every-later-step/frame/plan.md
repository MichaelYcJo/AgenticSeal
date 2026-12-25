# Implementation Plan: 1798189007-a-frames-gap-passes-every-later-step

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. What decides about a case left out is what the target gives in it, and no word of the frame (H4's second paragraph, H5) | A round raises a case the owner knows and accepts | chosen: two of the five gaps were named in the frame and passed on its word (`frame/grounding.md` F1, F2). The issue's body or the owner's quoted answer still passes a case |
| D2. The round lists the cases itself, at stage 1 and before it opens the frame (H4's first paragraph) | The list grows past what the issue covers, and the round spends itself on it | chosen: this is what reaches a row that is narrow without the framer knowing (F3). The cases come from the issue's words and the code the diff touches, and a case is no finding by itself |
| D3. A result that a later act brings is read where that act does not come, by the framer (H2) and by the round (H4's third paragraph) | The text names one shape of a wrong sentence, and another shape passes | chosen: it is this design's answer to the sentence of owlery#1767 that was wrong and not knowingly narrow, and the framer of that work had read the fact that makes it wrong (F3). A wrong sentence of another shape is reached only where its case is among those of D2. The design promises no more |
| D4. The list is a table under `## Scope` of `frame/design.md`, in the template | Each frame writes one more section | chosen: a session that draws a frame starts from the template (F5), a round already reads *Scope* as a record it acts on, and one `agentic section` call prints the table (F11). A case stands there in place of an *Out* item, so the frame says nothing twice |
| D5. The kinds of a case are named in the template and again in H4's first paragraph | The two lists come apart | chosen: the round lists the cases before it opens a frame or its template, and the framer does not open the round's text. A case of the new module holds the four kinds, an input, a state, an order of two events and one of several members, in both files, the fourth in the words each file's own sentence gives it |
| D6. The orchestrator's reading takes the cases of H3 in place of the open question | The reading still proposes nothing | chosen: a case found there costs no round, and the open question proposed nothing on three frames of three (F4). *Judgments of the run* already counts what the reading proposes |
| D7. A harm in a case that no *Done when* item covers is a `should` | The harm ships and waits in an issue | chosen: #2068 decided that a `should` buys no round. The case leaves the run as an issue a person sees, where today it leaves as a sentence of a record |
| D8. The measurement is taken before round 1 and not beside the later runs on the real path | A fix of round 1 changes a measured sentence, and the run is taken again | chosen: a result that sends the design back would make a round spent on it worthless. `agentic close-row --taken-at` closes its row for a run taken before |
| D9. The new cases stand in a module of their own | None | chosen: `tests/text/test_review_axes.py` holds the round's reading, and this subject runs across the template, the framer, the orchestrator and the round |
| How the module cuts and names its cases, and the wording of its docstrings | None | left to the build: no person, program or later phase reads them by their spelling |
| The words of the rule in `docs/running/the-agent-set.md`, beyond its one bold sentence, which states the decision of `## Rule changes` | None | left to the build: H1 to H5 hold what a party acts on, and the document's paragraph gives the grounds that `## Rule changes` names |
| Each further statement of R1 to R4 that the searches of `frame/design.md` do not match, outside the policy root | A sentence left standing says the frame's word settles a case | left to the build: the proofer of the first round stands on it, and reads in `trail/phases/phase-1.md` under `## What this phase found` each such place the build found and rewrote |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A frame lists the cases of the issue it leaves out, and the review round runs them and answers the issue in each case its words cover, so the frame's word no longer passes a gap. *Scope* items 1 to 7; H1, H2, H3, H4, H5; R1, R2, R3, R4 | The suites: `bin/test tests/text tests/behaviour/test_the_frame_is_cut_by_reader.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/behaviour/test_the_inspector_inspects.py tests/evals -q`, and the command of the `Fast checks` key. Each new case is shown red with `agentic red` against the commit before the change. The promise of the first *Done when* item, visible without rereading the frame and a text that says what makes it a finding: the cases of A1 and A5, which run `agentic section` on the template in the tree and read `skills/code-review/SKILL.md` in the tree. The promise of the second *Done when* item, the changed proofer on kept work, A7: the orchestrator's run of H6, because it spawns an agent. The build writes its row of `gaps.md` as `before the preflight` | b766be4e3 |

## Overlap with the release

The spawn names #2147 and #2148 as the release's other open work items. Neither had a committed frame on 2026-12-25, so what follows stands on the issues and on the files the spawn names as likely. #2148 meets no file, rule or check of this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2147 | No file is known to be changed by both. That work changes the building texts and what the inspector reads after a repair of tests, and this one leaves `agents/crafter.md`, `skills/implement/fix-pass.md`, `skills/implement/SKILL.md` and `agents/inspector.md` as they are. The two can meet in `docs/running/the-agent-set.md`, where each may write a rule, and in the check of `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, which reads the texts of both | #2147 | This work runs its measurement before its first round, so it is likely to be cleared later, and the integration then falls into rounds it takes anyway |

#2147 merges before this work. #2148 meets nothing here, so it may merge before or after either.

## Operational impact

- No migration, no new environment variable, no new dependency and no new configuration key. A frame drawn before this work holds no `### Cases left out`, and H4 has a round read its *Scope* and its acceptance rows as in any frame.
- This work item does not carry the release's version move.
- `CONTRIBUTING.md` *What a change to a gate must carry*:
  - Failure direction: no gate, hook or script changes. What changes is guidance, and it has a round raise more. A case raised wrongly costs one judgment and at most a fix pass. A case passed wrongly ships the harm the issue reported. The measurement counts both.
  - Prompt budget: no question is put to a person during a run.
  - Platforms: nothing here depends on one.
  - What it removes: `frame/design.md` `## Removes` says why nothing goes.
  - What it reads: no script reads the new table. The orchestrator reads it at the spawn, and the proofer at stage 2 of a finding round.
- The measurement spawns one proofer for each of five targets, and one more for a target where a gap was missed. It runs on the machine that holds the kept runs.
- What the measurement does not show: the kept frames hold no `### Cases left out`, so it runs the reading of older frames, and it runs no framer. The first frames drawn after the release show whether framers fill the table.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-25 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | the frame as the framer handed it back, committed with this row. The issue calls its direction untested, and `frame/grounding.md` F2 and F3 show which gaps it reaches and which it does not; the first *Done when* item is held by A1 and A5, the second by A7 and H6. Q1 of `frame/questions.md` goes on its default | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-25 | Which targets of H6 are taken again after round 1's finding 1: one, owlery#1767 with a `### Cases left out` that says no case is left out, and none of the five as they stood. | The changed sentence asks for the same reading as before of a frame with no table, and the five kept frames hold none, so their runs would show nothing of the change. What it changes is a frame that has the table and misses a narrow row, which is owlery#1767 with a table added. The one run costs about 3 USD where the five cost 10.46. | `frame/design.md` *The measurement of the changed proofer* |
| 2026-12-25 | Which prefix the pull request's title takes: `fix:`. | A review round passed a case on the frame's word where the issue was not met; the change corrects what the round reads and what the frame lists, and adds no command, key or option. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-25 | What the merge of `release/next` at 9708f4566, which brought #2147, owes: a new dispatch of the repository's CI, no round and no broad run. | `git show --remerge-diff --name-only` on it printed no path, so git's own merge stands. #2147 merged before #2148, which still owed a fix pass; #2148 meets no file of this work, so the order between them changes nothing here. | `skills/code-review/merge-of-the-base.md` |
