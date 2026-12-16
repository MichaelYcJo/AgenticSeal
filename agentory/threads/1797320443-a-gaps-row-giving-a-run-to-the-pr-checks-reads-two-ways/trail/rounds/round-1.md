# Review round 1: 1797320443-a-gaps-row-giving-a-run-to-the-pr-checks-reads-two-ways

```iadd
target: 33ce4341 against release/next
```

This is the first round, so no fact is carried from an earlier round: every verdict below was reached at `33ce4341`. The base is `release/next` at `f0ad3b7a`. In the commands below, `<clone>` stands for this round's `git clone --no-local` of the branch at `33ce4341`, made inside the round's scratch directory, with a `uv` virtual environment of its own holding `pytest`. The issue was read with `gh issue view 2005`, and the code before the work item's records, as `agents/proofer.md` *Order of work* orders it.

The issue asks for step 4 of `agents/inspector.md` to give one reading for an open `gaps.md` row that gives a run to the pull request's checks. Findings 1 and 2 are places where a second reading of that row still stands: one in the orchestrator's text that step 4 cites, and one inside the new kind's own sentences. Finding 3 is a scenario of the frame that the new texts do not keep.

## Findings

### 1. The orchestrator's order still makes every run on a platform its machine lacks a person's row, the pull request's own check among them, against step 4's new fourth kind

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:111`, `skills/implement/orchestration.md:471`, `agents/inspector.md:213`, `tests/behaviour/test_the_inspector_inspects.py:397`
evidence: executed `git grep -n -i -e "machine lacks" -e "no machine of the run" -e "merge ref among them" -- . ':!agentory/threads'` and `git grep -n -F "is a person's: the frame holds it" -- . ':!agentory/threads'` at `33ce4341`; read `skills/implement/orchestration.md:62-69`, `:108-114`, `:466-476`, `agents/inspector.md:195-218`
```

Why it matters: step 4's fourth kind says that a row giving a platform's cases to the work item's own pull request's checks is answered by `agentic pr-wait <N>`, and is no person's row (`agents/inspector.md:195-218`). Two sentences of `skills/implement/orchestration.md` still say the opposite, and neither names a promise:

- Step 2, at `:111-114`: "A run that needs a platform the orchestrator's machine lacks too is a person's: the frame holds it as a row of `frame/questions.md` that a person answers, and its `gaps.md` row names that person." The same step, at `:65-69`, now says that "a run on a platform this machine lacks that the checks of the work item's own pull request take" stays open for `agentic pr-wait`. So one step gives the Linux and Windows legs two answerers.
- *The frame is read against the issue at the spawn*, at `:471-476`: "a run that needs a platform the orchestrator's machine lacks too, a pull request's own check on its merge ref among them, stays a row of `frame/questions.md` that a person answers, and the orchestrator's reading of that check once the pull request is open is the row's default and not its answer". The Linux and Windows legs on the pull request are exactly "a pull request's own check on its merge ref". Read as written, this sentence makes the checks row a person's question, and makes `agentic pr-wait`'s reading no answer.

Step 4 cites that second section at `agents/inspector.md:213-216` for "A promise's run given to the pull request's checks". That reading needs the word "promise", which the cited sentence does not hold. The frame reads the sentence the same narrow way: `frame/design.md` *Grounding* paraphrases it as "A promise's run that needs a platform...", and *Scope* Out leaves it "as it reads at `f0ad3b7a`". The tree's words are wider than that paraphrase.

A reader who acts on either sentence does something wrong. The orchestrator, at the reading at the spawn or at step 2, would have the framer add a person's row to `frame/questions.md` for the CI legs. `agentic pr-body` then quotes that row to the person, which is the question the frame's fourth `Alternatives considered` row rejects as the most expensive step. An inspector that follows step 4's citation finds a sentence saying that the pull request check's reading is "not its answer", against step 4's "Its answer is `agentic pr-wait <N>`'s reading". The issue's *Asked* item 2 asks for words that admit one reading. Rule 19 asks that the change remove what stood on the old fact.

The search above printed these other statements, and each one names a run on the real path, so none of them needs a fix: `agents/crafter.md:86`, `skills/implement/SKILL.md:496`, `skills/implement/framing.md:163`, `templates/records/sdd-plan.md:19`. `skills/code-review/orchestration.md:658-661` makes a platform that a dispatched run reached none of a person's row. That stays right, because the pull request's checks run the same workflow and would not reach that platform either. The docstring of `tests/text/test_the_rules_have_one_owner.py:2209-2211` says "a run whose platform the orchestrator's machine lacks too", and the fix pass may add "a promise's" there. A search on these words is a sample under contract rules 12 and 19: a statement of the fact in other words escapes it.

```markdown
<!-- skills/implement/orchestration.md, step 2, replacing the sentence at :111-114 -->
A promise's run on the real path that needs a platform the
orchestrator's machine lacks too is a person's: the frame holds it as a
row of `frame/questions.md` that a person answers, and its `gaps.md` row
names that person. A run of the work's cases or of the suite on such a
platform, which holds no promise's run, is no person's row where the
checks of the work item's own pull request take it: it is the pull
request's checks row of `agents/inspector.md` step 4.

<!-- skills/implement/orchestration.md, *The frame is read against the issue at the spawn*, replacing the sentence at :471-476 -->
A proposal that changes which party answers a run keeps the rule of
step 2 of *Orchestrator: the order inside a ticket*: a promise's run on
the real path that needs a platform the orchestrator's machine lacks
too, a pull request's own check on its merge ref among them, stays a row
of `frame/questions.md` that a person answers, and the orchestrator's
reading of that check once the pull request is open is the row's default
and not its answer (#1888). A run of test cases that holds no promise's
run, given to those checks, is no such row: `agents/inspector.md` step 4
reads it as the pull request's checks row.
```

```python
# tests/behaviour/test_the_inspector_inspects.py, in
# test_an_open_row_giving_a_run_to_the_pull_requests_checks_has_one_reading,
# after the clause of step 2 is read from `order`:
for said in (
    "A promise's run on the real path that needs a platform the orchestrator's machine lacks too is a person's",
    "a promise's run on the real path that needs a platform the orchestrator's machine lacks too, a pull request's own check on its merge ref among them",
):
    assert said in order, f"the order no longer says {said!r}"
```

```iadd
verdict: fixed 2d6a73d
answer: Applied the paste-ready fix with a rewrap: step 2 of `skills/implement/orchestration.md` and its sentence in *The frame is read against the issue at the spawn* now read a promise's run on the real path as a person's row, and say a run of test cases that holds no promise's run, given to the pull request's checks, is the checks row of `agents/inspector.md` step 4. The case pins both sentences in `order`, each seen red alone with that sentence replaced. The `git grep` of the finding printed the same lines after the fix, and each stands: `agents/crafter.md:86`, `skills/implement/SKILL.md:496`, `skills/implement/framing.md:163`, `templates/records/sdd-plan.md:19` and `skills/code-review/orchestration.md:660` name a promise's run or a platform a dispatched run reached none of, and `agents/inspector.md:161` is the first kind, a promise's run; `agents/inspector.md:189` and `:196` and `tests/text/test_the_rules_have_one_owner.py:2210` (a docstring) state the broad run's machine and the person's run without the word promise, and read the same. The grep is a sample under contract rules 12 and 19.
```

### 2. The fourth kind's sentence on a platform no check runs withholds on every row whose platform no check runs, a person's row of the first kind among them, where H3 said such a row is not the checks row

```iadd
severity: should
kind: handover mismatch
location: `agents/inspector.md:210`, `tests/behaviour/test_the_inspector_inspects.py:421`
evidence: read `agents/inspector.md:156-166`, `agents/inspector.md:195-218`, `frame/design.md` *Data & interfaces* H3 and *User scenarios & acceptance* S2 at `33ce4341`; executed `git grep -n -e "later pull request runs" -- . ':!agentory/threads'`, which printed `agents/inspector.md:211` alone
```

Why it matters: H3 says "A platform that only a later pull request runs is not this row." So such a row is not the fourth kind, and it is read under H1's default or under another kind. S2 scopes the withheld verdict to "the same row", which is a row that gives the run to the pull request's checks. The build wrote, at `agents/inspector.md:210-213`: "A row whose platform only a later pull request runs, or that no workflow at HEAD runs on the work item's own pull request, is a `withheld` reason naming the row and the platform that no check of the pull request runs."

The sentence names no answerer, so it reaches every row that names a platform. Take the first kind's own example, at `:160-161`: a person's row for "a run on a platform no machine of the run has", with its row of `frame/questions.md`. Such a promise's run is often one that no workflow runs on the pull request, such as an agent spawn on Windows. The first kind gives it no reason, and this sentence makes it a `withheld` reason. On the same row, one inspector clears and another withholds. That is the two-reading defect the issue reports, moved to a new row. The clause the build dropped, "is not this row", is what kept the sentence inside the fourth kind.

The case pins the build's wording at `tests/behaviour/test_the_inspector_inspects.py:421`, so the fact changes with the text.

```markdown
<!-- agents/inspector.md step 4, replacing the sentence at :210-213 -->
A row that gives such a run to the pull request's checks where only a
later pull request runs its platform, or where no workflow at HEAD runs
those cases on the work item's own pull request, is not this row, and is
a `withheld` reason naming the row and the platform that no check of the
pull request runs.
```

```python
# tests/behaviour/test_the_inspector_inspects.py:421, the fact in place of
# "or that no workflow at HEAD runs on the work item's own pull request":
"or where no workflow at HEAD runs those cases on the work item's own pull request, is not this row",
```

```iadd
verdict: fixed 2d6a73d
answer: Applied the paste-ready fix: `agents/inspector.md` step 4 now says a row that gives such a run to the pull request's checks where only a later pull request runs its platform, or where no workflow at HEAD runs those cases on the work item's own pull request, is not this row and is a `withheld` reason; the sentence no longer reaches a person's row. The case fact at `tests/behaviour/test_the_inspector_inspects.py` reads "or where no workflow at HEAD runs those cases on the work item's own pull request, is not this row" and was seen red with that sentence replaced. `git grep -n -e "later pull request runs"` prints `agents/inspector.md:215` alone, the repaired sentence.
```

### 3. The new texts say the checks row stays open and that the orchestrator closes it in no case before the preflight, and lose S7's dispatched run, which closes the rows it answered

```iadd
severity: should
kind: promise not shown
location: `agents/inspector.md:208`, `skills/implement/orchestration.md:65`, `skills/code-review/orchestration.md:655`, `tests/behaviour/test_the_inspector_inspects.py:397`
evidence: executed `git grep -n -e "neither takes nor closes" -e "so does a run on a platform" -e "stays open through the inspection and the pull request" -- . ':!agentory/threads'` at `33ce4341`; read `skills/code-review/orchestration.md:639-664`, `agents/inspector.md:149-155`, `frame/design.md` S7 and H3
```

Why it matters: S7 promises that "Where the work's risk is platform-specific, the dispatch of `skills/code-review/orchestration.md` still runs before the broad run and closes the rows it answered, as at `f0ad3b7a`", and gives its check to the case of *Scope* item 4. That paragraph, at `skills/code-review/orchestration.md:655-661`, has the orchestrator close "each `gaps.md` row the run answered", naming the run, before the broad run. A checks row whose Linux and Windows legs the dispatch ran is such a row.

The new texts state no exception for that case:

- `agents/inspector.md:208-210`: "The orchestrator neither takes nor closes it before the preflight".
- `skills/implement/orchestration.md:65-69`: the row of "a run on a platform this machine lacks that the checks of the work item's own pull request take" stays open through the inspection, beside the broad gate's row.

H3 holds the same absolute sentence, so the build follows the handover word for word, and the handover contradicts S7. Each reader then has two readings. An orchestrator after a passing dispatch can leave the row open by step 2, or close it by the dispatch paragraph. An inspector reads a closed row "against what `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* has the orchestrator name in a row it closes" (`agents/inspector.md:152-155`). It meets a checks row that the dispatch closed, and its own fourth kind says the orchestrator closes no such row before the preflight. It can withhold on a row closed correctly. No case holds S7's dispatch clause: the case's facts are the open row's alone (`tests/behaviour/test_the_inspector_inspects.py:397-449`).

The fix also owes H3's sentence "The orchestrator neither takes nor closes it before the preflight" a correction row of `frame/plan.md` *Judgments of the run*.

```markdown
<!-- agents/inspector.md step 4, replacing "The orchestrator neither takes nor closes it before the preflight, and commits nothing to it after the verdict." -->
The orchestrator takes no run for it before the preflight, and commits
nothing to it after the verdict. Where the work's risk was
platform-specific, a dispatched run of `skills/code-review/orchestration.md`
*Orchestrator: the pull request opens once the work item is cleared* that
ran those cases closes the row before the broad run, and the row is read
as a closed row.

<!-- skills/implement/orchestration.md step 2, the clause at :67-69 -->
work*, step 4), and so does a run on a platform this machine lacks that
the checks of the work item's own pull request take, which `agentic
pr-wait` reads once the pull request opens, unless a dispatched run of
`skills/code-review/orchestration.md` before the broad run answered it
and closed its row.
```

```python
# tests/behaviour/test_the_inspector_inspects.py, in the new case: step 4
# and step 2 both keep the dispatched run's close.
assert "a dispatched run of `skills/code-review/orchestration.md`" in " ".join(step.split())
assert "unless a dispatched run of `skills/code-review/orchestration.md` before the broad run answered it" in clause
```

```iadd
verdict: fixed 2d6a73d
answer: Applied the paste-ready fix to the three texts that state the absolute, per the correction row of `frame/plan.md` *Judgments of the run* for H3's sentence: `agents/inspector.md` step 4 says the orchestrator takes no run for the row before the preflight and that a dispatched run of `skills/code-review/orchestration.md` that ran those cases closes the row before the broad run, read as a closed row; step 2 of `skills/implement/orchestration.md` and the gate sentence of `skills/code-review/gate-to-pull-request.md` carry "unless a dispatched run ... answered it and closed its row". The case pins the step 4 facts, the clause of step 2 and the gate sentence, each seen red alone with its sentence replaced (`agentic red --from 33ce4341` over the three texts exits red as a whole). `git grep -n -e "neither takes nor closes" -e "so does a run on a platform"` prints `skills/implement/orchestration.md:67` alone, which now carries the exception. The first draft of the fix kept the rewrapped lines under 88 columns after `test_docs_line_wrap.py` failed on one; the changelog fragment names the dispatched run and the promise's person row.
```

## Confirmations

What matched: what worked before still works. The second and third kinds of step 4 read as they did at `f0ad3b7a`, and the existing step 4 cases pass beside the new one: 35 passed, with only the case the break below aimed at failing (`<clone>`, executed). The diff to `agents/inspector.md:149-218` was read whole against the text at `f0ad3b7a` (read).

What matched: the tests protect the change. The new case pins H1's reach, H2's person's row and H3's conditions in step 4, and the two orchestrator sentences, in the tree. The diff touches one seam that an existing case held: the broad run's exception in the sentence of `skills/code-review/gate-to-pull-request.md:135`, which the diff rewrote. With "the broad run's row and the" taken out of that sentence, `test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` failed at `tests/behaviour/test_the_inspector_inspects.py:385` (executed, row of `## Probes`).

What matched: the suite's label is honest. The crafter handed the broad gate back open in `gaps.md:7`, naming the orchestrator's broad run, and claims no run of it (read `gaps.md`, `trail/phases/phase-1.md:30-39`).

What matched: the correction row of `frame/plan.md:58` holds against the build. Step 4 at `agents/inspector.md:162-163` says "where the pull request body quotes the row", and `lib/body_quotes.py:19-29` quotes a row of `frame/questions.md` whose `Who can answer` cell is exactly `a person`. The three places the orchestrator's commit left, `frame/plan.md:17`, `frame/plan.md:47` and `frame/design.md:17`, say that `agentic pr-body` quotes the person's row, and `lib/body_quotes.py` shows that this still holds (read).

What matched: the workflow condition of the fourth kind has an answerer in this repository. `.github/workflows/test.yml:3-12` runs on every `pull_request` event, and `CONTRIBUTING.md:25-28` names the Linux and Windows legs on a pull request into `release/next` (read).

## Nits

| What differs | Location |
|---|---|
| H2 makes the person's row one "on a ground `skills/implement/SKILL.md` *3. The SDD file set* gives such a row", and gives the platform run and the question with a default as examples ("one such item", "another"). Step 4 at `agents/inspector.md:158-162` drops the ground and gives the two after a colon, which reads as a closed list. Every row that `a person` answers has a default the build took (`skills/implement/SKILL.md:494-506`), so the second item covers the other grounds, and no verdict changes. | `frame/design.md` *Data & interfaces*, H2 |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the whole suite, the repository-wide lint and the typecheck at HEAD. This round ran the inspector's cases in one module alone. | `gaps.md:7` | the orchestrator, at the broad run |

## Probes

| Command | Result |
|---|---|
| In `<clone>`, the sentence of `skills/code-review/gate-to-pull-request.md:135-136` edited through the `Edit` tool to drop "the broad run's row and the", then `.venv/bin/python -m pytest tests/behaviour/test_the_inspector_inspects.py -q -p no:cacheprovider -k TestDefinition`, then the edit restored and `git status --porcelain` printing nothing | exit 1: `test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` failed at `:385` on "except the broad run's row"; 35 passed, 4 deselected |
| `git grep -n -i -e "machine lacks" -e "no machine of the run" -e "merge ref among them" -- . ':!agentory/threads'` and `git grep -n -F "is a person's: the frame holds it" -- . ':!agentory/threads'` at `33ce4341` | the lines finding 1 lists, `skills/implement/orchestration.md:112` among them |
| `git grep -n -e "neither takes nor closes" -e "so does a run on a platform" -e "stays open through the inspection and the pull request" -e "later pull request runs" -- . ':!agentory/threads'` at `33ce4341` | `agents/inspector.md:209`, `:211`, `skills/code-review/gate-to-pull-request.md:140`, `skills/implement/orchestration.md:67` |
