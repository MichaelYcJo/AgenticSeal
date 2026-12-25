# Review round 1: 1798189007-a-frames-gap-passes-every-later-step

```aicd
target: 243b6a9b4 against release/next
```

`<scratch>` is this round's scratch directory. Two claims of the build were put to this round. The four kinds of a case are one set in both files, worded for each file's sentence, so the wording is a nit on D5 below. The words "the cases it leaves out" in stage 2 say what the paragraph on such a case has the round do, and they hold.

## Findings

### 1. A frame that has the table but misses a narrowed case gets a weaker reading than a frame with no table

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/SKILL.md:131`, `skills/code-review/SKILL.md:132`
evidence: executed `git grep -n -E 'no such (section|table)' -- skills/code-review/SKILL.md agentory/threads/1798189007-a-frames-gap-passes-every-later-step`; read `templates/records/sdd-design.md:13`, `agents/proofer.md:108`
```

Why it matters: at stage 2 the round reads the acceptance rows for a *Given* narrower than the issue, and the items *Scope* puts out, only "Where the frame has no such section". The new template gives every new frame that section. A framer who does not notice that a row is narrow writes the other rows, or the sentence that no case is left out, and stage 2 then has nothing to run for the narrow row. This is owlery#1767, where the row said "an open release" and the issue "after the step". The template counts such a row as a case left out even where the framer did not mean it, so the two texts give the term different reach.

Stage 1 can still find the case, since the round lists cases from the issue before it opens the frame, so this is a `should`. What is lost is the second read, and with it the list of what is no ground for passing the case, which the paragraph ties to the rows it takes. H6 could not show the loss: the kept frames hold no table, so each of its runs had the reading that new frames lose.

The frame told the build to write this, in H4's second paragraph and A5. The fix changes a sentence of H4, so by *The measurement of the changed proofer* it owes H6 again: five sessions, which cost 10.46 USD the first time by the result posted on the issue. For a frame with no table the new sentence asks for the same reading as the old one.

The search printed the statements of the fact in `frame/design.md` (A5 and H4) and `changelog.md`. It is a sample. The fix owes those too: A5's "or in a frame with no such section", H4's fenced text, and the last sentence of the first entry of `changelog.md`.

```markdown
At stage 2 a finding round takes each row of `### Cases left out` of
`frame/design.md`, each item that *Scope* puts out and that names an input
or a state, and each acceptance row whose *Given* says less than the issue's
words, and runs the case at the target.
```

The sentence takes the place of the two that open "At stage 2" and "Where the frame has no such section", and keeps the strings that the case of A5 pins.

```aicd
verdict: fixed e25655489
answer: the sentence stands as the finding proposed it, and A5 and the fenced H4 of `frame/design.md` and the last sentence of the first entry of `changelog.md` say the same. The finding's command, run again after the fix, prints this round record alone, whose text describes the target. The measurement is taken again on one target, a frame with a table that misses a narrow row, by a row of `frame/plan.md` *Judgments of the run*
```

### 2. No test fails when the round's text stops saying that the frame's word is no ground

```aicd
severity: should
kind: promise not shown
location: `tests/text/test_a_case_the_frame_leaves_out_is_run.py:162`, `skills/code-review/SKILL.md:134`, `skills/code-review/SKILL.md:139`
evidence: executed `bin/agentic mutate skills/code-review/SKILL.md` with the two replacements of the first row of `## Probes`
```

Why it matters: A5 promises that the text names an acceptance row narrower than the issue as a case, and names what is no ground for passing a case. The case for A5 holds neither. With the clause on acceptance rows deleted, and with "a *Scope* item, an acceptance row, a `chosen` row", the test that pins the result and "that the issue does not name the case" deleted from the list of non-grounds, every case still passed. Those non-grounds are what #2146 is about: the round of owlery#1840 passed its case on *Scope*. The build's mutation run broke other sentences of the file and not these.

The fix changes no sentence of H4 or H5, so it owes no new measurement. With the strings below in place both breaks failed the case. They also stand in the sentence finding 1 proposes.

```python
            "each item that *Scope* puts out",
            "each acceptance row whose *Given* says less than the issue's words",
            "a *Done when* item or a decision of the issue not met",
            "the harm the issue describes, or something that worked at the base",
            "None of these is a ground for passing it: a *Scope* item, an acceptance "
            "row, a `chosen` row, a row of `gaps.md`, a test that pins the result, "
            "that the issue does not name the case, or that the base gives the same",
            "Two grounds pass it",
```

```aicd
verdict: fixed e25655489
answer: the case of A5 holds the clause on acceptance rows and the whole list of what is no ground. The finding's two breaks, run again with `agentic mutate` over the module, are both red
```

## Confirmations

What matched: whether the change does what the issue asks. Read for a case dropped knowingly, a case narrowed knowingly, a row narrow without the framer knowing (finding 1 is what remains there), a frame drawn before the table, and a wrong sentence about a later act. `agentic section` printed the table alone from the template. The second *Done when* item rests on the result the orchestrator posted on the issue, which this round read and did not run again.

What matched: whether what worked before still works. The words that the sentences of `agents/proofer.md` and of stage 1 held before stay, a finding of stage 1 still stands over the frame, and a frame with no table still has a reading.

## Nits

| What differs | Location |
|---|---|
| D5 says a case holds the four kinds "equal in both files". H1 and H4 word the fourth differently, "one of several members" and "one member of several", and the test holds each wording in its own file. | `agentory/threads/1798189007-a-frames-gap-passes-every-later-step/frame/plan.md` *Alternatives considered* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the inspection should also answer the issue case by case. The issue's title names it, and its *Direction* and *Done when* do not. | `agentory/threads/1798189007-a-frames-gap-passes-every-later-step/frame/questions.md` Q1 | a person |
| Whether framers fill the table, and how a round reads a filled one. No kept frame holds the table and this round spawns no agent. | `agentory/threads/1798189007-a-frames-gap-passes-every-later-step/frame/plan.md` *Operational impact* | the orchestrator, from the first frames drawn after the release |

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate skills/code-review/SKILL.md`, one `--replace` deleting ", and each acceptance row whose *Given* says less than the issue's words", one cutting the non-grounds to "a row of `gaps.md`, or that the base gives the same", with `--tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_review_axes.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -p no:xdist"` | 2 mutants, 2 SURVIVED: no case failed |
| The same two breaks with finding 2's strings in the clone's test, `--tests` naming that module alone | 2 mutants, 2 red |
| `bin/agentic mutate agents/proofer.md`, the citation of the new paragraph's heading changed, the three modules of the first row | red: `test_the_frames_word_is_no_ground_for_a_case_it_leaves_out` and `test_every_cited_section_stands_in_its_file` among them |
| `bin/agentic mutate skills/implement/frame-reading.md`, the citation of the framer's rule changed, the same modules | red: `test_every_cited_section_stands_in_its_file` |
| `bin/agentic mutate skills/implement/framing.md`, the citation of the template's *Cases left out* changed, the same modules | red: `test_every_cited_section_stands_in_its_file` |
| `python3 skills/implement/scripts/agentic.py section templates/records/sdd-design.md '### Cases left out'` | exit 0, the table and nothing else |
| A script comparing the five texts of `frame/design.md` *The wording* with the five files, whitespace flattened | each text stands word for word |
