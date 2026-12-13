# Review round 1: 1797112445-an-owners-correction-stays-in-one-machines-memory

```iadd
target: 3bb6b1f87 against release/next
```

A finding round over the whole build, `5f6a980a7..3bb6b1f87`. The range holds the routing commit `58e36cabc`, the frame at `02dd3d1fa`, the orchestrator's reading at `abbd18cfa`, and phase 1, `fa81d631e` and `3bb6b1f87`. The round read issue #1870 and `routing.md` first, then the diff of `skills/implement/orchestration.md`, `skills/settle/SKILL.md`, `templates/records/sdd-plan.md` and the new case file, with the code they call: `skills/settle/scripts/settle.py`'s printing of *The judgments* and the landing-branch paragraph of `skills/implement/orchestration.md`. Only after that did it read `frame/plan.md` (*Judgments of the run* first, which holds the spawn reading and no correction row), `frame/design.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, each whole at the target. No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json` and no `File length` key. The diff adds no case that drives a window or a process it does not own.

The crafter's account was read as claims. Claimed in `trail/phases/phase-1.md:7`: the section's "prints this cell alone" holds, because H1 asks the `Judgment` cell to state the correction whole. Found: `skills/settle/scripts/settle.py:1975-1977` prints a `grounds:` line under every judgment row, and the round's run of the dry run printed one (finding 1). Claimed in the same record: all nine cases failed under `agentic red --from 5f6a980a7`. Each case pins only sentences the diff adds, so none of them can pass against the base (read). Claimed: the search the section states printed the probe row alone. The round ran the same search and got the same result (executed, `## Probes`).

The new case file was read against its group. Its last case, `test_the_plan_template_gives_the_kept_correction_its_opening`, repeats two assertions of `tests/text/test_the_rules_have_one_owner.py::test_the_plan_template_gives_the_correction_rows_opening` (the two older openings). It also pins the new opening, which no other case covers, so it covers something its group does not. No existing case pinned a sentence the diff rewrites, as `git grep -n -F` at the base on "worked with" and on "earlier run" over `tests` and `evals` showed (executed).

## Findings

### 1. The orchestrator's section says the settle's dry run prints a kept correction's `Judgment` cell alone, and the dry run also prints its `Grounds` cell

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:1070-1073`, `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:102`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:29`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:103`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/plan.md:7`
evidence: executed `python3 skills/settle/scripts/settle.py --released-at HEAD` in a `git clone --no-local` of the branch at 3bb6b1f87, with one row whose `Judgment` cell opens with the kept correction's opening appended to `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md` and no commit; executed `git grep -n -F 'prints this cell alone' 3bb6b1f87 -- .` and `git grep -n -F 'Judgment` cell alone' 3bb6b1f87 -- .`; executed `git diff --quiet 58e36cabc 3bb6b1f87 -- skills/settle/scripts lib` (exit 0); read `skills/settle/scripts/settle.py:1975-1977`
```

Why it matters: the section is the text every later orchestrator reads before it writes a kept-correction row. It gives the settle's output as the reason for the row's form: "because the settle's dry run prints this cell alone". That is false. The dry run printed the row's line, `frame/plan.md:118  2026-12-13  Which correction the person gave holds for the next run: test_tmp probe row, ...`, and below it `grounds: TMPGROUNDS the person said so.`. `settle.py:1975-1977` prints that `grounds:` line for every row. `settle.py` and `lib` are the same at `58e36cabc`, the commit the frame read, so `frame/design.md` G4 ("It printed the date and the `Judgment` cell, and not the `Grounds` cell") was already false at its own commit. H1 (`frame/design.md:103`, "since the dry run prints this cell alone (G4)") and `frame/plan.md:7` carry the same statement. The build followed the frame here. The case at `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:102` pins the false clause, so a correction of the sentence fails the suite until the pin changes too.

Who is misled: the instruction to state the correction whole in the `Judgment` cell still produces a usable row. But the false reason tells the next writer of the row form, or the next editor of the dry run's output, that the `Grounds` cell is out of the settling session's view. Someone acting on that may move needed text out of the grounds, or treat a change to the dry run as free.

The search `git grep -n -F 'prints this cell alone'` printed `skills/implement/orchestration.md:1073`, the case's line 102, `frame/design.md:103` and `trail/phases/phase-1.md:7`. `git grep -n -F 'Judgment` cell alone'` printed `frame/design.md:29` and `frame/plan.md:7`. A search on these words is a sample: a statement of the same fact in other words escapes it. The phase record is no record a later step acts on, so the fix does not owe it. The three frame places are the orchestrator's correction row to make.

```markdown
<!-- skills/implement/orchestration.md, replacing lines 1070-1073; wrap to 88 columns -->
The row's `Judgment` cell
opens with `Which correction the person gave holds for the next run:`, spelt
so, and states after it, whole, what a later run does in place of what this
run did, naming the act, because the settle's dry run prints this cell as the
row's own line and its `Grounds` cell on a line below it.
```

```python
# tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:102
            "naming the act, because the settle's dry run prints this cell as "
            "the row's own line and its `Grounds` cell on a line below it",
```

```iadd
verdict: fixed 4cb0eee49
answer: The section's sentence now says the dry run prints the row's `Judgment` cell as the row's own line and its `Grounds` cell on a line below it, and the case pins that clause; the paste-ready fix applied as written. Read against the first correction row of `frame/plan.md` *Judgments of the run*, which holds the same statement. The case `test_the_row_is_written_once_and_the_person_is_asked_nothing` was shown red by `agentic red --from 3bb6b1f87` on this clause, with the other two changed cases. Rerun after the last fix commit, `git grep -n -F 'prints this cell alone' HEAD -- .` still prints `frame/design.md:103` (H1), a frame line the first correction row corrects and the fix pass does not edit, `frame/plan.md:60`, the correction row quoting it, `trail/phases/phase-1.md:7`, which states what phase 1 found at its commit and stays as it reads (HEAD's section says the row's own line and a `grounds:` line below, as that record's own departure paragraph found), and this round record. `git grep -n -F 'Judgment` cell alone' HEAD -- .` is the sample's second search and prints the frame places the orchestrator's row corrects.
```

### 2. The exclusion for "what the work item in progress builds or states" also covers the issue's own second example, so an orchestrator can apply it and keep nothing

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:1053-1056`, `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:79-80`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:59`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:87`
evidence: executed `git grep -n -F 'builds or states' 3bb6b1f87 -- .`; read `skills/implement/orchestration.md:1050-1065`, issue #1870 (`gh issue view 1870`)
```

Why it matters: issue #1870 gives two corrections that a later run should not repeat. The second is "`pr.md` owes a Question and a Status line for every `a person` row of `frame/questions.md`". The section keeps "a correction ... of an act that a later run takes again" (`orchestration.md:1050-1051`). It then excludes, first among "Three corrections are not kept by this paragraph", "A correction of what the work item in progress builds or states", which goes to *Orchestrator: the order inside a ticket* as a decision of that work item (`:1054-1055`). The issue's second correction fits both. It corrects what the work item in progress states, its `pr.md`. It also corrects how every later run writes `pr.md`. The text does not say which reading wins, and it lists the exclusion after the kept class, so an orchestrator reads it as the narrower rule. Applying it, the orchestrator records a decision in this work item and writes no H1 row (the kept-correction row of `frame/design.md` H1). The slip then comes back in the next run, which is the symptom the issue reports. The case at line 79 pins the exclusion as written.

The frame told the build this: `frame/design.md` *Scope* item 1's first bullet (`:59`) and S4 (`:87`). G3 puts the two 0.51.0 corrections out of scope because both now stand in the tree. That settles those two instances, not the class the rule draws for the next correction of the same kind. `git grep -n -F 'builds or states'` printed `orchestration.md:1054`, the case's line 79, `frame/design.md:59` and `:87`. It is a sample of the statements of this exclusion.

```markdown
<!-- skills/implement/orchestration.md, replacing "A correction of what the work item in
     progress builds or states is a decision of *Orchestrator: the order inside a
     ticket*." at lines 1054-1055; wrap to 88 columns -->
A correction of what the work item in progress builds or states, where no later
run takes the corrected act again, is a decision of *Orchestrator: the order
inside a ticket*. A correction of how a record that every work item holds is
written, such as a line `pr.md` owes for each `a person` row of
`frame/questions.md`, corrects an act a later run takes again: the work item
records it as that decision, and the row keeps it as well.
```

```python
# tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:79-80
            "A correction of what the work item in progress builds or states, "
            "where no later run takes the corrected act again, is a decision of "
            "*Orchestrator: the order inside a ticket*",
            "corrects an act a later run takes again: the work item records it "
            "as that decision, and the row keeps it as well",
```

```iadd
verdict: fixed 4cb0eee49
answer: The exclusion now reads "where no later run takes the corrected act again" and says that a correction of how a record every work item holds is written, such as the line `pr.md` owes for each `a person` row of `frame/questions.md`, is recorded as the work item's decision and kept by a row as well; the paste-ready fix applied as written, which is the second correction row's statement. The case pins both sentences and was shown red by `agentic red --from 3bb6b1f87` on `test_three_corrections_are_not_kept`. `changelog.md` says the same. The sentence "Three corrections are not kept by this paragraph" stands: the first of the three is now the narrowed one. `git grep -n -F 'builds or states' HEAD -- .` prints the section, the case, `frame/design.md:59` and `:87` which the second correction row corrects, and the plan's rows.
```

### 3. A later run's search reads only its own checkout's root, so a row merged into the release branch is not found by a run whose checkout stands on the default branch until the release merges

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:1111-1116`, `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:153-155`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:96`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/plan.md:28-29`
evidence: read `skills/implement/orchestration.md:668-672`, `:1111-1116`, `frame/plan.md:28-29` (A16, A17), `frame/design.md:96` (S13); executed `git grep -n -F 'over the files of the resolved root' 3bb6b1f87 -- .`
```

Why it matters: the issue asks that a correction be written "so that the next run, on any machine, reads it". The section has a later run run `grep -n -F` "over the files of the resolved root", before its batch (`orchestration.md:1111-1116`). The resolved root is `<repo>/agentory/` of the session's own checkout. The section names no branch, so the search reads whatever branch that checkout holds. The release branch is the default landing branch (`orchestration.md:668-672`), and "A pull request into the release branch is not a release". So once its work item merges, an H1 row stands on the release branch and reaches the default branch only when the release pull request merges. A later run started from a checkout of the default branch while the release pull request waits finds no row, and repeats the slip. This repository's main checkout stands on `main`, with the release branch in a worktree. A run that starts while an earlier release pull request waits for the owner's merge is that case.

The frame meant to cover this window. `frame/plan.md` A17 (`:29`) rejects the settle's dry run for the read because it "misses a row merged into the release branch and not yet released", and so takes the search to cover such a row. A16's failure column (`:28`) admits only the window before the row's own pull request merges. S13 (`frame/design.md:96`) gives the rows "in the checkout a run starts from", which is the defect's cause. In shared mode the root is committed, so the release branch's tree can be searched without a checkout. In local mode the root is not tracked, and every worktree's files already hold the row (G12), so the search over the files stays.

`git grep -n -F 'over the files of the resolved root'` printed `orchestration.md:1115`, the case's line 153 and `trail/phases/phase-1.md:11`. It is a sample of the statements of the read. A16, A17 and S13 are the orchestrator's correction row to make.

```markdown
<!-- skills/implement/orchestration.md, after "which hold no row of a root kept in
     local mode." at line 1116; wrap to 88 columns -->
Where the root is committed and the release branch holds commits the checkout
does not, it also runs `git grep -n -F` for the same opening over that branch's
tree, `<the release branch> -- '<the root>/threads/*/frame/plan.md'`, since a
row merged into the release branch reaches the default branch only with the
release.
```

```python
# tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py, in
# test_a_later_run_reads_the_rows_before_its_batch, beside line 153
            "it also runs `git grep -n -F` for the same opening over that "
            "branch's tree",
```

```iadd
verdict: fixed 4cb0eee49
answer: The section's search now adds, where the root is committed and the release branch holds commits the checkout does not, a `git grep -n -F` of the same opening over that branch's tree, with the placeholders `<the release branch>` and `<the root>`, and says a row merged into the release branch reaches the default branch only with the release. The paste-ready fix applied in the correction row's words: it names no branch and no commit, so it states no value outside the branch. The case `test_a_later_run_reads_the_rows_before_its_batch` pins it and was shown red by `agentic red --from 3bb6b1f87`. Local mode keeps the search over the files alone, as G12 states. `git grep -n -F 'over the files of the resolved root' HEAD -- .` prints the section, the case, `trail/phases/phase-1.md:11`, which records what phase 1 built and stays as it reads, and this record; A16 and S13 are the third correction row's to correct. The wrap check, `tests/behaviour/test_docs_line_wrap.py`, passes on the section's file.
```

### 4. The design's `to` for `docs/running/the-run.md` repeats the rule that `skills/settle/SKILL.md` step 5 keeps

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:116`, `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:121`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 5f6a980a7 --root <worktree> --worktree`; read `skills/settle/SKILL.md:251-258`, `docs/releasing/release-checklist.md:124-140`
```

Why it matters: the chain check printed this notice:

```text
agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md:116  this `to` repeats a passage of `skills/settle/SKILL.md`: 10 of its runs of 15 words stand there, one of them "is written into the section its judged against cell names in the first settle that"
```

The settle writes each `to` of `## Rule changes` into the file it names. So after the settle, `docs/running/the-run.md` *The run* holds a second statement of the rule that `skills/settle/SKILL.md` *The settling session's procedure* step 5 keeps at `:251-258`, word for word over most of its length. `skills/core/SKILL.md` *The rule a mechanism is kept against* says "A fact has one source, and every other place links to it". The `to` already cites step 5, so the restatement adds nothing a reader needs, and a later change to step 5 leaves it stale. The `to` at `frame/design.md:121` for `docs/releasing/release-checklist.md` states the same rule in other words ("writes each row that keeps a correction the person gave into the section that row's `Judged against` cell names, though the row stands alone, unless that section already states it or the code has moved past it"). It is the same class, which the check's word-run match does not reach. The first `to` (`:111`) names the record by its home's coordinate and states what the reader of *The run* needs to know, so it was judged a pointer and not a copy.

```markdown
- change
  file: docs/running/the-run.md
  section: The run
  from: The settling session rewrites the section where one kind of judgment keeps costing rounds, in one release or across several, and deciding that two rows are one kind is its own judgment.
  to: The settling session rewrites the section where one kind of judgment keeps costing rounds, in one release or across several, and deciding that two rows are one kind is its own judgment. A row that keeps a correction the person gave is written as `skills/settle/SKILL.md` *The settling session's procedure* step 5 states.
- change
  file: docs/releasing/release-checklist.md
  section: Settle what earlier releases left behind
  from: **Before `agentic settle --apply`, the settling session reads the dry run's *The judgments* and *The judgments earlier settles removed*, and rewrites a section where the same kind of judgment came back, within this release or over several, or cost rounds each time it was made.**
  to: **Before `agentic settle --apply`, the settling session reads the dry run's *The judgments* and *The judgments earlier settles removed*, and rewrites a section where the same kind of judgment came back, within this release or over several, or cost rounds each time it was made.** A row that keeps a correction the person gave is written as `skills/settle/SKILL.md` *The settling session's procedure* step 5 states.
```

```iadd
verdict: fixed ab5b43ecb
answer: The orchestrator rewrote both `to` values in place in `ab5b43ecb` so each cites `skills/settle/SKILL.md` *The settling session's procedure* step 5 and states no second copy of it; this pass made no edit for the finding.
location: `agentory/threads/1797112445-an-owners-correction-stays-in-one-machines-memory/frame/design.md`
```

## Confirmations

What matched: whether the change does what the issue asks, apart from findings 2 and 3. Read: `skills/implement/orchestration.md:1050-1065` says which correction is kept. `:1047` and `:1067-1085` say where it is written, one row of `frame/plan.md` *Judgments of the run*. `:1067-1070` says the person is asked nothing, in a run of any `Automation` answer, which is within the issue's "at most once per run". `:1059-1061` keeps a correction the person said to keep whatever the orchestrator would have judged. `:1111-1130` names two readers, the orchestrator of each later run before its batch and the settling session. `skills/settle/SKILL.md:251-258` and `:341-343` have the settle write the row and name it in its pull request body.

What matched: whether what worked before still works. Read: the two rewritten sentences of `skills/implement/orchestration.md` (`:529-540`, `:1139-1142`) still leave a rule given for an earlier run alone to that run, and still let local memory hold what belongs to one machine. Executed: no case at the base pins a rewritten sentence (see the third paragraph of this record). The four modules phase 1's *Verified by* names pass in the round's clone (`## Probes`).

What matched: whether the tests protect the change, apart from the false clause finding 1 names. Read: the nine cases of `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py` hold S1 to S14's sentences in the three files, and each pins only text the diff adds, so each fails against the base.

What matched: the diff splits no module and removes, moves or narrows no test, so it touches no seam that the round owed a break of (read, `git diff --stat 5f6a980a7..3bb6b1f87`).

What matched: the *Security* axis. A row binds a later run only once it stands under the records root, which in shared mode means a merged commit that went through review. The search reads the row's text, runs nothing from it, and writes nothing (read, `skills/implement/orchestration.md:1111-1125`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite over the whole tree, the repository-wide lint and the typecheck. The round ran only the four modules phase 1's *Verified by* names. The build's label of the suite as the orchestrator's broad gate is honest | `gaps.md` *Not verified* | the orchestrator, in the broad gate |
| The three promises applied first by acts after the merge: the orchestrator writing an H1 row, the orchestrator reading one before its batch, and the settle writing one. Their rows of `gaps.md` match the acts and parties of phase 1's *Verified by* cell, and stay open | `gaps.md` *Not verified* | the orchestrator of the first run of the release that carries this work in which the person corrects an act; the orchestrator of that release's first run that starts where an H1 row stands; the settling session the owner runs at the first settle after that release that reads an H1 row |
| The phase's cases on Linux and Windows | `gaps.md` *Not verified* | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py -q -p no:xdist`, in a `git clone --no-local` of the branch at 3bb6b1f87 | `9 passed` |
| `bin/test tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, in the same clone | `218 passed, 1 warning` |
| `python3 skills/settle/scripts/settle.py --released-at HEAD`, in the same clone, with one row appended with no commit to `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md` whose `Judgment` cell opens with `Which correction the person gave holds for the next run:` and whose `Grounds` cell reads `TMPGROUNDS the person said so.`; the edit was restored after | exit 0; under `judged against:` and the row's `Judged against` cell, the line `frame/plan.md:118  2026-12-13  Which correction the person gave holds for the next run: test_tmp probe row, ...`, then `grounds: TMPGROUNDS the person said so.` (finding 1) |
| `grep -n -F 'Which correction the person gave holds for the next run:' agentory/threads/*/frame/plan.md`, in the same clone with the same row | the probe row alone, at `agentory/threads/1796827005-agents-inherit-no-mcp-tools/frame/plan.md:118` |
| `python3 skills/code-review/scripts/chain_check.py --baseline 5f6a980a7 --root <worktree> --worktree`, before this record was written | exit 0; the notice at `frame/design.md:116` that finding 4 quotes |
