# Phase 2: 1797814042-a-fact-stands-in-one-record

## What this phase found

In the commands below, `<scratch>` is the crafter's scratch directory.

**The frame holds for this phase**, as `frame/design.md` H2, *Scope* items 7 and 8 and operations 13 to 15 of `## Rule changes` state it, judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*. Each of the three operations' `to` stands in its document as the design writes it: the records arm's run in the clone below prints a line for operations 16 to 19 and none for 13 to 15.

**Gaps of the frame filled**, each read by the proofer of the round that reads this phase:

- **What the inspector and the round read in place of the memo row of a person.** *Scope* items 7 and 8 take the opening out of `agents/inspector.md` step 4 and `skills/code-review/SKILL.md` *A promise is read four ways*, and name no sentence that says what they read instead. I wrote one for each. Step 4 says a person's item is no row of the memo, that it stands in the row of `frame/questions.md` whose `Who can answer` cell reads `a person`, and that a promise whose run is a person's and that no such row holds is a `withheld` reason naming the promise. The round's paragraph says it reads that such a row holds the run and that the memo holds none beside it. Step 4's kinds of open row go from four to three, and its ordinals change with them (`The first kind`, `The second`, `The third`).
- **Where the closing of an older memo's person row is stated.** H2 says the orchestrator closes such a row `` recorded in `frame/questions.md` `` and names no home for the sentence. I took one paragraph of `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*, **A person's item is a row of `frame/questions.md`, and no row of the memo.**, which also states that the records arm refuses a cell opening `a person`. `skills/code-review/gate-to-pull-request.md` and `skills/implement/before-the-preflight.md` state the closing where each repairs or closes a row.
- **The crafter's and the fix pass's hand-back of a person's run.** With no memo row, a run given to a person goes back `unverified` in the hand-back naming the row of `frame/questions.md` and the person, and no row of `gaps.md` is written beside it. I wrote that into step 7 of `agents/crafter.md` and into `skills/implement/fix-pass.md`.

**Test files the frame's *Scope* items 7 and 13 do not list.** `tests/behaviour/test_the_inspector_inspects.py` pins step 4's ordinals and holds the `Removes` sentence about a person's row, so its pins and one docstring changed. `tests/text/test_the_memo_form_gives_the_answerer_openings.py` listed `ANSWERER.PERSON` among the openings the round's paragraph spells, so the member went. `tests/text/test_review_axes.py` carries a docstring on the paragraph the round reads, which names a person's row of the memo, so it was reworded. In `tests/skills/test_gate_records.py` I removed, beside the cases `## Removes` lists, the constants `ROW_AD3300BD`, `QUESTIONS_AD3300BD`, `QUESTIONS_A0ECED7D`, `ROWS_502E1E89` and `QUESTIONS_502E1E89` and the helpers `questions_of`, `QUESTIONS_HEAD` and `question`, which nothing read once those cases went. `ROW_A0ECED7D` stays, since the new S8 case reads it. The person member of `test_accepts_each_row_that_may_stand` went with the same resolution.

**A statement HEAD contradicts in a frame line the builder does not write.** The *Verified by* cell of phase 2 says that after the row is closed `` recorded in `frame/questions.md` `` the records arm's run is read for exit 0. At this phase's commit that run exits 1: the four lines it prints are the `to` of operations 16 to 19, which phase 3 writes into the policy root, and none names the memo (`<scratch>/s8-closed.txt`). The orchestrator rewrites the cell in place to read for no line naming the row. *Scope* item 7 lists the cases of two test files and the policy documents, and the three files above stand beside them; the orchestrator rewrites the item in place.

**Decision: a person's item has no row in the memo, and the arm reads no `frame/questions.md`.** `READERS` of `skills/verify/scripts/gate_records.py` loses `lib/questions.py` and `lib/body_quotes.py`, which only the person resolution loaded. Grounds: H2 has `frame/questions.md` hold a person's item alone, and no opening names a row of it, so the arm has no coordinate to resolve there. Judged against `frame/design.md` H2 and `## Removes`.

**Seen red.** The new and changed cases of the commit `bb6d0a781`, shown red with the 14 paths of the code commit as `477132a60` holds them and green at HEAD. Three of the new members, the refusals of `a person, Q1` and `a person, Q12: ...` and the case that the refusal sentence names no person opening, and the S8 case of `tests/skills/test_gate_records.py`, failed at the old code. The members `a person` and `a person:` were refused before the change as well, so they pin nothing the change adds and stay as S8's members.

```
bin/agentic red --from 477132a60 --tests "bin/test tests/lib/test_answerer.py tests/skills/test_gate_records.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_memo_form_gives_the_answerer_openings.py tests/text/test_review_axes.py -q -p no:xdist" <paths>
agentic red: red (exit 1 with the paths as 477132a60 holds them, exit 0 at HEAD b4607275e; 0 of 14 paths did not stand at 477132a60, and 0 files of HEAD's were taken out; 10.0s)
```

`<paths>` is the 14 files `git diff --name-only 477132a60 b4607275e` printed. Seven cases failed in that run: three of `tests/lib/test_answerer.py`, the S8 case of `tests/skills/test_gate_records.py`, and three of `tests/behaviour/test_the_inspector_inspects.py` on step 4's ordinals and the new sentences. The case that the closed row `` recorded in `frame/questions.md` `` passes was not shown red: it passed at the old code too, since a closed row's path was read the same way before, and it stays as S8's case of the closing.

**Seam broken, and the unit that changed.** The phase adds no unit that adds behaviour; it narrows `lib/answerer.py#OPENINGS` and `skills/verify/scripts/gate_records.py#Coordinates.__call__`, so each was broken once, after the commit `bb6d0a781`.

```
bin/agentic mutate lib/answerer.py --replace 'OPENINGS = (LATER_ACT,' 'OPENINGS = ("a person", LATER_ACT,' --tests "bin/test tests/lib/test_answerer.py tests/skills/test_gate_records.py -q -p no:xdist -x" --out <scratch>/mutants-answerer
1 failed, 12 passed in 0.04s
```

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace '        if found.opening == a.LATER_ACT:' '        if found.opening == a.LATER_ACT and False:' --tests "bin/test tests/skills/test_gate_records.py -q -p no:xdist -x" --out <scratch>/mutants-records
1 failed, 14 passed in 0.20s
```

**Commands of the phase's *Verified by* cell, run at `bb6d0a781`, and their results.** `bin/test tests/lib/test_answerer.py tests/skills/test_gate_records.py -q` ended `129 passed`, exit 0. `bin/test tests/text tests/behaviour -q` ended `2311 passed, 25 skipped, 1 warning`, exit 0. The `git grep --no-color --no-line-number -F 'a person, Q' -- . ':!agentory/threads' ':!tests'` of the cell printed nothing and exited 1. The command of the `Fast checks` key ended exit 0; `agentic rules --check` printed `agentic rules: not read: skills/agent-contract/SKILL.md:343 ...` for a line this phase did not touch, and `all 233 check lines in 83 rule files hold`.

**The run on the real path, for S8.** A clone of the checkout made with `git clone --no-local` under `<scratch>`, checked out at `bb6d0a781`. In the clone this work item's `gaps.md` had its third row, the orchestrator's `before the preflight` row, replaced by an open row whose cell opens `a person, Q1: the owner`, so that no other refusal of the memo stood in the way. Then `python3 skills/verify/scripts/gate_records.py --base 7616bad68` ran in the clone. It exited 1 and printed `gaps.md:9: the `Who must answer` cell of this open row opens with none of the openings ...`, naming the row's line, and lines for operations 16 to 19 of `frame/design.md`. After the row was closed `` recorded in `frame/questions.md` `` in the clone, the same run printed no line for the memo and the four lines for operations 16 to 19, and exited 1. The exit 0 the cell asks for waits on phase 3, which writes those four operations into the policy root. The base `7616bad68` is the commit the frame was read at (`frame/design.md` *Grounding*), taken for the release branch's commit, which the clone did not need to fetch.
