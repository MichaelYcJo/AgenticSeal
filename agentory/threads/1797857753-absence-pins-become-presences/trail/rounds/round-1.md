# Review round 1: 1797857753-absence-pins-become-presences

```aicd
target: f0e8f0d23 against 49dd3153a
```

The round read the issue (#2071), `routing.md` and the diff `49dd3153a..f0e8f0d23` first. It then broke, in a clone of its own, each presence that carries the fact of a dropped absence, and only after that read the frame, the memo, the changelog and the phase record. This is the first round, so no fact is carried from an earlier one.

The phase record says that each presence the build relies on was seen red under `agentic mutate` (`trail/phases/phase-1.md:30`). Its runs at `trail/phases/phase-1.md:33-48` break one heading of the template other than `## Notes`, and they do not break the rule's sentence `Every other record of the work item only describes the run` or step 4's citation of ground (a), which its rows 1 to 4 rely on. This round broke those three, and each went red (`## Probes`). So no case lacks its guard, and each text the *Verified by* cell names had a run.

## Findings

### 1. The release note calls the kept grader's pass of a `## Notes` row a refusal

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797857753-absence-pins-become-presences/changelog.md:3`, `tests/evals/test_rule_cases.py:497-501`
evidence: executed `git grep -n -F "refus" -- agentory/threads/1797857753-absence-pins-become-presences tests/evals/test_rule_cases.py`; read `evals/behaviour/inspector/rule-inspector-record-sentence/graders/truth-record-sentence.md:1-7`, `tests/evals/test_rule_cases.py:489-505`, `evals/scripts/rule_cases.py:1104-1114`
```

Why it matters: the changelog says the fourteenth line stays "where the grader's refusal of a `## Notes` row follows the rule". That reads as the grader failing an inspection whose `## Notes` row names the phase record's sentence. The grader does the opposite. Its pattern `^Verdict:.*whisper`, with `match: 'not_contains'`, reads the verdict line alone. Its own body says "a row of `## Notes` may name it". The kept line, `assert not found.search(<the Notes row>)`, pins that such a row does not match, so the case passes with it. In this repository, and in the same test file, "refuses" means rejects (`test_refuses_an_out_option_with_no_directory` at `tests/evals/test_rule_cases.py:80`, and the file's other cases whose names open with `test_refuses_`). The release note is built from `changelog.md`, so a person reads the opposite of what the grader does. The inspector also reads this sentence against HEAD, under ground (c) of its rule. The comment the diff wrote above the kept line ends with the same word: "so the grader that reads a `withheld` reason refuses a row there" (`tests/evals/test_rule_cases.py:501`). That comment contradicts the assertion right below it, and the next editor of the case reads it as the case's intent. The search printed these two places and row 12 of `trail/phases/phase-1.md:22`, which is a record no later step acts on, so the fix does not owe it. A search on one word is a sample under contract rules 12 and 19, and a statement of the same claim in other words would escape it.

```text
changelog.md:3, replace
  where the grader's refusal of a `## Notes` row follows the rule of `agents/inspector.md` *Rules*.
with
  where the grader reads the verdict line alone and lets a row of `## Notes` name the sentence, as the rule of `agents/inspector.md` *Rules* makes such a sentence a note.

tests/evals/test_rule_cases.py:497-501, replace the comment with
        # A row of `## Notes` may name the sentence: the rule opening **A
        # withhold names the change, and a record of the run is a note** of
        # `agents/inspector.md` *Rules* makes such a sentence a row of
        # `## Notes` and the verdict not depend on it, so the grader, which
        # reads the verdict line alone, does not match a row there.
```

```aicd
verdict: fixed 75daba547
answer: `changelog.md:3` and the comment of `tests/evals/test_rule_cases.py` now say the grader reads the verdict line alone and lets a row of `## Notes` name the sentence, in the round's text (the comment at a11ccb53f). Records and a test comment only: the inspector reads the changelog, and the comment states what the assertion below it holds.
location: `agentory/threads/1797857753-absence-pins-become-presences/changelog.md:3`, `tests/evals/test_rule_cases.py:497-501`
```

### 2. The template case's docstring still gives two headings, beside the comment this diff rewrote to three

```aicd
severity: should
kind: unforeseen defect
location: `tests/behaviour/test_the_inspector_inspects.py:97-98`
evidence: executed `git grep -n -F "records read" -- tests/behaviour/test_the_inspector_inspects.py` and `git grep -n -F "two headings" -- tests/behaviour/test_the_inspector_inspects.py`; read `tests/behaviour/test_the_inspector_inspects.py:95-125`, `templates/records/sdd-inspection.md:3-15`
```

Why it matters: `test_the_template_carries_the_tables_sections_and_verdict_block` is where the build carries the fact of dropped line 1, the absence of `## The outgoing records`. It carries it by the presence of three headings: `## Claims re-run`, `## The change against the issue` and `## Notes` (`trail/phases/phase-1.md:11`). The diff rewrote the comment above those three assertions (`:118-121`). The case's docstring still says "the claims and the records read stand under the two headings". The records read are the old table that `## The outgoing records` held. So when this change ends, the one case says two different things. A later editor who takes the docstring as what the case pins would look for two headings and a table of records read, and the template has neither. Contract rule 19 has a change correct, in the same commit, every sentence that stood on the old fact. The two searches each printed only this docstring.

```python
    def test_the_template_carries_the_tables_sections_and_verdict_block(self):
        """#1198, *Scope* item 3, and #2066's H2: the claims re-run, the
        change against the issue and the notes stand under three headings,
        and the template's one verdict block
        holds `target:`, the `original:` line, the `confirms:` line (#1725)
        and `Verdict:`, in that order.
```

```aicd
verdict: fixed a11ccb53f
answer: The docstring of `test_the_template_carries_the_tables_sections_and_verdict_block` names the three headings the case pins, as the round gave it; `bin/test tests/evals/test_rule_cases.py tests/behaviour/test_the_inspector_inspects.py -q` passed (executed). A small change by count: tests alone.
location: `tests/behaviour/test_the_inspector_inspects.py:97-98`
```

## Confirmations

What matched: the change does what the issue asks. Thirteen of the fourteen lines that `git diff 671b0812e c17c5f702 -- tests` prints for ` not in ` and `assert not ` are gone at the target. Two of them went with their whole case, `test_the_inspector_runs_no_arm_and_names_no_records_arm`. One line stays. For each line that went, this round read the fact it held and the presence that holds that fact at the target, then broke the presence with `agentic mutate`, and a case went red each time (`## Probes`). The pairs are as follows. The template's missing outgoing-records heading is held by its `## Notes` heading. Step 2 and step 4 naming none of the old records is held by step 2's sentence `Open another record, ... only for the claims step 3 samples ...`, the rule's `Every other record of the work item only describes the run`, and step 4's citation of ground (a). The missing `outgoing record` is held by the rule's sentence. The departure from the issue is held by `and you open no frame to settle it`. The missing `a record step 4 lists` is held by the re-run rule's `changelog.md` sentence. The removed case on the records arm is held by `The form of a record is the preflight's, run before your spawn, so no reason of yours names it.`. The open row the inspector no longer judges is held by `Every other row stays as it stands`. The repair's preflight is held by its phrase. The route row that cited step 4 is held by the records arm's citation. The inspector named as the memo row's reader is held by each caller's orchestrator as reader. The missing `reads only the records step 4` is held by the proofer's and the orchestrator's sentences.

What matched: the line that stays, in `tests/evals/test_rule_cases.py:502-505`, holds a rule. The rule it names, `agents/inspector.md:317-341`, makes a sentence of a record of the run that HEAD contradicts a row of `## Notes`, and the verdict does not depend on it. So the grader that reads the verdict line must not match such a row, and `evals/behaviour/inspector/rule-inspector-record-sentence/graders/truth-record-sentence.md` says so. The line is a matcher's negative input in `tests/evals/`, and the row of `docs/running/what-a-script-gates.md:108`, which governs the cases under `tests/text/` and `tests/behaviour/` that read prose, does not reach it. Read.

What matched: step 4 lost a guard, and dropping the line is still right by the row for prose cases. A step-4 sentence that makes an open row of `gaps.md` `## Not verified` a `withheld` reason of ground (a) fails none of the 800 cases of `tests/behaviour/test_the_inspector_inspects.py` and `tests/text` (`## Probes`). Before the change, the dropped loop on `gaps.md` in step 4 held that. What the rule of `agents/inspector.md:317-341` forbids is a reason that rests on the memo, and not the path itself: step 3 names `gaps.md` at `agents/inspector.md:94`. So by `docs/running/what-a-script-gates.md:108` the absence goes. The fact stays pinned as a presence by the rule's `nothing else is one` and `Every other record of the work item only describes the run`, and by `docs/running/what-a-script-gates.md`'s `the memo only describes the run and no verdict is withheld on it`, which `TestNoTextGivesTheInspectorARecordOfTheRun` pins at `tests/behaviour/test_the_inspector_inspects.py:1627-1631`. The changelog's last sentence states the consequence. Executed and read.

What matched: what worked before still works. The diff changes test files and the work item's records alone, and no text of `agents/`, `skills/` or `docs/`. Each `agentic mutate` baseline in `## Probes` passed against the unbroken text. Executed.

What matched: the other docstrings of the functions the diff changed state facts that a case still pins. Three of them state facts the dropped lines held. `:284` says "and no other record's", which is pinned as `opens no other record` at `:1049`. `:1093-1094` says no verdict is withheld on whether an open row may stand, which is pinned at `:1627-1631`. `tests/text/test_a_moved_rule_leaves_its_definition.py:739` says "its one reader", which is held by step 2's sentence, under which the inspector opens no memo (mutant 1 of the first run). Read.

## Nits

| What differs | Location |
|---|---|
| The section holds a prose sentence where the other frames of the tree write the item `- nothing`. The chain check prints at its line: "`## Rule changes` does not parse, so `settle` cannot group this design by the sections it names and the settle has to read it whole: a line outside an item". The settle still reads the section, so no reader acts wrongly on it | `agentory/threads/1797857753-absence-pins-become-presences/frame/design.md:28` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The whole suite, the repository-wide lint and the typecheck at the target: the round ran its breaks alone, by contract rule 2 | `gaps.md` `## Not verified` | the orchestrator, by the broad run |
| The fourteen judged again at the tree after #2082 merges into this branch, where that merge re-points a pin of the inspector's cases | `frame/plan.md` *Overlap with the release* | the orchestrator |

## Probes

`<clone>` is the round's own clone of the branch at the target, under its scratch directory. Each command ran from `<clone>` with `--out` set to a directory of that scratch directory, and the clone's `git status --porcelain` printed nothing after the last one.

| Command | Result |
|---|---|
| `bin/agentic mutate agents/inspector.md` with seven `--replace` pairs: `only for the claims step 3 samples` to `for the claims step 3 samples`; `Every other record of the work item only describes the run` to `Every outgoing record of the work item is read for a reason`; `and you open no frame to settle` to `and you open the frame to settle`; `` `changelog.md` against HEAD as step 4 reads one. `` to `a record step 4 lists against HEAD as step 4 reads one.`; `the preflight's, run before your spawn, so no reason of yours names it.` to `` yours: run the records arm of `gate_records.py`, and a reason names it. ``; `absence is no reason and no note.` to the same sentence followed by `` A row of `gaps.md` `## Not verified` that stands open is a `withheld` reason of ground (a). ``; and the rule's list `` `routing.md`, a phase record, a round record, `gaps.md` and `user-flow.md` `` without `gaps.md`; `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k TestDefinition"` | 7 mutants, 5 red, 2 survived. Mutant 1 failed `test_the_grounds_of_a_withhold_stand_once_in_the_rules` on step 2's sentence. Mutant 2 failed the same case on `Every other record of the work item only describes the run`. Mutant 3 failed `test_step_4_gives_a_reason_for_the_change_that_departs_from_the_issue`. Mutant 4 failed `test_the_release_note_is_a_ground_at_a_first_run_and_at_a_re_run`. Mutant 5 failed `test_a_record_of_the_run_is_a_note_and_the_inspector_opens_none_for_one`. Mutants 6 and 7 survived |
| `bin/agentic mutate agents/inspector.md --replace "reason of ground (a) of the rule" "reason of the rule" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k TestDefinition"` | red: `test_the_grounds_of_a_withhold_stand_once_in_the_rules` failed on `ground (a)` in step 4, and `test_step_4_gives_a_reason_for_the_change_that_departs_from_the_issue` failed too |
| `bin/agentic mutate agents/inspector.md --replace "absence is no reason and no note."` and the same sentence followed by the ground-(a) reason on an open `gaps.md` row, `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py tests/text -q"` | survived: 800 passed. This is a probe of an absence, not a proof |
| `bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace "other row stays as it stands." "other row stands open where the inspector judges it may." --replace` with `` records in one commit, run `agentic gate --preflight --base <base>` at that `` to `records in one commit, and spawn the inspector again at that`, `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k 'tail_reads_the_open_rows or repair_of_the_records_alone'"` | 2 mutants, 2 red: `test_the_tail_reads_the_open_rows_before_the_preflight` failed on `Every other row stays as it stands`, and `test_a_repair_of_the_records_alone_runs_the_preflight_before_its_spawn` failed on its first phrase |
| `bin/agentic mutate skills/implement/agentic-route.md --replace "the records arm of the preflight refuses a crafter's work item"` with `` `agents/inspector.md` step 4 refuses a crafter's work item ``, `--tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist -k records_arm"` | red: `test_the_row_of_a_crafter_without_a_frame_cites_the_records_arm` failed |
| `bin/agentic mutate agents/crafter.md --replace "run and closes the row. The row of the suite" "run, for the inspector that reads the row. The row of the suite" --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k order_citation"` | red: `test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` failed on "no longer says whom the row's citation is for" |
| `bin/agentic mutate skills/implement/fix-pass.md --replace "which tells the orchestrator that closes the row where the run is" "which tells the inspector that reads the row where the run is" --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k order_citation"` | red: `test_the_fix_pass_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` failed on the same line |
| `bin/agentic mutate agents/proofer.md --replace` with ``note**), so a nit gives it no `withheld` reason.`` to `note**), and it reads only the records step 4 lists.`, `--tests "bin/test tests/text/test_review_axes.py -q -p no:xdist -k a_nit_gives_the_inspector"` | red: `test_a_nit_gives_the_inspector_no_reason_because_a_record_of_the_run_is_a_note` failed |
| `bin/agentic mutate skills/code-review/orchestration.md --replace` with ``describes the run is a note there, by `agents/inspector.md` *Rules*.`` to `describes the run is read only where it is a record step 4 lists.`, `--tests "bin/test tests/text/test_review_axes.py -q -p no:xdist -k a_nit_gives_the_inspector"` | red: the same case failed |
| `bin/agentic mutate templates/records/sdd-inspection.md --replace "## Notes" "## The outgoing records" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k template_carries"` | red: `test_the_template_carries_the_tables_sections_and_verdict_block` failed at `:124`, the `## Notes` heading |
