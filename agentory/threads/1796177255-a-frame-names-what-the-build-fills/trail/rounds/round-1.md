# Review round 1: 1796177255-a-frame-names-what-the-build-fills

```iadd
target: 4a9a904b0 against origin/release/next
```

The range is `321e6108f..4a9a904b0`, where `321e6108f` is the merge base with the release branch. No earlier round exists, so this round carries no fact from one. It re-derived each `## Grounding` coordinate it stood on: G6 by its own `git grep` at the target, G9 by reading `agentory/config.json` at the target, and G13 by reading the four files the plan rewrites.

Axes named for this change, beyond the table of `skills/code-review/SKILL.md`: whether each rewritten sentence of a text an agent reads has one reading; whether each fact the change rewrites has one statement, or statements that agree, across `agents/framer.md`, `templates/records/sdd-plan.md`, `skills/implement/SKILL.md` and `skills/implement/orchestration.md`; whether each citation resolves; whether each new case can fail; and whether the records a later step acts on say what the target holds. The rows *Concurrency & atomicity*, *Security* and the input and query rows reach no code here, since the diff changes text that agents read and the cases that read it.

## Findings

### 1. `agents/framer.md` states two different conditions for a row's second ground, so a framer may leave a spelling it could state

```iadd
severity: should
kind: unforeseen defect
location: `agents/framer.md:33-41`, `agents/framer.md:340-345`, `agents/framer.md:373-376`
evidence: executed `git grep -n -F -e 'second ground' -e 'names the later phase' -e 'Where one breaks' -e 'cannot state before the build' 4a9a904b0 -- agents skills templates docs evals tests`; executed the probe `test_tmp_round1_mutants.py`, mutant M2; read `agents/framer.md:33-50`, `agents/framer.md:338-386`, `agentory/threads/1796177255-a-frame-names-what-the-build-fills/frame/plan.md:21`
```

Why it matters: the guide's paragraph is the home of the two grounds (design H2). It gives the second ground only "for a fact that a reader stands on and that the frame cannot state before the build" (`agents/framer.md:39-40`). The checklist rule gives it "when a later phase or a party of the run stands on what the build takes" (`agents/framer.md:343-345`), and drops the condition. Its third item says "State in a handover each name, value, heading or path ... or leave it by a `left to the build` row that names the later phase as its reader" (`agents/framer.md:373-376`), which offers the row as an equal choice even for a spelling the framer can fix before the build. A framer that follows the checklist can therefore leave by a row a spelling a later phase matches. That is the failure scenario `frame/plan.md` D1 names: "a framer leaves by the second ground a choice it should have decided". The guide's own opening also reads two ways. "Where one breaks, the frame states it precisely" (`agents/framer.md:33-35`) has no exception for the second ground. The next sentence, "A choice or a fact that the framing met, and that the table's second column does not already leave, is named as left to the build", lost the old text's "that none of them breaks on" and gained no other bound. Read as written, it also covers a choice the frame states.

The search above printed the guide (`agents/framer.md:33`, `:37`, `:40`), the checklist rule (`:343`), its third item (`:376`) and the case that pins item 3's phrase (`tests/text/test_a_frame_names_what_the_build_fills.py:136`). The fix below keeps that phrase. The search is a sample under contract rules 12 and 19. The table row at `agents/framer.md:65` and the placeholder at `templates/records/sdd-plan.md:11` state the second ground in summary and send the reader to the guide, so the fix leaves them. Mutant M2 removed "and that the frame cannot state before the build" from the guide, and every case stayed green, so the fix also owes a case for the condition. The fix narrows the wording of design S3's item. Whether that is a decision to fold is the orchestrator's to judge, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*.

```markdown
<!-- agents/framer.md, the guide's paragraph in *Job* (lines 33-38), in place of
"Where one breaks, ... that gives one of two grounds." -->
Where one breaks, the frame
states it precisely, as a scope edge or a result, as a handover, or as a
decision with its reason, except a fact the frame cannot state before the
build, which the second ground below leaves. A choice or a fact that the
framing met, that the frame does not state, and that the table's second
column does not already leave, is named as left to the build, in a
`left to the build` row of `plan.md` that gives one of two grounds.

<!-- agents/framer.md, the checklist rule (lines 341-345), in place of
"A fact the work meets is stated ... stands on what the build takes." -->
A fact the work meets is stated in
the place its item names, or left by a `left to the build` row in the
verdict's opening that the template gives, on the first ground of the
guide, or on its second for a fact that a later phase or a party of the run
stands on and that the frame cannot state before the build.

<!-- agents/framer.md, the checklist's third item (lines 372-376), in place of
"State in a handover ... names the later phase as its reader." -->
State in a handover each name, value, heading or path
that one phase's build writes and another phase's code, cases or text
match by spelling or cite. Where the frame cannot state one before the
build, leave it by a `left to the build` row that names the later phase as
its reader.
```

```python
# tests/text/test_a_frame_names_what_the_build_fills.py: one assertion each,
# seen red with the condition removed (contract rule 15).
# In test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader:
    assert "that the frame cannot state before the build" in guide
# In test_a_spelling_a_phase_matches_is_a_handover_or_names_its_reader:
    assert "Where the frame cannot state one before the build" in item
```

```iadd
verdict: fixed 76e5ccfd7
answer: The finding holds. The fold b705f5b30 made the second ground open only for a fact the frame cannot state before the build, and the three texts the paste-ready fix names now say so, in my own wording where the fix's lines had moved: the guide's paragraph excepts such a fact from "the frame states it precisely" and covers only what the frame does not state, the checklist rule leaves by the first ground or by the second for such a fact, and the third item leaves a spelling only where the frame cannot state it before the build. The second item's sentence on the search names that the frame cannot name each further place before the build. Cases added: the guide holds "except a fact the frame cannot state before the build" and "that the frame cannot state before the build", the rule and the third and second items hold their conditions; each went red under `agentic mutate` with its phrase removed (five mutants on `agents/framer.md`, none survived). The table row at `agents/framer.md` and the template's placeholder state the ground in summary and cite the guide, so they stand. The finding's search printed lines in the guide, the rule and its item, and the case at `tests/text/test_a_frame_names_what_the_build_fills.py:136`; the command `git grep -n -F -e 'second ground' -e 'names the later phase' -e 'Where one breaks' -e 'cannot state before the build' HEAD -- agents skills templates docs evals tests`, run again at the last fix commit, prints only the guide, the rule, item 3 and the cases, each with the condition. The first item's row on a list the build cannot make whole and the fourth item's cut stand as they read: the first already says the list cannot be made whole before the build, and the fourth leaves a cut the frame cannot place before the build. The other sentence of the rewritten texts that stood on the old fact, a stale comment at `tests/text/test_the_rules_have_one_owner.py` that said step 7 gives a choice "of format or structure", is corrected in the same commit. The changelog fragment carries the condition in its Fixed entry and its process row, in `df20da8ff`. Account of the read: at HEAD `5f71bf448`, `agentic range agentory/threads/1796177255-a-frame-names-what-the-build-fills --from 4a9a904b0 --out <scratch>/fix-1/range.txt` printed `agentic range: 4a9a904b049e65615198c7adff1e063f069b3038..df20da8ffd9510b2d5db5104a7d1feefb16fc135`, `754 lines` and `printed hunks cut at it: 0`, and was read to its last line; `git show 5f71bf448` printed the paragraphs the wrap check made me rewrap, which changed line breaks and no word. The frame files read whole state nothing HEAD contradicts. The sample, the `git grep` above, does not reach a sentence that says a second ground in other words.
```

### 2. No case holds that the guide table's row on what a frame leaves never names an outside reader

```iadd
severity: should
kind: promise not shown
location: `tests/text/test_a_frame_names_what_the_build_fills.py:191-197`, `agents/framer.md:65`
evidence: executed the probe `test_tmp_round1_mutants.py`, mutant M1; read `agentory/threads/1796177255-a-frame-names-what-the-build-fills/frame/design.md:84`
```

Why it matters: design S6 promises that the guide's paragraph, the first column's row on what the frame leaves, and the template's placeholder each give both grounds of H2 and each say that a row never names another program or a person outside the run. Two of the three places have a case for the "never" clause: `test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader` for the guide and `test_the_plan_template_gives_both_grounds_of_the_verdict` for the template. `test_the_guides_row_on_what_a_frame_leaves_gives_both_grounds` checks only the row's two grounds. Mutant M1 removed ", never another program or a person outside the run" from `agents/framer.md:65`, and every case of the module stayed green. Phase 1's record says each mutant it ran went red. That holds for the phrases its cases pin, and this phrase is not one of them.

```python
def test_the_guides_row_on_what_a_frame_leaves_gives_both_grounds():
    """S6, the first column's row of the guide's table."""
    rows = [
        line
        for line in section(read(FRAMER), "## Job").splitlines()
        if line.startswith("| The choices the framing met")
    ]
    assert len(rows) == 1, rows
    row = rows[0]
    assert (
        "why no reader breaks on either way, or the reader that stands on what the build takes"
        in row
    )
    assert "never another program or a person outside the run" in row
```

```iadd
verdict: fixed 76e5ccfd7
answer: The finding holds. `test_the_guides_row_on_what_a_frame_leaves_gives_both_grounds` now finds the one table row that opens "| The choices the framing met" and holds both its grounds and "never another program or a person outside the run". Seen red as the finding asks: `agentic mutate agents/framer.md` removing ", never another program or a person outside the run" from that row failed the case on the "never another program" assertion.
```

### 3. `pr.md` does not say what the added rule removes, which `CONTRIBUTING.md` asks of a pull request that adds a rule

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796177255-a-frame-names-what-the-build-fills/pr.md:1-6`
evidence: read `CONTRIBUTING.md:370-374`, `CONTRIBUTING.md:399-406`, `CONTRIBUTING.md:423-426`, `agentory/threads/1796177255-a-frame-names-what-the-build-fills/frame/design.md:106-109`, `skills/code-review/scripts/pr_body.py:17-25`; executed `git log --all --format=%h -n 400 -- 'agentory/threads/*/pr.md'`, then `git show` of each commit, filtered with `grep -E '^\+.*(Removes|budget)'`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* asks that "A pull request that adds a mechanism (a gate, a checker, a hook, a CI step, a rule) names the existing one it removes, or says why none can go, and with either answer what that one caught against what it costs". It also says that what a change removes is "answered in the pull request body or [it is] not answered". This work adds a rule, the checklist (`frame/design.md` `## Removes`: "the work adds one rule"). Below `pr.md`, `agentic pr-body` copies the changelog, `## Phases`, the phase records' paths, the round and gate blocks, `gaps.md` and `frame/questions.md` (`skills/code-review/scripts/pr_body.py:17-25`), and none of these holds `## Removes`. So the body the inspector checks and the owner reads never answers the question. The design already holds the answer. Earlier work items of this repository that added a mechanism quoted their `## Removes` in `pr.md`, as the `git log` search printed. The prompt budget bullet of the same section is asked of a gate change. This change adds no question to a person and touches no gate under `lib/` or `.github/workflows/`, so this finding does not ask for that bullet.

```markdown
- "the work adds one rule, the checklist, and rewrites in place the sentences that say what a frame leaves. Nothing in the tree does the checklist's job, so nothing can go in return: the reading at the spawn looks for a gap after the frame is written, and the builder's rule names one after it is met." (`frame/design.md` `## Removes`)
- "What weighs the checklist later is the record it was drawn from: the rows of `frame/plan.md` *Judgments of the run* that send a builder's gap to the framer, which the settle reads." (`frame/design.md` `## Removes`)
```

The two lines go after the prefix quotes and before the attribution line of `pr.md`.

```iadd
verdict: fixed ea5eae6a5
answer: The finding holds, and the orchestrator repaired it in `ea5eae6a5`, which quotes the work item's `## Removes` in `pr.md`.
```

## Confirmations

What matched: design *Scope* items 1 to 4 stand in the tree as stated. The guide's paragraph (`agents/framer.md:31-55`) holds both grounds, the readers, the record of H3 and where a fix pass writes. The table's second column holds S5's count and placement (`agents/framer.md:64-65`). The checklist rule stands under `## Rules` with four items in the order S1 to S4 (`agents/framer.md:338-386`). Step 7 cites it and no longer says "format or structure" (`agents/framer.md:201-219`), and neither does the residue rule (`agents/framer.md:401`). The template's placeholder gives both grounds and cites the guide (`templates/records/sdd-plan.md:11`). Read.

What matched: the H1 lead is spelled exactly as design H1 spells it (`agents/framer.md:338`). It is cited in that spelling at `agents/framer.md:64`, `agents/framer.md:217-219` and `skills/implement/orchestration.md:313-314`, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` passed at the target. The H2 opening `left to the build` stays in lower case at the start of the verdict, and the grader pattern that reads only that opening (`evals/scripts/rule_cases.py:589-594`) is unchanged in the range. Executed and read.

What matched: phase 2's sentences stand as design S7 to S11 state them. S7 and the orchestrator's side of S9 are at `skills/implement/orchestration.md:101-108`. S8 and the builder's side of S9 are at `skills/implement/SKILL.md:185-192`. S10 is at `skills/implement/orchestration.md:150-153`, and the paragraph's sentence on a changed promise is untouched. S11 is at `skills/implement/orchestration.md:313-317`. The probe's control mutants M3 and M4 each removed one pinned clause, and each turned the case that names it red. Executed.

What matched: the rewritten phrase "an argument of one, a coordinate or a count of what the build produced" was changed in `tests/text/test_the_rules_have_one_owner.py:553-554` in the same commit as the paragraph, as phase 2's record claims (`git diff 321e6108f..4a9a904b0`). Read.

What matched: design S12 holds as phase 2's record reads it. The diff does not change the gap definition at `skills/implement/SKILL.md:194-195`, and `skills/code-review/SKILL.md` has no change in the range. Read.

What matched: the orchestrator's judgment in `frame/plan.md` *Judgments of the run* sends no fold for the template's link or the rule's closing sentence. Both sentences agree with the frame. The template's link at `templates/records/sdd-plan.md:11` is the citation design H2 gives the template. The closing sentence at `agents/framer.md:348-349` states the first item of design *Scope*, *Out*. Read.

What matched: no other statement in the tree contradicts the new rule that a choice taken under a `left to the build` row is no decision. That covers `skills/implement/SKILL.md:208-213`, `docs/running/the-agent-set.md:202-213`, `skills/code-review/orchestration.md:130-146`, `skills/implement/fold-and-reframe.md:19-22` and `agents/crafter.md:85-92`, which this round's `git grep` printed for "hand-back names", "builder filled" and "left to the build" at the target. The search is a sample. Executed and read.

What matched: `pr.md`'s two quotes stand word for word in the third row of `frame/plan.md` *Judgments of the run*: first the `Judgment` cell, then the `Grounds` cell, as `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* orders them. Both language keys are English, so no `pr.<lang>.md` is owed. The changelog fragment's statements match the diff, and its process row matches `templates/records/process.md`. `gaps.md` is new in the range, so no row of it was removed. Read.

What matched: `chain_check.py --baseline 321e6108f --worktree` printed no notice for `frame/design.md` and no `File length` line. `agentory/config.json` holds no `File length` key at the target. Executed and read.

Outside `## Findings`: the comment at `tests/text/test_the_rules_have_one_owner.py:1313` still says step 7 gives the row to "a choice of format or structure", which the diff made untrue. It does not affect what the case pins. The assertion at `tests/text/test_a_frame_names_what_the_build_fills.py:207` repeats the one at `tests/text/test_the_rules_have_one_owner.py:1315`, and its other two assertions in that case are new.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Design S13, a framer spawned from the branch's `agents/framer.md` acting on the checklist in a scratch clone. Phase 1's *Verified by* cell gives the run to the orchestrator, and the row stands open at the target | `agentory/threads/1796177255-a-frame-names-what-the-build-fills/gaps.md:7` | the orchestrator |
| The framer eval suite's two `noninferiority.py run` runs and their `compare` | `agentory/threads/1796177255-a-frame-names-what-the-build-fills/gaps.md:8` | the orchestrator |
| An orchestrator and a builder acting on phase 2's sentences under a frame whose row names a reader | `agentory/threads/1796177255-a-frame-names-what-the-build-fills/gaps.md:9` | the orchestrator of the next work item whose frame holds such a row |
| The full suite, the repository-wide lint and the format check: `unverified`. Phase 2's record reports 1034 passed for `tests/text tests/behaviour`. That is a count, and this round did not run it (contract rule 2) | `agentory/config.json` `Broad gate` | the orchestrator's broad run |

When the findings above are closed, the orchestrator's runs on the real path come next, then its broad run, then the inspector's spawn, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_frame_names_what_the_build_fills.py tests/text/test_a_choice_left_to_the_build_owes_no_fold.py tests/text/test_the_rules_have_one_owner.py -q`, in a `git clone --no-local` at `4a9a904b0` | 92 passed |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_review_axes.py -q`, in the same clone | 92 passed |
| `python3 test_tmp_round1_mutants.py`, run once. In the clone, it removes one phrase per mutant, runs the module that should hold it with `bin/test <module> -q -p no:xdist`, then restores the file | M1, ", never another program or a person outside the run" removed from `agents/framer.md:65`: exit 0, no case failed. M2, "and that the frame cannot state before the build" removed from `agents/framer.md:40`: exit 0, no case failed. M3, the clause "a row whose ground the build found false is a gap, which is a decision" removed from `skills/implement/orchestration.md:107-108`: exit 1, `test_a_row_whose_ground_the_build_found_false_is_still_a_decision` failed. M4, ", and in a fix pass where the sentences below give a gap a fix pass fills" removed from `skills/implement/SKILL.md:187-188`: exit 1, `test_the_builder_writes_what_it_took_where_the_reader_reads_it` failed. `git status --short` in the clone was empty after the run |
| `python3 skills/code-review/scripts/chain_check.py --baseline 321e6108f --root <the branch worktree> --worktree` | exit 0. It printed that the work item has no round record, no gate record and no inspection yet, and no notice for the design or for `File length` |
