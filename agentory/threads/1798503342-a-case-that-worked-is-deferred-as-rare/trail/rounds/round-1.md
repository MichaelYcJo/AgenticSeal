# Review round 1: 1798503342-a-case-that-worked-is-deferred-as-rare

```aicd
target: dc2e4b4e6 against 7b53bb676
```

`<root>` is the repository's top, `<round>` this round's scratch directory, and `<runs>` the orchestrator's scratch directory, which holds the four sessions of runs A and B.

## Findings

### 1. A session that resumes among the messages cannot tell how many went out, so the bound of four does not hold there

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/frame-reading.md:194`, `skills/implement/frame-reading.md:238`, `agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare/frame/design.md:44`, `agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare/frame/design.md:55`
evidence: executed `git grep -n -i -E 'in no record|which message|number of (the )?messages|count of messages|how many messages|these messages|messages counted' dc2e4b4e6 -- skills docs templates agents agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare`; executed `python3 -c "import json; print(json.load(open('<runs>/a1/run.json'))['result']); print(json.load(open('<runs>/a2/run.json'))['result'])"`
```

Why it matters: #2193 reports that nothing says when to stop sending cases back. The new bound is a count: "No more than four messages go in all, the reading's among them", with the question put once. No text has the orchestrator write down that a message went out, or which one put the question. The row of *Judgments of the run* on cases decided as built names the cases and their grounds alone. The search printed no sentence that asks for a count in a record.

Both sessions of run A took over a work item whose messages had gone out before, and neither could establish the count. The first reported that the records confirm two earlier messages, that its own is the third, and that its own is the last if one more had gone out that nothing confirms. The second reported that the records do not say how many went out, and that its message is the last if three had. A session that starts the count again may send four more framers, at about USD 2.1 each by `frame/grounding.md` F7.

`frame/design.md` S9 has a resumed session decide "by the same rules", and puts the cost at one message. That is the cost of a repeated question. It does not cover the count, which the rules also need.

The row on cases decided as built is written before the message goes, so it can hold the count with no new record. The reading's own row is written once the framer has answered, so the fix asks nothing before that message. S9 and H2 of the frame state the fact too and follow the fix. The search is a sample: a statement in other words escapes it.

```text
skills/implement/frame-reading.md, the "Built." bullet, its last sentence, in place of
"One row of *Judgments of the run*, apart from a reading's row and with none of its
numbers, names the cases decided as built and the grounds of each.":

  One row of *Judgments of the run*, apart from a reading's row and with none of its
  numbers, names the cases decided as built and the grounds of each. It also says how
  many messages to the framer have gone out, the reading's and the one about to go
  among them, and whether one of them put the question below. The orchestrator writes
  the row, or brings it up to date, and commits it before it sends any message after
  the reading's, one that holds rows to fill alone among them, so that a session that
  resumes reads the count there.

frame/design.md S9, from "Where no commit": the resumed session reads in that row how
many messages went out and whether the question was put, and goes on from there. Its
last cell: a case that reads the section.

frame/design.md H2: the same sentence on the count and on the question.

tests/text/test_a_case_the_frame_leaves_out_is_run.py,
test_a_barred_row_brought_by_a_built_case_asks_about_the_mechanism: pin "how many
messages to the framer have gone out" and "commits it before it sends any message after the reading's".
```

```aicd
verdict: fixed f5491341e
answer: The row on cases decided as built now says how many messages have gone out and whether the question was put, and the orchestrator writes it before each message after the reading's. The paste-ready fix also had the row committed before each message; that clause is left out, since `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The orchestrator commits its records at the points**, commits no record at such a step, so a resumed session reads the row in the working tree. S9 and H2 follow, and S9 says what stays uncounted, the reading's own message until the framer has answered it. Held by test_the_count_of_the_messages_stands_in_a_record_before_each_goes, seen red by `agentic red --from dc2e4b4e6` over the section. Cases that drive another program: none in tests/text/test_a_case_the_frame_leaves_out_is_run.py. The search of the evidence line, run again after the last fix commit, prints the row's new sentence, the places that cite the bound, and the frame's S9, which are right as they stand.
```

### 2. The sentence on what "each of these messages" may hold also covers the reading's message, which holds the proposals, and no case holds the sentence that excepts it

```aicd
severity: should
kind: promise not shown
location: `skills/implement/frame-reading.md:229`, `skills/implement/frame-reading.md:239`, `tests/text/test_a_case_the_frame_leaves_out_is_run.py:808`, `agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare/frame/design.md:55`
evidence: executed `git grep -n -F 'these messages' dc2e4b4e6 -- .`; executed `TMP_REPORT=<round>/report.txt bin/test tests/text/test_tmp_sentences.py -q -p no:xdist`
```

Why it matters: the paragraph counts "four messages in all, the reading's among them", and goes on "Each of these messages may also hold rows to fill, and nothing beside cases decided as built, the question and rows to fill". Read as written, that takes the proposals out of the reading's message. *The frame is read against the issue at the spawn* of the same file sends them there. The one thing that settles it is an earlier sentence of the paragraph, "The reading's message, and a message on a row that an answer first gave, go as stated above."

H2 promises that the reading's message stays as it is, and no case holds that. With the earlier sentence deleted, every case the probe ran stays green, so a later edit can drop it and leave the text barring proposals. Run B's session read the paragraph correctly and sent four proposals in its first message, so the harm is a possible misreading and not one a run showed.

The search printed two statements, the section's and H2's. `skills/implement/framing.md` says "A message after it may hold", which is right as it stands.

```text
skills/implement/frame-reading.md, in the paragraph opening "Where handling a case
brings a barred row", in place of "Each of these messages may also hold rows to fill,
and nothing beside cases decided as built, the question and rows to fill.":

  Each message after the reading's may also hold rows to fill, and holds nothing
  beside cases decided as built, the question and rows to fill.

frame/design.md H2: the same sentence.

tests/text/test_a_case_the_frame_leaves_out_is_run.py,
test_a_barred_row_brought_by_a_built_case_asks_about_the_mechanism, two facts:
  "The reading's message, and a message on a row that an answer first gave, go as "
  "stated above",
  "Each message after the reading's may also hold rows to fill, and holds nothing "
  "beside cases decided as built, the question and rows to fill",
```

```aicd
verdict: fixed f5491341e
answer: The sentence now reads "Each message after the reading's", in the section and in H2, and test_a_barred_row_brought_by_a_built_case_asks_about_the_mechanism pins it and the sentence that has the reading's message go as stated above, seen red on the old text by the same run. Cases that drive another program: none in tests/text/test_a_case_the_frame_leaves_out_is_run.py. The account of the read, at 297ddd87a: `agentic range agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare --from dc2e4b4e6 --out <scratch>/range.txt` printed 367 lines at f5491341e, read to line 367; the commit after it rewraps the two paragraphs and changes no word, read in its own hunks. The sample `git grep -n -i -E 'in no record|these messages|how many messages|messages went out|count and the question' -- . ':!agentory/threads' ':!docs/experiments'` printed no other statement the fix makes false. What it did not reach is a statement of the fact in other words.
```

## Confirmations

What matched: the change does what the issues ask, read in these cases. For #2200: a rare state under the bar on what worked at the base, a refusal the base gave, a refusal the issue asks to end, a state only an earlier version leaves, a deferral written before the rule, and a session that drew the frame itself. The bars now stand before any weighing, and "however rare the state is" holds of each of them (`skills/implement/frame-reading.md:151`). Both sessions of run A left the third row undeferred and wrote no exception for it, read in the clones they left. For #2193: a barred row brought by a built case, one an answer first gave, a row still to fill, and the last message. Run B's log holds two messages, its cost and times are those posted on the issue, and its one barred row reads `open`. The count after an interruption is finding 1. The control did not defer the row either, and `gaps.md` and the comment on #2200 both say so.

What matched: what worked before still works. The rules on a kept exception, an `open` row, a missed exception and a stop between the two writes stand unchanged but for "below" and "above", and each of those words points at text on that side. The round's text, the inspector's, `skills/implement/decisions-after-the-frame.md` and the templates cite the section by its heading or read only the word `deferred`, and none states the old form of the cell.

What matched: the tests protect the change, except as finding 2 states. The probe deleted each sentence the change wrote in the three texts, one at a time, and the cases of the changed module failed for each but five. One of the five is finding 2's. The others are two pointers to the section and two sentences of grounds in `docs/running/the-agent-set.md`.

What matched: the diff touches no seam between units of code. It changes texts and the cases that read them.

Cases that drive another program: none in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose changed cases read the tree's texts

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the new text, and not chance, keeps such a row from being deferred: the control on v0.69.7 did not defer it either | `agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare/gaps.md` *Not verified* | the orchestrator, from the tables of later runs |
| The whole suite, the repository-wide lint and the typecheck: `unverified` in the memo, as it should be | `agentory/threads/1798503342-a-case-that-worked-is-deferred-as-rare/gaps.md` *Not verified* | the broad run |

## Probes

| Command | Result |
|---|---|
| `TMP_REPORT=<round>/report.txt bin/test tests/text/test_tmp_sentences.py -q -p no:xdist`, a probe that deletes each sentence the change wrote in `skills/implement/frame-reading.md`, `skills/implement/framing.md` and `docs/running/the-agent-set.md`, one at a time, and calls the cases of `tests/text/test_a_case_the_frame_leaves_out_is_run.py` that take no argument, except the one that runs a command | 36 deletions red, 5 green: "What else such a message holds, and how many messages go", "The reading's message, and a message on a row that an answer first gave, go as stated above", and in the policy document "One exchange bounds the proposals", "That exchange does not bound the messages" and "The count and the question are in" |
| `diff -q` of `skills/implement/frame-reading.md` and `skills/implement/framing.md` between the plugin clone the runs used and the target | no difference |
| S9's case, a session that takes over among the messages: the `result` of `<runs>/a1/run.json` and `<runs>/a2/run.json` | each session says it cannot establish how many messages went out before it, finding 1 |
