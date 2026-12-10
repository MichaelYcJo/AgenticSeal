# Review round 1: 1796915825-the-frame-is-rewritten-after-each-round

```iadd
target: 74c2810e7 against release/next
```

The round read the diff from the merge base `e01f5d52e` to `74c2810e7`, in a `git clone --no-local` of the branch at the target. This is the first round, so no fact is carried from an earlier one: each fact below was re-established at the target. The suite over the whole tree, the repository-wide lint and the typecheck were not run here. The build labels them `unverified` in `gaps.md` `## Not verified` and names the orchestrator's broad gate as their answerer, and that label is honest.

## Findings

### 1. The parts of the frame a decision rewrites in place leave out the pact anchor table that `agentic pact` reads

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:155-163`, `tests/text/test_the_rules_have_one_owner.py:1027-1091`, `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/changelog.md:3`, `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:103`, `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:122`, `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:171-173`, `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/plan.md:25`
evidence: executed `git grep -n -E "design\.md|plan\.md|questions\.md" -- 'lib/*.py' 'skills/*/scripts/*.py' 'bin/*' 'hooks/*'`, `git grep -n -c "Pact | Clause | Hash" e9936fcda -- skills/verify/scripts/pact_check.py`, `git grep -n -i -e "keep file" -- skills/implement/orchestration.md skills/implement/fold-and-reframe.md agents agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/changelog.md`; read `skills/verify/scripts/pact_check.py:1-49`, `docs/layout/the-pact.md:68-84`
```

Why it matters: the new rule tells the orchestrator to rewrite in place only the parts of a frame a script or a human output reads. It lists them at `skills/implement/orchestration.md:157-161` and then says "The orchestrator rewrites no other sentence of the frame for a decision." `frame/design.md` also holds a script-read part the list leaves out: the pact anchor table, a `| Pact | Clause | Hash |` table that `agentic pact` reads from every work item's `frame/design.md` (`skills/verify/scripts/pact_check.py:1-24`, `docs/layout/the-pact.md:70-84`). Suppose a decision after the frame changes which clause of a pact the work is built against. The orchestrator then writes a correction row and is told to leave the anchor table alone, so `agentic pact` grades the old clause. The inspector cannot catch it either. `agents/inspector.md` step 4 withholds only where a correction row disagrees with a part of the frame that the orchestration rule has the orchestrator rewrite, and the anchor table is not one of those parts. The frame told the build to write this list: `frame/design.md` H3 (line 122) lists the same parts. G1 (line 21) built H3 from a search for section headings, and that search cannot find a reader that looks for a table header. `pact_check.py` already read the anchor table at the framer's commit `e9936fcda`. The `chosen` row at `frame/plan.md:25` says the list is "built from the readers", and that ground does not hold for this reader. The search on "keep file" printed these statements of the list: `skills/implement/orchestration.md:158`, `changelog.md:3`, `frame/design.md:21`, `:122`, `:173` and `frame/plan.md:25`. Row A2 at `frame/design.md:103` states the list too, but under no word that search used. Searching on words is a sample (contract rules 12 and 19). The design title line that `agentic path` draws is no member, because a decision does not change a work item's id.

The fix pass owes the rule, its case and the changelog fragment:

```markdown
`## Rule changes` and `## Removes` of `frame/design.md`, and its pact
anchor table, which `agentic pact` reads (`docs/layout/the-pact.md` *The
pact anchor*); of `frame/plan.md`, a row of *Phases*, whose Status cell
stays the builder's, and *Operational impact*; a row of
`frame/questions.md`; and a keep file, whose lines the party
`skills/verify/SKILL.md` *An absence claim is only as good as the search
behind it* names writes. `agentic pr-body`, `agentic path`, `agentic pact`
and the settle read those parts and no correction row, so
```

```python
        # The parts of the frame a decision rewrites in place (H3, A2, A11).
        "`## Rule changes` and `## Removes` of `frame/design.md`, and its pact "
        "anchor table",
```

The second snippet goes in the facts of `test_a_decision_after_the_frame_stands_as_a_correction_row`, in place of the fact that names `## Rule changes` and `## Removes`. The line of `changelog.md:3` that lists the parts gains "the pact anchor table of `frame/design.md`" after `## Removes`. The frame's statements of the list are no file the fix pass writes. These are H3, row A2, the `chosen` row at `frame/plan.md:25`, and the `to` at `frame/design.md:171-173`. Each takes the orchestrator's correction, and finding 2's snippet replaces that `to`'s list with a pointer.

```iadd
verdict: fixed 0493392a2
answer: The rule's list in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* now takes the pact anchor table of `frame/design.md`, which `agentic pact` reads, as the paste-ready text gives it, and names `agentic pact` among the readers. The fact of `test_a_decision_after_the_frame_stands_as_a_correction_row` names the table, and `changelog.md` names it in the line that lists the parts and in the first `### Process changes` row. The frame's statements of the list, H3, row A2, the `chosen` row of `frame/plan.md` and the `to` of `## Rule changes`, were the fold's at `a705cfbd5`. Seen red: `agentic mutate` deleted the table from the list and the case went red (4 mutants of the pass, 4 red). The evidence's search, `git grep -n -i -e "keep file" -- skills/implement/orchestration.md skills/implement/fold-and-reframe.md agents agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/changelog.md`, run again after the fix, prints: `changelog.md:3`, `frame/design.md:21` and `:122`, `frame/plan.md:25` and `skills/implement/orchestration.md:160`, each of which now names the table; `skills/implement/fold-and-reframe.md:45`, which cites the order's list and names no member but the keep file; and `agents/crafter.md:25`, `agents/framer.md:95`, `agents/proofer.md:163` and `skills/implement/orchestration.md:861`, which state who writes a keep file or which records a round reads, another fact. The search is a sample: a statement of the list under none of its words escapes it. Account of the read: at `0493392a2`, `bin/agentic range agentory/threads/1796915825-the-frame-is-rewritten-after-each-round --from 74c2810e7 --out <scratch>/fix-1/range.txt --fix-pass` printed `wrote: …/range.txt, 788 lines`, `bytes: 106447 in the file, 97557 in its hunks, 8680 in its records`, `bound: 40 lines, printed hunks cut at it: 3`, and named `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md` as not printed whole; the read reached line 788, the last. It found `gaps.md` stating two things HEAD no longer holds, corrected at `870eda3a2` (`git show 870eda3a2`): the list of A1 to A11's cases lacked the new A3 case, and `## Not done` named the two `docs/` sentences no operation reached, which the fold's operations of `a705cfbd5` now reach. `trail/phases/phase-1.md` states that gap at the commit it closed and stays.
```

### 2. Two `## Rule changes` operations paste passages of rule files into `docs/`, and the suite refuses that pair once the settle writes them

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:168-188`, `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:231-233`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline e01f5d52e --root <the branch worktree> --worktree`, and the probe `test_tmp_to_windows.py` of `## Probes`; read `tests/text/test_no_passage_is_pasted_into_a_second_file.py:1-50`
```

Why it matters: the check names both copies:

- "agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:168  this `to` repeats a passage of `skills/implement/fold-and-reframe.md`: 6 of its runs of 15 words stand there, one of them "only where it leaves a design choice open or a fix needs a unit the""
- "agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:231  this `to` repeats a passage of `skills/code-review/orchestration.md`: 2 of its runs of 15 words stand there, one of them "to the orchestrator's correction row, or to a framer where it leaves a design choice""

The settle writes each `to` into `docs/` word for word. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads every tracked `*.md` under `docs/` and `skills/`, and it fails on any pair of files that share a run of 15 words. After the settle it would fail on `docs/running/the-agent-set.md` with `skills/implement/fold-and-reframe.md`, and on `docs/forms/the-round-record.md` with `skills/code-review/orchestration.md`. In each pair the second file is the home of the passage, so the `docs/` text should cite it rather than restate it. The probe shows that the two replacements below share no run of 15 words with any rule document other than the file each one replaces text in. The operations that the decided gap of *Judgments of the run* adds for `docs/running/the-agent-set.md` and `docs/releasing/issues-and-milestones.md` face the same check.

```markdown
  to: **A decision made after the frame is committed stands as a correction row of
    `frame/plan.md` *Judgments of the run*, which each reader of the frame reads as
    what the frame states, and only a part of the frame a script or a human output
    reads is rewritten in place.** Those parts are listed where the row's form is.
    A rewrite of every sentence that stated the fact took a framer spawn of three
    to six minutes after each round, and seven of the eighteen folds read for #1939
    changed no part a script reads. The orchestrator writes the row. The framer
    judges what the work should be, so a decision whose words admit more than one
    design reaches it, and so does a unit a fix needs that no frame sentence names;
    its answer stands as the rows it adds. No row answers a statement the build
    contradicts only in a name, an argument or a coordinate of the code: the
    phase record's line on the departure, or a close block's `answer:` after a
    fix pass, holds it. The row's form, what sends a decision to a framer and the
    order are `skills/implement/orchestration.md` *Orchestrator: the order inside
    a ticket*, how a row is read is `skills/implement/SKILL.md` *Document layout*,
    and what a unit is, the fix pass's stop and its reason are
    `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
    name waits for the fold*.
    check: tests/text/test_the_rules_have_one_owner.py
```

```markdown
  to: a `frame gap`
    to the frame, which the orchestrator answers with a correction row unless a
    framer's answer is owed, and an `acted-on record` to the keeper of that record
```

```iadd
verdict: fixed a705cfbd5
answer: The two `to` texts of `## Rule changes` that pasted a rule document's passage are rewritten with the round's replacements in the fold at `a705cfbd5`, by a fresh framer the orchestrator sent this finding with the run's other decisions (`frame/plan.md` *Judgments of the run*, the row opening "How are round 1's findings routed?"). The framer's probe parsed all nine operations with `skills/settle/scripts/rule_changes.py`, applied each to its document, and found no new run of 15 words shared with another rule document in the four documents they change, the two operations the fold added for phase 1's `docs/` sentences among them (`executed`, its hand-back).
```

### 3. Rule 41's links test nothing that the three new reader cases do not already test

```iadd
severity: should
kind: unforeseen defect
location: `tests/text/test_the_rules_have_one_owner.py:674-678`
evidence: read `tests/text/test_the_rules_have_one_owner.py:694-705`, `tests/text/test_the_rules_have_one_owner.py:1107-1130`, `tests/text/test_review_axes.py:285-313`, `tests/behaviour/test_the_inspector_inspects.py:154-182`
```

Why it matters: rule `41` gives `test_every_link_names_the_owner` a case for each of the three readers. Each case asserts only that `agents/crafter.md`, `agents/proofer.md` or `agents/inspector.md` holds the citation `the paragraph opening **A correction row is what the frame states.** of `skills/implement/SKILL.md` *Document layout*` somewhere in the file. The diff also adds a case for each reader, and each of those asserts the same string inside the narrower passage where the reader acts on it. `test_the_crafter_reads_the_correction_rows_before_the_frame` checks step 2, `test_a_round_reads_the_frame_as_its_correction_rows_correct_it` checks the rule that opens **A round reads the records a later step acts on**, and `test_step_4_reads_the_frame_as_its_correction_rows_correct_it` checks step 4. A text in which a link case fails also fails the reader's own case, so the link cases cover nothing their group does not. The owner case of rule `41` is not a duplicate: no other case holds the facts of the paragraph in `skills/implement/SKILL.md`.

```python
    "41 a correction row is what the frame states": (
        IMPLEMENT,
        (
            # ... the owner's facts as they stand ...
        ),
        # The three readers cite the paragraph by its lead. The case of
        # each reader's own step holds the citation where that reader acts
        # on it: `test_the_crafter_reads_the_correction_rows_before_the_frame`,
        # `test_a_round_reads_the_frame_as_its_correction_rows_correct_it` of
        # `tests/text/test_review_axes.py`, and
        # `test_step_4_reads_the_frame_as_its_correction_rows_correct_it` of
        # `tests/behaviour/test_the_inspector_inspects.py`.
        {},
    ),
```

```iadd
verdict: fixed 0493392a2
answer: Rule `41` of `tests/text/test_the_rules_have_one_owner.py` keeps its owner's facts and holds no link, as the record proposes; its comment names the case of each reader's own step that holds the citation where the reader acts on it. The three cases ran green at `0493392a2` in `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, `214 passed`, with `tests/text/test_review_axes.py` and `tests/behaviour/test_the_inspector_inspects.py` in the run after the closes. The same commit adds the case design row A3 now names, `test_the_row_sent_to_a_framer_becomes_the_correction_row_once_it_agrees`, which reads the paragraph opening **The orchestrator writes its row before it sends a decision** for the row's turn into the correction row and the decision kept in `Grounds`, and the order for a rejected decision's row; each of its three sentences deleted by `agentic mutate` turned it red. The round's nit on `test_the_framer_folds_a_decision_it_is_sent`: its two comments now say what each fact holds, `contract rule 12` for a list the framer's answer states and *Judgments of the run* as the table whose rows the framer does not write.
```

## Confirmations

What matched: the issue's *Asked* 1, the reading of the folds, is posted on #1939, and it is the text of `frame/design.md` *The reading of Asked 1*. Executed: `gh issue view 1939 --comments`.

What matched: the issue's *Asked* 2 is built in the files it names. `skills/implement/orchestration.md:117-206` has a decision stand as a correction row and has only the listed parts rewritten in place, apart from finding 1. `skills/implement/fold-and-reframe.md:9-63` has a framer write its answer as rows and rewrite only those parts. The paragraph that says how a row is read is at `skills/implement/SKILL.md:109`, and the three readers cite it at `agents/crafter.md:46`, `agents/proofer.md:58` and `:184`, and `agents/inspector.md` step 4. Read.

What matched: the issue's *Asked* 3, no fold before the next phase. `skills/implement/orchestration.md:164-171` has a decision that changes a later phase rewrite that phase's row of *Phases*, and has the phase's spawn prompt name the correction row. Read.

What matched: what worked before still works. The route of a fix that needs a unit the frame does not name, and the route of a `regression:`, stand as they were (`skills/implement/fix-pass.md:55-90`, `skills/implement/fold-and-reframe.md:63-92`). The seven `## Rule changes` operations each apply to their document, as the probe `test_tmp_rule_changes_apply.py` shows. The *Verified by* run of phase 1, `bin/test tests/text tests/behaviour -q`, gave `1204 passed, 23 skipped` at the target. Executed. The phase record shows that set only at `34bf4e754`, where 2 cases failed, and after the repair it shows a subset of the files. The run at the target answers the rest.

What matched: the tests protect the change. The eight changed test modules gave `237 passed` at the target. Executed. The base `e01f5d52e` holds no "correction row" in `agents`, `skills` or `templates` (executed: `git grep -c -F "correction row" e01f5d52e -- agents skills templates`, which printed nothing), so each case that pins the new words fails against the base, as the build's `seen red` claim says. The diff splits no module. The behaviours that the removed and narrowed cases held are the ones `## Removes` takes out, or they now stand in new words that the rewritten cases pin. The probe of `## Probes` broke the one citation of a renamed lead that no case held at the base.

What matched: the handovers H1 to H6 of `frame/design.md` against the build, word for word. H1, H3 and H5 are the paragraphs at `skills/implement/orchestration.md:117-206`. H2 is `skills/implement/SKILL.md:109-132`. H4 is `agents/inspector.md` steps 2 and 4. H6's leads are spelt as it gives them. Each `chosen` row of `frame/plan.md` *Alternatives considered* is kept. Read.

What matched: the two notices of the check at `frame/design.md:149` and the two at `frame/design.md:192` name test pins that are not pins of `docs/running/the-agent-set.md`. `tests/text/test_review_axes.py:1152` reads `skills/code-review/orchestration.md`, `tests/text/test_review_axes.py:270` reads `agents/proofer.md`, and `tests/text/test_the_rules_have_one_owner.py:1384`, `:1427` and `:1789` read `skills/implement/fold-and-reframe.md` and `skills/implement/orchestration.md`. The operations therefore take out nothing those cases pin. Read.

## Nits

| What differs | Location |
|---|---|
| The row names `test_the_framer_folds_a_decision_it_is_sent` as a pin the work narrows. The build left that case unchanged, and `trail/phases/phase-1.md` says so | `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/frame/design.md:248` |

The case `test_the_framer_folds_a_decision_it_is_sent` keeps the fact "*Judgments of the run*" under the comment "The table whose row the framer reads with `plan.md`" (`tests/text/test_the_rules_have_one_owner.py:1383-1384`). The sentence that said so left `skills/implement/fold-and-reframe.md` with this work. The fact now passes on that file's "no *Judgments of the run* row", so the comment claims more than the fact pins.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's second *Done when* item: the blind re-run of owlery#1130 and of a plan of more than one phase, with less wall-clock time and no rise in what the reviewers find | `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/gaps.md` `## Not verified` | the session that runs the benchmark of #1940 |
| The suite over the whole tree, the repository-wide lint and the typecheck | `agentory/threads/1796915825-the-frame-is-rewritten-after-each-round/gaps.md` `## Not verified` | the orchestrator, in the broad gate |

## Probes

| Command | Result |
|---|---|
| In the clone, `skills/implement/fix-pass.md:274` edited to cite the old lead **One fold reaches every statement of the fact it changes**, then `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_rule_reaches_the_copies_it_names.py tests/text/test_review_axes.py -q`, and the file restored | `234 passed`: no case reads a bold-lead citation in `fix-pass.md`, and no case held this one at the base either, so it is no seam of the diff |
| `test_tmp_rule_changes_apply.py`, which runs `skills/settle/scripts/rule_changes.py`'s `parse` over `frame/design.md` and `apply_op` over each operation's document | 7 operations parsed, and each changed its document |
| `test_tmp_to_windows.py`, which reads the two proposed `to` values of finding 2 through `skills/settle/scripts/passages.py`'s `words` and `windows` against each tracked rule document | the agent-set `to` shares runs only with `docs/running/the-agent-set.md`, and the round-record `to` only with `docs/forms/the-round-record.md`: in each case the file whose text it replaces |
