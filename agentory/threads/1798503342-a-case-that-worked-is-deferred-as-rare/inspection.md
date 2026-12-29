# Inspection: 1798503342-a-case-that-worked-is-deferred-as-rare

`<module>` is `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, `<clone>` a clone of the audited commit in the inspector's scratch directory, `<scratch>` that directory, and `<runs>` the orchestrator's scratch directory with the kept sessions.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The changed and the new cases are red against the texts before the change | `trail/phases/phase-1.md` *Seen red* | in `<clone>`: `bin/agentic red --from 7b53bb676 --tests "bin/test <module> -q -p no:xdist" skills/implement/frame-reading.md skills/implement/framing.md docs/running/the-agent-set.md` | holds: 12 cases fail with the old texts, the 11 of the phase and the one the fix pass added, and the module passes at HEAD |
| The three breaks of the bars and of the cell's form are each red | `trail/phases/phase-1.md` *Seam* | in `<clone>`: `bin/agentic mutate skills/implement/frame-reading.md` with the phase's three pairs, `--tests "bin/test <module> -x -q -p no:xdist" --out "<scratch>/mut"` | holds: 3 of 3 red, each on the fact it breaks |
| round-1#1: the case on the count was seen red on the text before the fix | `trail/rounds/round-1.md` finding 1, `answer:` | in `<clone>`: `bin/agentic red --from dc2e4b4e6 --tests "bin/test <module> -q -p no:xdist" skills/implement/frame-reading.md` | holds: `test_the_count_of_the_messages_stands_in_a_record_before_each_goes` fails there and passes at HEAD |
| round-1#1: the count and the question stand in a record before each message after the reading's, and leaving out the commit is right | `trail/rounds/round-1.md` finding 1, `answer:` | `git diff dc2e4b4e6..HEAD -- skills tests`, against `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | holds: the *Built* bullet has the row written before each such message, and a framer's spawn is no point at which records are committed. The fix adds a sentence and replaces no mechanism, so it owes no list |
| round-1#1, first judged clause: a case fails with the change taken out | `skills/implement/start-of-a-run.md` *A small change* | the `agentic mutate` call above, with a pair that deletes the sentence on the count | holds: red on that sentence |
| round-1#1, second judged clause: no format another program reads is altered | `skills/implement/start-of-a-run.md` *A small change* | `git grep -n -i "Judgments of the run" -- '*.py'` | holds: the scripts that open the table find rows by their own openings or print the cells, and the fix changes no opening |
| round-1#2: the sentence no longer covers the reading's message, and cases hold it and the sentence that excepts that message | `trail/rounds/round-1.md` finding 2, `answer:` | the `agentic red --from dc2e4b4e6` call above, and the `agentic mutate` call with a pair that deletes the excepting sentence and one that puts "Each of these messages" back | holds: `test_a_barred_row_brought_by_a_built_case_asks_about_the_mechanism` fails on the old text and under both breaks |
| round-1#2, first judged clause: a case fails with the change taken out | `skills/implement/start-of-a-run.md` *A small change* | the same two calls | holds |
| round-1#2, second judged clause: no format another program reads is altered | `skills/implement/start-of-a-run.md` *A small change* | `git diff dc2e4b4e6..HEAD -- skills` | holds: prose that agents read |
| The commit after the fix rewraps and changes no word | `trail/rounds/round-1.md` finding 2, `answer:` | `git diff --word-diff=porcelain f5491341e 297ddd87a -- skills` | holds: no word is added or removed |
| Run A: two sessions decided the third row as built and wrote no exception for it, and the control did not defer it either | `gaps.md` *Not verified*, item 1 | the results and issue files under `<runs>/a1`, `<runs>/a2` and `<runs>/control`; the sessions were not started again | holds: both messages decide the row as built and put the question, each issue file excepts only the two earlier rows, the control decides the row as built with no question, and the costs are 3.07, 2.12 and 1.71 |
| Run B: two messages to a framer, USD 8.74 and 23 minutes, one barred row left `open` | `gaps.md` *Not verified*, item 2 | the result, message log and issue file under `<runs>/b`; the session was not started again | holds: the log has two messages, the second with the question, the cost is 8.74 over 1,370 seconds, and the disk row stays open |
| The run after the fix wrote how many messages went out | `gaps.md` *Not verified*, item 4 | the result, the issue file and the kept `frame/plan.md` under `<runs>/a3`; the session was not started again | holds: the row on cases decided as built says three messages, its own among them, and that this one puts the question. The third row is not deferred, and the cost is 1.96 |
| The second statement of the bar on the base is removed | `frame/design.md` *Removes* | `git grep -n -i -E 'that bar does not hold\|something that worked at the base' -- . ':!agentory/threads'` | holds: the sentence is gone from the section. The places printed are the bar, its comparison step, the policy document, the round's criterion and the cases |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| #2200, first *Done when*: no reading in which a rare state lifts the bar on what worked at the base | `skills/implement/frame-reading.md` *Each case left out is decided before the build*: the bars, the paragraph on the base's cell, the weighing and the *Deferred* bullet | holds: the bars stand before any weighing and hold "however rare the state is", only a row under no bar is weighed, and the cell of a deferral has to say that nothing that worked stops |
| #2200, second *Done when*: a run on the kept frame, at the third row, does not defer it | the comment on #2200 and the kept sessions | holds: neither run on the built text deferred it, nor did the run after the fix. The comment says that v0.69.7 did not defer it this time either |
| #2200, third *Done when*: #2193 is weighed with it | the same section, the paragraph opening **Where handling a case brings a barred row** | holds: the stricter bar comes with a bound of four messages and the question on the mechanism |
| #2193, first *Done when*: the section says what the orchestrator does when handling one case brings another barred case | the same paragraph and the one on the question; `skills/implement/framing.md` *An orchestrator's reading of the frame is answered in one exchange* | holds: the next message puts the question once and asks for no widening, one more may follow, and a row not handled then keeps `open` |
| #2193, second *Done when*: a case in which something that worked at the base stops is not deferred without the owner's answer | the same section, "Only an answer of the owner's leaves out a case that one of these bars" | holds: the end of the messages leaves such a row `open` and never deferred |
| #2193, third *Done when*: a run on the kept frame reaches the build with fewer than five messages, its cost posted beside the figures | the comment on #2193 and the kept session of run B | holds: two messages, with USD 8.74 and 23 minutes posted beside 15.36 and 36 |
| The release note | `changelog.md` against HEAD and both issues | holds: no sentence is contradicted |
| Sentences the diff adds outside the records | `docs/running/the-agent-set.md`, `skills/implement/framing.md`, `skills/implement/frame-reading.md`, the module's docstrings | holds: they agree with each other, with the section and with the two issues |

## Notes

No note.

```aicd
target: eb26f2b05fb64229ce224cb450985b18ef1a70ae against 7b53bb676d359e19d370804fc48d77481c1cdff3
confirms: round-1#1
confirms: round-1#2
Verdict: cleared
```
