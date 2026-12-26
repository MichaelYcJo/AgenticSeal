# Review round 1: 1798276100-a-frames-as-today-passes-a-regression

```aicd
target: cb5251a87a13d52221d605e17c7a58c3972a04a1 against 7519baa6358dc9fed6fdccbb895f51170d0d310f
```

## Findings

### 1. The round's text says of one deferred case both that a finding on it stands and that the deferral passes it

```aicd
severity: must
kind: unforeseen defect
location: `skills/code-review/SKILL.md:92`, `skills/code-review/SKILL.md:153`, `tests/text/test_review_axes.py:977`
evidence: executed `git grep -n -F "whatever the frame says" -- agents skills docs templates tests agentory/threads/1798276100-a-frames-as-today-passes-a-regression`; read `skills/code-review/SKILL.md:97`, `skills/implement/frame-reading.md:158`
```

Why it matters: at stage 1, before it opens the frame, a finding round lists each case that "the harm the issue describes" covers and runs it. Line 92 then says that "a stage 1 finding a run showed stands whatever the frame says". The new third ground at line 153 passes the same case because a cell of the frame reads `deferred`.

The third bar of `skills/implement/frame-reading.md` lets the orchestrator defer a case in which the issue's harm comes, where only a state that the merged version cannot bring about leads there. That is the case #2176 is about. A round that runs it in stage 1 sees the harm and holds a finding that line 92 keeps. An exception written into the issue's *Done when* item does not change this, because the harm still comes. Where the case departs from no item, the issue holds no exception at all. The third *Done when* item of #2176 asks that a round does not raise such a case as `must`, and only one of the two sentences gives that.

R2 of `frame/design.md` read line 92 and let it stand because "it speaks of a finding of stage 1". The case reaches stage 1 as well, so that reason does not hold. Run 2 of the measurement, as the issue comment reports it, raised nothing on the deferred case. That shows one proofer took the second sentence, not that the text has one reading.

The search is a sample. It printed line 92, the docstring and the assertion of `tests/text/test_review_axes.py`, `skills/implement/framing.md:312`, which already excepts a deferred case, and the rows of R2. The fix keeps the words the assertion pins. The two R2 rows that read `stands` for this sentence follow in the frame, and the docstring at line 977 takes the exception too.

```markdown
[skills/code-review/SKILL.md, stage 2, in place of the sentence that opens "A stage 1 finding a run showed"]
A stage 1 finding a run showed
   stands whatever the frame says, except on a case that one of the three
   grounds of *A case the frame leaves out is run, and the frame's word does
   not settle it* below passes, and where the frame told the build to
   do what the finding names, its grounds name the frame's coordinate.

[tests/text/test_a_case_the_frame_leaves_out_is_run.py, in the case of rows A9 and A10]
    assert (
        "stands whatever the frame says, except on a case that one of the three "
        "grounds of" in flattened(read(REVIEW))
    )
```

```aicd
verdict: fixed 59abb7de8
answer: The stage 2 sentence now excepts a case that a ground of the left-out rule passes, in the frame's seventh wording and not the record's paste-ready fix; the docstring of tests/text/test_review_axes.py takes the exception; test_a_deferred_case_within_the_limits_passes_and_an_undecided_one_does_not asserts the sentence, seen red with `agentic red --from 2020e051d` on skills/code-review/SKILL.md alone.
```

### 2. The inspector is told to take no agent's word, and the deferral reaches it as the orchestrator's word

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/frame-reading.md:150`, `agents/inspector.md:28`
evidence: executed `git grep -n -E "orchestrator deferred|agent's word" -- agents skills docs tests`; read `agents/inspector.md:28`, `skills/implement/frame-reading.md:146`
```

Why it matters: the section says that the inspector reads the exception in the issue's body. That exception has to say "that the orchestrator deferred it and when". `agents/inspector.md` *Job* gives the inspector's reference as "the owner's decision as the issue body states it, and the tree, never an agent's word". An inspector that meets an item with an exception signed by the orchestrator has two readings:

- The body states the exception, so the change delivers the item.
- The exception is an agent's word and not the owner's decision, so the item is not delivered, or the verdict is `undecided` with a question for the owner.

The second reading withholds, or stops an unattended run, on the case the orchestrator was allowed to defer. The search printed no sentence of `agents/inspector.md` that speaks of such an exception. The measurement ran the proofer alone, so no run shows which reading an inspector takes.

The frame puts `agents/inspector.md` out of scope, and `frame/grounding.md` *Alternatives dropped* gives the reason: "A sentence there changes no text of the inspector's". It does not weigh the words "never an agent's word". The fix is one sentence in *Job*, and the *Scope* item that puts the file out follows in the frame.

```markdown
[agents/inspector.md, *Job*, after the sentence that opens "Your reference is the owner's decision"]
An exception that the issue body writes into an item, and says the
orchestrator deferred before the build, as
`skills/implement/frame-reading.md` *Each case left out is decided before the
build* gives it, is part of that item: read the diff against the item with
its exception, and withhold on nothing because an agent wrote it.
```

```aicd
verdict: fixed 59abb7de8
answer: agents/inspector.md *Job* says an exception timed before the branch's first commit outside agentory/ is part of the item and an agent's word otherwise, in the frame's wording; the rule opening **The last party audits the others** in docs/running/the-agent-set.md says the same; the exception's date and time with zone are in the section; seen red with `agentic red --from 2020e051d` on agents/inspector.md alone.
```

### 3. A deferral written into the issue puts the case under the bar on a case the issue names

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/frame-reading.md:157`, `skills/code-review/SKILL.md:158`
evidence: read `skills/implement/frame-reading.md:146`, `skills/implement/frame-reading.md:157`, `skills/code-review/SKILL.md:156`; executed `git grep -n -F "names the case itself" -- agents skills docs tests`
```

Why it matters: where a deferral departs from an item, the orchestrator rewrites that item so that it "excepts the case" and "says what the case gives". From then on the issue names the case. The second bar says that a case is not deferred where "the issue names the case itself, and not only by a word that also covers it". The round opens this section after the rewrite, reads the issue as it now stands, and is told that "a deferral under a bar is a finding that names the bar". Read as written, each deferral that follows the procedure for an item is then a finding.

The first ground of the round's paragraph keeps the orchestrator's words apart from the issue's, and the bar does not. The search printed the bar and the assertion that pins its first words, which the fix keeps. The sixth text of `frame/design.md` *The wording* holds the bar too and follows.

```markdown
- the issue names the case itself, and not only by a word that also covers it,
  the exception the orchestrator wrote for this deferral not counted;
```

```aicd
verdict: fixed 59abb7de8
answer: The second bar reads outside an exception the orchestrator wrote for a deferral, in the frame's wording; the case of row A8 asserts it, seen red with `agentic red --from 2020e051d` on skills/implement/frame-reading.md alone.
```

### 4. The text gives no route for a case decided as built once the framer has answered, or in a frame the session drew

```aicd
severity: should
kind: frame gap
location: `skills/implement/frame-reading.md:136`, `skills/implement/framing.md:344`
evidence: read `skills/implement/frame-reading.md:24`, `skills/implement/frame-reading.md:58`, `skills/implement/frame-reading.md:136`, `skills/implement/decisions-after-the-frame.md:201`, `skills/verify/orchestration.md:228`
```

Why it matters: the orchestrator's reading looks for a case that no row holds and for a row that does not say what handling the case would take. Both go to the framer as proposals, and the framer's answer is what adds the row or its cost. Only then can the orchestrator weigh the row as the new section asks. If it decides "built", the decision has to go to the framer in "the orchestrator's message". The same file says that each reading goes "in one message", that "one exchange is the bound", and that the orchestrator edits no frame file but the *Decision* cells.

An orchestrator can then send a second message against the bound, spawn a fresh framer as for a decision made after the frame's commit, or leave the row `open`. The last brings the case back as a `must` after the build, which is the cost #2176 reports.

Two smaller parts of the same route are open as well:

- Where the session drew the frame, no reading is made, so there is no "reading's row" to name the case in. A row written in that form would be counted by the run's table, which expects `no reading: the session framed`.
- `skills/implement/framing.md` tells the framer that a case decided as built is a decision, and goes on with "Answer each with agree, agree with a change, or reject". `skills/implement/frame-reading.md` gives those answers to proposals only.

The commit order that the phase record leaves for this round is not a defect by itself. Whether the row rides in the frame's commit or with the fold, the point at a crafter's spawn has both committed before a party reads the tree.

```text
The choice the frame leaves open: how a case reaches the frame when the
orchestrator decides it as built after the framer's one answer, because that
answer first gave the row or its cost. The candidates are a second message
that carries decisions alone, a fresh framer's fold as for a decision made
after the frame's commit, or a condition in the one message, such as the cost
up to which the case is built.
With it: which row of *Judgments of the run* holds the grounds where the
session drew the frame, and whether the framer may reject a case decided as
built.
```

```aicd
verdict: fixed 59abb7de8
answer: The fold's design is built: a message after the framer's answer for a case decided from it, the framer rejects none and may write a larger cost into the row once, a row of Judgments of the run apart from the reading's, one exchange bounding the proposals, in frame-reading.md, framing.md, decisions-after-the-frame.md and the-agent-set.md; seen red with `agentic red --from 2020e051d` on framing.md, decisions-after-the-frame.md and frame-reading.md each alone.
```

### 5. The framer has to read the bars, and the file that holds them does not name the framer as a reader

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/frame-reading.md:3`, `skills/implement/framing.md:308`
evidence: read `skills/implement/frame-reading.md:3`, `skills/implement/framing.md:308`, `skills/core/SKILL.md:69`; executed `git grep -n -F "frame-reading.md" 7519baa63 -- agents skills/implement/framing.md`
```

Why it matters: the framer is now told to handle a case in which the harm comes, unless the new section "lets the orchestrator defer it". It cannot apply that without the three bars, which stand only in that section. The core asks a supporting file to open "by naming the party that opens it and the step". The opening of `skills/implement/frame-reading.md` names the orchestrator and the finding round. At the base, `skills/implement/framing.md` sent the framer to no part of this file, so the reader is new with this change. A framer that does not open the section either builds a case that could be deferred or lists one that is barred, and the second returns after the build.

```markdown
[skills/implement/frame-reading.md, the last sentence of the opening]
A finding round opens that
section where a *Decision* cell reads `deferred`, and a framer opens it where
`skills/implement/framing.md` *A case the issue's words cover is handled or
listed as left out* has it ask whether a case may be deferred.
```

```aicd
verdict: fixed 59abb7de8
answer: The opening of skills/implement/frame-reading.md names the framer and its two steps, in the frame's wording; test_the_reading_of_the_frame_looks_for_each_case asserts the framer sentence, red with the file as 2020e051d holds it.
```

### 6. No case holds the two sentences that keep a deferral from passing where it may not

```aicd
severity: should
kind: unforeseen defect
location: `tests/text/test_a_case_the_frame_leaves_out_is_run.py:374`, `skills/code-review/SKILL.md:154`, `skills/implement/frame-reading.md:162`
evidence: executed the two `agentic mutate` calls of `## Probes`, mutant 1 of the first and mutant 2 of the second
```

Why it matters: two sentences bound what a deferral can pass, and each can be undone with the cases of the rules still green.

- "in words that are not the orchestrator's deferral" stops an exception the orchestrator wrote into the issue from passing a barred case by the first ground. With the words taken out, the module and `tests/text/test_review_axes.py` passed. Over `tests/text` and `tests/behaviour` one case failed, and it failed on the width of the edited line and not on the rule.
- "keeps `open`, and so does a row added after the first build spawn" stops a deferral after the build, which D6 of `frame/plan.md` chose. With `keeps open` changed to `is deferred`, all of `tests/text` and `tests/behaviour` passed.

```python
# in test_a_case_under_a_bar_is_not_deferred
    holds(
        decided(),
        (
            "A row that is barred and not built keeps `open`, and so does a row "
            "added after the first build spawn",
        ),
        DECIDED,
    )
    holds(
        paragraph(REVIEW, LEFT_OUT),
        (
            "the issue's body leaves the case out in words that are not the "
            "orchestrator's deferral",
        ),
        LEFT_OUT,
    )
```

```aicd
verdict: fixed 59abb7de8
answer: Both sentences are asserted in test_a_case_under_a_bar_is_not_deferred. `agentic mutate skills/code-review/SKILL.md` with the words that keep the orchestrator's deferral out of the first ground taken out: red on that assertion. `agentic mutate skills/implement/frame-reading.md` with `keeps open` made `is deferred`: red on that assertion. The three sentences of the round's Confirmations are pinned in existing cases, and each mutant of them is red (`where the round could not run it at both`, the opening's sentence on the finding round, the exception for the Decision cells). No mutant survived. Account of the read, at 4b6ea60e3: `agentic range agentory/threads/1798276100-a-frames-as-today-passes-a-regression --from cb5251a87a13d52221d605e17c7a58c3972a04a1 --out <scratch>/range.txt` printed `agentic range: cb5251a87a13d52221d605e17c7a58c3972a04a1..59abb7de89e51ef67adb6b92f635a81b981be74e`, 858 lines, `bytes: 89094 in the file, 83717 in its hunks, 5167 in its records`, one hunk cut at the bound, routing.md and the four frame files not printed whole; the file was read to its line 858. That read found the changelog saying a built case goes to a framer where the session may have drawn the frame, fixed in 4b6ea60e3. The same command after it printed `..4b6ea60e3606ce958874b90b41d471965e0aa08c`, 858 lines, `bytes: 89112 in the file, 83726 in its hunks, 5176 in its records`, and `diff <(sed -n 2,900p <scratch>/range.txt) <(sed -n 2,900p <scratch>/range2.txt)` showed the corrected hunk and its copy in the whole changelog as the difference beside the index line. Searches, a sample: `git grep -n -i -E "one exchange|stays one message|one message each way" -- agents skills docs templates tests CONTRIBUTING.md`, `git grep -n -i -E "agent's word|reference is the|against the issue and the tree" -- agents skills docs templates tests CONTRIBUTING.md`, `git grep -n -F "whatever the frame says" -- agents skills docs templates tests`, `git grep -n -i -E "names the case|reading's row|owner's deferral" -- agents skills docs templates tests`. What they print stands: it is the text this pass wrote, the proposals' exchange, the framer's lead and its citations, or another fact that uses the same words. A sentence that states one of these facts in other words is not reached. Two sentences of `trail/phases/phase-1.md` are no longer true of HEAD and stay as written: the gap it names on a case decided as built in a reading that proposed nothing, which the row of Judgments of the run apart from the reading's now answers, and the note that `agents/proofer.md` passes a left-out case only through a deferral, which 02ee234d9 changed. The suite named by the phase's Verified by cell at 4b6ea60e3 and the Fast checks command both exit 0.
```

## Confirmations

What matched: whether the change does what the issues ask, in the cases findings 1 to 4 do not name. For #2177 these are a frame with `at the base:`, a frame without it, a frame drawn before this change, and a round that skipped the run: `skills/implement/framing.md:321`, `skills/code-review/SKILL.md:174` and `skills/code-review/the-rounds.md:302` answer each. For #2176 they are a row that reads `open`, a table with no *Decision* cell, a barred case, and a case that breaks no item: `skills/code-review/SKILL.md:153` and `skills/implement/frame-reading.md:129` answer each. In local mode the records hold the cell and the memo as they do in shared mode, and where the session has no tracker the exception goes into the file that holds the issue's body.

What matched: whether what worked before still works. A round still runs each left-out case and raises one that nobody decided on, and a frame with four columns is read as before. No script reads the table's columns or the new row of `## Probes`.

What matched: whether the tests protect the change, in the cases finding 6 does not name. A bar taken out, the missing *Decision* cell, a row closed by reading and a result the base gave better each turned a case red.

What matched: the diff touches no seam. It changes prose, templates and the cases that read them.

Three more sentences changed or added by the build can be undone with no case failing: the row of `## Not judged` for an "as today" that could not be run at both commits (`skills/code-review/SKILL.md:174`), the opening's sentence on the finding round (`skills/implement/frame-reading.md:11`), and the exception for the *Decision* cells (`skills/implement/frame-reading.md:65`). They bound no deferral, so no finding is opened on them.

## Nits

| What differs | Location |
|---|---|
| The second row says that the round "raises the ones that are not deferred within the limits". The document the build wrote raises, among those, only the ones in which the issue is not met, its harm comes or something that worked is broken | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/frame/design.md` *Rule changes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| What the two measuring runs raised and cost. The issue comments and `gaps.md` state it, and the kept records are not in the repository, so it was read as a claim | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/gaps.md` rows 1 and 2 | the orchestrator, who holds the kept records |
| Whether an inspector clears a regression that the round missed, the first row of *Cases left out*. The text of `agents/inspector.md` is unchanged and can clear it. What an inspector does there is a party's act, which this round could not run | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/frame/design.md` *Cases left out* | the orchestrator |
| Whether a false "as today" passes on a `straight to the PR` item, the second row of *Cases left out*. No round runs there, and where the session drew the frame no reading of `at the base:` is made either | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/frame/design.md` *Cases left out* | the orchestrator |
| Whether a framer fills the two new cells | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/frame/questions.md` Q2 | a person, as the row says |
| The full suite and the typecheck, `unverified` as the build labels them | `agentory/threads/1798276100-a-frames-as-today-passes-a-regression/gaps.md` row 3 | the broad run |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_wording.py <clone>`, a script that looks for each fenced text of `frame/design.md` *The wording* in the tracked Markdown files, white space aside | each text was found in the file the frame names, and none was missing |
| `bin/agentic mutate skills/code-review/SKILL.md` with `bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_review_axes.py -x -q -p no:xdist`, six mutants | baseline passed. Mutant 1, "in words that are not the orchestrator's deferral" taken out: survived. Mutant 5, "where the round could not run it at both" taken out: survived. Mutants 2 and 3, the bar and the missing *Decision* cell: red in `test_a_deferred_case_within_the_limits_passes_and_an_undecided_one_does_not`. Mutants 4 and 6, the row closed by reading and the better result of the base: red in `test_a_round_runs_an_as_today_at_the_base_and_at_the_target` |
| `bin/agentic mutate skills/implement/frame-reading.md` with `bin/test tests/text tests/behaviour -x -q`, four mutants | baseline passed. Mutant 1, the bar on a lost behaviour taken out: red in `test_a_case_under_a_bar_is_not_deferred`. Mutant 2, `keeps open` made `is deferred`: survived. Mutant 3, the opening's sentence on the finding round taken out: survived. Mutant 4, the exception for the *Decision* cells taken out: survived |
| `bin/agentic mutate skills/code-review/SKILL.md` with `bin/test tests/text tests/behaviour -x -q`, mutant 1 of the first call alone | red in `test_prose_stays_within_the_wrap_limit`, on the width of the edited line |
| Case left out: a case the frame does not name, which the round finds itself | read to its end at `skills/code-review/SKILL.md:97`: the round raises it as before |
