# Design: 1798421235-a-left-out-case-reaches-the-issue-too-late

The tree as read at `7b2e27795006e1fff630ff7d9cb573dc9def82b6`.

## Scope

*The table* is the table of *Cases left out* in a work item's `frame/design.md`. *The base* is the commit that file names under its title. *The exception* is the text a deferral writes into an item of the issue. *The build begins* at the first build spawn, or at the session's own first edit of the build.

In:

1. **The table gains a column for the base** (H1, H2), in `templates/records/sdd-design.md`, directly before the column on what the built work gives, so that the two are read side by side. The placeholder's text says what the new cell holds and counts the cells anew.
2. **The framer fills it** in the paragraph of `skills/implement/framing.md` opening **A case the issue's words cover is handled or listed as left out.** The paragraph says that a row states the base's result and what shows it, as the template gives them, and that the framer handles a case in which something that worked at the base no longer does, as it handles one in which the harm comes.
3. **The orchestrator holds the row against the base** (H3), in `skills/implement/frame-reading.md` *Each case left out is decided before the build*. The list of what the reading looks for, in *The frame is read against the issue at the spawn*, names a row that lacks the base's result or what shows it.
4. **A row to be filled goes to the framer outside the exchange of proposals** (H4). `skills/implement/frame-reading.md`, its opening paragraph included, the paragraph of `skills/implement/framing.md` opening **An orchestrator's reading of the frame is answered in one exchange.** and the sentence of `skills/implement/decisions-after-the-frame.md` that names what is no fold say so.
5. **The exception and the *Decision* cell are one step that ends before the build begins** (H5), in the same section of `skills/implement/frame-reading.md`, for the issue's body and for the file that holds the body where the session has no tracker.
6. **The policy root states the rules** of `## Rule changes`.
7. **The cases that hold items 1 to 5** stand in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose subject these rules are.
8. **No shipped text and no test describes the left-out cases of owlery#1767**, since the run of `frame/plan.md` *Phases* asks a session to judge them.
9. **`changelog.md` ends with `### Process changes`**, as `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* asks.
10. **An item keeps no exception for a case that is not deferred** (H6), which answers `round-1#1`. The rule stands once, in *Each case left out is decided before the build* of `skills/implement/frame-reading.md`. In that section the sentence on an edit that is refused or fails, the paragraph on a run that stopped between the two writes and the paragraph on a missed exception follow it. `docs/running/the-agent-set.md` states it as `## Rule changes` gives it, `changelog.md` says it in the entry on #2189, and the cases stand in the file of item 7.
11. **An `open` row waits for nothing but a finding round that is still to come** (H7), which answers `round-2#1`. The rule stands once, in *Each case left out is decided before the build* of `skills/implement/frame-reading.md`, for every `open` row whatever left it so. In that section it takes the place of the end of the rule on a kept exception, from "Where it fails again" to "No person is asked". The paragraph on a missed exception points to it in place of its promise of a finding round, and the section's last paragraph does so in place of its words on who judges the row. `changelog.md` says it in the entry on #2189, and the cases stand in the file of item 7.

Out:

- **`agents/inspector.md`.** The issue asks that its rule on the time of an exception stays as it is.
- **The finding round's text**, `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it*. The round already runs each row and judges what worked at the base. The new cell is a claim to it, as every sentence of the frame is.
- **Every script, hook and command.** `frame/plan.md` D1 and D2 give why.
- **What the orchestrator does after a `withheld` verdict**, which is #2191's.
- **The policy root's text on item 11.** `docs/running/the-agent-set.md` says that the orchestrator decides the rows as the section of item 11 states, and nothing in it says who judges an `open` row where no finding round comes.
- **The version**, which this work item does not move.

### Cases left out

The frame leaves out no such case. What a judgment can still get wrong is stated in `frame/plan.md` *Operational impact*, *The failure direction*.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A row says what the base gives | Given a case the frame leaves out, when the framer writes its row, then the row holds H2 beside what the built work gives | a case that runs `agentic section` on the template in the tree, and one that reads the framer's paragraph; the run of `frame/plan.md` *Phases* |
| A2. The base has no such case | Given a case in what the work first adds, then the cell says what a person or another program gets at the base instead, with what shows it | the case on the template |
| A3. The orchestrator reads it against the bar | Given a filled row, when the orchestrator decides it, then it opens what the cell names as showing the result and compares the two cells. Where something that worked at the base no longer does, the row is not deferred. Where it defers, the grounds in the *Decision* cell say from the two cells why that bar does not hold | a case that reads the section; the run |
| A4. A row lacks it | Given a row with no base column, as a frame drawn by an earlier release has, with an empty cell, with a result and nothing that shows it, or with evidence that does not show the result, then the row is not deferred, and goes back to the framer by H4, also where the framer's answer first gave the row. Where the session drew the frame, it fills the cell itself | a case that reads the section and the reading's list; the run, whose frame has no such column |
| A5. Nothing can show it | Given a case that neither a read of the base nor a run there settles, then the framer writes that and why into the cell, and the row is not deferred: it is decided as built, or keeps `open` | a case that reads the section |
| A6. The exception stands before the build | Given a deferral that departs from a decision or a *Done when* item, then the orchestrator writes the exception into that item, and into each such item where there are several, then writes the *Decision* cell, and only then does the build begin. The text says that the inspector takes a later exception, or one that stands outside the item as a note or a comment, as an agent's word and withholds | a case that reads the section |
| A7. No tracker | Given a session whose issue body stands in a file, then A6 holds of that file, with the same limit in time and the same cost | the same case |
| A8. The item cannot be rewritten | Given an edit of the issue that is refused or fails, then the row is not deferred, since the cell is written after the exception. Where the case departs from several items and another one already took the exception, H6 takes it out there | the same case, which also pins that the exception another item took is taken out |
| A9. The orchestrator stops between the two writes | Given an exception that stands and a cell that reads `open`, when a session resumes, and the build has not begun, then it decides the row as any open row. Where it defers, it writes the exception into each item the case departs from that still lacks it, and then the cell. Where the case is built or the row keeps `open`, it takes the exception out by H6. Where the build has begun, the row is not deferred, H6 holds of the exception and H7 of the row | a case that reads the section and pins each of the three outcomes, the row that keeps `open` among them |
| A10. The exception was missed | Given a build that has begun and a cell that reads `deferred` while an item it departs from holds no exception, then the orchestrator writes no exception and sets the cell back to `open`. It then takes the exception out of each other item that holds one, by H6, and H7 holds of the row | a case that reads the section and pins both acts and the pointer to the rule on an `open` row |
| A11. The inspector's rule stands | Given an exception, then the inspector takes it by its time as before | the standing case on `agents/inspector.md` *Job*, unedited |
| A12. A row ends as not deferred | Given an exception of the orchestrator's in one item or several, when the row is built or reads `open`, whatever brought it there and whether or not the build has begun, then no item keeps the exception, and each reads as it did before the deferral. What the owner excepted stays | a case that reads the section and pins the rule for a built row and for an `open` one, that it also holds once the build has begun, and that the owner's words stay; a case that reads the paragraph of `docs/running/the-agent-set.md` |
| A13. The exception cannot be taken out | Given an edit of H6 that is refused or fails, then the orchestrator makes it again before it spawns the inspector. Where it fails again, the item keeps the exception. An `open` row is then judged or settled by H7 as any other, and an exception that still stands settles nothing | a case that reads the section and pins the second edit, and that an exception that still stands settles nothing |
| A14. No finding round will judge an `open` row | Given a row that reads `open`, whatever left it so, that no finding round has read as `open`, in a work item routed `straight to the PR` or one whose finding round has run, then the orchestrator has the case handled before it spawns the inspector, or puts it to the owner by H7. It raises no route and spawns no finding round for it | a case that reads the section and pins both states, both outcomes and the limit in time |
| A15. A finding round is still to come | Given a row that reads `open` in a work item that takes the review chain, before its finding round, then the row waits for that round | the case of A14 |
| A16. The case goes to the owner | Given an `open` row of A14 whose handling costs more than the question, then it is a row of `frame/questions.md` that a person answers. Where the case departs from an item, or a bar holds of it or cannot be ruled out, the default is that the work item waits, and a `cleared` verdict does not take the answer's place. In every other case the default leaves the case as the built work gives it, and the run goes on | a case that reads the section and pins the two defaults |

## User flow

The work changes no flow a user follows: it changes what agents write and read before a build.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The table's header: `\| The issue's words \| Case left out \| What the base gives in it, and what shows it \| What the tree gives in it once the work is built \| Why it is left out \| What handling it would take \| Decision \|`. A new row's last cell reads `open` as before. | the framer or the session that draws the frame, the orchestrator, the finding round |
| H2 | The third cell: what a person or another program gets at the base after the same events as the fourth cell states, then what shows it, which is the command that ran them there with what it gave, or the file and the quoted line. A cell that cannot be shown says so and why. | the orchestrator, the finding round |
| H3 | A row is not deferred while its third cell lacks the result or what shows it. The orchestrator opens the file at the quoted line, or reads the command and what it gave, and runs nothing for it. The `<grounds>` of `deferred <date>, <home>: <grounds>` say why the first bar does not hold. The three bars and the cell's spelling stay as they are. | the orchestrator, the framer, the finding round |
| H4 | A row that lacks its third cell's content goes to the framer as a row to fill, which is no proposal: the framer rejects none, and the reading's four numbers do not count it. It goes in the reading's message, or, where the framer's answer first gave the row, in a message after that answer. Such a message holds rows to fill and cases decided as built, and nothing else. Each row is sent once to be filled, and one that still lacks the content after that is decided as built, or keeps `open`. | the orchestrator, the framer |
| H5 | The order of a deferral that departs from an item: the exception in the item, then the *Decision* cell, both before the build begins. The exception keeps its content: the case, what it gives, that the orchestrator deferred it, and the date and the time with its zone. | the orchestrator, the inspector for the exception |
| H6 | An item holds an exception that says the orchestrator deferred a case only while the row's *Decision* cell reads `deferred`, or between the two writes of H5. In every other state the orchestrator takes it out of each item that holds it, as soon as it decides or finds that the row is not deferred, also once the build has begun. The item then reads as it did before the deferral, and what the owner wrote stays. A cell that is set back to `open` is written before the exceptions are taken out. Where the edit is refused or fails, the orchestrator makes it again before it spawns the inspector. Where it fails again, the item keeps the exception, and H7 holds of an `open` row as it does of any other. | the orchestrator, the inspector for the item |
| H7 | An `open` row is judged by a finding round that reads it as `open`. It waits for one only where one is still to come. Where none has read it so and none is to come, as in a work item routed `straight to the PR` or once the finding round has run, the orchestrator settles the row itself, whatever left it `open`, as soon as it finds this and at the latest before it spawns the inspector. It weighs handling the case against asking the owner. **Handled:** before the build begins, the case is decided as built. After that, it is a decision made after the frame is committed, and the change gets the reader that any change at that point gets. **The owner's:** the case is a row of `frame/questions.md` whose `Who can answer` cell reads `a person`. Where the case departs from a decision or a *Done when* item, or a bar holds of it or cannot be ruled out, the row's default is that the work item waits for the answer, which stops it as `docs/running/the-run.md` *The run* states of a default that leaves the issue, and a `cleared` verdict does not take the answer's place, since an item may still hold an exception. In every other case the default leaves the case as the built work gives it. Whether an inspection runs while the question stands is that document's to say, and the section does not say it. | the orchestrator, the owner for the question |

## Rule changes

| Rule | Document |
|---|---|
| A frame's row on a case it leaves out also says what the base gives in the case and what shows it, and no row that lacks this is deferred. | `docs/running/the-agent-set.md` *What each party writes, and when*, the paragraph opening **A frame lists each case the issue's words cover that it leaves out** |
| A deferral that departs from an item of the issue stands in that item before the build begins, since the inspector takes a later one as an agent's word. | the same paragraph |
| No item keeps such an exception for a case that is not deferred, since the inspector opens no frame and would read it as part of the item. | the same paragraph |
| A row the framer has to fill is no proposal, and may go in a message after the exchange, as a case decided as built may. | `docs/running/the-agent-set.md`, the paragraph opening **The orchestrator reads the frame against the issue before the first build spawn** |

## Statements of a rewritten fact

### R1 what a row of the table holds

*Scope* items 1 to 3, H1 and H2 change it.

```
git grep -n -i -E "What the tree gives in it once|(third|fourth|fifth|sixth) (says what a person|gives a reason that|names what handling|reads .open. until)|(what )?handling (it|the case) would (take|add)|a row of that table that does not" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `templates/records/sdd-design.md`, *Cases left out*, the header "The issue's words" | rewritten |
| `templates/records/sdd-design.md`, *Cases left out*, "one row for each case the frame leaves out" | rewritten |
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "It looks for where the frame is weaker than the issue asks" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "It weighs what handling the case would take" | stands: the cost is still weighed as the row gives it |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "A frame lists each case the issue's words cover that it leaves out" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, `HEADER`, "What the tree gives in it once the work is built" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "a row of that table that does not say what handling the case would take" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "What handling it would take", in the case on the row's cost | stands: the last two columns keep their order |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "The fifth names what handling the case would add" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "The sixth reads `open` until the orchestrator decides the row" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "<what handling it would add>" | stands: the last two placeholder cells stay |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "what handling the case would take, as the row says" | stands: the section's sentence stays |

### R2 when a deferral reaches the issue

*Scope* item 5 and H5 change it.

```
git grep -n -E "rewrites that item|item excepts|orchestrator deferred|time with its|time it gives is before|decision made before the build|written before the build|decides each before the build" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "Where the case departs from a decision or a *Done when* item of the issue" | rewritten |
| `agents/inspector.md`, *Job*, "An exception in an item that says the orchestrator deferred the case" | stands: the issue keeps the inspector's rule |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "An exception that the orchestrator's deferral writes" | stands: it states the inspector's rule |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "handling it would take, the orchestrator decides each before the build" | rewritten |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "A decision made before the build stands where the round reads it" | rewritten |
| `docs/running/the-run.md`, *The run*, "A case the orchestrator defers before the build" | stands: it says that the item excepts the case, and the time is the cited section's |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "rewrites that item in the issue's body" | rewritten where the section's words change |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "so that the item excepts the case" | stands: the exception keeps its content |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "with the date and the time with its zone" | stands: the exception keeps its content |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "part of the item where the time it gives is before the branch's" | stands: it holds the inspector's rule |

### R3 what reaches the framer beside the proposals

*Scope* item 4 and H4 change it.

```
git grep -n -E "holds such cases and nothing|message after (it may|the exchange)|(case|except a case) (it )?decide[sd] as( built|$)|as built and nothing|decides as built before|both go to the framer|as built is no proposal" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, the opening paragraph, "The orchestrator opens this file where a framer drew the frame" | rewritten |
| `skills/implement/frame-reading.md`, *The frame is read against the issue at the spawn*, "Each reading goes to the framer in one message" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "A case it can decide only from the framer's answer" | rewritten |
| `skills/implement/framing.md`, *Rules*, "Before the first build spawn the orchestrator may send you its reading" | rewritten |
| `skills/implement/framing.md`, *Rules*, "A message after it may hold cases decided as built and nothing else" | rewritten |
| `skills/implement/framing.md`, *Rules*, "Handle each case decided as built, whichever message holds it" | rewritten |
| `skills/implement/decisions-after-the-frame.md`, *Orchestrator: a decision made after the frame is committed*, "The reading of `skills/implement/frame-reading.md`" | rewritten |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "The framer judges what the work should be and the orchestrator holds the issue" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "goes in a message after that answer that holds such cases and nothing else" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "except a case it decides as built, which is a decision" | rewritten where the paragraph's words change |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "A message after it may hold cases decided as built and nothing else" | rewritten |

### R4 which case the framer handles

*Scope* item 2 changes it.

```
git grep -n -E "Handle a case in which" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/framing.md`, *Rules*, "Handle a case in which the harm comes" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "Handle a case in which the harm comes" | rewritten where the sentence's words change |

### R5 who judges a row that reads `open`

*Scope* item 11 and H7 change it. The statements are those of the tree at `220b401e3`.

```
git grep -n -E "judges the case before|it as a case nobody|round has read the row|raised to the review( chain for| .$)|finding round (runs each|raises every other)|row that reads .open. or has no" -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "finding round has read the row" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "raised to the review chain for it" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "so that the finding round judges the case before the inspector meets" | rewritten |
| `skills/implement/frame-reading.md`, *Each case left out is decided before the build*, "the finding round judges it as a case nobody decided on" | rewritten |
| `skills/implement/framing.md`, *Rules*, "The finding round raises every other" | stands: it tells the framer what a round does with a row it reads |
| `skills/code-review/SKILL.md`, *A case the frame leaves out is run, and the frame's word does not settle it*, "a row that reads `open` or has no *Decision* cell" | stands: a round that runs reads the row as before |
| `docs/running/the-agent-set.md`, *What each party writes, and when*, "and the finding round runs each and raises" | stands: it says what a finding round does, and not that each work item has one |
| `templates/records/sdd-design.md`, *Cases left out*, "The finding round runs each row" | stands: the same |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, the module's docstring, "the finding round runs each row" | stands: the same |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "a row that reads `open` or has no *Decision* cell is one nobody" | stands: it holds the round's text |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "spawned until a finding round has read the row" | rewritten |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "is raised to the review" | rewritten |

## Removes

- nothing
  why: The work makes two rules of one section exact and adds no script, hook or check. The two parties that caught the cases of #2188 stay: the finding round, which ran both versions, and the inspector's rule on the time of an exception, which #2189 asks to keep.

Framed 2026-12-28 by framer, before the build.
