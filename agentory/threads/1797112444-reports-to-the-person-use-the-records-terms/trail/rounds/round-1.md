# Review round 1: 1797112444-reports-to-the-person-use-the-records-terms

```iadd
target: 61e1b49e2 against release/next
```

The base `release/next` stood at `5f6a980a7`. This is the work item's first round, so no fact was carried from an earlier round; each coordinate below was opened at the target in a `git clone --no-local` of the branch.

## Findings

### 1. The table gives no words for the runs on the real path or for a repair after a failed step, while the home says a report gives a step no other name and its own example names one

```iadd
severity: should
kind: frame gap
location: `skills/implement/orchestration.md:1055`, `skills/implement/orchestration.md:1060`, `skills/implement/orchestration.md:1083`, `skills/implement/orchestration.md:1113`
evidence: read `skills/implement/orchestration.md:1055`, `skills/implement/orchestration.md:1083`, `skills/implement/orchestration.md:1113`, `skills/implement/orchestration.md:61`, `skills/implement/orchestration.md:74`, `skills/implement/orchestration.md:79`, `skills/code-review/gate-to-pull-request.md:49`, `skills/code-review/gate-to-pull-request.md:241`, `skills/verify/orchestration.md:144`
```

Why it matters: the orchestrator writes "the step in progress" of every status line from this table, and the paragraph above it says "a report gives a step no other name" (`skills/implement/orchestration.md:1055`). The table was built from the step kinds `agentic path` draws and the acts after the inspection (`frame/design.md` G10). The steps of a run were listed by taking apart `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 into its acts, and the exits of `skills/code-review/gate-to-pull-request.md` that send the orchestrator to work. Read that way, the run holds these steps, and the table has no row for any of them:

- the orchestrator's runs on the real path, and the fix a failing one causes (`skills/implement/orchestration.md:61`);
- the drain of the rows, the preflight and the body's dry run before the final check (`skills/implement/orchestration.md:74`, `:79`);
- the repair after a final check that held the work back or could not decide (`skills/code-review/gate-to-pull-request.md:241`);
- the repair after a full test run that failed (`skills/verify/orchestration.md:144`);
- the repair after a pull request check that failed (`skills/code-review/gate-to-pull-request.md:49`, exit 1).

The first of these is the worst case. The paragraph on the words left out lists "a run on the real path" among them (`skills/implement/orchestration.md:1083`). So while the orchestrator takes those runs, it has no word for the step in progress that the home allows. Each of the failed steps in the paragraph opening **A step that failed is said once for the step** is followed by a repair, and that paragraph asks the report to say "what comes next". The home's own example does this at `skills/implement/orchestration.md:1113`, where its status line reads "in progress, the repair it asked for". That phrase is not in the table, so the one example the home gives breaks the sentence two paragraphs above it. The issue's second *Done when* line is a report after a withheld inspection that "names what failed and what comes next". Under this text, what comes next is a step with no allowed words.

The frame neither decides nor leaves this. H2 part 3 lists "each step of G10", and G10 left out the orchestrator's runs on the real path and every repair except the fix after a review. H2 part 4 forbids the plugin's own name for the first of them. The sentence "a report gives a step no other name" was written by the build, and H2 part 3 does not hold it. Which words a repair and the runs on the real path take, and whether the table is closed, is open. The words of the table are the person's taste through row Q1 of `frame/questions.md`. This finding is about the missing rows, not about which words fill them.

```text
The choice the frame leaves open: whether the table of the steps' words is
closed, and if it is, the words for the steps it lacks:
- the orchestrator's runs on the real path, and the fix a failing one causes;
- the drain, the preflight and the body's dry run before the final check;
- the repair after the final check held the work back or could not decide;
- the repair after the full test run failed;
- the repair after a pull request check failed.
The home's example takes its in-progress words from whatever this choice
gives, in place of "the repair it asked for".
```

```iadd
verdict: fixed 24c149300
answer: Built to the correction row of H2 part 3 at 1c67e68c5, which is the frame's statement. The table of the home holds the six rows the row gives, in its words: the orchestrator's runs on the real path (trying the change as it will be used), the fix a failing one causes (fixing what that try found), the drain, preflight and dry run before the final check (getting ready for the final check), and the repair after the full test run, the final check and the pull request's checks (fixing what each found). The example's step in progress is now "fixing what the final check found", a row of the table. Six cases of STEP_WORDS pin the new words, the example case pins that its step in progress is a table row, and test_the_words_of_the_table_pass_the_check reads every word of the table against the left-out patterns. Seen red with agentic red --from 61e1b49e2 over skills/implement/orchestration.md: 9 failed there, the six new words, the example, the table-words case and the wrap case among them. A gap filled: the home's paragraph says a report gives a step no other name and stands as written, since the row closes the table. Phase 1's record says the words are the default of the person's question in the sentence it states; the home still cites no row, so no sentence of it is made false.
location: `agentory/threads/1797112444-reports-to-the-person-use-the-records-terms/frame/plan.md`, `skills/implement/orchestration.md:1060`
```

### 2. The file's opening paragraph now holds a 108-column line, and the wrap case fails on it

```iadd
severity: must
kind: unforeseen defect
location: `skills/implement/orchestration.md:9`
evidence: executed `bin/test tests/behaviour/test_docs_line_wrap.py -q` in the clone at the target, and the same case with `skills/implement/orchestration.md` checked out at `5f6a980a7`
```

Why it matters: *Scope* item 2 added "what the person is told during a run" to the list in the opening paragraph. The edit left line 9 at 108 columns. `tests/behaviour/test_docs_line_wrap.py::test_prose_stays_within_the_wrap_limit[skills/implement/orchestration.md]` fails at the target with "skills/implement/orchestration.md:9 is 108 columns (limit 88)", and it passes against the base's file. The `Broad gate` command of `agentory/config.json` runs this case, so the broad run fails on it. The phase's narrow set did not include it: the phase record's `bin/test tests/text -q` holds, because the case lives under `tests/behaviour/`.

```markdown
the order of the parties, the correction row of a decision made after the frame, the
one batch of questions asked before the first edit, the rows of the routing
declaration, the route chosen under `agentic`, the ladder that says whether
a work item has a frame, the drain before the broad run, what the person is
told during a run, and where a decision or a lesson is written. Where no
`agentory/` whose `README.md` opens with the marker stands at any of the
places the opening paragraph of `skills/core/SKILL.md` names, which
`agentic mode` answers by exiting 1, the orchestrator reads
`skills/implement/bootstrap.md` first.
```

```iadd
verdict: fixed 24c149300
answer: The opening paragraph of skills/implement/orchestration.md is rewrapped at lines 8 to 12, inside 88 columns, and each inline code span stays on one line. bin/test tests/behaviour/test_docs_line_wrap.py -q passes at 24c149300 and is now in the narrow set with tests/text, the cited-section case and the census case; it passes there. It was red at 61e1b49e2 in the agentic red run over the file (the wrap case among the 9 failures). The phase record's sentence that tests/text was the set stays as the phase wrote it, a claim about that commit.
```

### 3. The case that holds the example free of the words left out refuses only the examples the paragraph names, and lets through the plugin's own names for the steps the table renames

```iadd
severity: should
kind: promise not shown
location: `tests/text/test_the_person_is_told_where_each_issue_stands.py:81`, `tests/text/test_the_person_is_told_where_each_issue_stands.py:258`
evidence: executed `bin/test tests/text/test_tmp_leak_kinds.py -q -p no:xdist` in the clone at the target, and `python3 -c` running each pattern of the fix below against the home's example
```

Why it matters: *Scope* item 5 and S2 promise a case that holds "the example of H2 part 7 holding none of the words H2 part 4 lists". `test_the_example_holds_none_of_the_words_the_home_leaves_out` reads the example through `leaks`, whose `LEAKS` list holds one pattern for each example word the paragraph names. It holds no pattern for the rest of each kind. The phase record says the case "holds a pattern for each kind of word the paragraph lists". A kind has patterns only for the examples the paragraph names, and the probe in `## Probes` shows this: "Round 2 of phase 1 found it.", "The inspection held the work back.", "The frame says nothing of it.", "The broad run failed.", "The config.json key is wrong." and "The gate refused it." all pass `leaks`. The words most likely to enter the example in a later edit are the plugin's own names for the steps: round, phase, inspection, broad run, frame. These are the left column of the home's own table, and the case refuses none of them. A later edit that writes "the inspection held the work back" in the example passes the case, and the issue's second *Done when* line loses its guard.

Each kind left out is an open set of words, so any list of patterns stays a sample (contract rule 12). The fix below reaches the names in the table's left column and the kinds the probe found, and the fix pass names in its `answer:` what the list still does not reach. Each pattern below was run with `re.search(p, example, flags=re.I)` against the example at `skills/implement/orchestration.md:1106` to `:1115`, and none of them matches it.

```python
# Append to LEAKS: the plugin's own names for the steps the home's table
# renames, and the kinds the first patterns reach only by their examples.
    r"\bround \d",
    r"\bphase \d",
    r"\binspection\b",
    r"\bbroad run\b",
    r"\bframe\b",
    r"\bgate\b",
    r"\.json\b",
    r"\bsettle\b",
    r"\bclosing memo\b",
    r"\bhandover\b",

# Append to BAD: one sentence for each pattern above.
    "Round 2 found it.",
    "Phase 1 built it.",
    "The inspection held it back.",
    "The broad run failed.",
    "The frame says so.",
    "The gate refused it.",
    "The config.json key is wrong.",
    "The settle removes it.",
    "The closing memo lists it.",
    "The handover differs.",
```

```iadd
verdict: fixed 24c149300
answer: The class is each kind H2 part 4 lists, and the rule the fix holds is that a report names none of the repository's words of a kind, read from the home's own paragraph and its table. LEAKS is now a pattern or more for each of the seven kinds: file name or path (the extensions md, json, py, txt, toml, yml and the repository's top directories), field, cell or section name, row, item or finding number, verdict, severity or close word, check, arm or script, the plugin's names for records and acts (round, phase, inspection, broad run, frame, reframe, handover, settle, closing memo, drain, keep file among them, which are the left column of the table) and an agent's name (builder added). BAD is now a dict by kind, one sentence for each pattern; test_a_sentence_with_a_word_left_out_is_refused is parametrized over the sentences, so a pattern dropped or broken leaves its sentence red, and test_each_pattern_of_the_words_left_out_has_a_sentence refuses a pattern no sentence reaches. test_the_words_of_the_table_pass_the_check keeps the table's own words passing. Mutation at 24c149300: 6 mutants (inspection, round, the json extension, finding, fold, and builder dropped from the agent names), 6 red, 0 SURVIVED. What the list still does not reach: it is a sample of an open set, since a kind is words nobody has listed (a record or script name not spelled in the home, such as a new plugin command or a new section name), so it refuses a word only where a pattern names it. The home's example and the run on the real path, which gaps.md leaves with the orchestrator, are what read a word no pattern names. Not reached by pattern on purpose: check and report are ordinary words and step words (the final check), and part N of M carries a number the table gives.
```

## Confirmations

What matched: one text the orchestrator works from states what the person is told at each step, and the files of the orchestrator's half outside the policy root cite it in their openings, which is the issue's first *Done when* line. This was read at `skills/implement/orchestration.md:1030`, `skills/code-review/orchestration.md:21`, `skills/code-review/gate-to-pull-request.md:8` and `skills/verify/orchestration.md:14`. The two places inside the policy root wait on the settle (`frame/design.md` `## Rule changes`). Both `from` values stand in their files at the target, and this was executed with `grep -n -F` on `docs/running/the-run.md` and on the joined lines of `docs/running/the-review-and-parity-arms.md`.

What matched: the diff splits no module and removes, moves or narrows no test, so it touches no seam to break. This was read in `git diff --stat 5f6a980a7..61e1b49e2`, which adds one test file and changes four texts.

What matched: the new case's module runs green at the target, and the modules that read the cited sections and the pasted passages pass. This was executed with `bin/test tests/text/test_the_person_is_told_where_each_issue_stands.py -q -p no:xdist` (63 passed) and `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` (69 passed).

## Nits

| What differs | Location |
|---|---|
| The entry says "A step has one set of words:" and then lists ten of the table's twelve, leaving out "deciding how the issue is run" and "revising the plan" | `changelog.md` *Added* |
| The list says `skills/code-review/gate-to-pull-request.md` does not change, and *Scope* item 3 and the target change its opening | `frame/plan.md` *Technical context* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| A report written against the home's text by a session started on the branch's tree, read for each kind of word the home leaves out. The run of *Phases* row 1 has not been taken yet, and its row is open in `gaps.md` | `frame/plan.md` *Phases* row 1, *Verified by* | the orchestrator |
| The full suite, the repository-wide lint and the format check at the branch's HEAD. The suite is labelled `unverified` in `gaps.md`, and that label is honest: the phase's narrow set leaves out `tests/behaviour/test_docs_line_wrap.py`, which fails at the target (finding 2) | `gaps.md` `## Not verified` | the orchestrator |
| Whether the words of the table, and the end of each reply as the place for the lines, are what the person wants to read | `frame/questions.md` Q1 | the person |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_section_marked_for_one_role_reaches_only_that_role.py tests/text/test_a_rule_reaches_the_copies_it_names.py tests/text/test_the_chain_section_has_one_shape.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/text/test_a_language_section_of_writing_style_opens_alone.py -q`, in the clone at the target | 1 failed, 229 passed, 22 skipped. The one failure is `test_prose_stays_within_the_wrap_limit[skills/implement/orchestration.md]`: "skills/implement/orchestration.md:9 is 108 columns (limit 88)" |
| `git checkout 5f6a980a7 -- skills/implement/orchestration.md`, then `bin/test "tests/behaviour/test_docs_line_wrap.py::test_prose_stays_within_the_wrap_limit[skills/implement/orchestration.md]" -q -p no:xdist`, then the file restored to the target | 1 passed against the base's file, so the target's diff causes the failure |
| `bin/test tests/text/test_tmp_leak_kinds.py -q -p no:xdist`: a probe that imports `leaks` from the new case and asks it to refuse ten sentences, each holding a word of a kind the home leaves out | 9 failed, 1 passed. `leaks` let through "Round 2 of phase 1 found it.", "The inspection held the work back.", "The frame says nothing of it.", "The broad run failed.", "The config.json key is wrong.", "The closing memo lists it.", "The settle removes it.", "The gate refused it." and "The handover differs."; it refused only "See trail/gate.md for it." |
