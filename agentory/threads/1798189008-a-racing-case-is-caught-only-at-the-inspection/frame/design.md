# Design: a racing case is caught only at the inspection

The tree as read at `6b2388334`.

## Scope

A *racing case* is a test case of the class `skills/code-review/when-a-case-acts.md` describes: it drives a window or a process that is not the case's own, and acts or reads before the state it assumes is reached. The *builder* is the crafter or the session that builds, as `skills/implement/SKILL.md` *Procedure* defines it.

In:

1. **The builder opens the class before it writes such a case.** The rule stands once, in `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, as a paragraph of its own after the one opening "A new test starts from its group". It says four things. Before the builder writes or changes a case that drives a window or a process that is not the case's own, it opens `skills/code-review/when-a-case-acts.md`. It writes the case so that each act and each read waits, through the harness's own wait for a condition, for the state it stands on. Where the harness has no wait for that state, the builder adds one to the case or to a helper only the tests read. A pass at full speed on the builder's machine does not show that the case waits. The paragraph ends with a `check:` line naming its case.
2. **Two texts send a builder to that rule at its step.** Each is one sentence that names the condition, the file `skills/code-review/when-a-case-acts.md` and the section of item 1, and restates nothing else. One stands in `agents/crafter.md` *Order of work* step 5. The other stands in `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*, after the paragraph opening "A case that holds the fix of a race", and says that it holds for the repair of a `withheld` verdict too.
3. **`skills/code-review/when-a-case-acts.md` names its new reader and what it does.** Its opening names the builder beside the proofer and the inspector, with the condition "before it writes or changes" such a case and the places of items 1 and 2. Its closing paragraph says that for the builder the reading is no finding: the builder writes the wait into the case. The description of the class and its three forms are unchanged.
4. **A `withheld` reason over a racing case, or over a changed behaviour that no case holds, sends the repair to no round.** In `agents/inspector.md` *Order of work* step 4, only a failed second judged clause of `skills/implement/orchestration.md` *A small change* has the reason say that a verifying round reads the pass. Where the first judged clause fails, a racing case among the ways it fails, the reason names the case, or the behaviour no case holds, and names no reader of the repair. The closing sentence of `skills/code-review/when-a-case-acts.md` says the same of step 4.
5. **`skills/code-review/gate-to-pull-request.md` says who reads a repair that touches test files alone: the inspector's next run, with no verifying round.** The sentences stand in the paragraph opening "Commit `inspection.md`; a verdict other than `cleared` opens no pull request", beside the sentence that gives a repair small by count to the inspector. They say three things. A path the `tests` globs of the `Small change` key match is not counted, so a repair that touches such paths alone adds nothing to the count, and the inspector's next run reads it. A test file no glob matches is counted as any other file. Where the reason says that a verifying round reads the pass, a round reads the repair whatever the count gives. The sentence of `skills/code-review/orchestration.md` *Orchestrator: the rounds end with a verifying round* that opens "A round reads that repair" says the same.
6. **A later inspection confirms the closes the earlier verdict left unconfirmed.** The list of `agents/inspector.md` *Rules*, "The inspection covers HEAD, and a re-run audits what came after", gains one act: the run takes the check of step 4 with `--inspecting`, and reads each finding it names in the words of `skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED` as step 4 reads a close. The sentence that has the run open no other record excepts the round record that holds such a close.
7. **A later inspection re-runs the claims that the commits since the block touched, also after a round.** The same rule states once which claims are touched (H1), and both kinds of run read it: the run after a block with no round record since, and the run after a round record was written or changed since. A run of item 8 is neither kind. The second kind, and any other run where the records root stands under the common git directory, gives all that the rule's list gives and takes steps 2 and 4 whole, the check among them. At step 3 it re-runs the touched claims alone. It judges no commit the round read as a fix no round read, as today.
8. **What still audits as a first run does, every step whole.** A block that stands on no audit, in the cases the rule names today, and a listing of the commits since the block that exits non-zero.
9. **The tables of `inspection.md` after a later run** are H2, which `agents/inspector.md` *Order of work* step 5 states beside "every row of its tables filled for this run".
10. **The reason `skills/code-review/orchestration.md` *Orchestrator: the rounds end with a verifying round* gives for weighing the judged clauses before the inspection** is corrected to what a withheld verdict now costs: a second inspection with a repair, and a round where the second clause failed. The weighing and the round it starts are unchanged.
11. The policy documents of `## Rule changes`, and the statements and cases of `## Statements of a rewritten fact`.

Out:

- `skills/core/SKILL.md`, `skills/code-review/scripts/chain_check.py`, `lib/small_change.py` and the `Small change` key. They already give a repair of tests alone to the inspector (`frame/grounding.md` *Facts* F3 and F4).
- `agents/proofer.md`. A round already reads the class.
- The orchestrator's weighing of the judged clauses before a first inspection, item 10's reason excepted. The issue is about the repair after a verdict.
- A sentence that has any party open less. The work names which claims are run again and shortens no reading.
- The waiting of an unattended session (#2148) and the frame's gaps (#2146).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 the builder's rule | Given a builder about to write or change a case that drives a window or a process that is not the case's own, when it reads the text of its step, then the text sends it to `skills/code-review/when-a-case-acts.md` before the write, and says each act and read waits for its state | a case that reads `skills/implement/SKILL.md`, `agents/crafter.md` and `skills/implement/fix-pass.md` in the tree |
| A2 the file names each reader | The opening of `skills/code-review/when-a-case-acts.md` names the builder, the proofer and the inspector, each with its place and condition | the case of the file's opening, in `tests/text/test_a_moved_rule_leaves_its_definition.py` |
| A3 a racing case in a small pass | Given a pass small by count whose case races, when the inspector withholds, then the reason names the case and its line and no verifying round | the case of step 4, which also asserts that the sentence on the round names the second judged clause |
| A4 a repair of tests alone | Given such a verdict and a repair in paths the `tests` globs match, when the orchestrator runs the preflight, then no round is owed and the inspector's next run reads the repair | the case of the paragraph in `skills/code-review/gate-to-pull-request.md`; the check's behaviour is `frame/grounding.md` *Facts* F4 |
| A5 a test file no glob matches | It is counted, so the repair goes to the inspector where the commits are still small and to a round where they are not | the case of A4 |
| A6 a changed format | Given a pass whose second judged clause fails, the reason says a verifying round reads the pass, and a round reads the repair | the case of step 4 and the case of A4 |
| A7 a reason an older build wrote | A reason over a racing case that says a verifying round reads the pass, as release 0.69.2 writes it, still gets its round | the third sentence of item 5, held by the case of A4 |
| A8 a close left unconfirmed | Given a verdict that withheld and confirmed no close of the last record, when the next run follows with no round, then it reads each close the check names as owed and confirms it or withholds | the case of the re-run rule |
| A9 the run after a round | Given a round record written after the block, the run takes steps 2 and 4 whole and re-runs at step 3 the touched claims alone; a row of an untouched claim stands as it reads | the case that holds #1954, rewritten to this result |
| A10 local mode | Where the records root stands under the common git directory, and the run is not A11's, it is A9's, since the listing shows no round record there | the same case |
| A11 no audit, or no listing | A block that stands on no audit, or a listing that exits non-zero, gives a first run's audit whole | the same case and the case on a run after no audit |
| A12 a doubtful claim | A claim the inspector cannot tell to be untouched is re-run | the case of A9 reads the sentence; the judgment is the inspector's |

## User flow

The work changes no flow a user follows: it changes what the builder, the inspector and the orchestrator are told.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **A touched claim.** The commits are those the rule's first command lists since the newest block's `target:`, with the resolution of each merge of the base. A claim is touched where one of them changes a file the claim names (the file of the unit it breaks, of a case it runs, or that it searches or reads), a file such a case loads, such as a helper or a fixture, or a file that decides how the claim's command runs, such as a lockfile or a runner's configuration. A claim a record makes of one of those commits is touched too, whether or not `## Claims re-run` holds a row for it. A claim that the inspector cannot tell to be untouched is touched. Step 3's exceptions still hold for a touched claim, so one the broad run answers is not re-run | the inspector, at a later run |
| H2 | **`inspection.md` after a later run.** In `## Claims re-run`, the row of a claim the run took again is replaced by this run's row, a claim taken for the first time gains a row, and the row of an untouched claim stays as it reads. In `## The change against the issue`, a run that takes step 4 whole fills every row, and any other run replaces the rows it read again. A run that audits as a first run does fills every table. `## Notes` holds this run's notes. The verdict blocks of earlier runs stand as today | the inspector of a later run, which tells the untouched rows by H1, and the orchestrator |

## Rule changes

| Rule | Document |
|---|---|
| The builder, the crafter or the session, reads the description of a racing case before it writes or changes a case that drives a window or a process that is not the case's own, because the inspector was the first party to see such a case in two runs of #1922 and each cost a repair and a second inspection | `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* |
| A repair after a `withheld` verdict that touches test files alone is read by the inspector's next run and by no round, unless the reason says that a round reads it, since the count of a small change leaves test files out | `docs/running/the-agent-set.md` *What each party writes, and when* |
| An inspection after an earlier verdict re-runs the claims that the commits since that verdict touched, also where a round record was written in between, and reads that round's record and its closes whole | `docs/forms/the-inspection.md` *The inspection* |

## Statements of a rewritten fact

### R1 who opens the description of a racing case

*Scope* items 1, 2 and 3.

```
git grep -n -F 'when-a-case-acts' -- ':!agentory/threads'
```

The file's own opening does not print, since it does not hold its own path, and the build rewrites it by *Scope* item 3.

| Statement | The build |
|---|---|
| `agents/inspector.md` *Order of work*, step 3, "`skills/code-review/when-a-case-acts.md` and read the case as that file" | stands: the inspector still opens the file at step 3 |
| `agents/inspector.md` *Order of work*, step 4, "a process it does not own, open `skills/code-review/when-a-case-acts.md`" | stands: the inspector still opens the file at step 4; what the case gives there is R2 |
| `agents/proofer.md` *Order of work*, step 4, "`skills/code-review/when-a-case-acts.md` and read each such case as that" | stands: the proofer's reading does not change |
| `docs/layout/the-record-layout.md`, "`skills/code-review/when-a-case-acts.md`," | stands: the list is of files whose change owes a process row, and the file stays on it |
| `tests/behaviour/test_the_inspector_inspects.py`, "does not own, is read by `skills/code-review/when-a-case-acts.md`" | stands: step 3 is unchanged |
| `tests/behaviour/test_the_inspector_inspects.py`, "`skills/code-review/when-a-case-acts.md`," | stands: step 3 is unchanged |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "WHEN_A_CASE_ACTS_CITED = " | stands: the constant holds the path; the case of the file's opening that uses it is rewritten to name the builder too |

### R2 who reads a pass whose judged clause failed

*Scope* items 4, 5 and 10.

```
git grep -n -E 'reads the pass|then the round|judged clause fails' -- ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `agents/inspector.md` *Order of work*, step 4, "where a judged clause fails, the reason says a verifying round reads" | rewritten |
| `agents/inspector.md` *Order of work*, step 4, "case and says a verifying round reads the pass" | removed: `agents/inspector.md` *Order of work* |
| `docs/running/the-broad-gate.md`, "the gate reads the pass off its own recorder's record" | stands: it speaks of a suite's pass |
| `skills/code-review/orchestration.md` *Orchestrator: the rounds end with a verifying round*, "a round reads the pass, and the" | stands: it reads the check's words after a fix pass and before an inspection |
| `skills/code-review/orchestration.md` *Orchestrator: the rounds end with a verifying round*, "an inspection and then the round" | rewritten |
| `skills/code-review/when-a-case-acts.md`, "does not hold for it, and at step 4 a verifying round reads the pass" | removed: `skills/code-review/when-a-case-acts.md` |
| `templates/setup/config.md` *Small change*, "round reads the pass, and the check's refusal gives the count" | stands: it speaks of commits not small by count |
| `tests/behaviour/test_the_inspector_inspects.py`, "a failed clause says a verifying round reads the pass" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "a verifying round reads the pass" | rewritten |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "reaches is read by the party that reads the pass next" | stands: it speaks of a fix pass's range |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "acting before its state gives, and that a verifying round reads the pass" | rewritten |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "reads the pass" in the assertion on step 4 | rewritten |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "step 4 a verifying round reads the pass." | rewritten |

### R3 what a later inspection takes again

*Scope* items 6, 7, 8 and 9.

```
git grep -n -E 'first run does|coordinates those|steps 2 to 4 whole|opens no other record|filled for this run|what changed since|earlier audit' -- ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `agents/inspector.md` *Order of work*, step 5, "its tables filled for this run" | rewritten |
| `agents/inspector.md` *Rules*, "what changed since it, and opens no other record" | rewritten |
| `agents/inspector.md` *Rules*, "paragraph below has the run audit as a first run does" | rewritten: the paragraph now also gives a run that takes steps 2 and 4 whole |
| `agents/inspector.md` *Rules*, "Then re-run the claims whose coordinates those" | rewritten: it reads H1 |
| `agents/inspector.md` *Rules*, "no audit, and the run after it audits as a first run does. So does the run" | rewritten: the first sentence stands, and "So does the run" is taken out |
| `agents/inspector.md` *Rules*, "It runs steps 2 to 4 whole, the check step 4 runs" | removed: `agents/inspector.md` *Rules* |
| `agents/inspector.md` *Rules*, "What your context holds of the earlier audit tells you where to" | stands: a resumed inspector still takes nothing from its context as a result at HEAD |
| `agents/inspector.md` *Rules*, "gives is taken again at HEAD, and a claim of the earlier audit that this rule" | stands: the claim the rule does not reach is the untouched claim |
| `docs/forms/the-inspection.md` *The inspection*, "earlier verdict reads that verdict's reasons and what changed since" | rewritten: the row of `## Rule changes` lands in this paragraph or beside it |
| `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, "block, it audits as a first run does, and where it holds one" | stands: a file with no verdict block still gets a first run |
| `tests/behaviour/test_the_inspector_inspects.py`, "block's reasons, the gate's record and what changed since the" | stands: the docstring's account of #1925 still holds |
| `tests/behaviour/test_the_inspector_inspects.py`, "own commits touched, and opens no other record" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "re-run the claims whose coordinates those commits touched" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "opens no other record" alone in the list of facts | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "stands on no audit, and the run after it audits as a first run does" | stands: *Scope* item 8 |
| `tests/behaviour/test_the_inspector_inspects.py`, "block, and the run audits as a first run does: steps 2 to 4 whole" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "It runs steps 2 to 4 whole, the check step 4 runs among them" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "opens no other record, except where the closing paragraph below" | rewritten |
| `tests/behaviour/test_the_inspector_inspects.py`, "has the run audit as a first run does" | rewritten |
| `tests/text/test_a_later_round_resumes_its_agent.py`, "a claim of the earlier audit that this rule does not reach stands" | stands: the sentence it reads stands |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The clause that has a reason over a racing case say a verifying round reads the pass | `agents/inspector.md` *Order of work*, step 4 | *Scope* item 4; the reader of the repair stands in `skills/code-review/gate-to-pull-request.md` |
| The same clause in the description of the class | `skills/code-review/when-a-case-acts.md`, its last paragraph | the same |
| The sentences that have the run after a round record, and each later run in local mode, take step 3 whole again | `agents/inspector.md` *Rules*, "The inspection covers HEAD, and a re-run audits what came after" | *Scope* item 7. What #1954 added them for is kept: such a run reads the round's record and closes whole, and judges no commit the round read as unread |
| The assertions that hold the three sentences above | `tests/text/test_a_moved_rule_leaves_its_definition.py#test_each_reader_of_a_window_case_names_the_file_and_the_condition`, `tests/text/test_a_moved_rule_leaves_its_definition.py#test_the_file_of_a_window_case_names_its_readers_and_when` and `tests/behaviour/test_the_inspector_inspects.py`, the case on a run after a repair a round read | the cases stay, each asserting the new sentence in the old one's place; what they hold beside it is kept |

Framed 2026-12-25 by framer, before the build.
