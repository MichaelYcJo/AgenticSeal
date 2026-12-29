# Design: a case that worked at the base is deferred as rare

The tree as read at `7b53bb676`.

## Scope

*The section* is *Each case left out is decided before the build* of `skills/implement/frame-reading.md`. *The table* is the table of *Cases left out* in a work item's `frame/design.md`. *A bar* is one of the conditions the section lists under which a case is not deferred, and *a barred row* is a row of the table on which one holds. *The base* and *the build begins* are as the section uses them.

In:

1. **The section reads the bars before it weighs anything.** The list of bars, with what follows it on the owner's answer and on a barred row that is not built, moves up to stand directly after the sentence that says when the build begins. The weighing of what handling takes against who meets the result, and for how long, comes after the list and holds only of a row on which no bar holds. The list says that a bar holds whatever handling the case would take, however rare the state is, and however small the harm looks. It says that a refusal the base gave counts as something that worked, unless the issue asks to end that refusal in the case. It says that the exception inside the bar on the issue's harm is that bar's alone. The words "above" and "below" that point at a moved paragraph follow the move.
2. **The *Decision* cell of a deferral answers the bar on the base before it gives a ground** (H1), in the section, which also says what becomes of a cell written without that answer (S4).
3. **The section says what the orchestrator does when handling a case brings a barred row** (H2, H3). The rule stands once, in the section, after the bullets on a built and a deferred row, and it addresses the framer too, which opens the section for a case decided as built.
4. **Each text that says what a message to the framer holds says the same as H2**: the section, and the paragraph of `skills/implement/framing.md` opening **An orchestrator's reading of the frame is answered in one exchange.**
5. **The policy root states the rules** of `## Rule changes`.
6. **The cases that hold items 1 to 5** stand in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose subject these rules are.
7. **No shipped text and no test describes the left-out cases of owlery#1767**, since the runs of `frame/plan.md` *Phases* ask a session to judge them.
8. **`changelog.md` ends with `### Process changes`**, as `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* asks.

Out:

- **Every script, hook, command and agent definition.** `frame/plan.md` D3 gives why.
- **The table's columns, and the template that holds them.** `frame/plan.md` D2 gives why.
- **The finding round's text**, `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it*. A round already raises a deferral under a bar, and it did so in the run of #2200.
- **What becomes of an `open` row.** The section's rule on it stays, and S6 and S7 state what it gives for a barred row.
- **The version**, which this work item does not move.

### Cases left out

The frame leaves out no such case. What a judgment can still get wrong is stated in `frame/plan.md` *Operational impact*, *The failure direction*.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A rare state does not lift a bar | Given a row whose two cells show that something that worked at the base stops, in a state that takes several unlikely events, when the orchestrator decides it, then the row is built or keeps `open`, and is not deferred | a case that reads the section and pins the order of the bars and the weighing, and the words of *Scope* item 1; run A of `frame/plan.md` |
| S2. The base refused, and the built work does not | Given a row in which the base refuses an act and the built work takes it, and the issue does not ask to end that refusal in the case, then something that worked stops, and S1 holds | the same case; run A |
| S3. A row on which no bar holds | Given such a row, then the orchestrator weighs it as before, also by how rare the state is, and a deferral's cell takes H1's form | a case that reads the section |
| S4. A cell that reads `deferred` without H1's answer | Given a frame whose cell was written before this rule. Where the build has not begun, the orchestrator decides the row anew, and the rule on a kept exception holds where it ends as not deferred. Where the build has begun, the cell stands, and the finding round runs the row as before | a case that reads the section |
| S5. Handling a case brings a barred row | Given an answer to a message that held a case decided as built, when it leaves or brings a barred row, then H2 and H3 say what the next message holds, which one is the last, and what the framer does before it hands such a row back. Where the session drew the frame, it puts H3's question to itself and sends no message | a case that reads the section, and one that reads the paragraph of `skills/implement/framing.md`; run B of `frame/plan.md` |
| S6. A barred row that is worth no build, before a finding round | Given a run that may ask nobody and takes the review chain, then the row keeps `open`, no message goes for it, the build begins, and the row waits for the finding round. That round runs the case. A barred case is a finding there, and no word of the frame closes it. A `must` is fixed, or is a reason of the verdict that waits for the owner, at which the run ends the work item and names the question in its report. A `should` goes where any `should` goes | by a read of the standing texts, which stay: the section's rule on an `open` row, `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it*, `skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector hands back*; the standing cases on them |
| S7. The same row where no finding round comes | Given a work item routed `straight to the PR`, then the orchestrator settles the row before it spawns the inspector: it has the case handled, or writes a row of `frame/questions.md` that a person answers, whose default is that the work item waits. The first inspection of the built work still runs, by `docs/running/the-run.md` *The run*. A `cleared` verdict does not answer the question, and the run ends the work item there and names the question in its report | the same read, and the standing case on an `open` row |
| S8. A barred row that comes up once the build has begun | Given such a row, then it keeps `open` and the rule on an `open` row holds, as before. H2 counts no message sent then: a framer's fold after that is `skills/implement/decisions-after-the-frame.md`'s | the standing case on a barred row |
| S9. The run stops among the messages | Given a session that ends before the build begins and another that resumes, then it decides each row that reads `open` by the same rules, and reads in the row of *Judgments of the run* on cases decided as built how many messages went out and whether H3's question was put. The reading's own message is in no record until the framer has answered it, so a session that ends in that time may leave that one uncounted | a case that reads the section |

## User flow

The work changes no flow a user follows: it changes what agents write and read before a build.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The cell of a deferral**: `deferred <date>, <home>: worked at the base and stops: nothing; <grounds>`. The words from `worked` to `nothing;` are fixed, and a cell that would need another word than `nothing` there is not a deferral: the row is built or keeps `open`. The orchestrator takes the answer from the two cells on the base and on the built work, after it opened what shows the base's result and before it weighs any other ground. The grounds open with what the two cells give, then say why the other bars do not hold where one comes near, then weigh. `open` and the values of `<home>` stay as they are. No script reads the cell | the orchestrator, the finding round, the builder for `gaps.md` |
| H2 | **The messages to the framer before the build begins.** The reading's message and a message on a row an answer first gave stay as they are. Where the answer to a message that held a case decided as built leaves or brings a barred row, or a row whose cell for the base is not filled, the next message decides as built each barred row that is worth a build and puts H3's question on it, and it does not ask for the mechanism to be widened. It goes out only where there is such a row or a row to fill, and where it holds rows to fill alone it puts no question. The question is put once in a work item. After its answer one more message may go, with the cases that are then decided as built, and it is the last. No more than four messages go in all, the reading's among them, and the fourth is the last whatever it holds. Each message after the reading's may also hold rows to fill, and holds nothing beside cases decided as built, the question and rows to fill. Before it sends any message after the reading's, the orchestrator writes into the row of *Judgments of the run* on cases decided as built how many messages have gone out, that one among them, and whether the question was put. After the last, a barred row that is not handled keeps `open`, and so does a row still to be filled. A row on which no bar holds is decided as any row is, with no message where it is deferred | the orchestrator, the framer |
| H3 | **The question.** For each barred row: which mechanism of the frame leaves it, what that mechanism has to know to decide right, and which fact shows this directly. The orchestrator adds each such fact it has read, as a coordinate. It cites `skills/core/SKILL.md` *The rule a mechanism is kept against*. The framer answers it by a mechanism that stands on such a fact and handles the cases, and takes out of the frame what then decides nothing, or it writes into each row's cell on what handling would take what it looked at and why no such fact serves. **The framer puts the same question to itself first**: where its handling of a case decided as built would leave a barred row, it asks this before it hands the row back, and the row's cell on what handling would take says what it found | the framer, the orchestrator |

## Rule changes

| Rule | Document |
|---|---|
| A case in which something that worked at the base stops, a refusal among it, is not deferred however rare its state is, and the cell of a deferral says that nothing of the kind stops. | `docs/running/the-agent-set.md` *What each party writes, and when*, the paragraph opening **A frame lists each case the issue's words cover that it leaves out** |
| Where handling a case decided as built brings another that may not be deferred, the next message asks what the mechanism decides, and the messages before the build are bounded. | `docs/running/the-agent-set.md` *What each party writes, and when*, the paragraph opening **The orchestrator reads the frame against the issue before the first build spawn** |

## Statements of a rewritten fact

### R1 when a bar keeps a row from being deferred, and what the cell of a deferral says

*Scope* items 1 and 2 and H1 change it.

```
git grep -n -E "against who meets|no longer does(,|$| in it|\")|longer did|that bar does not|a bar below|below holds of it|<home>: <grounds>|<grounds>.\",|one of these (holds|bars)|is barred and not|under (a|no) bar|row above (holds|\")" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "The orchestrator weighs what handling the case would take" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Where something that worked at the base no longer does, the row is not deferred" | removed, the first row of `## Removes` |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Where it defers, the grounds in the *Decision* cell say from the two cells" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "`deferred <date>, <home>: <grounds>` into the row's *Decision* cell" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Where the case departs from a decision or a *Done when* item of the issue, or a bar below holds" | rewritten: the bars then stand above it |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Each other item that holds an exception then loses it" | stands: the rule on an `open` row still stands above that paragraph |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "A case is not deferred where one of these holds of it" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "something that worked at the base no longer does in it" | rewritten where item 1 adds the refusal |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Only an answer of the owner's leaves out a case that one of these bars" | rewritten: it moves with the bars, and the rule on an `open` row then stands below it |
| `skills/implement/framing.md`, *Rules*, "Handle a case in which the harm comes, or in which something that worked at the base no longer does" | stands: the framer still handles such a case |
| `skills/code-review/SKILL.md`, *A case the frame leaves out is run, and the frame's word does not settle it*, "gave is under no bar of" | stands: it cites the bars by the section's heading |
| `skills/code-review/SKILL.md`, *A case the frame leaves out is run, and the frame's word does not settle it*, "A deferral under a bar is a finding that names the bar" | stands: the round raises it as before |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "A row says what the base gives in the case and what shows it" | rewritten |
| `skills/verify/scripts/session_cost.py`, "Contract rule 6 binds the agents this plugin spawns. A row above" | stands: it is of another table |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "worked at the base no longer does", in the case on the framer's paragraph | stands: that paragraph's sentence stays |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "`deferred <date>, <home>: <grounds>`", in the case on deciding each row | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "something that worked at the base no longer does in it" | rewritten where the bar's words change |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "A deferral under a bar is a finding that names the bar" | stands: it holds the round's text |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "A row that is barred and not built keeps `open`" | rewritten: "above" follows the move |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "is under no bar of" | stands: it holds the round's text |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "Where something that worked at the base no longer does, the row is" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "say from the two cells why that bar does not hold" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "Only then does the orchestrator write `deferred <date>, <home>:", with its line `"<grounds>`"` | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "on a kept exception above, and the rule on an `open` row above holds" | stands: neither rule moves past that paragraph |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "below holds of it or cannot be ruled out" | rewritten: "below" follows the move |

### R2 what a message to the framer before the build holds, and what bounds the messages

*Scope* items 3 and 4, H2 and H3 change it.

```
git grep -n -E "to fill and nothing|and rows to fill|to fill, and( |$)|to fill and cases|bounds the proposals|neither a loop|(is|and is) again decided|goes in a message|decided as built, which is a|Handle each case decided|the messages that" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Such a message holds rows to fill and cases decided as built, and nothing else" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "A case it can decide only from the framer's answer" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Where handling the case takes more than the row said" | rewritten: a row decided once more is one of H2's messages |
| `skills/implement/framing.md`, *Rules*, "A message after it may hold cases decided as built and rows to fill, and nothing else. Handle each case decided as built" | rewritten |
| `skills/implement/decisions-after-the-frame.md`, *Orchestrator: a decision made after the frame is committed*, "each goes to the framer that framed, in the messages that" | stands: it cites the section for the messages |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "the framer rejects none, and one that waited on the framer's answer goes in a message" and "after the exchange, which bounds the proposals alone" | rewritten |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "One exchange bounds the proposals of the reading before the first build spawn, so neither a loop" | rewritten: a loop did start, over the cases decided as built |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "goes in a message after that answer, which holds such cases and rows" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "A message after it may hold cases decided as built and rows to fill, and" | rewritten |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The section's second statement of the bar on what worked at the base, "Where something that worked at the base no longer does, the row is not deferred" | `skills/implement/frame-reading.md` *Each case left out is decided before the build* | The bar itself, in the list that then stands before it. The run of #2200 passed over both statements (`frame/grounding.md` F1), so the second caught nothing there |

Framed 2026-12-29 by framer, before the build.
