# Review round 1: 1796353311-a-later-acts-gaps-row-clears-the-inspection

```iadd
target: d840db51d against release/next
```

The range is `f05a03845..d840db51d`, the whole branch against the release branch's tip `f05a03845`, which is also the merge base. The round read the diff whole, every hunk of the seven texts and of the two test modules, and the work item's records at `d840db51d`. This is the first round, so no fact is carried from an earlier record.

Commit `d840db51d` follows the phase close (`960e9e39a`), and `frame/plan.md` *Phases* gives `edcc96966` as the phase's Status. The phase record does not cover that commit's two edits, so the round read them as part of the range. The commit says it rewraps the framer's paragraph. In fact `skills/implement/framing.md:171` is now 133 columns wide. `tests/behaviour/test_docs_line_wrap.py` does not cover that file, and other lines there already exceed its limit (`framing.md:193` is 103), so the width is no finding. Finding 1's fix rewraps the line.

## Findings

### 1. The framer's paragraph still says two causes alone excuse the build from a run, and counts the new kind as a third kind of promise

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/framing.md:160`, `skills/implement/framing.md:168`
evidence: executed `git grep -n -i "two causes\|causes alone\|third kind" -- agents skills docs templates tests` at `d840db51d`; read `skills/implement/framing.md:146-180`, `agents/crafter.md:72-75`, `frame/design.md:17`, `frame/plan.md:14`
```

Why it matters: *Scope* item 2 has the paragraph "name this kind beside the two causes that excuse the build from a run". The build added its sentences after the paragraph's end and left `framing.md:160` as it stood: "Two causes alone excuse the build from a run: it spawns an agent, or it needs a platform the build's machine lacks." After this change, a promise that a later act first applies also excuses the build from its run. `agents/crafter.md:72-75` says such a run "is not yours to take". So the word "alone" now states a universal that the same paragraph contradicts. This is the stale sentence contract rule 19 has a change remove.

The new sentence at `framing.md:168` opens "A third kind of promise". The only two kinds the paragraph names before it are a promise that a file of the tree states and a promise about what a party or a program does (`framing.md:155-158`). A promise of the new kind is usually also of the first kind, since its reading is "a case that reads the rule's file in the tree". So "third" reads as a class separate from both, and it is not one.

The framer is the one reader of this paragraph. Design G3 and `frame/plan.md` *Alternatives considered* row 2 name a framer that follows "two causes alone", gives the run to the orchestrator, and so writes a cell that step 4 withholds on. With "alone" still in place, that failure stays open for a framer who stops at the sentence.

The search printed `framing.md:160` and `framing.md:168` in shipped text, plus an unrelated line of `tests/text/test_a_question_says_who_can_answer_it.py:8`. Design G3 and plan row 2 quote the old sentence in sections dated to the framer's commit, so the fix owes them nothing. The search runs on these words only, so it is a sample. Any sentence that restates the count in other words is outside it.

```markdown
only the run on the real path holds the promise. Two causes give a run to
the orchestrator and excuse the build from it: it spawns an agent, or it
needs a platform the build's machine lacks. Where one holds, the cell says
which, and the orchestrator takes the run where `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* places it. Where the run needs a
platform your own environment lacks too, the frame also holds it as a row
of `frame/questions.md` that `a person` answers, with that reason, as that
section states.
A promise that a later act first applies excuses the build from its run
too, and gives the run to no party of the run. A later act is one that
runs only after the pull request merges, so no party of the run can take
it before the pull request opens. The settle after the release that
carries the work is one. For such a promise the cell names three things:
the reading that holds the rule before the merge, which is a case that
reads the rule's file in the tree, or, where the rule stands only as an
operation of the design's `## Rule changes`, the round that reads that
operation; the later act that first applies the promise; and the party
that takes that act. The frame holds it as no row of
`frame/questions.md`, since no person's answer and no measurement closes
it before the pull request. The builder writes its row from the cell, and
the inspector clears past that row where the cell and the row name the same
act and party.
```

```iadd
verdict: fixed b665c2dae
answer: Applied the paste-ready paragraph in `skills/implement/framing.md`, read first against H1: it keeps the three names the cell holds, the later act's definition and the case's two pinned phrases. The paragraph now says two causes give a run to the orchestrator and excuse the build from it, and the later act's promise excuses it too and gives the run to no party of the run, so "alone" and "third kind" are gone. `git grep -n -i "two causes\|causes alone\|third kind" -- agents skills docs templates tests` at `b665c2dae` prints `skills/implement/framing.md:160`, whose sentence now holds, and `tests/text/test_a_question_says_who_can_answer_it.py:8`, which is about the values of a questions row and is unrelated. The search runs on those words, so a sentence stating the count in other words is outside it, and I read `agents/crafter.md` step 7, `skills/implement/orchestration.md` step 2 and `skills/code-review/SKILL.md` for one and found none.
```

The snippet keeps the phrases the case `test_each_party_that_writes_or_reads_the_row_of_a_later_acts_promise_says_so` pins in the paragraph: "a later act first applies" and "runs only after the pull request merges".

### 2. The closing memo leaves open a row that step 4 still names a `withheld` reason

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796353311-a-later-acts-gaps-row-clears-the-inspection/gaps.md:8`
evidence: read `agentory/threads/1796353311-a-later-acts-gaps-row-clears-the-inspection/gaps.md:8`, `agents/inspector.md:136-155`, `agentory/threads/1796353311-a-later-acts-gaps-row-clears-the-inspection/frame/plan.md:31`, `agentory/threads/1796353311-a-later-acts-gaps-row-clears-the-inspection/frame/design.md:40`, `agentory/threads/1796353311-a-later-acts-gaps-row-clears-the-inspection/routing.md:17`
```

Why it matters: `gaps.md:8` is the open row "Done when item 2, the role bundle's inspector: this work changes the plugin's inspector alone", and its answerer is "MichaelYcJo/owlery#802". The inspector reads open rows by step 4 at HEAD (`agents/inspector.md:136-155`). A *Done when* item is a promise, and an open row is a `withheld` reason "except two kinds". This row is neither kind. It names no person for a platform that no machine of the run has. It also names no later act that runs after this pull request merges: Owlery's issue is another repository's work, not an act after this merge.

So an inspector that reads the step's words withholds on this row. An inspector that clears past it does so by judgment against the words, which is exactly the case the issue fixes for Owlery's #545. Nothing in this work item is unverified here. The issue's second *Done when* line gives each side "its own issue". `frame/plan.md:31` says the plugin's side is item 1's case, executed in phase 1, and that the role bundle's side is owlery#802, "which no run of this work item takes". Design *Scope* Out (`design.md:40`) and `routing.md:17` already state the same thing.

A row is ended by marking it `closed`, not by removing it (`skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*). A verifying round reads the fix diff, so a removed row would show there as a row that left without `closed`. The fix closes the row in place:

```markdown
| closed Done when item 2, the role bundle's inspector: no run of this work item takes it, since the issue gives each side its own issue; the plugin's side is item 1's case, run in phase 1 | design *Scope* Out and `routing.md` *Why this way*; MichaelYcJo/owlery#802 carries the role bundle's side |
```

```iadd
verdict: fixed b665c2dae
answer: Closed the row in place in `gaps.md`, as the paste-ready row has it, so its `Item` cell opens with `closed` and its second cell names what answers it: design *Scope* Out and `routing.md` *Why this way*, and MichaelYcJo/owlery#802 for the role bundle's side. `frame/plan.md` *Phases* row 1 and `frame/design.md` *Scope* Out state the same split, and no other record states the row otherwise. `bin/agentic unverified` over the work item prints one open row, the suite's, which the orchestrator closes, and one closed.
```

## Confirmations

What matched: *Scope* item 1 and *Done when* item 1. At `agents/inspector.md:140-155`, step 4 names the open row of a promise that a later act first applies, beside the person's row. It defines a later act as one that runs only after the pull request merges. It clears the row where the cell names the reading, the act and the party (H1) and the row's `Item` and `Who must answer` cells name the same act and party (H2). It says to read their meaning, never their spelling (S8). It withholds where the cell gives the run to the build or the orchestrator, names another act or party, or names an act a party could take before the pull request (S2). Read.

What matched: S3. The person's-row exception still stands at `agents/inspector.md:141-143`, worded as before, and `test_step_4_reads_the_rows_of_the_runs_on_the_real_path` passes at `d840db51d`. Executed: `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist`, 107 passed.

What matched: the claim that the *Done when* item 1 case was seen red. The crafter's hand-back says it was seen red before the edit, not by deleting the new sentences afterwards. The round showed it red both ways. With every new sentence of step 4 deleted, the case fails on `'a later act first applies'`. With only the clearing sentence deleted, it fails on `'the party that takes it'`, which is that guard's own line. Each of the five pinned phrases occurs 0 times in step 4 at `f05a03845`, so none of them was already held by the old text. Executed: see `## Probes`.

What matched: H1 and H2 hold in each of the seven texts, read sentence by sentence and not through the one phrase each case pins. In `skills/implement/framing.md:168-179` the cell names the reading (a case on the rule's file, or the round that reads the `## Rule changes` operation), the act and the party, and no row of `frame/questions.md` (H1, S4). `templates/records/sdd-plan.md:19` names the same three and cites the paragraph. `agents/crafter.md:72-87` says the run is not the crafter's, the `Item` cell says the act first applies the promise, and the `Who must answer` cell names the act and its party with no section of the orchestrator's (H2, S5). `skills/implement/fix-pass.md:202-204` sends the row to that step. `skills/code-review/SKILL.md:56-59` makes the open row no finding where its act and party match the cell, and a finding where they differ (S6). `skills/implement/orchestration.md:57-59` says no run is taken and no row is closed, and the row stays for the settling session (S7). Finding 1 is the one defect found in these texts, and it is outside H1 and H2's wording. Read.

What matched: *Scope* item 8. The docstrings at `tests/behaviour/test_the_inspector_inspects.py:199-204` and `tests/text/test_the_rules_have_one_owner.py:1920-1925` now name the new kind beside the person's row. Read.

What matched: plan row 9 and the class of texts that name a promise row's answerer. The build's search was a sample (`trail/phases/phase-1.md:7`). The round built its list from the row's identifiers instead: `git grep -n -i "not verified\|who must answer"`, then `git grep -n -i "real path"`, then `git grep -n -i "open row\|stands open\|stays open\|gaps\.md"`, each over `agents skills docs templates CONTRIBUTING.md` outside `agentory/threads`, and every sentence they printed was read. Beyond design G4's texts and the inspector, the sentences that state who answers or closes the row are these: `skills/implement/SKILL.md:456`, which says the orchestrator closes the row of each run it takes; `skills/implement/orchestration.md:78-86`, which covers the run the orchestrator takes and the person's row; `docs/checks/the-fold.md:30-31`; and the settle's texts, where the settling session decides every open row. Each of them holds for the new kind. `skills/code-review/gate-to-pull-request.md:172-177` and `:205-209` take only the runs that step 2 places before the preflight, so they hold too. `agents/crafter.md:100` and `agents/proofer.md:186-191` hold as design G5 says. The list covers each text that names the row by its file, heading or column, or by the run on the real path. A sentence that names the row in none of those words is outside it, so the list is a sample by contract rule 12. Executed.

What matched: design G6. No script reads the cell or the row. `git grep -l "gaps" -- '*.py' ':!tests'` prints no file of the pull request's check, and the scripts it does print read `gaps.md` to copy or list rows, not to refuse them. Executed.

What matched: the line limit and the paste check after `d840db51d`, which edited `skills/implement/fix-pass.md`, a covered file. `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` passed 59 cases. `uvx ruff check` and `uvx ruff format --check` on the two changed test modules exit 0. Executed.

What matched: the new tests were read against their groups. `test_step_4_clears_an_open_row_of_a_promise_a_later_act_first_applies` holds facts that `test_step_4_reads_the_rows_of_the_runs_on_the_real_path` does not hold. `test_each_party_that_writes_or_reads_the_row_of_a_later_acts_promise_says_so` holds facts that `test_a_promise_a_file_states_is_run_by_a_case_that_reads_the_file_in_the_tree` and `test_the_framer_writes_a_persons_row_for_a_run_no_machine_of_the_run_has` do not. Neither test file declares `TARGET`, so no pair list applies. Read.

What matched: `changelog.md`, `routing.md`, *Operational impact* and `## Removes` against the diff and against `CONTRIBUTING.md` *What a change to a gate must carry*. They state the failure direction, a prompt budget of none, the untested platforms (none), what reads the cell and the row (the inspector and the proofer, no script), and a removal of nothing with its reason. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck. This round ran only the two changed modules, the two line checks and ruff on the changed files. The suite is `unverified` | the whole tree at `d840db51d` | the orchestrator, by its broad run after the last round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist` at `d840db51d` | 107 passed, exit 0 |
| The same case, `test_step_4_clears_an_open_row_of_a_promise_a_later_act_first_applies`, with every new sentence of step 4 removed from `agents/inspector.md` in the clone by an edit, then restored with `git checkout` | exit 1, `AssertionError: step 4 no longer says 'a later act first applies'` |
| The same case with only the sentence opening "It clears where the phase's *Verified by* cell names" removed, then restored | exit 1, `AssertionError: step 4 no longer says 'the party that takes it'` |
| Each of the five phrases the case pins, and each of the framing paragraph's phrases, counted in the flattened text of `skills/implement/framing.md` and `agents/inspector.md` at `f05a03845` and at `d840db51d` | 0 at the base for every phrase, and 1 at HEAD in the file the case reads |
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` | 59 passed, exit 0 |
| `uvx ruff check` and `uvx ruff format --check` on the two changed test modules | exit 0 and exit 0 |
