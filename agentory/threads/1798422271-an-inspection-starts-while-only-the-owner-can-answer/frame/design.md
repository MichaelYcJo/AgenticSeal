# Design: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

The tree as read at `7b2e27795006e1fff630ff7d9cb573dc9def82b6`.

## Scope

In:

1. **The reasons of a verdict are sorted before a repair, and what waits on the owner holds each later inspection.** `skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector hands back* gains one paragraph that states H1, H2 and H3. It takes over the sentence on the question of an `undecided` verdict, so one text says how an owner's answer is asked for, written and taken up. The results are S1 to S10.
2. **The hold reaches every text that starts a later inspection.** The paragraph of `skills/code-review/preflight.md` opening **Every spawn of the inspector follows the preflight** says in one sentence that no inspection after the work item's first starts while H1 holds it, and cites the paragraph of item 1. The files that start an inspector after a repair, a gate's run or a merge already cite that paragraph of `skills/code-review/preflight.md`, or stand under it, and stay as they are. The result is S6.
3. **The list of what stops one work item names the new member.** The paragraph of `skills/implement/agentic-route.md` *Under agentic* opening **After the batch, no question for the person holds an `agentic` run.** names a reason that waits on the owner beside the `undecided` verdict. Of a row of `frame/questions.md` whose default leaves the issue's decisions or its *Done when*, it says that the row holds no first inspection of work that is built. It cites item 1's paragraph and states no part of the sort. The result is S7.
4. **The inspector reads the owner's answer to a reason as the owner's decision.** `agents/inspector.md` *Job* names the answer line of H3 as part of the inspector's reference, whichever verdict block it stands below. `skills/code-review/later-inspection.md` reads each reason with the answers below the block, as it reads a question. The result is S4.
5. **A question beside a defect is not lost.** `agents/inspector.md` states H4 where it states the `undecided` verdict. The result is S8.
6. **The policy root states the rules**, as the rows of *Rule changes* give them.

Out:

- **The first inspection.** The issue keeps it as it is: it found two defects while the owner's question was open.
- **When a deferral reaches the issue, and which case may be deferred.** #2189 and #2190 own both. This work meets their result: a case that stays barred reaches a verdict as a reason, and H1 sorts it.
- **`agentic path`.** It marks an inspection as the next step after a `withheld` verdict, also while the owner's answer is out. It reads records and starts nothing, and no record it reads exactly says that a reason waits on a person (`frame/grounding.md` F7).
- **A hook or a check that refuses the spawn.** `frame/plan.md` D2 weighs it.

### Cases left out

The frame leaves out no case that the issue's words cover.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a mixed verdict, nobody to ask | Given a newest verdict `withheld` with a defect and a reason that only the owner can answer, on a run whose `Automation` row does not read `no`, when the inspector has handed back, then the orchestrator repairs the defect and commits it, takes what the repair owes before the preflight, writes H2, starts no preflight for an inspection, no broad run and no inspector, commits its records, and ends the work item's run with every waiting reason in its report. The request's other work items go on | a case that reads H1 and H2 in `skills/code-review/after-the-inspection.md` in the tree; the orchestrator's run on the real path, `frame/plan.md` *Phases* |
| S2 only reasons of the owner's | Given a `withheld` verdict whose every reason waits on the owner, when the orchestrator has sorted it, then it repairs nothing, and the rest is as S1 | the case of S1 |
| S3 a run that may ask | Given `Automation` `no`, when the repairs are committed, then the orchestrator puts every waiting reason to the person together, and starts the inspector only once each has an answer | the case of S1 |
| S4 the answer leaves the case out | Given an owner's answer to each waiting reason, when the orchestrator has written H3 and the inspector runs again, then the inspector takes no reason whose case the answer leaves out, or whose result it accepts, as a reason again. This holds also where the run takes step 4 of `agents/inspector.md` whole because a round read the repair, and where a later block stands below the answer | a case that reads *Scope* item 4 in both files in the tree; the second run on the real path |
| S5 the answer asks for a change | Given an answer that asks for the case to be built, when the orchestrator takes it up, then it is a decision made after the frame, the change is built and gets the reader every repair gets, and the inspector starts after that. The inspector reads what the answer asks for against HEAD as it reads an item of the issue, so a change that was asked for and not delivered is a reason. An answer that drops the work ends the work item | the case of S1; the case of S4, for how the inspector reads what the answer asks for |
| S6 another text starts the inspector | Given a reason that waits, when a gate has recorded its run, a merge of the base owes an inspection or the pull request is already open, then no inspector starts before the answer. An open pull request stays open and is not merged | a case that reads the sentence of *Scope* item 2 in the tree |
| S7 the first inspection | Given work that is built, with an open question whose default leaves an item of the issue, when the first inspection is due, then it runs as at the base | a case that reads the words of *Scope* item 3 in the tree |
| S8 a question beside a defect | Given an audit that finds a defect and an item that HEAD and the issue cannot decide, when the inspector writes its verdict, then it is `withheld` and holds both, so the orchestrator meets the question before the next inspection and not in it | a case that reads H4 in `agents/inspector.md` in the tree |
| S9 the run stops and another session takes the answer | Given a run that ended as S1, when a later session gets the answer, then the newest verdict block, the rows of H2 and the answers below the block tell it which reasons still wait. Where the owner answered some of them, it writes those answers and starts no inspector | the case of S1 |
| S10 a question found before or after the verdict | Given a question that stood open before the first inspection, as a case left out that `skills/implement/frame-reading.md` *Each case left out is decided before the build* sends to the owner, and a verdict that names it in no reason, then it holds each later inspection by H1 (d). Given a repair whose round finds a case that only the owner can leave out, when the round's record stands, then that question joins the waiting reasons, and the owner gets one question for all | the case of S1 |
| S11 an inspection of an earlier build | Given an `inspection.md` that an earlier release wrote, when the orchestrator sorts its newest block, then it sorts it alike, since H1 reads no new spelling and the block's grammar stays | `frame/grounding.md` F6; the cases of `tests/lib/test_fields.py` on the verdict line, which stay |

## User flow

The work changes no flow a user follows in a product. It changes when a run asks its owner, and S1, S3 and S5 state that.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The sort. After a verdict other than `cleared`, the orchestrator sorts each reason before it repairs any. (a) A reason that a change, a run or a restart within the issue's words answers is the orchestrator's, and it takes it. A defect is never put to the owner as a choice. (b) Every other reason waits on the owner. The paragraph gives four examples and says they are no closed list: a case the change leaves out against an item of the issue and that the orchestrator does not build; a value or an act only a person may give, such as the `Broad gate` key; a question that HEAD and the issue cannot decide, the one an `undecided` verdict asks among them; and a reason the orchestrator holds to be wrong, since a restart over an unchanged tree cannot clear it. (c) For a case left out, the orchestrator weighs building it against the stop and the question, because asking is the dearest step. Only an owner's answer leaves the case out. (d) An open question whose default leaves the issue's decisions or its *Done when*, or is that the work item waits for the answer, waits as a reason does, whether it was found before the verdict or since. (e) What the orchestrator took comes first, with everything it owes before the preflight, a verifying round and the runs on the real path among them, and is committed. (f) While one reason waits, no preflight for an inspection, no broad run beside one and no inspector starts. The preflight that reads the count of a repair outside the records, which says whether a round reads it, is not one for an inspection. (g) The reasons go to the owner together, once (e) is done. A run whose `Automation` row does not read `no` ends that work item there and names each question in its report, and the request's other work items go on. A run whose row reads `no` may put them at that point, in one message | the orchestrator, and a later session that takes the run over |
| H2 | One open row of `frame/questions.md` for each reason that waits, an existing row where one asks the question already. Its `Who can answer` cell reads `a person`. Its `Question` cell names the item of the issue and what the change gives. Its `Default until answered` cell says that the work item waits for the answer and is not cleared without it. The rows are committed with the run's records before the run ends | the owner; a later session; a verifying round, which passes a case on an owner's answer this file quotes; `agentic pr-body`, by the columns the template gives |
| H3 | The answer stands in two places in one commit, each for its own reader. Below the newest verdict block of `inspection.md`, outside the block, one line for each reason answered: `Answered <date> by <who>: <the reason it answers, by its number where the verdict numbers its reasons and by its words otherwise>: <the answer>`. An answer to an `undecided` verdict keeps the spelling `Answered <date> by <who>: <answer>`. `<who>` is the person, and the orchestrator writes no such line from its own judgment or from a default. In the row of H2, the `Status` cell takes the form the template gives. The inspector starts once every waiting reason has its line, after a preflight that exits 0 at that commit. Where `Test runner` reads `local` or is absent and a commit since the newest broad run changed a path outside the work item's records, as a repair made before the answer did, the broad run that (f) of H1 held starts on that exit 0 too, and the inspector is started beside it. An answer alone owes no broad run | the inspector, which opens no `frame/questions.md`, reads the line; the readers of H2 read the cell |
| H4 | Where an audit finds a reason of any ground and also an item that HEAD and the issue body cannot decide, the verdict is `withheld`, and the question is one of its reasons, which names the item and asks the question whole. `undecided` stays the verdict where the question stands alone. The spelling of the `Verdict:` line does not change | the orchestrator |

## Rule changes

| Rule | Document |
|---|---|
| After a work item's first inspection, no inspection starts while a reason of the newest verdict stands that only the owner can answer, or a question stands open whose default leaves the issue or has the work item wait for the answer. The orchestrator first repairs what it can, puts such reasons to the owner together, and a run that may ask nobody ends the work item there. The grounds: the kept run of #2188 started an inspection that could not clear, and it cost USD 2.82 with its gate. They cite the procedure and repeat no part of the sort | `docs/running/the-run.md` *The run* |
| A question whose default leaves the issue's decisions or its *Done when* stops its work item, but holds no first inspection of work that is built | `docs/running/the-run.md` *The run* |
| The owner's answer below a verdict block answers a reason of a `withheld` verdict as it answers the question of an `undecided` one, and a question found beside another reason stands among the reasons of a `withheld` verdict | `docs/forms/the-inspection.md` *The inspection* |

## Statements of a rewritten fact

### R1 when an inspection after the first starts

*Scope* items 1 and 2 change the fact.

```
git grep -n -E 'start(s|ed)? (the|an) inspector|inspector (runs|is started) again|Every spawn of the inspector follows' -- agents skills docs/forms docs/running docs/releasing hooks lib tests
```

| Statement | The build |
|---|---|
| `skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector hands back*, "commit, and when that exits 0 start the inspector again at the new HEAD" | `stands`: it says how a repair of the records reaches the inspector, and the paragraph of *Scope* item 1 says when |
| the same section, "start the broad gate again and start the inspector beside it" | `stands`: as the row above, for a repair outside the records |
| the same section, "that commit, and start the inspector again on its exit 0" | `removed`: the first row of `## Removes` |
| the same section, "so start the inspector again with the branch worktree itself as its clone" | `stands`: a restart answers that reason, H1 (a) |
| the same section, "which the pull request's check refuses as stale, start the inspector again" | `stands`: *Scope* item 2 holds the start |
| `skills/code-review/preflight.md` *Orchestrator: from the preflight to the inspector's spawn*, "**Every spawn of the inspector follows the preflight at the commit it audits.**" | `rewritten`: it gains the sentence of *Scope* item 2, and its lead stays |
| `skills/code-review/broad-run.md`, `skills/code-review/open-pull-request.md` and `skills/code-review/merge-of-the-base.md`, each of the lines the search prints there | `stands`: each start there cites the paragraph of `skills/code-review/preflight.md`, or stands under its words on each run after the first |
| `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared*, each of the two lines | `stands`: they speak of a run of the CI, which holds no start, and *Scope* item 2 holds the start |
| `skills/code-review/gate-record.md`, "which answers the failure and starts an inspector again beside the next run" | `stands`: what an inspector may expect after it wrote no verdict |
| `skills/code-review/the-rounds.md` *Orchestrator: the rounds end with a verifying round*, "the repair the same way, and the inspector runs again" | `stands`: a repair for a note, after a `cleared` verdict |
| `skills/implement/agentic-route.md` *Under agentic*, "runs, and the inspector runs again after it" | `stands`: a raised route, after a note |
| `docs/forms/the-inspection.md` *The inspection*, "goes on a line below the newest block, and the inspector runs again at" | `rewritten`: the third row of *Rule changes* |
| `docs/forms/the-inspection.md`, each other line the search prints there | `stands`: a gate that failed, a gate's block after the verdict, and a lapsed inspection |
| `tests/behaviour/test_the_inspector_inspects.py`, "commit, run the preflight at that commit, and start the inspector again on" | `rewritten`: to the words the moved sentence takes |
| the other lines the search prints under `tests/` | `stands`: they hold sentences this table keeps, or messages of `chain_check.py`, which stay |

### R2 where an owner's answer is read, and what it answers

H3, H4 and *Scope* items 1, 4 and 5 change the fact.

```
git grep -n -E 'Answered <date> by <who>:|answer below the|n undecided question|question for (the owner|you)|`undecided` is a question|its question below|Answered. line' -- agents skills docs/forms docs/running README.md tests
git grep -n -E 'the issue body cannot decide|`undecided question:' -- agents skills docs/forms tests templates README.md
```

| Statement | The build |
|---|---|
| `skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector hands back*, "`undecided` is a question for the owner, put after", with the two lines after it | `removed`: the first row of `## Removes` |
| `skills/code-review/later-inspection.md`, "`Answered <date> by <who>:` line below it, read against HEAD with each" | `rewritten`: *Scope* item 4 |
| `skills/code-review/later-inspection.md`, "record or an answer below the block settles it" | `stands`: it already says so of a reason |
| `agents/inspector.md` *Order of work*, "Where HEAD and the issue body cannot decide it, the verdict is `undecided`" | `rewritten`: H4 |
| `agents/inspector.md` *Rules*, "the issue body cannot decide ground (a), the verdict is `undecided` with the question" | `rewritten`: H4, stated whole in one of the two places and cited in the other |
| `agents/inspector.md` *Order of work*, "Edit no earlier block, keep an `Answered <date> by <who>:` line" | `stands`: it says what the inspector does with the line |
| `docs/forms/the-inspection.md` *The inspection*, "An undecided question is the owner's: the answer" | `rewritten`: the third row of *Rule changes* |
| `docs/forms/the-inspection.md` *The inspection*, "`undecided question: <the question, for the owner>`" | `stands`: the grammar stays |
| `skills/code-review/broad-run.md`, "merge of the base, after an `Answered` line or after a run that ended, names" | `rewritten`: it holds only where no broad run is owed, since H3 starts the one a repair before the answer owes |
| `skills/code-review/scripts/chain_check.py`, "or answer its question below the newest block, and the inspector" | `stands`: the message says how a verdict is answered, and a waiting reason is a question of the verdict |
| `README.md`, "what the tree contradicts, or `undecided` with a question for you" | `stands`: it names the three verdicts |
| `tests/behaviour/test_the_inspector_inspects.py`, the two lines that end a paragraph at "`undecided` is a question" | `rewritten`: the paragraph ends elsewhere once the sentence moves |
| the other lines the searches print in `tests/behaviour/test_the_inspector_inspects.py` | `stands` where H4 keeps the pinned words, and `rewritten` otherwise |

### R3 what stops one work item

*Scope* item 3 and the first two rows of *Rule changes* change the fact.

```
git grep -n -E 'stops (its|the) one work|default leaves the issue|the one work item it belongs' -- agents skills docs/running tests
```

| Statement | The build |
|---|---|
| `docs/running/the-run.md` *The run*, "Such a question is one only a person answers, and it stops its one work" | `rewritten`: the second row of *Rule changes* |
| `skills/implement/agentic-route.md` *Under agentic*, "What only a person can give stops the one work", with the list after it, the row on a default that leaves the issue among it | `rewritten`: *Scope* item 3 |
| `tests/behaviour/test_waiver_decided_at_start.py`, "stop the one work item it belongs to" and "the one work item it belongs to" | `stands`: the words stay |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence that says how the question of an `undecided` verdict is put, answered and followed by an inspection | `skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector hands back*, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.** | the paragraph of *Scope* item 1, which states it for a reason and for a question alike |

No other rule can go for the new one: none in the tree says when a later inspection may not start, and the first inspection and the repairs' readers stay.

Framed 2026-12-28 by framer, before the build.
