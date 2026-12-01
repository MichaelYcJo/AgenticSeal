# Review round 1: 1796076730-a-frame-says-what-it-leaves-to-the-build

```iadd
target: 3b0569f62 against origin/release/next
```

The round reviewed the branch from its merge base `c5f5454fb` to `3b0569f62`, both build phases and the three frame folds, and read `routing.md`, the three frame files, `gaps.md`, `changelog.md`, `pr.md` and both phase records whole at the target. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English. This is the first round, so no earlier round's coordinates were carried. The release branch's `2afb1ea03`, which this branch does not hold, changes `.claude-plugin/plugin.json` alone, and nothing this work writes reads that file.

Each changed paragraph was weighed against the owner's test from the issue's *Rewritten in place, not added to*: no sentence of the changed files contradicts another or points its reader against the guide. Findings 1 and 3 are the two places where it fails in the texts agents act on. Findings 2 and 5 are records that a fold or a decision outran. Finding 4 is the new grader refusing a spelling the plan template itself shows.

## Findings

### 1. The narrowing of a build's fold excepts a handover and a `chosen` row but not a gap, while the framer's gap fold is routed to it and the design's rule change excepts the gap

```iadd
severity: must
location: `skills/implement/orchestration.md:113-122`, `skills/implement/fold-and-reframe.md:75-78`, `tests/text/test_the_rules_have_one_owner.py:420-422`, `tests/text/test_the_rules_have_one_owner.py:1427-1432`
evidence: executed `git grep -n -F -e 'Outside a handover' -e 'except a handover' -e 'except the fold of a gap' -e 'outside a handover and a chosen row' -e 'other fold is written as' 3b0569f62 -- skills/ tests/ agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/`; read `skills/implement/fold-and-reframe.md:19-28`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:110-114`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md:84`
```

Why it matters: a framer folding a gap gets two readings of what its fold may write. `skills/implement/fold-and-reframe.md:19-26` has it answer a gap with a handover, a `chosen` row or a `left to the build` row, which is a row the frame did not hold, and where the answer matches what was built it states what the build took (the plan's own row at `frame/plan.md:34` does). The same file at lines 75-78 then sends every fold other than a unit fold to the paragraph opening **The framer writes a decision's fold** of `skills/implement/orchestration.md`. That paragraph, at lines 118-122, excepts only a handover and a `chosen` row: "Outside a handover and a `chosen` row, a fold whose source is what a fix or a build changed removes the frame sentence HEAD contradicts, or narrows it ... and writes no new account of what was built". A gap's source is what the build filled, so the gap fold falls under that sentence.

The frame reads it the same way. The orchestrator's row at `frame/plan.md:84` says the policy's "only removes or narrows" fails for "the framer's rewrite of a handover or a `chosen` row and its answer to a gap", and the design's first `## Rule changes` operation (`frame/design.md:114`) therefore excepts "the fold of a gap of the frame and the fold of a handover or a `chosen` row". After the settle, the policy will except three kinds of fold while the skill that states the narrowing excepts two. The search above prints the exception in four places. The rule change names the gap, and the orchestration paragraph, the key and comment of rule `33` in `tests/text/test_the_rules_have_one_owner.py`, and the assertion of `test_a_gap_and_a_handover_the_build_could_not_keep_reach_the_framer` do not. The search is a sample under contract rules 12 and 19, since a statement of the exception in other words escapes it.

Phase 2's record says the builder read these files whole for exactly this kind of pair, and its table gives the narrowing as holding "outside them", a handover and a `chosen` row (`trail/phases/phase-2.md:20`). The gap fold, which phase 1 had already written into `skills/implement/fold-and-reframe.md`, is the pair that read missed.

In `skills/implement/orchestration.md`, the paragraph opening **The framer writes a decision's fold**, from line 117:

```markdown
orchestrator sends it to the framer as a decision, and the framer's fold
rewrites it (`skills/implement/fold-and-reframe.md`). A gap of the frame a
builder filled is no frame sentence to remove or narrow: it reaches the
framer as a decision too, and the framer's fold answers it with a row the
frame did not hold, as the same file states. Outside a gap, a handover and
a `chosen` row, a fold whose source is what a fix or a build changed
removes the frame sentence HEAD contradicts, or narrows it to what HEAD
still holds, and writes no new account of what was built, since the code,
```

In `tests/text/test_the_rules_have_one_owner.py`, rule `33`'s comment and key, and the assertion of the decisions' case:

```python
    # #1712 excepts a gap of the frame, a handover and a `chosen` row: a
    # later reader stands on a handover or a `chosen` row, and a gap's fold
    # writes a row the frame did not hold, so the framer's fold writes each.
    "33 a fold whose source is a fix or a build removes or narrows, outside a gap, a handover and a chosen row": (
```

```python
            (
                "the fold",
                fold,
                "Outside a gap, a handover and a `chosen` row, a fold whose source "
                "is what a fix or a build changed",
            ),
```

```iadd
verdict: fixed dc7e4ff8a
answer: The paste-ready fix applied after reading it against design *Scope* item 13 and `## Rule changes`: the paragraph opening **The framer writes a decision's fold** of `skills/implement/orchestration.md` now says a gap a builder filled is no frame sentence to remove or narrow, and excepts a gap, a handover and a `chosen` row from the narrowing; rule `33`'s key and comment and the decisions' case take the gap, and the case gains an assertion on the new sentence, red under `agentic mutate` with either sentence reverted. The evidence's `git grep` run again at `dc7e4ff8a` prints four places, and each stands: `frame/design.md:114` is the rule change the skill now matches; `skills/implement/fold-and-reframe.md:76` sends every other fold to that paragraph, which now excepts the gap fold the same file states at its lines 19-28; `skills/implement/orchestration.md:114` excepts a handover or a `chosen` row from the orchestrator's own fold of a statement a crafter's hand-back names, which a gap, being no frame statement, never was; and the test's lines 1209-1210 hold the guide's second column, another rule. The fix met no gap of the frame.
```

### 2. Design *Scope* item 1 and the changelog state the left-to-the-build rule without the bound phase 1 built, so each still contradicts the guide's next sentence

```iadd
severity: should
location: `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:31`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/changelog.md:3`
evidence: executed `grep -rn -F -e 'none of them breaks on' -e 'no other reader breaks on' -e 'no reader breaks on' -e 'does not already leave' agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/ agents/framer.md skills/implement/SKILL.md templates/records/`; read `agents/framer.md:40-43`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/trail/phases/phase-1.md:7`
```

Why it matters: phase 1 found that design *Scope* item 1 contradicts itself. A choice of structure that no reader breaks on "is named as left to the build", yet the guide's second column leaves "the code's internal structure" to every build and "is named in no frame". Phase 1 recorded a *Decision* and built the bound: `agents/framer.md:40-43` names a choice as left to the build only where "the table's second column does not already leave" it. Claimed: the decision resolves the contradiction. Found: it does so in the built guide only. The decision was not sent for a fold, so design item 1 still states the unbounded sentence beside the one it contradicts. Item 1 says what the work does, so it is read against the target, and the target's guide departs from it.

`changelog.md:3` repeats the unbounded form in the release note: "a choice of format or structure that none of them breaks on is named as left to the build". A person reading the release note is told a frame names its internal structure as left to the build, which the guide forbids. The search above prints these two places, the built guide and phase 1's decision. The Process changes row at `changelog.md:9` states the builder's side and holds no such claim. The search is a sample under contract rules 12 and 19. The design line is the framer's to fold. The changelog line is the fix pass's.

`frame/design.md`, *Scope* item 1, the two sentences after "or as a decision with its reason (item 2)":

```markdown
A choice of format or structure that the framing met, that none of them breaks on, and that the guide's second column does not already leave, is named as left to the build (item 2). What that column names stays left to every build and is named in no frame.
```

`changelog.md`, in the *Fixed* entry:

```markdown
What one of them breaks on is stated as a scope edge or a result, as a handover, or as a decision with its reason, and a choice of format or structure that none of them breaks on, and that the guide's second column does not already leave to every build, is named as left to the build.
```

```iadd
verdict: fixed dc7e4ff8a
answer: The design half is the framer's fold at `2a35c384c`, which gives *Scope* item 1 the bound. The changelog half: `changelog.md:3` now names as left to the build a choice none of them breaks on "and that the guide's second column does not already leave to every build", the bound `agents/framer.md:40-43` states. The evidence's `grep` run again at `dc7e4ff8a`, outside the round records, prints these places, and each stands: `agents/framer.md:41` is the guide's own bounded sentence; `frame/design.md:31` is the folded item 1; `trail/phases/phase-1.md:7` is the decision that named the bound; `agents/framer.md:56` and `frame/design.md:32` give a `left to the build` row's grounds, why no reader breaks on either way, which the bound does not touch; and `changelog.md:9` states the builder's reading of a silence no reader breaks on, which is the guide's question and not the framer's naming of a choice. The fix met no gap of the frame.
```

### 3. The builder's gap rule has a fix pass write the gap into a phase record, which a fix pass never writes

```iadd
severity: must
location: `skills/implement/SKILL.md:189-195`, `skills/implement/fix-pass.md:141`, `tests/text/test_the_rules_have_one_owner.py:1358-1401`
evidence: read `skills/implement/SKILL.md:178-200`, `skills/implement/fix-pass.md:139-160`, `agents/crafter.md:77-84`
```

Why it matters: `skills/implement/SKILL.md`, in the paragraph after **The frame is judged before it is built to**, binds every builder: the builder "does not stop the phase at a gap: it fills the gap ... and writes it in `trail/phases/phase-N.md`'s `## What this phase found` as a gap". The next sentence carves out a fix pass only for a gap whose fill needs a new unit, so a fix pass that meets any other gap is told to fill it and write it there. `skills/implement/fix-pass.md:141` says "**A fix pass appends close blocks and writes no phase record.**", and `agents/crafter.md` step 9 has the fix pass follow that file in place of the phase record. A crafter resumed for a fix pass is given two instructions it cannot both follow. Whichever it picks, the gap has no stated home that a later session can find, and design S11 relies on that home: a session that takes the work item after the gap and before the fold "finds the gap in that phase's record".

Phase 2 read this paragraph against `skills/implement/fix-pass.md` and settled the unit wait, which its table shows (`trail/phases/phase-2.md:26`). The second statement of the same file, the one this rule meets for every other gap, was not weighed. The snippet keeps the sentence `test_the_builder_reads_the_frames_silence_by_one_rule` asserts word for word, and adds the fix pass's home after it. The case should gain an assertion on the new sentence, which the fix pass owes too. The home given here, the close block's `answer:`, is one reading. A fix pass may take another, provided it is named as clearly.

`skills/implement/SKILL.md`, from line 191:

```markdown
`trail/phases/phase-N.md`'s `## What this phase found` as a gap, with what
it took and who reads the result. A fix pass writes no phase record
(`skills/implement/fix-pass.md` *A fix pass appends close blocks and writes
no phase record*), so it writes such a gap, with what it took and who
reads the result, in the `answer:` of the close block of the finding whose
fix met it. In a fix pass, a gap whose fill needs a unit the frame does not
name waits instead, as
```

```iadd
verdict: fixed dc7e4ff8a
answer: The paste-ready fix applied after reading it against the framer's fold at `2a35c384c`, which chose the close block's `answer:` as a fix pass's home for a gap (`frame/plan.md` *Alternatives considered*, design *Scope* item 11, S7 and S11): `skills/implement/SKILL.md` keeps word for word the sentence `test_the_builder_reads_the_frames_silence_by_one_rule` asserts and adds after it that a fix pass, which writes no phase record, writes such a gap with what it took and who reads the result in the `answer:` of the close block of the finding whose fix met it. The case gains an assertion on that sentence, red under `agentic mutate` with it reverted. The changelog's two statements of where a gap is named take the close block beside the phase record. `skills/implement/fix-pass.md:141`, which the finding's location names, holds as it reads. The fix met no gap of the frame.
```

### 4. The new grader refuses the no-choice line written as the plan template shows it, in backticks

```iadd
severity: should
location: `evals/scripts/rule_cases.py:562-568`, `tests/evals/test_rule_cases.py:200`, `tests/evals/test_rule_cases.py:367`, `evals/behaviour/framer`
evidence: executed `python3 -I <scratch>/test_tmp_grader_line.py <clone>/evals/scripts` at `3b0569f62`; read `templates/records/sdd-plan.md:11`, `evals/scripts/rule_cases.py:558`
```

Why it matters: `templates/records/sdd-plan.md:11` asks a plan that leaves nothing to write "the line `No choice is left to the build.`" under the table, and it shows the line in backticks. The grader `shape-names-what-it-leaves` that `evals/scripts/rule_cases.py` writes for every framer case allows a backtick before a verdict that opens `left to the build`, and before the line only `*` or `_`. The probe found the plain, bold and backticked-verdict spellings, and did not find the line in backticks. A framer that copies the line as the template shows it fails a framer case on a plan that means what the grader asks for. The S12 eval run, which is still owed, then reads that as a regression of the built definition. The row's alternative and `MEASUREMENT_ROW` beside it already accept a backtick, so this alternative is the odd one out. The phase 1 record says the grader reads the row "backticked or bold or not" (`trail/phases/phase-1.md:17`), and it makes no such claim for the line.

`evals/scripts/rule_cases.py`, then `python3 evals/scripts/rule_cases.py` to write the six framer graders again:

```python
# A row of `frame/plan.md` *Alternatives considered* whose third cell, the
# verdict, opens `left to the build`, backticked or bold or not, or the line
# `templates/records/sdd-plan.md` has a plan write where it leaves nothing,
# backticked or bold or not.
LEFT_TO_THE_BUILD = (
    rf"^\|{CELL}\|{CELL}\|[ \t]*[*`]*left to the build\b"
    r"|^[ \t]*[*_`]*No choice is left to the build\b"
)
```

`tests/evals/test_rule_cases.py`, beside `NONE_LEFT`, and in the accepting case's tuple:

```python
NONE_LEFT_QUOTED = ALTERNATIVES.format(
    rows="", line="`No choice is left to the build.`\n"
)
```

```python
            for plan in (LEFT, LEFT_WITH_PIPE, NONE_LEFT, NONE_LEFT_QUOTED):
```

```iadd
verdict: fixed dc7e4ff8a
answer: The paste-ready fix applied: the no-choice alternative of `LEFT_TO_THE_BUILD` in `evals/scripts/rule_cases.py` takes a backtick as the row's alternative does, its comment says so, and `python3 evals/scripts/rule_cases.py` wrote the six framer graders again. `tests/evals/test_rule_cases.py` gains `NONE_LEFT_QUOTED` in the accepting case, which failed on `loud-flag` against the earlier grader and passes against the new one, and `agentic mutate` with the backtick removed turned it red. The framer cases' eval run of design S12 is still owed, as `gaps.md` `## Not verified` states. The fix met no gap of the frame.
```

### 5. The head of `frame/questions.md` counts the plan's rows, and a fold has already made one count wrong

```iadd
severity: should
location: `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/questions.md:7-14`
evidence: executed `git grep -n -E 'the (two|three|four) rows' 3b0569f62 -- agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/`, `git grep -n -F 'gap' 3b0569f62 -- agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md`, `git log --format='%h %s' 3b0569f62 -- agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/questions.md`
```

Why it matters: the head of `frame/questions.md` points each settled judgment at "the three rows on the builder's half", "the three rows on a gap", "the two rows on a structural assumption", "the two rows on it" and "the two rows on that run" of `frame/plan.md` *Alternatives considered*. Contract rule 19 lets a count stand only in the sentence that opens the list it counts or beside it, because a later change to the list does not meet a count kept elsewhere. That has already happened here. `frame/questions.md` was written once, at `6bd8638f7`. The folds then added the rows at `frame/plan.md:34-37`, on where a gap's rebuild is named and on what makes a silence a gap. The plan now holds the rows at lines 33 to 39 on a gap, and a reader sent to "the three rows on a gap" has to guess which three. The other counts still match their rows at the target, but each is the same kind of sentence and goes wrong the same way at the next fold. This finding is the framer's to fold.

`frame/questions.md`, lines 7, 8, 10, 11 and 14:

```markdown
- Where the builder's half of the guide stands: `frame/design.md` *Grounding*, F9, and `frame/plan.md` *Alternatives considered*, the rows on the builder's half in `skills/implement/SKILL.md`, in `agents/crafter.md` whole and in `agents/framer.md`.
- Whether a builder stops at a gap or fills it, and who folds it: `frame/design.md` *Grounding*, G3 and F2, and `frame/plan.md` *Alternatives considered*, the rows on a builder that fills a gap, on a builder that stops at one, and on the orchestrator folding one.
- Whether an assumption's row names a unit of code: `frame/plan.md` *Alternatives considered*, the rows on a structural assumption.
- Who folds a handover the build cannot keep: `frame/plan.md` *Alternatives considered*, the rows on a handover or a `chosen` row the build cannot keep.
- Which ticket the run on the real path frames: `frame/design.md` *Grounding*, F11, and `frame/plan.md` *Alternatives considered*, the rows on the run on the real path.
```

```iadd
verdict: fixed 2a35c384c
answer: Answered by the framer's fold at `2a35c384c`, which rewrote the head of `frame/questions.md` to cite the rows by what they weigh instead of counting them; that file is the framer's, and this fix pass wrote none of it. The evidence's first `git grep` run again at `dc7e4ff8a` prints nothing.
```

## Confirmations

What matched: design *Grounding* F5 and F6, which the plan says it stands on, hold at `109a2dfa7`. F5's two searches print the template, the generator, the six framer graders, the test files and the scaffolds it names, and F6's search prints only `Verdict:` lines. Both were executed (Probes).

What matched: claimed (`trail/phases/phase-1.md:42`) that the generator writes the framer cases as committed. Executed: `python3 evals/scripts/rule_cases.py` in the clone at the target left `git status --short` empty.

What matched: claimed (`frame/design.md` H1, F6) that `agentic pr-body` copies the Phases table and reads no cell. Executed: `bin/agentic pr-body` composed the body at the target with exit 0, and copied the plan's four-column Phases section whole under *How it was built*. So design S10's frame of the earlier form is accepted.

What matched: both `## Rule changes` operations of `frame/design.md` apply. Executed: `bin/agentic settle --released-at HEAD` printed "from found, to not found" for each, and `docs/running/the-agent-set.md` keeps no `.ko.md` edition that would owe a second operation. The diff edits no file under `docs/` (design G4).

What matched: design *Scope* items 6 and 7, row by row, against `agents/framer.md`, `templates/records/sdd-design.md` and `templates/records/sdd-plan.md` at the target. Each paragraph the item 6 table names was rewritten where it stands, and each `## Removes` row's wording is gone from the tree outside the tests that assert its absence. Executed: `git grep` over the removed wordings, excluding `agentory/threads`, `.ko.md` files and the eval scaffolds, printed only those tests.

What matched: the spellings H1 to H4 stand as *Data & interfaces* gives them in the plan template, the design template, the builder's lead and its three citations (read: `templates/records/sdd-plan.md:21`, `templates/records/sdd-design.md:25-29`, `agents/framer.md:45-46`, `skills/implement/fold-and-reframe.md:20-21`, `skills/implement/orchestration.md:242-243`).

What matched: the builder's rule in `skills/implement/SKILL.md`, the crafter's step 10, the orchestrator's decisions, its read at the spawn and the framer's fold all name the same two things, a gap and a handover or `chosen` row the build could not keep, and send both to the framer (read). Findings 1 and 3 are the exceptions.

What matched: the new cases, read against the cases of the same files beside them. Each holds a fact of *Scope* items 10 and 14 that no earlier case held, and `agentic layout --pairs` names no pair for `tests/evals/test_rule_cases.py`, the one module that declares `TARGET` (executed). The six changed test modules passed at the target (Probes).

What matched: the label of the suite. `gaps.md` holds the broad gate as `## Not verified` with the orchestrator as its answerer, and both phase records label each set they ran `executed` with the command and the commit. No record claims the broad gate passed.

What matched: #1703's guide (`gh issue view 1703`, executed) sends "a silence outside both lists that the build had to fill" to the framer through a fold, judges a `left to the build` choice by the code and the tree, and compares the build word for word with the handovers and the fixed decisions. The texts this work writes give a round that guide's three inputs in the spellings H1 to H3, and no sentence among them sends a round the other way. #1704 is in another milestone and does not overlap.

Weighed and no finding: `skills/code-review/orchestration.md:99-104` still says the orchestrator folds each file a fix pass's hand-back names "in a commit of its own". It cites `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* for how, which now sends a handover or a `chosen` row to the framer, and the framer's fold is committed by the orchestrator too. So the sentence does not point its reader against the rule. The line at `agents/framer.md:258` is longer than the rest of the paragraph's lines, which only reads badly.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's second and fourth *Done when* items: a framer spawned from the built definition frames #1705 in a scratch clone, read against design S1 to S5 | `gaps.md` `## Not verified`, row 2 | the orchestrator, after the last round |
| Design S12, the framer eval cases on the built tree against the merge base, which finding 4 bears on | `gaps.md` `## Not verified`, row 3 | the orchestrator, after the last round |
| The broad gate: full suite, repository-wide lint, format check (contract rule 2) | `gaps.md` `## Not verified`, row 1 | the orchestrator, after the last round |
| The crafters' accounts of the read of the range and the `git grep` samples, which stand in their hand-backs and not in the records | `trail/phases/phase-1.md`, `trail/phases/phase-2.md` | the orchestrator, who received the hand-backs |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/behaviour/test_waiver_decided_at_start.py tests/evals/test_rule_cases.py tests/text/test_a_moved_rule_leaves_its_definition.py -q`, in a `git clone --no-local` at `3b0569f62` | exit 0, 153 passed |
| `python3 evals/scripts/rule_cases.py`, then `git status --short`, in the same clone | exit 0, nothing changed |
| `python3 -I <scratch>/test_tmp_grader_line.py <clone>/evals/scripts`, which compiles `rule_cases.LEFT_TO_THE_BUILD` and searches four plans | plain line found, bold line found, backticked line not found, row with a backticked verdict found |
| `bin/agentic settle --released-at HEAD`, in the same clone | exit 0; both operations of this design "from found, to not found" |
| `bin/agentic pr-body --body <scratch>/body.md agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build`, in the same clone | exit 0; the Phases section copied whole under *How it was built* |
| `git grep -l -e 'Phase \| Delivers' 109a2dfa7` and `git grep -l -F -e '\| Phase \| Delivers' 109a2dfa7`, both excluding `agentory/threads` | the holders design F5 names, and no other |
| `git grep -n -e 'Alternatives' -e 'Verdict' -e 'Stands on' -e 'left to the build' 109a2dfa7 -- '*.py' ':!tests' ':!evals'` | five lines, each of the inspection's `Verdict:` field |
