# Review round 1: 1796618525-the-path-list-holds-one-short-line-per-step

```iadd
target: e8b763c30 against release/next
```

The round read the branch's whole range from the merge base `a9a118e4e` to `e8b763c30`. No earlier round record stands, so the round carried no coordinate and no fact from one; every verdict below was reached at this target. Two findings follow. The first is a pair of orders the frame fixes that no case can fail on. The second is a sentence of the Korean README that tells a reader the wrong part of the frame.

## Findings

### 1. Two orders the frame fixes are held by no case that can fail on them

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_run_path.py:1088`, `skills/code-review/scripts/run_path.py:576`, `tests/lib/test_questions.py:155`, `lib/questions.py:165`
evidence: executed `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -q` with `run_path.py:576` iterating `sorted(counts.items())`: 327 passed; executed `bin/test tests/lib/test_questions.py tests/skills/test_run_path.py tests/skills/test_pr_body.py -q` with `lib/questions.py:165` iterating `reversed(bold(status))`: 340 passed; read `tests/skills/test_run_path.py:996`, `tests/skills/test_run_path.py:1080`, `tests/skills/test_run_path.py:2271`, `tests/lib/test_questions.py:155`, `tests/lib/test_questions.py:185`
```

Why it matters: two promises of the frame fix an order, and a later edit can change either order with every case still green.

The first order belongs to the scenario *A round in the list* of `frame/design.md`. The scenario writes each `severity:` value "in the order of the first finding that carries it", and `run_path.py:576` keeps that order through the insertion order of `counts`. The case named for it, `test_accepts_a_round_as_its_count_of_findings_by_severity_in_first_seen_order` (`tests/skills/test_run_path.py:1080`), feeds `must`, `should`, `must` and expects `2 must, 1 should`. Alphabetical order and descending count give that same line. The other cases that hold a round's line give the same answer: `3 must, 1 should` at `tests/skills/test_run_path.py:1034` and `1 must, 1` followed by a Hangul value at `tests/skills/test_run_path.py:2271`, where the Hangul value also sorts after `must`. The probe replaced the line's iteration with `sorted(counts.items())`, and the path and body suites passed whole. Phase 2's record (`trail/phases/phase-2.md`, *Mutation*) claims 11 mutants of `run_path.py` red, "the severity count" among them. That claim may be true, but that mutant was not this one, so the order is still unpinned.

The second order belongs to H2 and *Scope* item 4. H2 makes the chosen option "the first `**` span of its `Status` whose text is the text of a `**` span of its options cell", and `lib/questions.py:165` takes the first. No case gives a `Status` holding two option names. The probe made the line take the last matching span instead, and the questions, path and body suites passed whole. `agentic path` and the body's list show the option this line picks, so a change here changes the line a person reads.

The class is the orders the frame's promises fix. The round listed them from the scenarios, H2 and H3: the routing rows in the file's order, the verdict words of a fix in first-seen order, the order of a row's two lacks, a round's severities in first-seen order, and H2's first matching span. Three of them are held. `test_accepts_the_routing_rows_but_branch_as_one_line_in_the_files_order` uses rows whose file order is not their sorted order. `test_accepts_a_fix_as_the_findings_numbers_under_each_close_word` expects `fixed`, then `deferred`, then `open`, which is not alphabetical. `test_refuses_a_status_that_names_no_option_exactly` asserts the lacks `(summary, option)` in order. The last two in the list are the ones this finding names.

```python
# tests/skills/test_run_path.py, test_accepts_a_round_as_its_count_of_findings_by_severity_in_first_seen_order:
# a first finding of `should` puts `should` first, which neither an
# alphabetical order nor a descending count gives.
        """S6 of #1873: a round whose findings carry `should`, `must` and
        `must` has the line `1 should, 2 must`, the value as written and the
        order of the first finding that carries it, which is neither the
        values' sorted order nor their counts' order, and a round with no
        finding the line `no finding`; no finding's heading stands in the
        list."""
        findings = [
            {"severity": "should", "heading": "Alpha symptom"},
            {"severity": "must", "heading": "Beta symptom"},
            {"severity": "must", "heading": "Gamma symptom"},
        ]
        ...
            assert held[4] == ["1 should, 2 must"]

# tests/lib/test_questions.py, test_accepts_a_row_with_its_summary_option_and_line,
# appended after its last assertion, with its docstring adding: "of a
# `Status` that names two options, the first is the row's option".
        two = srow(status="answered 2026-12-07 by the owner: **Two**, not **One**")
        assert QUESTIONS.facts("# Q\n\n" + SHEAD + two)[0][0].option == "Two"
```

```iadd
verdict: fixed 542c9c645
answer: Applied the paste-ready cases as written after reading them against the code. `test_accepts_a_round_as_its_count_of_findings_by_severity_in_first_seen_order` now feeds `should`, `must`, `must` and expects `1 should, 2 must`, and `Test_facts::test_accepts_a_row_with_its_summary_option_and_line` holds a `Status` of `**Two**, not **One**` giving `Two`. Seen red on each mutant alone: `run_path.py` iterating `sorted(counts.items())` fails the round case, and `lib/questions.py` iterating `reversed(bold(status))` fails the facts case (`bin/test tests/lib/test_questions.py tests/skills/test_run_path.py -q`: 2 failed, 147 passed), both restored after and 340 passed over the questions, path and body suites. The class is the orders the frame's promises fix, read from `frame/design.md` scenarios and H2 and H3: the routing rows in the file's order (held by `test_accepts_the_routing_rows_but_branch_as_one_line_in_the_files_order`), a fix's verdict words in first-seen order (`test_accepts_a_fix_as_the_findings_numbers_under_each_close_word`), the two lacks (`test_refuses_a_status_that_names_no_option_exactly`), a round's severities and H2's first matching span (the two cases above), and the frame headings in the hunks' order, which `tests/lib/test_frame_parts.py::test_accepts_the_headings_a_commit_changed_and_names_no_row` holds with `Scope` before `User scenarios & acceptance` and `Data & interfaces` after it, which is not their sorted order. The order of the frame files is `FILES`, which is also their sorted order, so no case can tell the two apart and none is owed; the numbers within a verdict word follow the findings' numbers, which are also sorted, so no input tells those apart either. No other order of the frame is held by no case.
```

### 2. The Korean README names a frame file's title where the line holds the headings under which a line changed

```iadd
severity: should
kind: promise not shown
location: `README.ko.md:466`
evidence: executed `git grep -n -F '프레임 파일의 제목'`, which printed `README.ko.md:466` alone; read `README.md:470`, `lib/frame_parts.py:10`, `skills/code-review/scripts/run_path.py:115`
```

Why it matters: *Scope* item 9 has the `agentic path` row of both READMEs say what each step's line holds. The English row (`README.md:470`) says that a change of the frame holds "the headings of the frame's files under which it changed a line that is not blank", which is what `lib/frame_parts.py` gives. The Korean row's new sentence reads `커밋이 빈 줄이 아닌 줄을 바꾼 프레임 파일의 제목`. Its relative clause qualifies `프레임 파일`, so a Korean reader reads "the title of the frame file whose non-blank line the commit changed". That is the file's one title, not the level-2 headings under which the changed lines stand. The row before this diff said `프레임 파일에서 커밋이 빈 줄이 아닌 줄을 바꾼 곳의 제목`, the heading of the place that changed, and the diff lost that. The search above is a sample: it finds only this spelling, so the round also read the Korean row whole against the English one. The rest of the row matches the English.

```markdown
그리고 `frame/design.md` 를 바꾼 커밋마다 그 커밋의 제목 대신, 프레임 파일에서 커밋이 빈 줄이 아닌 줄을 바꾼 곳의 level-2 제목이 그것이다.
```

```iadd
verdict: fixed aa3a779bc
answer: The Korean row now reads `프레임 파일에서 커밋이 빈 줄이 아닌 줄을 바꾼 곳의 level-2 제목`, the English row's meaning, with the place that changed as the head noun. Run again after the last fix commit, `git grep -n -F '프레임 파일의 제목'` prints only this record's own lines quoting the old spelling (`round-1.md:59` and `round-1.md:62`), and no place of the tree states it. The whole Korean row was read against the English one, and the sentence of the findings matched. Account of the read of the range: `bin/agentic range agentory/threads/1796618525-the-path-list-holds-one-short-line-per-step --from 71693d9a4 --fix-pass --out <scratch>/range-fix1.txt` printed `range: 71693d9a4..aa3a779bc`, 232 lines, `bound: 40 lines, printed hunks cut at it: 1`. I read all 232 lines. The one hunk cut at the bound is the `tests/skills/test_run_path.py` hunk, whose changed lines (the docstring, the first two findings and the expected line) were printed; I opened no path at HEAD for the cut lines. The range holds the two fix commits, `README.ko.md` and the two test files, and no statement of the work item's records that a fix makes false: the phase 2 record states what it found at its own commit and holds no sentence about the Korean row's wording or about these two orders.
```

## Confirmations

What matched: *Scope* item 4 and H3. `lib/questions.py#facts` (`lib/questions.py:148` to `lib/questions.py:172`) gives each row's `#` cell, its summary or None, the option or None, the `Status` cell, the 1-based line and the lacks in the order `summary`, `option`. It gives `([], why)` where the walker refuses and `([], None)` for a file with no table line, as H3 states. The comparison is exact (`n in names`), and an `open` `Status` lacks none. Read, and executed through `tests/lib/test_questions.py` in the narrow run below.

What matched: *Scope* item 5 and the scenarios *A row with no summary*, *An answer that names no option*, *Older template* and *A table its reader refuses*. `pr_body.py#_question_causes` runs inside `_unfolded` for every work item, so a work item with no round record is refused too, as the plan's `chosen` row on the refusal's reach states. `--check` reaches it through `compared`. The note `QUESTIONS_REFUSED` joins `_noted` in both forms. Like the other notes, it prints only where the command exits 0, since `main` returns at the `refused:` lines first. Read at `skills/code-review/scripts/pr_body.py:1422` and `skills/code-review/scripts/pr_body.py:1553`, and executed through `test_refuses_a_question_row_with_no_summary_or_no_option_named` and `test_names_a_questions_table_its_reader_refuses_and_refuses_no_row`.

What matched: *Scope* item 6 and the scenarios of the list. Each step's content is one line: the routing rows joined by `; ` without `Branch`, a phase's cell followed by `; no phase record stands`, a round's counts or `no finding`, a fix's words in first-seen order with a deferral's home, and a change of the frame's file lines joined by `; `. A question's decision is `(None, None)`, which `_text_form` and `_mermaid_form` still read as a step that asks and whose edge carries no label. Read at `skills/code-review/scripts/run_path.py:420` to `skills/code-review/scripts/run_path.py:870`. Executed: `bin/agentic path` over this work item in the clone printed the routing step as one line and Q1 as `Should phases, judgments and inspection reasons get a short form too?: open`. That is the last clause of phase 2's *Verified by* cell, and the build's account of it in `trail/phases/phase-2.md` *The real path* is labelled as a run.

What matched: *Scope* item 7 and `## Removes`. `TABLES_OF`, `_rows` and `_row_line` are gone from `lib/frame_parts.py`, and so is its `tables` import. `_file_lines` returns the one file line, and the docstrings of `lib/frame_parts.py` and `lib/closing.py` say a heading is left out where the old text said a cell. The cases of a changed row's line left `tests/lib/test_frame_parts.py` as `## Removes` names. Read.

What matched: *Scope* items 1 to 3. The template's header is H1, and its `Q1` row says where the summary and the bold name are written. `agents/framer.md` *Job* and `skills/implement/SKILL.md` *3. The SDD file set* spell the `Status` as H2 does. Read, and executed through `tests/text/test_a_question_says_who_can_answer_it.py`.

What matched: *Scope* item 10. `tests/behaviour/test_evals_layout.py` passed at the target, so `evals/behaviour/inspector/` is the generator's output. Executed.

What matched: *Scope* item 12. This work item's `frame/questions.md` holds the header H1, a summary in Q1 and bold option names, and the `Status` reads `open`. Read.

What matched: the whole copy's old statements are gone outside `docs/`. `git grep -n -e 'listed whole' -e 'whole and cut nowhere' -e 'as the record spells it' -e 'whole and reworded' -e 'copies whole' -e 'beside its id and whole' -e 'say of it, whole'` over `tests`, `evals/scripts`, `skills`, `lib`, `agents`, `templates`, both READMEs, `CONTRIBUTING.md`, `hooks`, `bin` and `.github` printed no line stating them. The `docs/` statements wait for the settle, as `gaps.md` row 4 and *Scope* item 11 state. Executed; a search on words is a sample (contract rule 12).

What matched: the readers of the questions' table. `git grep` for the loads of `lib/questions.py` and for the cells `Who can answer`, `Question` and `Default until answered` over `skills`, `lib`, `hooks`, `bin`, `.github` and `evals/scripts` found `run_path.py` and `pr_body.py` as the only loaders, and no other reader by position. `skills/code-review/orchestration.md` *pr.md* quotes cells this work keeps. Executed.

What matched: where the diff put each subject. The plan's `chosen` row places a row's summary and option in `lib/questions.py`, and the diff put them there. `run_path.py` and `pr_body.py` call into `facts`, which is wiring. Read.

What matched: `gaps.md` is new in the range, so the diff took no row out of it. Its `## Not verified` rows name the orchestrator for the broad gate, CI for the Linux and Windows legs, and the settle for the policy documents. Read.

What matched: the narrow suites of the changed modules at the target. `bin/test tests/lib/test_questions.py tests/skills/test_pr_body.py tests/skills/test_run_path.py tests/lib/test_frame_parts.py tests/lib/test_closing.py tests/text/test_a_question_says_who_can_answer_it.py tests/evals/test_rule_cases.py -q` passed 383. Executed.

One case gap with no finding: `test_names_a_questions_table_its_reader_refuses_and_refuses_no_row` (`tests/skills/test_pr_body.py:1064`) runs the write form alone, so the note under `--check` is held by reading `compared` and by no case.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the target; the suite is `unverified` | the whole tree | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The Linux and Windows legs of the changed modules' suites | `lib/questions.py`, `lib/frame_parts.py`, `skills/code-review/scripts/pr_body.py`, `skills/code-review/scripts/run_path.py` | CI at the pull request |
| `frame/questions.md` Q1, whether a phase, a judgment and an inspection's reason get a short form | `frame/questions.md` Q1 | a person |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_questions.py tests/skills/test_pr_body.py tests/skills/test_run_path.py tests/lib/test_frame_parts.py tests/lib/test_closing.py tests/text/test_a_question_says_who_can_answer_it.py tests/evals/test_rule_cases.py -q`, in a `git clone --no-local` at `e8b763c30` under the proofer's scratch directory | exit 0, 383 passed |
| `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -q` with `skills/code-review/scripts/run_path.py:576` iterating `sorted(counts.items())`, in that clone, the line restored after | exit 0, 327 passed: the mutant survived |
| `bin/test tests/lib/test_questions.py tests/skills/test_run_path.py tests/skills/test_pr_body.py -q` with `lib/questions.py:165` iterating `reversed(bold(status))`, in that clone, the line restored after | exit 0, 340 passed: the mutant survived |
| `bin/test tests/behaviour/test_evals_layout.py -q`, in that clone | exit 0, 16 passed |
| `bin/agentic path agentory/threads/1796618525-the-path-list-holds-one-short-line-per-step`, in that clone | exit 0; the list held the routing step as one line and Q1 as its summary, `: ` and `open` |
