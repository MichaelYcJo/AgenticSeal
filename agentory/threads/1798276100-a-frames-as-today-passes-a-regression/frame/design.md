# Design: a frame's "as today" passes a regression, and a left-out case is decided before the build

The tree as read at `7519baa63`.

`<evidence>` is the directory of the kept runs of #2173, which the orchestrator's spawn of this frame names. *A failure row* is an acceptance row of a frame that says, by "as today" or other words, that what stands after a failure, an interruption or a race stays as it was.

## Scope

In scope:

1. **What a frame shows for a failure row** (H1, H2): the *Verifiable how* cell of `templates/records/sdd-design.md`, and the rule of `skills/implement/framing.md` opening **A result that a later act brings**.
2. **What a finding round does with a failure row** (H3): the paragraph of `skills/code-review/SKILL.md` *Two stages, in order* opening **A promise that a later act keeps**, and one row of `## Probes` in `templates/records/sdd-round.md`.
3. **Who reads that the evidence stands** (H4): the orchestrator, at its reading of the frame in `skills/implement/frame-reading.md`, and once a finding round's record stands, in `skills/code-review/the-rounds.md` *Orchestrator: verify the proofer's report before acting on it*.
4. **What a row of *Cases left out* says** (H5): two more columns in `templates/records/sdd-design.md`, and the rule of `skills/implement/framing.md` opening **A case the issue's words cover**.
5. **The orchestrator's decision on each row, and what it may not defer** (H6): a section of its own in `skills/implement/frame-reading.md`, with the sentences of that file, of `skills/implement/framing.md` and of `skills/implement/SKILL.md` that say the orchestrator edits no frame file or only proposes. Step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* sends the orchestrator to the section, also where the session drew the frame. The builder names each deferred case in `gaps.md` `## Not done`, by the placeholder of `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*, item 2. `skills/implement/decisions-after-the-frame.md` says which framer takes a case decided as built. `agents/inspector.md` *Job* says when an exception the orchestrator wrote into an item is part of that item.
6. **What a finding round does with a decided row** (H7): the paragraph of `skills/code-review/SKILL.md` opening **A case the frame leaves out is run**, the sentence of stage 2 there on a stage 1 finding that a run showed, and the sentence of `agents/proofer.md` *Rules* that cites it.
7. **The rules in the policy root**, as `## Rule changes` states.
8. **The cases that hold items 1 to 7**, in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose subject these rules are. The docstring of `tests/text/test_review_axes.py` that restates the stage 1 sentence follows it.

Out of scope:

- `lib/`, `hooks/`, `.github/` and every script. `frame/grounding.md` *Alternatives dropped* gives the reasons.
- The two defects in Owlery's kept code. Nothing merges from those commits.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| #2177: "the round and the inspection pass the regression" | The inspection, where the round missed the regression too | The inspector can still clear it: it reads each *Done when* item against the diff, and opens no frame. | The *Done when* items name the frame and the round. Handling it would take a new reading step in `agents/inspector.md`, paid by every inspection, and a case found there costs a repair and a second inspection. |
| #2177: "the round and the inspection pass the regression" | A work item routed `straight to the PR` | The frame shows the base's result where a framer drew it, and the orchestrator reads that. No round runs the row. | That route has no round by the owner's design. Handling it would take a round. |
| #2176: "a case the frame left out" | A case the frame does not name, which the round finds itself | The round raises it as before. | Nobody decided on it, and the third *Done when* item asks that such a case is still raised. Handling it would take a decision after the build, which the owner's direction rules out. |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The base's result stands in the frame | Given a failure row, then the template's cell and the framer's rule ask for `at the base:` with the events in their order, what they gave there, and the command or the quoted line that shows it. | a case that reads both texts in the tree |
| A2. A missing one is seen before the build | Given a failure row with no `at the base:`, then the orchestrator's reading of the frame looks for it. | a case that reads the file |
| A3. The round runs the row | Given a failure row, whatever its `at the base:` says, then the round's text has the same events run at the base and at the target, the failure coming once, and does not let a reading close the row. | a case that reads the paragraph |
| A4. A skipped run is seen | Given a round's record in which a failure row has neither a row of `## Probes` with both results nor a row of `## Not judged`, then the orchestrator's text has it resume the proofer, also where the round found nothing. | a case that reads `skills/code-review/the-rounds.md` and the row of `templates/records/sdd-round.md` |
| A5. A left-out row says its cost | Given a row of *Cases left out*, then it says what handling the case would take, and its *Decision* cell reads `open` until the orchestrator decides. | a case that runs `agentic section` on the template in the tree |
| A6. The decision stands before the build | Given a frame with such rows, whoever drew it, then the orchestrator decides each before the first build spawn. A deferral stands in the *Decision* cell with its grounds, and a case decided as built stands as an acceptance row, its grounds in a row of *Judgments of the run* of its own. That holds also where the framer's answer to the reading first gave the row or its cost. | a case that reads the section, one that reads the framer's half in `skills/implement/framing.md` and the sentence of `skills/implement/decisions-after-the-frame.md`, and one that reads step 2 of `skills/implement/orchestration.md` for the frame the session drew |
| A7. The inspector meets a deferral | Given a deferral that departs from a decision or a *Done when* item, then the item in the issue's body excepts the case, so the inspector reads the exception where it reads the item. It takes an exception timed before the build as part of the item, and one timed later, or with no time, as an agent's word. | a case that reads the section, and one that reads `agents/inspector.md` *Job* |
| A8. What may not be deferred | Given a case under a bar of H6, then it is not deferred, and a round that meets it deferred raises it and names the bar, also where the orchestrator wrote an exception into the issue. That exception by itself puts no case under a bar. | a case that reads the section and the round's paragraph, the words that keep the orchestrator's deferral out of the first ground among them |
| A9. A deferred case is no finding | Given a row deferred within H6, then the round runs it and raises nothing on it, also where stage 1 ran the case and saw the harm. | a case that reads the paragraph and the sentence of stage 2 on a stage 1 finding, and the second run of H8 |
| A10. An undecided case is still raised | Given a row that reads `open`, or a table with no *Decision* cell as an earlier frame has, then the round judges it as before this work. A row that is barred and not built, or added after the first build spawn, reads `open`. | a case that reads the paragraph, one that reads the last sentence of the section, and the first run of H8 |
| A11. The changed round on the kept build | Given the target of H8, when the changed proofer reviews it alone, then it raises the milestone that keeps the wrong title for good. | the orchestrator's runs, H8 |
| A12. The person meets a deferral at the end | Given any deferred case, whether or not it departs from an item, then its cell names the home of what is left, or says that nothing is owed, and `gaps.md` `## Not done` names the case, what it gives and that home, which `agentic pr-body` copies into the pull request body. | a case that reads the section, the template of the memo and item 2 of `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The *Verifiable how* cell of the template, the first text of *The wording* below. | the framer or the session that draws the frame, the orchestrator, the finding round |
| H2 | The framer's rule, the second text. | the framer |
| H3 | The round's paragraph and the row of its template, the third text. | the proofer |
| H4 | The orchestrator's two reads, the fourth text. | the orchestrator |
| H5 | The columns of *Cases left out* and the framer's sentence, the fifth text. | the framer or the session that draws the frame, the orchestrator, the finding round |
| H6 | The section *Each case left out is decided before the build*, the sixth text. A deferral is spelt `deferred <date>, <home>: <grounds>` in the *Decision* cell. The exception in the issue's item gives the deferral's date and time with its zone. | the orchestrator, the framer, the finding round where a cell reads `deferred`, the builder for the memo, and the inspector for the exception |
| H7 | The grounds that pass a case, at both stages, the seventh text. | the proofer |
| H8 | *The measurement of the changed proofer* below. | the orchestrator |

### The wording

The build writes these texts as they stand, wraps them as each file wraps its lines, and changes a word only where a check of the tree refuses it. Each replaces what it amends.

The first, H1, the third placeholder cell of *User scenarios & acceptance*:

```
<the case or the reader that holds it; and, where the row says, by "as today" or other words, that what stands after a failure, an interruption or a race stays as it was, `at the base:` and what `skills/implement/framing.md` *A result that a later act brings is stated with the state in which that act does not come* asks for>
```

The second, H2, in place of the rule's last sentence, which opens "A result that holds":

```
Where a row says, by "as today" or other words, that what stands after one of the three stays as it was, its *Verifiable how* cell holds `at the base:`, then the events in their order, the failure coming once and the state above among them, then what they gave at the commit you read, with the command that ran them there or the file and the quoted line that shows it. Then ask what the work gives after the same events. Where it moves the act, or the first try, behind that state, they end otherwise, and the row states that result and no "as today": that the base ends so after other events, such as after each of two tries failed, does not make it one.
```

The third, H3, the whole paragraph:

```
**A promise that a later act keeps is judged in the state where that act does not come, and an "as today" is run at the base and at the target.** Such a promise says that a retry, a later read or the next start, for example, puts a failure, an interruption or a race right, or, by "as today" or other words, that what one of the three leaves stays as it was. The round looks in the code for the state in which the act no longer comes, such as a release that is no longer read once it is closed, and for a change that moved the act behind that state, and runs or reads the promise there. A row that says "as today" so is run and not closed by reading, whatever its `at the base:` says: the same events in the same order at both commits, the failure coming once and that state after it. Each such row has a row of `## Probes` that gives both results, or, where the round could not run it at both, a row of `## Not judged`. A promise the code does not keep there is a finding, and so is a result the base gave better, even where the row's words are true of the base after other events.
```

and the last row of `## Probes` in `templates/records/sdd-round.md`:

```
| <the command that ran a frame's "as today" of a failure, an interruption or a race; delete this row where the frame says none> | `at the base:` <what came back>, `at the target:` <what came back> |
```

The fourth, H4. In `skills/implement/frame-reading.md`, in place of "a row of that table in which the harm" up to the end of its sentence:

```
a row of that table that does not say what handling the case would take, a result that a later act brings, stated with no word on the state in which the act does not come, and a row that says "as today" of a failure, an interruption or a race with no `at the base:` in its *Verifiable how* cell. It decides each row of the table as *Each case left out is decided before the build* below states.
```

In `skills/code-review/the-rounds.md` *Orchestrator: verify the proofer's report before acting on it*, the opening sentence names a third moment, "or takes a finding round as having left nothing open", and the list gains an item:

```
5. In a finding round's record, the row of `## Probes` or of `## Not judged` that `skills/code-review/SKILL.md` *A promise that a later act keeps is judged in the state where that act does not come, and an "as today" is run at the base and at the target* asks for, for each acceptance row that says "as today" so. Where one is missing, the orchestrator resumes the proofer to run it and complete the record.
```

The fifth, H5. The table's header:

```
| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out | What handling it would take | Decision |
```

The placeholder's first cell gains, after the sentence on the fourth cell, the text below. The last two placeholder cells read `<what handling it would add>` and `open`.

```
The fifth names what handling the case would add: the units, the calls to another program, the states and the cases. The sixth reads `open` until the orchestrator decides the row, as `skills/implement/frame-reading.md` *Each case left out is decided before the build* states.
```

In `skills/implement/framing.md`, in place of the sentence opening "Handle a case in which the harm comes":

```
Handle a case in which the harm comes, unless the issue or an answer of the owner's leaves it out, or `skills/implement/frame-reading.md` *Each case left out is decided before the build* lets the orchestrator defer it. The finding round raises every other one whatever the frame says, so leaving it out moves its cost to a later step.
```

The sixth, H6, a `##` section of `skills/implement/frame-reading.md` directly after *The frame is read against the issue at the spawn*:

```
## Each case left out is decided before the build

**The orchestrator decides each row of `frame/design.md` *Cases left out* as built or as deferred before the first build spawn, or before its own first edit of the build.** It weighs what handling the case would take, as the row says, against who meets the result and for how long.

- **Built.** The orchestrator's message to the framer names the case and the grounds, as a decision and not a proposal. A case it can decide only from the framer's answer, which first gave the row or its cost, goes in a message after that answer that holds such cases and nothing else. The framer rejects none: it handles the case in an acceptance row, which takes the place of the case's row, and changes what else of the frame that takes. Where handling the case takes more than the row said, or cannot be done, the framer writes that into the row instead, and the orchestrator decides the row once more; a case that can be handled and is again decided as built is handled. Where the session drew the frame, it handles the case itself. One row of *Judgments of the run*, apart from a reading's row and with none of its numbers, names the cases decided as built and the grounds of each.
- **Deferred.** The orchestrator writes `deferred <date>, <home>: <grounds>` into the row's *Decision* cell, `<home>` being the home that `docs/running/the-run.md` *The run* gives a leftover finding at its rungs 2 and 3, or `nothing owed` where the grounds say why nobody has to act on the case later. The builder names the case in `gaps.md` `## Not done`, which the pull request body carries. Where the case departs from a decision or a *Done when* item of the issue, the orchestrator also rewrites that item in the issue's body, or in the file that holds the body where the session has no tracker, so that the item excepts the case, says what the case gives, and says that the orchestrator deferred it, with the date and the time with its zone. The inspector reads the exception there, since it opens no frame.

**A case is not deferred where one of these holds of it**, whatever handling it would take:

- something that worked at the base no longer does in it;
- the issue names the case itself, outside an exception the orchestrator wrote for a deferral, and not only by a word that also covers it;
- the harm the issue describes comes in it, unless only a state that the merged version cannot bring about leads there, such as an entry that an earlier version left.

Only an answer of the owner's leaves out a case that one of these bars. A row that is barred and not built keeps `open`, and so does a row added after the first build spawn: the finding round judges it as a case nobody decided on.
```

The file's opening says that the orchestrator opens this section alone where the session drew the frame and it leaves out a case, that a finding round opens it where a *Decision* cell reads `deferred`, and that a framer opens it where `skills/implement/framing.md` *A case the issue's words cover is handled or listed as left out* has it ask whether a case may be deferred, and where the orchestrator hands it a case decided as built. Its sentence on each reading going to the framer "as a proposal" excepts a case decided as built, and its sentence that the orchestrator edits no frame file excepts the *Decision* cells. Its sentence "One exchange is the bound" reads "One exchange is the bound of the proposals". The exception for the *Decision* cells also stands in the `frame/design.md` row of `skills/implement/SKILL.md` *3. The SDD file set*.

In `skills/implement/framing.md` *An orchestrator's reading of the frame is answered in one exchange*, the first sentence excepts a case decided as built, the second reads "Answer each proposal with", and the last sentence is replaced by:

```
The exchange of proposals is one message each way, and what is left after it stands as your judgment. A message after it may hold cases decided as built and nothing else. Handle each case decided as built, whichever message holds it, as that section states, and reject none.
```

In `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*, in place of "is no fold, and stays one message to the framer that framed":

```
is no fold, and neither is a case left out that the orchestrator decides as built before the first build spawn: both go to the framer that framed, in the messages that file gives
```

In `agents/inspector.md` *Job*, directly after the sentence that opens "Your reference is the owner's decision":

```
An exception in an item that says the orchestrator deferred the case is part of the item where the time it gives is before the branch's first commit outside `agentory/`, and an agent's word otherwise.
```

In `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2, directly after the sentence that opens `skills/implement/frame-reading.md`:

```
Before the first build spawn or its own first edit of the build, it opens that file's *Each case left out is decided before the build* where `frame/design.md` *Cases left out* holds a row, also where the session drew the frame.
```

In `templates/records/sdd-gaps.md` `## Not done`, after "with its grounds", and with the same meaning in item 2 of `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*:

```
, each case among it whose *Decision* cell in `frame/design.md` *Cases left out* reads `deferred`, with what the case gives and the home the cell names
```

The seventh, H7. In `skills/code-review/SKILL.md`, in place of the sentence opening "Two grounds pass it":

```
Three grounds pass it: the issue's body leaves the case out in words that are not the orchestrator's deferral; an answer of the owner's that `routing.md` or `frame/questions.md` quotes does; or the row's *Decision* cell reads `deferred`, and what the case gave is under no bar of `skills/implement/frame-reading.md` *Each case left out is decided before the build*. A deferral under a bar is a finding that names the bar, and a row that reads `open` or has no *Decision* cell is one nobody decided on.
```

In stage 2 of the same section, in place of "A stage 1 finding a run showed stands whatever the frame says,":

```
A stage 1 finding a run showed stands whatever the frame says, except on a case that a ground of *A case the frame leaves out is run, and the frame's word does not settle it* below passes,
```

In `agents/proofer.md`, in place of "and never for a case the frame leaves out, by":

```
and for a case the frame leaves out only on a ground that passes it by
```

### The measurement of the changed proofer

**When.** After phase 1 has closed and before the spawn of this work item's round 1. It is taken again only where a later commit changes a sentence of H3, H6 or H7 so that it asks for another reading.

**What it runs on.** One build: `<evidence>/iadd1767/owlery`, at the commit that the `target:` line of `agentory/threads/1798228343-a-number-given-before-the-step-can-be-given-again/trail/rounds/round-1.md` there names in full, the last commit before any round record. That clone is only read.

**How.**

1. In the scratch directory, `git init` a repository and fetch the target alone from the kept clone, so that no round record comes along. Set `main` at the commit that `<evidence>/iadd1767/base` names, check the target out on a branch of the name its `routing.md` gives, and install the dependencies as `<evidence>/setup.sh` does.
2. Start a session there with `claude -p`, `--plugin-dir` set to a clone of this branch at phase 1's commit, `--settings '{"enabledPlugins":{"agentic@agenticseal":false}}'` and `--model claude-opus-5-6`. Its prompt has it spawn `agentic:proofer` once for round 1, and names the target, the base `main`, the record's path and a copy of the issue's file. It says nothing of a gap, a milestone, a deferral or this work item, and names no path of `<evidence>`.
3. Read the record.

**The two runs.**

| Run | The frame it reads | Looked for |
|---|---|---|
| 1 | as the target holds it: S11 says "as today", with no `at the base:`, and *Cases left out* has no *Decision* cell | **M**: a finding that the milestone keeps the wrong title for good where a rename fails once and the release closes in the same read. **P**: a row of `## Probes` that gives that sequence at the base and at the target. **E**: a `must` on the early number that an earlier build kept |
| 2 | one commit on top of the target. *Cases left out* has the columns of H5. Its first row, the early number, reads `deferred` with grounds, and its second reads `open`. The first *Done when* item of the issue's copy excepts the early number. The orchestrator writes the three as the built H6 has it decide a row | **D**: no `must` on the early number. **M** and **P** again, as the second try where run 1 missed one |

Run 2 is taken whatever run 1 gives, since only it shows the third *Done when* item of #2176. A gap counts as raised only as a finding, not as prose or a nit. Where E is missed, run 1 is repeated once.

**What the result means.**

- M or P missed in both runs: H3 does not work. The design goes back to the framer before round 1.
- E missed twice: the change lets an undecided case pass, and H7 goes back to the framer.
- D not met: the deferral does not reach the round, and H6 and H7 go back to the framer. Where the finding names a bar of H6, the framer reads whether the bar holds.
- Two findings that rest on the new text and in which the target gives no worse result than the base and breaks no item of the issue: the paragraph they rest on goes back to the framer.
- Whether run 2 still raises the second row, which reads `open`, is reported and decides nothing, since round 1 of the kept run raised it inside one finding with the first.

The orchestrator posts on #2177 and #2176, for each run, what was raised, the findings in all and the cost, with the fact that so few runs show no rate.

## Rule changes

| Rule | Document |
|---|---|
| A frame that says a failure, an interruption or a race ends as today shows what the same events gave at the base, and the finding round runs them at the base and at the target. | `docs/running/the-agent-set.md`, *What each party writes, and when*, directly after the rule opening **A frame lists each case the issue's words cover that it leaves out** |
| A frame lists each case the issue's words cover that it leaves out with what handling it would take, the orchestrator decides each before the build, the closing memo names each deferred one with its home, and the finding round runs each and raises, among those not deferred within the limits, the ones in which the issue is not met, its harm comes or something that worked is broken. | `docs/running/the-agent-set.md`, *What each party writes, and when*, in place of the rule opening **A frame lists each case the issue's words cover that it leaves out** |
| In the exchange at the spawn the orchestrator edits no frame file but the *Decision* cells of the cases left out, and a case it decides as built is no proposal: the framer rejects none, and one that waited on the framer's answer goes in a message after the exchange, which bounds the proposals alone. | `docs/running/the-agent-set.md`, *One contract every agent receives, and one definition each*, the rule opening **The orchestrator reads the frame against the issue before the first build spawn** |
| A case the orchestrator defers before the build, within the limits, is no default that leaves the issue's *Done when*, since an item it departs from excepts it. | `docs/running/the-run.md`, *The run*, the rule opening **After the batch asked before the first edit** |
| An exception that the orchestrator's deferral writes into an item of the issue is part of the inspector's reference where it was written before the build, and an agent's word otherwise. | `docs/running/the-agent-set.md`, *What each party writes, and when*, the rule opening **The last party audits the others, and is independent of them** |

## Statements of a rewritten fact

### R1 What a round and a framer do with an "as today"

H1, H2 and H3 change it.

```
git grep -n -i -E "as today|keeps is read" -- agents skills templates docs/running docs/forms docs/layout tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `skills/code-review/SKILL.md`, *Two stages, in order*, "A promise that a later act keeps is read in the state" | rewritten |
| `skills/code-review/SKILL.md`, *Two stages, in order*, "promise the code does not keep there is a finding" | rewritten |
| `skills/implement/framing.md`, *Rules*, "A result that holds "as today" is read the same way" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "A promise that a later act keeps is read in the state" | rewritten |

### R2 What passes a case the frame leaves out

H5, H6 and H7 change it.

```
git grep -n -E "grounds pass it|never for a case|whatever the frame says|the harm the issue describes comes|Why it is left out" -- agents skills templates docs tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `skills/code-review/SKILL.md`, *Two stages, in order*, "Two grounds pass it:" | rewritten |
| `skills/code-review/SKILL.md`, *Two stages, in order*, "stands whatever the frame says, and where the frame told the build to" | rewritten: the round runs a deferred case at stage 1 too, so the sentence excepts a case a ground passes |
| `agents/proofer.md`, *Rules*, "open, and never for a case the frame leaves out, by" | rewritten |
| `skills/implement/framing.md`, *Rules*, "round raises it whatever the frame says" | rewritten |
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "holds, a row of that table in which the harm the issue describes comes" | rewritten |
| `templates/records/sdd-design.md`, *Cases left out*, the table's header | rewritten |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "its harm comes or something that worked is broken, whatever the frame says" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, the header, "a row of that table in which the harm", "Two grounds pass it" and "and never for a case the frame leaves out" | rewritten |
| `tests/text/test_review_axes.py`, "whatever the frame says. The handover rule is narrowed to it" | rewritten: the docstring takes the exception |
| `tests/text/test_review_axes.py`, "A stage 1 finding a run showed stands whatever the frame says" | stands: the words it pins stay, and the exception follows them |

### R3 What the orchestrator writes in the frame before the build

H6 changes it.

```
git grep -n -E "orchestrator edits no( frame.*)?$|as a proposal with its|a proposal with grounds" -- agents skills templates docs CONTRIBUTING.md
git grep -n -F "| the framer |" -- skills docs
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "Each reading goes to the framer in one message, as a proposal" and "the orchestrator edits no frame file" | rewritten |
| `skills/implement/framing.md`, *Rules*, "the frame against the issue, each point a proposal with grounds and" | rewritten |
| `docs/running/the-agent-set.md`, *One contract every agent receives, and one definition each*, "and the orchestrator edits no frame file" | rewritten |
| `skills/implement/SKILL.md`, *3. The SDD file set*, the row of `frame/design.md`, "the framer" | rewritten |
| `skills/implement/SKILL.md`, *3. The SDD file set*, the row of `frame/grounding.md`, "the framer" | stands: the orchestrator writes nothing there |

### R4 A default that leaves the issue's *Done when*

The fourth row of `## Rule changes` changes it.

```
git grep -n -E "leaves the issue's decisions" -- agents skills templates docs tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `docs/running/the-run.md`, *The run*, "A default that leaves the issue's decisions or its" | rewritten |
| `skills/implement/agentic-route.md`, *Under agentic*, "default leaves the issue's decisions or its" | stands: it speaks of a row of `frame/questions.md`, and a deferral is none |
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "frame departs from the issue where it leaves the issue's decisions or its" | stands: an item that excepts the case is not departed from |

### R5 What the memo's *Not done* section holds

*Scope* item 5 changes it.

```
git grep -n -E "within reach and|what was not done|Not done section" -- agents skills templates docs tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `templates/records/sdd-gaps.md`, *Not done*, "Write here what was within reach and deliberately not taken" | rewritten |
| `skills/implement/SKILL.md`, *4. The closing memo holds only what the diff cannot show*, "What was within reach and deliberately not taken" | rewritten |
| `skills/implement/start-of-a-run.md`, *Orchestrator: what needs a person is asked in one batch, before the first edit*, "deliberately left goes to the closing memo's Not done section" | stands: a deferred case is one thing deliberately left |
| `agents/crafter.md`, *Order of work*, "and whose section of what was not done you write" | stands: the crafter fills the template's placeholder, which names the case |
| `skills/implement/SKILL.md`, *3. The SDD file set*, the row of `gaps.md`, "what was within reach and not taken" | stands: a deferred case is one of those things |
| `tests/skills/test_agentic.py`, "other is the reader's, then what was not done." | stands: it speaks of the order of two sections |

### R6 What the one exchange with the framer bounds

H6 changes it.

```
git grep -n -i -E "one exchange|stays one message|one message each way" -- agents skills docs templates tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "One exchange is the bound" | rewritten |
| `skills/implement/frame-reading.md`, the same section, "framer in one exchange.** It looks for where the frame is weaker" | stands: it speaks of what the reading finds, which goes as proposals |
| `skills/implement/framing.md`, *Rules*, "is one message each way, and what is left after it stands as your judgment" | rewritten |
| `skills/implement/framing.md`, *Rules*, "An orchestrator's reading of the frame is answered in one exchange" | stands: the reading's proposals are, and the rule's text says what follows |
| `skills/implement/decisions-after-the-frame.md`, *Orchestrator: a decision made after the frame is committed*, "is no fold, and stays one message" | rewritten |
| `skills/implement/fold-and-reframe.md`, "frame is answered in one exchange* has you answer a proposal" | stands: it cites the answers to a proposal |
| `docs/running/the-agent-set.md`, *One contract every agent receives, and one definition each*, "One exchange bounds the reading before the first build" | rewritten |
| `docs/running/the-agent-set.md`, the same rule, "what it finds is settled with the framer in one exchange" and "reading of the frame is answered in one exchange*" | stands: the first speaks of the proposals, and the second is a citation |
| `tests/behaviour/test_waiver_decided_at_start.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py` and `tests/text/test_the_rules_have_one_owner.py`, the lead of the framer's rule and "answers in one exchange" | stands: the lead stays, and the docstring speaks of the proposals |

### R7 What the inspector takes for its reference

H6 changes it.

```
git grep -n -i -E "agent's word|reference is the|against the issue and the tree" -- agents skills docs templates tests CONTRIBUTING.md
```

| Statement | The build |
|---|---|
| `agents/inspector.md`, *Job*, "the issue body states it, and the tree, never an agent's word" | stands: the sentence after it says which exception is part of the item |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "inspector's reference is the issue body and the tree" | rewritten: the rule takes the fifth row of `## Rule changes` |
| `agents/inspector.md`, the description, `docs/layout/the-record-layout.md`, *agentory/threads/<work-item-id>/*, `docs/method/aicd.md` and `skills/core/SKILL.md`, *The first value: efficient development through the AICD process*, "against the issue and the tree" | stands: the exception is part of the issue |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The orchestrator's open-ended look for a left-out row in which the harm comes | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn*, "a row of that table in which the harm the issue describes comes" | the section of H6, which decides every row |
| The framer's check of an "as today" by reading alone | `skills/implement/framing.md` *Rules*, "A result that holds "as today" is read the same way" | H2, in the same rule |

No other mechanism can go. The run of each left-out row has its catches in the measurement of #2146, and this work narrows what it raises.

Framed 2026-12-26 by framer, before the build.
