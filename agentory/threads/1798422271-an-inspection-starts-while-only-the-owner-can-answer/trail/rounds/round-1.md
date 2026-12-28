# Review round 1: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

```aicd
target: 66676aca53623857e0c39e0493ef6f65885f6043 against origin/release/next
```

`<scratch>` below is this round's scratch directory, which holds the clone every run was taken in.

## Findings

### 1. After the owner answers, the inspector starts with no broad run for a repair committed before the wait, so that inspection cannot clear

```aicd
severity: must
kind: decision changed
location: `skills/code-review/after-the-inspection.md:133`, `skills/code-review/broad-run.md:40`
evidence: executed `git grep -n -F -e 'after an' -e 'acts in order' -e 'no broad run' 66676aca5 -- skills/code-review`; read `skills/code-review/after-the-inspection.md:68`, `skills/code-review/after-the-inspection.md:108`, `skills/code-review/after-the-inspection.md:133`, `skills/code-review/broad-run.md:40`, `skills/code-review/gate-record.md:51`
```

Why it matters: this is the mixed verdict of the issue, in a repository whose `Test runner` key reads `local` or is absent. The orchestrator repairs a defect in the code, commits it, and holds the broad run, because the new paragraph says "no broad run beside one" while a reason waits. Once the owner answers, the same paragraph gives the acts "in order": write the lines and the cells, commit, run the preflight, start the inspector. The held broad run is in none of them. `skills/code-review/broad-run.md` agrees with the omission, since it lists a spawn "after an `Answered` line" as one that no gate runs beside.

The repair's commit follows the newest run block and touches a path outside the records. An inspector whose prompt names no PID then writes `withheld reason: no broad run at HEAD` by `skills/code-review/gate-record.md`. That is the inspection that cannot clear which the issue reports, moved to after the answer.

The first paragraph of the same section says otherwise of the same repair: it owes "the broad gate again and the spawn beside it". `frame/plan.md` D4 also puts the broad run after the answer, beside the inspection. The later session that takes the answer up reads the ordered acts and has no memory of the held run.

The search is a sample, since a statement of the order in other words escapes it. The fix reaches the two places. In `skills/code-review/broad-run.md` an `Answered` line alone still owes no run, so its words are narrowed and not removed.

```
skills/code-review/after-the-inspection.md, in place of the sentence opening
"Once every waiting reason has its line":

Once every waiting reason has its line, the orchestrator takes these acts in
order: write the lines and the cells, commit, run the preflight at that
commit, and start the inspector again on its exit 0. Where `Test runner`
reads `local` or is absent and a commit since the newest broad run changed a
path outside the work item's records, as a repair made before the answer did,
the broad gate starts on that exit 0 too and the inspector is started beside
it, as `skills/code-review/preflight.md` gives.

skills/code-review/broad-run.md, in place of "after an `Answered` line":

after an `Answered` line where no broad run is owed

tests/behaviour/test_the_inspector_inspects.py, one more fact in
test_the_orchestrator_sorts_each_reason_and_holds_the_next_inspection:

            "the broad gate starts on that exit 0 too and the inspector is "
            "started beside it",
```

```aicd
verdict: fixed 1c99f40c1
answer: the ordered acts now start the broad gate with the inspector on the preflight's exit 0 where `Test runner` reads `local` or is absent and a commit since the newest broad run changed a path outside the records, and `broad-run.md` narrows `after an Answered line` to where no broad run is owed; the paste-ready text was applied with H3's sentence `An answer alone owes no broad run.` added, and the pinned sentence of `test_the_gate_and_the_inspector_start_together` follows the new words. The evidence command still prints, and each place stands: `after-the-inspection.md` 109 (the hold), 136 (the acts) and 142 (the new sentence); `broad-run.md` 39, 44 and 67 (the `no broad run at HEAD` verdict) and 40 (the narrowed words); `dispatch-and-opening.md` 54 and 55 (a repository that owes no broad run); `gate-record.md` 51 and `later-inspection.md` 1, 65 and 69 (that verdict and a file's title); `merge-of-the-base.md` 22, 27 and 68 and `preflight.md` 90 (merges and a check as runner); `pr_body.py` 307 and `run_path.py` 106 and 1101 (the words `after an` about something else). Cases that drive another program: none in `tests/behaviour/test_the_inspector_inspects.py`, whose changed cases read files of the tree.
location: `tests/behaviour/test_the_inspector_inspects.py`, `agentory/threads/1798422271-an-inspection-starts-while-only-the-owner-can-answer/changelog.md`
```

### 2. A question of the owner's that stood before the verdict holds no later inspection

```aicd
severity: must
kind: unforeseen defect
location: `skills/code-review/after-the-inspection.md:103`, `docs/running/the-run.md:80`
evidence: executed `git grep -n -F -e 'found since' -e 'question found' 66676aca5 -- agents skills docs tests agentory/threads/1798422271-an-inspection-starts-while-only-the-owner-can-answer`; read `skills/code-review/after-the-inspection.md:103`, `docs/running/the-run.md:80`, `docs/running/the-run.md:106`, `skills/implement/frame-reading.md:220`, `agents/inspector.md:85`
```

Why it matters: the hold covers a reason of the newest verdict and "a question found since the verdict". A question found before the first inspection is neither, unless the inspector happens to name it as a reason.

The merged tree makes that case ordinary. `skills/implement/frame-reading.md` *Each case left out is decided before the build* has the orchestrator put an `open` row to the owner at the latest before it spawns the inspector. For a barred case the default is that the work item waits, and a `cleared` verdict does not take the answer's place. The first inspection runs all the same. The inspector opens no `frame/questions.md`, and a barred case can depart from no item of the issue, or stand under an exception an item still holds. So the inspector can withhold on a defect alone. The orchestrator repairs the defect, finds no reason that waits, and starts a second inspection.

That inspection is spent whatever it says. The work item still waits, and the owner's answer changes the row's `Status` cell, a record outside the closing records, so it lapses the verdict.

`docs/running/the-run.md` also says two things of this question. One paragraph says that it stops the work item and holds no first inspection, which leaves the later ones held. The new paragraph above it holds a later inspection only for a question "found since".

`frame/design.md` H1 (d) and the first row of `## Rule changes` told the build to write "found since". The frame follows the fix. The command printed those two rows, S10, and the row on a question found beside another reason. S10 stays true. In the two shipped files the words stand across a line break, which the search does not match, and reading found them.

```
skills/code-review/after-the-inspection.md, in place of the sentence opening
"A question found since the verdict":

An open question whose default leaves the issue's decisions or its *Done
when*, or is that the work item waits for the answer, waits as a reason does,
whether it was found before the verdict or since.

docs/running/the-run.md, in place of the bold lead:

**After a work item's first inspection, no inspection starts while a reason
of the newest verdict stands that only the owner can answer, or a question
stands open whose default leaves the issue or has the work item wait for the
answer.**

tests/behaviour/test_the_inspector_inspects.py, in place of the fact opening
"A question found since the verdict":

            "waits as a reason does, whether it was found before the verdict "
            "or since.",
```

```aicd
verdict: fixed 1c99f40c1
answer: an open question whose default leaves the issue or has the work item wait now holds the next inspection whether it was found before the verdict or since, in the paragraph and in the lead of `the-run.md`, with the paste-ready words; `changelog.md` says so. The evidence command now prints only `frame/design.md` 40 (S10), 62 (the third rule change) and `frame/plan.md` 12 (D6), which state the rewritten frame or a question beside a defect.
location: `tests/behaviour/test_the_inspector_inspects.py`, `agentory/threads/1798422271-an-inspection-starts-while-only-the-owner-can-answer/changelog.md`
```

### 3. The inspector is told that a reason the owner answered with "build it" is no reason again

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:35`, `tests/behaviour/test_the_inspector_inspects.py`
evidence: executed `git grep -n -F -e 'reason again' -e 'answered reason' 66676aca5 -- agents skills docs tests agentory/threads/1798422271-an-inspection-starts-while-only-the-owner-can-answer`; read `agents/inspector.md:35`, `skills/code-review/after-the-inspection.md:128`
```

Why it matters: `agents/inspector.md` *Job* says of an `Answered` line that "a reason or a question it answers is no reason again". The new paragraph of `skills/code-review/after-the-inspection.md` gives three kinds of answer. One of them asks for a change, and then the change is built and inspected. Such an answer also stands on an `Answered` line and also answers the reason.

Where the build of that change does not deliver the item, the sentence read by its words forbids the withhold that is owed. The words before it, that the line is part of the reference, ask for the opposite. The inspector's text then has two readings, and one of them clears an undelivered item. `frame/design.md` S4 promises this result only for an answer that leaves the case out.

The command printed S4 and the run's cell in `frame/plan.md`, which both speak of a case left out and stand, and the sentence of `changelog.md`, which the fix owes too. The sentence in `agents/inspector.md` and the case that pins it break across lines, so reading found them. The search is a sample.

```
agents/inspector.md *Job*, in place of "it is the owner's decision, so a
reason or a question it answers is no reason again":

it is the owner's decision. What it leaves out or accepts is no reason again,
and a change it asks for is read against HEAD as an item of the issue is

changelog.md, in place of "so an answered reason is not held against the
change again":

so a case the answer leaves out is not held against the change again, and a
change it asks for is read as an item of the issue is

tests/behaviour/test_the_inspector_inspects.py, in
test_the_owners_answer_is_part_of_the_inspectors_reference: the first
assertion holds the new words of agents/inspector.md.
```

```aicd
verdict: fixed 1c99f40c1
answer: `agents/inspector.md` now says that what the answer leaves out or accepts is no reason again and that a change it asks for is read against HEAD as an item of the issue is; `changelog.md` and the first assertion of `test_the_owners_answer_is_part_of_the_inspectors_reference` follow. The evidence command still prints `frame/design.md` 34 (S4) and the Verified by cell of `frame/plan.md` 21, which speak of a case left out, `agents/inspector.md` 36 and the case at line 1879, which hold the new words.
location: `tests/behaviour/test_the_inspector_inspects.py`, `agentory/threads/1798422271-an-inspection-starts-while-only-the-owner-can-answer/changelog.md`
```

### 4. No case fails when the texts stop asking the owner once, committing the repairs, or stating the rule in the policy documents

```aicd
severity: should
kind: promise not shown
location: `tests/behaviour/test_the_inspector_inspects.py`
evidence: executed the `agentic mutate` calls on `skills/code-review/after-the-inspection.md`, `docs/running/the-run.md` and `docs/forms/the-inspection.md` of `## Probes`; read `tests/behaviour/test_the_inspector_inspects.py:1794`
```

Why it matters: eleven breaks survived. They take out what *Done when* 2 and 3 ask and what the frame gives to "the case of S1".

- *Done when* 2: the sentence that the reasons go to the owner together, and the place the answer line is written, were removed or changed, and nothing failed.
- *Done when* 3: the commit of the repairs, and the commit of the rows before the run ends, were removed, and nothing failed.
- S5: an answer that asks for a change was turned into a row of a later work item, and nothing failed, though `frame/design.md` names the case of S1 as what verifies S5.
- H1 (b) and H3: the question that HEAD and the issue cannot decide was dropped from what waits, and the condition that every waiting reason has its line was dropped from the start, and nothing failed.
- *Rule changes* 1 and 3: the lead of the new paragraph of `docs/running/the-run.md` was turned into "an inspection starts at once", and both new sentences of `docs/forms/the-inspection.md` were taken out, and nothing failed. The new paragraph's `check:` line and the one under *The inspection* name this test file, so each cites a case that does not exist.

The snippet uses the words of the target. The lead of `docs/running/the-run.md` takes the words finding 2 leaves there.

```python
# tests/behaviour/test_the_inspector_inspects.py, more facts in
# test_the_orchestrator_sorts_each_reason_and_holds_the_next_inspection
            "a question that HEAD and the issue body cannot decide, the one an "
            "`undecided` verdict asks among them",
            "a verifying round and the runs on the real path among them, and "
            "commits it.",
            "The rows are committed with the run's records before the run ends.",
            "The reasons go to the owner together, once what the orchestrator "
            "took is committed.",
            "Below the newest verdict block of `inspection.md`, outside the block, "
            "goes one line for each reason answered",
            "An answer that asks for a change is a decision made after the frame",
            "the change is built, it gets the reader every repair gets, and the "
            "inspector starts after that.",
            "Once every waiting reason has its line, the orchestrator takes these "
            "acts in order",

# and one new case in TestAnOwnersReasonHoldsTheNextInspection
    def test_the_policy_documents_state_the_hold_and_the_answer(self):
        """#2191, the first and third rows of the frame's *Rule changes*."""
        run = " ".join(
            (ROOT / "docs" / "running" / "the-run.md")
            .read_text(encoding="utf-8")
            .split()
        )
        assert (
            "**After a work item's first inspection, no inspection starts while a "
            "reason of the newest verdict stands that only the owner can answer, or "
        ) in run
        form = " ".join(DOCUMENT.read_text(encoding="utf-8").split())
        for fact in (
            "so is a reason of a `withheld` verdict that only the owner can answer: "
            "the answer to either goes on a line below the newest block",
            "A question the inspector finds beside another reason stands among the "
            "reasons of a `withheld` verdict.",
        ):
            assert fact in form, f"the document no longer says {fact!r}"
```

```aicd
verdict: fixed 1c99f40c1
answer: the sort case takes the proofer's facts and the facts of findings 1 and 2, and the new case `test_the_policy_documents_state_the_hold_and_the_answer` holds the whole lead of `the-run.md` and both sentences of `the-inspection.md`, so each `check:` line cites a case that exists. Seen red by `agentic red --from HEAD~1` at `f691e0dea` over the four texts (4 failed). `agentic mutate` over the eleven recorded breaks, with the words the texts have now, and five breaks of the new words (the broad gate after an answer, the found-before clause, the waiting default, the inspector's change clause, the narrowed `broad-run.md` words) read 16 red, 0 survived, run as one call per file with `bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`.
```

## Confirmations

What matched: whether what worked before still works. The first inspection runs as at the base, also with a question open (`docs/running/the-run.md:106`, `skills/implement/agentic-route.md:235`). The grammar of a verdict block is unchanged in `lib/fields.py`, and `agentic path` read a `withheld` block with an `Answered` line below it at exit 0. Every sentence on an `undecided` verdict that left the first paragraph of `skills/code-review/after-the-inspection.md` stands in the new one, the order against the run among them. The hold reaches each start in `skills/code-review/broad-run.md`, `skills/code-review/merge-of-the-base.md`, `skills/code-review/open-pull-request.md` and `skills/code-review/dispatch-and-opening.md` through `skills/code-review/preflight.md:215`, which names every inspection after the first.

The other two questions of stage 1 have no such line. Whether the change does what the issue asks fails in the case of finding 1, and holds by reading for a verdict with only owner's reasons, for a repair of the records alone, for a run whose `Automation` row reads `no`, for some reasons answered and not all, and for a session that takes the run over. Whether the tests protect the change fails in the cases of finding 4, and holds for the sort, the hold, the open row, the answer's spelling and the hold in `skills/code-review/preflight.md`.

Cases that drive another program: none in `tests/behaviour/test_the_inspector_inspects.py`, whose added and changed cases read files of the tree.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an orchestrator that reads these texts holds the inspection, and whether an inspector takes an answered reason as no reason again: Run A and Run B | `frame/plan.md` *Phases* | the orchestrator, before the preflight |
| The full suite, the repository-wide lint and the typecheck at the target, `unverified` | `gaps.md` `## Not verified` | the orchestrator, by the dispatched run of the CI |

## Probes

Each `agentic mutate` call ran one break at a time with `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_waiver_decided_at_start.py tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_ci_is_dispatched_before_the_inspector.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_question_says_who_can_answer_it.py -x -q -p no:xdist"`. That is a probe over the modules nearest the texts and no proof about the suite.

| Command | Result |
|---|---|
| `agentic mutate skills/code-review/after-the-inspection.md`, seven breaks: "The reasons go to the owner together, once what the orchestrator took is committed." deleted; ", and commits it" deleted after "real path among them"; "The rows are committed with the run's records before the run ends." deleted; "is a decision made after the frame" to "is a row of a later work item"; "Below the newest verdict block of `inspection.md`, outside the block, goes" to "Below the newest row of `gaps.md` goes"; the example of a question that HEAD and the issue body cannot decide deleted; "Once every waiting reason has its line, the" to "The" | 7 SURVIVED, no case failed |
| `agentic mutate docs/running/the-run.md`, two breaks: the new paragraph's lead to "After a work item's first inspection, an inspection starts at once."; "or a question found since whose default leaves the issue" to "and no question holds it" | 2 SURVIVED, no case failed |
| `agentic mutate docs/running/the-run.md`, "but it holds no first inspection of work that is built" to "and it holds the first inspection of work that is built" | red: `test_the_first_inspection_is_not_held_by_a_row_that_leaves_the_issue` |
| `agentic mutate docs/forms/the-inspection.md`, two breaks: the clause on a reason of a `withheld` verdict deleted; the sentence on a question beside another reason deleted | 2 SURVIVED, no case failed |
| `agentic mutate agents/inspector.md`, two breaks: "whichever block it stands below" to "where the newest block stands above it"; "Where it stands alone, the verdict is" to "Whatever stands beside it, the verdict is" | 2 red: `test_the_owners_answer_is_part_of_the_inspectors_reference`, `test_step_4_gives_a_reason_for_the_change_that_departs_from_the_issue` |
| `agentic mutate skills/code-review/preflight.md`, "No inspection after the work item's first starts" to "An inspection after the work item's first starts" | red: `test_no_later_inspection_starts_while_a_reason_waits` |
| `agentic mutate skills/implement/agentic-route.md`, ", which holds no first inspection of work that is built" deleted | red: `test_the_first_inspection_is_not_held_by_a_row_that_leaves_the_issue` |
| `agentic mutate skills/code-review/later-inspection.md`, "whichever block it stands below, and" to "and" | red: `test_the_owners_answer_is_part_of_the_inspectors_reference` |
| `agentic path` in the clone, over this work item with an `inspection.md` holding one `withheld` block and an `Answered` line below it, the case *Scope* leaves out | exit 0; it draws `inspection 1`, `cleared? no`, the round to come and `inspection 2`, starts nothing, and gives none of the three results that make a left-out case a finding |
