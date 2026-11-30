# Review round 2: 1796076730-a-frame-says-what-it-leaves-to-the-build

```iadd
target: 418a59d57, fixes 3b0569f62..418a59d57
```

This is a verifying round. It reviewed the range after round 1's target: the round 1 record at `cd29becaf`, the framer's fold at `2a35c384c`, the fix pass at `dc7e4ff8a` and the close blocks at `418a59d57`. The range holds no merge of the base. The release branch's `2afb1ea03`, which this branch does not hold, changes `.claude-plugin/plugin.json` alone, as round 1 found. The round read `routing.md`, the three frame files, `gaps.md`, `changelog.md`, `pr.md` and both phase records whole at `418a59d57`. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English.

Facts carried from round 1 and not re-established: design *Grounding* F5 and F6 as executed at `109a2dfa7`; the two `## Rule changes` operations applying, since the range edits no file under `docs/` and leaves `## Rule changes` as it was; and `agentic pr-body` copying the Phases section whole, since the range leaves `pr.md` and the Phases table as they were. Each finding's `evidence: executed` line was run again at the target, and finding 4's probe was written again from its `## Probes` row.

Each changed paragraph was weighed against the owner's test: no sentence of the changed files contradicts another or points its reader against the guide. Findings 1, 2, 4 and 5 hold. Finding 3's close holds for a fix pass that answers a finding, and the home it gives a gap does not exist for a fix pass that answers none. That is the one finding below.

## Findings

### 1. A fix pass that appends no close block is told to write a gap in a close block it does not write

```iadd
severity: should
location: `skills/implement/SKILL.md:194-197`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:65`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:95`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md:38`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/changelog.md:3`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/changelog.md:9`, `tests/text/test_the_rules_have_one_owner.py:1386`
evidence: executed `git grep -n -F -e 'close block of the finding whose fix met it' -e 'whose fix met it' 418a59d57 -- . ':!agentory/threads/*/trail/rounds/*'`; read `skills/implement/SKILL.md:186-203`, `skills/implement/fix-pass.md:119-136`, `skills/code-review/orchestration.md:215-218`
reopens: round-1#3
```

Why it matters: round 1's finding 3 said a fix pass that meets a gap has no stated home for it. The close at `dc7e4ff8a` gives it one, the `answer:` of the close block of the finding whose fix met it. That home exists only where the fix answers a finding, so the close does not hold for every fix pass. `skills/implement/fix-pass.md:119-126` names a fix pass that makes "the repair an inspector's `withheld` verdict asks for", and `skills/code-review/orchestration.md:215-217` says that repair "is no finding and takes no row". So no close block of such a pass names the fix. `skills/implement/fix-pass.md:133-135` meets the same shape for the account of the range read: "Where the pass appends no close block, because no finding names its fix, the account goes into `gaps.md` `## Not done`". The same file sends that account, where no finding names it, to the last close block the pass appends (lines 131-133). A gap met by a correction from the range read has no "finding whose fix met it" either.

A builder in such a pass is told to write the gap in a record that does not exist, and design S11 then fails: a session that takes the work item after that pass finds the gap nowhere. The search above prints each statement of the home: the design's *Scope* item 11 and S11, the plan's `chosen` row on it, both changelog lines and the case's assertion. `skills/implement/SKILL.md` wraps the phrase across lines 195-196, so the search misses it there, and the read names it. The search is a sample under contract rules 12 and 19, since a statement of the home in other words escapes it.

The home is a decision of the frame. The plan's `chosen` row at line 38 states it, so the framer's fold settles it before the fix pass. The snippets below give one reading, the one `skills/implement/fix-pass.md` already takes for the account of the read. The framer may choose another, and the fix pass then writes that one in every place listed.

`skills/implement/SKILL.md`, lines 194 to 197:

```markdown
no phase record*), so it writes such a gap, with what it took and who
reads the result, in the `answer:` of the close block of the finding whose
fix met it, otherwise in the `answer:` of the last close block the pass
appends, and where the pass appends none, as in a repair an inspector's
`withheld` verdict asks for, in `gaps.md` `## Not done`. In a fix pass, a
gap whose fill needs a unit the frame does not name waits instead, as
```

`frame/design.md`, *Scope* item 11, the sentence on a fix pass, and S11's *Then* cell:

```markdown
A fix pass writes no phase record, so it writes such a gap, with the same two things, in the `answer:` of the close block of the finding whose fix met it, otherwise in that of the last close block it appends, and where it appends none, in `gaps.md` `## Not done`.
```

```markdown
Then it finds the gap in that phase's record, or where *Scope* item 11 has the fix pass write it
```

`frame/plan.md` *Alternatives considered*, the `chosen` row on where a fix pass writes a gap, its *Approach* cell:

```markdown
A fix pass that fills a gap writes it in the `answer:` of the close block of the finding whose fix met it, otherwise of the last close block it appends, and where it appends none, in `gaps.md` `## Not done`
```

`changelog.md`, in the *Fixed* entry and in the Process changes row, where each says "or a fix pass in the close block of the finding whose fix met it":

```markdown
or a fix pass in its close block, or in `gaps.md` where it appends none
```

`tests/text/test_the_rules_have_one_owner.py`, in `test_the_builder_reads_the_frames_silence_by_one_rule`, beside the assertion at line 1386:

```python
            # A fix pass that appends no close block names the gap in the
            # closing memo (round 2's finding 1, design S11).
            "and where the pass appends none, as in a repair an inspector's",
```

```iadd
verdict: fixed 1ece70cc3
answer: Built as `frame/plan.md` *Phases* row 3, on the framer's fold at `bc344977e`, which chose the order the finding's snippets give: the `answer:` of the close block of the finding whose fix met the gap, otherwise of the last close block the pass appends, and where the pass appends none, `gaps.md` `## Not done`. `skills/implement/SKILL.md` now states that order, with the repair an inspector's `withheld` verdict asks for as the pass that appends none; the sentence round 1's case holds stays word for word. Both lines of `changelog.md` read "or a fix pass in its close block, or in `gaps.md` where it appends none". `test_the_builder_reads_the_frames_silence_by_one_rule` gains three assertions on the two new clauses, red before the rewrite, and one on "so it writes such a gap", the verb whose mutant survived in this round's probes; `agentic mutate` turned red the mutants that cut both clauses, that send the last place to the hand-back, and that change the verb to "keeps". The frame's places, design *Scope* item 11, S11 and the plan's `chosen` row, are the framer's fold. The evidence's `git grep`, run again at `d1e67f6be`, prints design line 65 and plan line 38, which now state the whole order; the case's line 1387, which holds the first place beside the new assertions; and `agentory/threads/1795841830-find-leftovers-before-a-round/changelog.md:8`, another work item's fragment on a missing suite command, which `skills/implement/fix-pass.md` *The narrow set, then the read of the range* already sends to the close block of the finding whose fix changed the file. The fix met no gap of the frame.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the paragraph opening **The framer writes a decision's fold** of `skills/implement/orchestration.md:118-122` now says a gap a builder filled is no frame sentence to remove or narrow, and excepts "a gap, a handover and a `chosen` row" from the narrowing. That matches the design's rule change at `frame/design.md:114` and the gap fold at `skills/implement/fold-and-reframe.md:19-28`, which lines 75-78 of the same file send to that paragraph. Rule `33`'s key and comment and the decisions' case take the gap. Executed: the finding's `git grep`, run again at the target with `Outside a gap` added, printed the places the close block names, and none of them excepts two kinds where the rule change excepts three. A `git grep -w` for `narrows` and `narrowing` over `skills`, `agents`, `docs` and `templates` printed no other statement of the narrowing outside the policy root, which the rule change rewrites. Executed: `agentic mutate` on `skills/implement/orchestration.md`, once with the gap sentence negated and once with "Outside a gap," cut back to the round 1 wording, turned both mutants red under `tests/text/test_the_rules_have_one_owner.py` (Probes).

```iadd
confirms: round-1#2
```
What holds: design *Scope* item 1 (`frame/design.md:31`) and the changelog's *Fixed* entry (`changelog.md:3`) each bound the choice left to the build by "the guide's second column does not already leave", the bound `agents/framer.md:40-43` states. Executed: the finding's `grep`, run again at the target outside the round records, printed the places the close block names and no new one.

```iadd
confirms: round-1#4
```
What holds: `evals/scripts/rule_cases.py:568` lets the no-choice line open with a backtick, and the six framer graders hold the same pattern. Executed: the probe, written again from round 1's row, found the plain, bold and backticked lines, and the row with a backticked verdict. It also showed each grader file's pattern equal to the generator's. `python3 evals/scripts/rule_cases.py` at the target changed nothing. `agentic mutate` with the backtick removed from the line's alternative, the generator run inside the mutant's command, turned `test_accepts_a_choice_left_to_the_build_or_the_line_saying_none_is` red on the backticked plan (Probes).

```iadd
confirms: round-1#5
```
What holds: the head of `frame/questions.md:5-16` cites each group of rows by what the rows weigh and counts none. Line 8 now names the rows the folds added, on where a fold names the phase that rebuilds, on what makes a silence a gap and on where a fix pass writes one. Each matches rows 33 to 41 of `frame/plan.md` *Alternatives considered* (read). Executed: the finding's first `git grep`, run again at the target, printed nothing.

What matched: the framer's fold at `2a35c384c` carries finding 3's decision into the frame, and the target does not contradict it except where finding 1 above says. Design *Scope* items 11 and 13, S7, S11 and the plan's rows 38 and 39 state what `skills/implement/SKILL.md` and `skills/implement/orchestration.md` now state (read).

What matched: the new assertions, read against their cases. `NONE_LEFT_QUOTED` joins the accepting case of `tests/evals/test_rule_cases.py`, and two new phrases join the builder's case and the decisions' case of `tests/text/test_the_rules_have_one_owner.py`. Each holds a fact that *Scope* items 9, 11 and 13 state and that no earlier assertion held. The four modules the range's tests and texts fall in passed at the target (Probes). The builder's case holds where a fix pass writes a gap, not the verb that sends it there: a mutant replacing "writes such a gap" with "keeps such a gap" survived (Probes). That is a gap of the case at `tests/text/test_the_rules_have_one_owner.py:1386`, and it pins the fact the frame states.

What matched: each quote of `pr.md` stands word for word in `frame/plan.md` at the target (executed). `pr.md` quotes none of the rows the folds added after it was written, rows 34, 36 and 38. Round 1 read rows 34 and 36 there and raised nothing, and which judgments the body quotes is the orchestrator's to choose (`skills/code-review/orchestration.md` *The pull request body's first part is the work item's `pr.md`*). This round raises nothing on it.

What matched: the label of the suite. `gaps.md` is unchanged in the range and still holds the broad gate, the run on the real path and the framer eval as `## Not verified`, each with the orchestrator as its answerer. No close block claims the broad gate passed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: full suite, repository-wide lint, format check (contract rule 2) | `gaps.md` `## Not verified`, row 1 | the orchestrator, after the last round |
| The issue's second and fourth *Done when* items: a framer spawned from the built definition frames #1705 in a scratch clone, read against design S1 to S5 | `gaps.md` `## Not verified`, row 2 | the orchestrator, after the last round |
| Design S12, the framer eval cases on the built tree against the merge base, which round 1's finding 4 bore on | `gaps.md` `## Not verified`, row 3 | the orchestrator, after the last round |
| The fix pass's account of its range read and its narrow set, which stand in the crafter's hand-back and not in the records | `trail/rounds/round-1.md`, the close blocks | the orchestrator, who received the hand-back |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/evals/test_rule_cases.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_waiver_decided_at_start.py -q`, in a `git clone --no-local` at `418a59d57` | exit 0, 133 passed |
| `python3 evals/scripts/rule_cases.py`, then `git status --short`, in the same clone | exit 0, nothing changed |
| `python3 -I <scratch>/test_tmp_grader_line.py <clone>/evals/scripts`, which compiles `rule_cases.LEFT_TO_THE_BUILD` and each framer grader's pattern and searches seven plans | plain, bold, backticked and bold-backticked lines found; a list-item line not found; the row with a backticked verdict found; a plan with only a `chosen` row not found; each of the six grader patterns equal to the generator's and finding the backticked line |
| `bin/agentic mutate skills/implement/orchestration.md` with two mutants, the gap sentence negated and "Outside a gap, a handover and" put back to "Outside a handover and", `--tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist"` | 2 mutants, 2 red |
| `bin/agentic mutate skills/implement/SKILL.md` with two mutants, "so it writes such a gap" to "so it keeps such a gap" and "in the `answer:` of the close block" to "in the `verdict:` of the close block", the same `--tests` | 1 red, 1 survived: the verb mutant survived |
| `bin/agentic mutate evals/scripts/rule_cases.py` with the backtick removed from the no-choice alternative, `--tests "sh -c 'python3 evals/scripts/rule_cases.py >/dev/null && bin/test tests/evals/test_rule_cases.py -q -p no:xdist'"` | red: `test_accepts_a_choice_left_to_the_build_or_the_line_saying_none_is` failed on the backticked plan; the graders written again afterwards and `git status --short` empty |
| `git grep -n -E 'the (two\|three\|four) rows' 418a59d57 -- agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/` | exit 1, nothing printed |
