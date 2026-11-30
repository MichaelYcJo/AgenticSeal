# Phase 2: 1796016328-stops-only-for-what-leaves-the-machine

## What this phase found

**The frame holds against the tree at `c480b2856` for *Scope* items 7 to 11.** Phase 1 moved the line numbers `frame/plan.md` *Technical context* gives for `skills/implement/orchestration.md` at `ce27e958e`, and moved no passage. *What the answer writes*, the paragraph on a person's eye and the *Automation* bullet stood at lines 329 to 335, 479 to 491 and 503 to 506. `git diff ce27e958e c480b2856 -- skills/implement/routing-question.md` changed row 2 of question 1 alone, so question 1's `agentic` row, box 1 and *What each answer writes* stood as the frame read them. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**The two lines phase 1 handed on.** Box 1's checked cell at `skills/implement/routing-question.md:100` said the run "stops only for what only you can decide"; *Scope* item 7 rewrote it. `skills/implement/orchestration.md:298` says that under `Automation` `yes` nobody is there to lift a rule with no source. It stands: under `docs/running/the-run.md` *The run* at HEAD, a run whose row reads `yes` asks the person nothing after the batch.

**Seen red** (executed).

- The S6 case, `test_agentic_writes_automation_yes_and_is_offered_no_no`, ran before either document changed. Neither section it reads changed between `ce27e958e` and `c480b2856`, so it ran against the text of `ce27e958e`. It failed on `assert no not in bullet`, with the bullet's "`no` where the item reaches outside the repository" in the message.
- Each guard of the case was then broken alone at `a8f0327cb` with `agentic mutate`, `--tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist -k agentic_writes_automation_yes"`, and each printed `red` on its own line. The bullet given `` `no` where the item reaches outside the repository `` failed at `assert no not in bullet`. The bullet with its `` `yes` `` replaced failed at `assert yes in bullet`. The `agentic` paragraph of *What each answer writes* writing `` `Automation` = `no` `` in place of `` `yes` `` failed at `assert row + yes in agentic[0]`. That paragraph given a second clause, "or `Automation` = `no` where it judges so", failed at `assert row + no not in agentic[0]`.

**Decision: *What each answer writes* gives `agentic` a paragraph of its own, which opens with what it writes.** At `ce27e958e` the sentence on `agentic` shared its paragraph with `complete`'s, which holds `` `Automation` = `yes` ``. A case that read the paragraph naming `agentic` passed against the old text, so it would pin nothing (`skills/agent-contract/SKILL.md` rule 15). The case reads the paragraph that opens with **Under `agentic`**.

**Decision: the *Automation* bullet does not name `no`.** It says `yes` for every item, gives #1675's ground, and names box 1 by its coordinate as the person's way to a run that may stop to ask. The `no` half is stated once, in the paragraph of *What the answer writes* that opens **Each answer is written without backticks**. So the S6 case can hold that the bullet offers no `no`. Judged against `skills/core/SKILL.md` *The rule a mechanism is kept against*, a fact has one source.

**Departure: box 1's checked cell says the decisions stand at the top of the pull request "where one opens".** *Scope* item 7 gives the cell as the decisions standing at the top of the pull request. Box 1 is answered under `manual` beside box 4, and a person who leaves box 4 unchecked gets no pull request. The cell without the clause reads as false for that person. Judged against `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다*. Where such a run leaves its defaults is the orchestrator's judgment of 2026-11-30 in `frame/plan.md` *Judgments of the run*, which the framer folded into design D4 and D5, and a commit after this record's first version builds it in `docs/running/the-run.md` *The run*, both READMEs and `changelog.md`.

**Departure: the changelog fragment's `### Process changes` table holds two rows.** *Scope* item 11 names a row for the rule of item 1. The second row is the change #1675 made: under `agentic` the orchestrator writes `yes` for every item. `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* asks for one row per change, and #1675 is a change to the way of working of its own.

**The keep file.** Phase 2 added, changed and removed no line in `frame/keep-2.txt`.

**What the phase ran** (executed, at `e19b0eac3`).

- `bin/test tests/behaviour/test_waiver_decided_at_start.py -q`: 26 passed.
- `bin/test tests/text tests/behaviour -q`: 894 passed, 10 skipped, 1 warning. The warning names `skills/code-review/SKILL.md:262`, which this phase did not change.
- *Command P2* printed nothing and exited 0. At `c480b2856` it printed five lines opening with `<`, so it can fail.
- `uvx ruff check` and `uvx ruff format --check` on `tests/behaviour/test_waiver_decided_at_start.py`, the one Python file the phase changed, exited 0. They ran at `a8f0327cb`, and `e19b0eac3` changed no Python file.
- At `a8f0327cb`: `bin/test tests/skills/test_passages.py tests/test_censuses.py tests/skills/test_rules.py -q`, 314 passed. `git grep -l` over `tests/` for the names of the changed paths printed these among files that only write a `README.md` into a fixture, so the list is a sample. `bin/agentic rules --check` and `bin/agentic layout --pairs` exited 0, and the pairs listing names no pair in `tests/behaviour/test_waiver_decided_at_start.py`.
