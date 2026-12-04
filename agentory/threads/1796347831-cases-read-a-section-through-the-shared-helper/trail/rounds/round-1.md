# Review round 1: 1796347831-cases-read-a-section-through-the-shared-helper

```iadd
target: 5d9e9e7e6 against origin/release/next
```

## Findings

### 1. Two cases in test_chain_hooks_hardening.py still find a section's text by a heading string, so the class the issue closes is not closed

```iadd
severity: must
kind: promise not shown
location: `tests/behaviour/test_chain_hooks_hardening.py:207-209`, `tests/behaviour/test_chain_hooks_hardening.py:469-480`, `tests/behaviour/test_chain_hooks_hardening.py:483-502`, `agentory/threads/1796347831-cases-read-a-section-through-the-shared-helper/frame/design.md:40`, `agentory/threads/1796347831-cases-read-a-section-through-the-shared-helper/gaps.md:12-14`
evidence: executed `git grep -n -E '(index|find|split|partition)\(f?"\\?n?#|\\n##|\(\?=\^#|startswith\("#' -- 'tests/behaviour/*.py'` (phase 2's own second search, which prints both lines), an `ast` walk over every `git ls-files 'tests/*.py'` file for `index`, `find`, `split` and `partition` calls whose first argument is a heading literal or a name bound to one, and `bin/test tests/test_tmp_round1_probe.py -q` (4 passed); read `tests/behaviour/test_chain_hooks_hardening.py:205-209`, `tests/behaviour/test_chain_hooks_hardening.py:469-502`, `README.md:6`, `README.md:361`
```

Why it matters: the issue's first *Done when* line, and `frame/design.md` U1, ask that no case under `tests/` find a section by splitting on a heading string. Two cases in one module still do. `frame/design.md` *Scope* item 3 lists neither, and its **Out** list names neither.

- `tests/behaviour/test_chain_hooks_hardening.py:207` reads the README's title paragraph with `lines[lines.index("# agentic") + 1 :]`. This is the construct the frame put in the class at *Scope* item 2: `first_paragraph` of `tests/text/test_a_language_section_of_writing_style_opens_alone.py` found its heading by `lines.index(heading) + 1`, and phase 1 rewrote it through `section`. G3 says its walk was whole over `index` calls with a literal that opens with a heading marker, and this line is such a call. Phase 2's record lists what its second search printed, and this line is missing from that list. The search does print it.
- `network_passage` at `tests/behaviour/test_chain_hooks_hardening.py:479` ends its passage with `text.find("\n#", at.start())`. Its docstring says the end is "the next heading". This end stops at any line that opens with `#`, including a comment line inside a fenced block. The probe shows that the old end drops a fenced `agentic settle` that `section` keeps. Phase 2 kept the cut under the **Out** bullet "whose start and end are no heading". That reading does not hold, because this end is a heading found by its string. The frame placed the same shape in the class three times: a passage that starts at a lead and ends at a heading. These are the *That contract binds the orchestrator too* paragraph of `tests/behaviour/test_chain_hooks_hardening.py` itself, `builders_reading` of `tests/text/test_the_rules_have_one_owner.py`, and the statement of `tests/behaviour/test_whether_a_line_is_live_is_asked_by_what_the_line_does.py`. Each was rewritten to read the section and then cut from the lead within it. So I agree with phase 3 that the end puts the cut in the class. Each sentence the case reads stands in one section: `## What runs on your machine` at `README.md:361`, and `## 내 컴퓨터에서 도는 것` in `README.ko.md`. `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` already reads both sections by those headings.

The probe ran both rewrites below against the tree's READMEs. In both editions, the title paragraph and the passage are the same text as the old cut gives. So neither case needs a row of *Scope* item 6. Both searches are samples over spellings (contract rule 12). The `## Not judged` row below says where the rest of the class stands.

```python
# tests/behaviour/test_chain_hooks_hardening.py, in the case that reads the
# README's title paragraph (`opening` is already imported by the module):
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        under = opening(f.read(), "# agentic").split("\n")
    assert under[:1] == [""], "README.md: a line other than a blank follows the title"
    paragraph = under[1 : under.index("", 1)]
    assert " ".join(paragraph) == source, "README.md, the paragraph under the title"


def network_passage(path, heading, said):
    """PATH's section HEADING from the sentence SAID to the section's end, as
    one line. The commands table elsewhere in each README names
    `/agentic:update` and `agentic settle` too, so a search over the whole file
    would pass with the passage's row gone."""
    from conftest import flattened, read

    text = section(read(path), heading)
    at = re.search(r"\s+".join(re.escape(word) for word in said.split()), text)
    assert at, (path, said)
    return flattened(text[at.start() :])


# test_the_places_that_reach_the_network_are_named: the docstring's "from the
# sentence that says so to the next heading" becomes "from the sentence that
# says so to the end of its section", and the loop names each heading:
    for path, heading, said in (
        ("README.md", "## What runs on your machine", "No hook reaches a network."),
        ("README.ko.md", "## 내 컴퓨터에서 도는 것", "훅은 모두 네트워크를 타지 않습니다."),
    ):
        passage = network_passage(path, heading, said)
```

The fix pass also owes the records that say these cuts stay. The fourth bullet of `gaps.md` `## Not done` says `network_passage` stays, and the bullet on phase 2 says the same. A fold of `frame/design.md` *Scope* item 3, which the orchestrator owns, names both cases. With that, the changelog's "Each such case now asks `tests/conftest.py#section`" holds as written.

```iadd
verdict: fixed f5992b10e
answer: Both cuts now read through the helper, as the paste-ready fix has them, in `tests/behaviour/test_chain_hooks_hardening.py`: the title paragraph reads `opening(README, "# agentic")`, and `network_passage(path, heading, said)` reads `section` of `## What runs on your machine` and of `## 내 컴퓨터에서 도는 것`, then the passage from the sentence within it to the section's end; its docstring and the case's docstring say "the end of its section". The paste-ready fix was read against the frame and the code and applied as written: both READMEs give the same text as the old cuts (the proofer's probe, and the narrow set passes). The frame part, G3's reading of its own walk as whole, Scope item 3's two entries and H1's Read by and plan A2's and phase 2's Stands on, was carried by the orchestrator's fold 02e716d04, which this fix pass built to. The class: the evidence command run again after the fix commit, `git grep -n -E '(index|find|split|partition)\(f?"\\?n?#|\\n##|\(\?=\^#|startswith\("#' -- 'tests/behaviour/*.py'`, no longer prints either line. It still prints fixtures that hold a heading string in a text a case builds (`test_a_cited_section_stands_in_its_file.py`, `test_a_section_marked_for_one_role_reaches_only_that_role.py`, `test_both_editions_carry_the_same_folds.py`, `test_release_hygiene.py`), the heading lists and orders `frame/design.md` Scope Out keeps (`test_a_phase_hands_the_next_one_a_record.py` lines 78 to 144, `test_unverified_rows_close.py:35`, `test_waiver_decided_at_start.py:663`), the key splits at `#` of `test_a_shrunken_corpus_declines_to_judge.py`, which are no Markdown headings, the shell and batch comment lines of `test_every_entry_point_runs_at_the_floor.py`, `test_first_setup_asks_once.py:279` and `test_the_gate_asks_the_range_ci_will_ask.py:301`, `test_one_heading_rule_holds_to_commonmark.py:6`, a docstring, and `test_the_set_a_work_item_always_has.py:124`, which reads the heading after one from `lib/lines.py`'s list. This list is a sample over those spellings, and `gaps.md` `## Not done` now says so in place of the lines that kept `network_passage` and called G3's listing whole; phase records stay as written, and phase 2's line that kept the two cuts is false of HEAD (`trail/phases/phase-2.md`, the paragraph opening **What stays in `tests/behaviour/`**, and `trail/phases/phase-3.md`, the paragraph opening **The question phase 2 left**). Seen red: `agentic mutate README.md` renaming the heading to `## What runs on your computer` makes `test_the_places_that_reach_the_network_are_named` fail at `tests/conftest.py:889` with `the text holds 0 headings '## What runs on your machine'`; the file was restored by the tool.
```

### 2. A negative assertion over `opening` holds less than the old cut, which stopped at a heading it named

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_chain_check.py:6795-6796`, `tests/text/test_the_rules_have_one_owner.py:909-914`
evidence: executed `bin/test tests/test_tmp_round1_probe.py -q` (the case `test_tmp_opening_head_misses_a_table_under_a_new_heading_above_findings` passes: the old cut holds a table placed under a new `## Extra` above `## Findings`, and `opening` of the title does not); read `tests/skills/test_chain_check.py:6770-6796`, `tests/text/test_the_rules_have_one_owner.py:909-914`, `tests/text/test_the_rules_have_one_owner.py:1005`, `tests/text/test_the_rules_have_one_owner.py:2169-2186`, `templates/records/sdd-round.md:1-7`
```

Why it matters: `frame/design.md` U2 asks that each rewritten case still assert each fact it asserted before. Two of the old cuts ended at a heading they named. `opening` ends at the first heading of any level. Today that first heading is the named one, so the text is the same. But nothing asserts that this stays true. Under a positive assertion, a heading added before the named one fails the case loudly. Under a negative assertion, the case passes over less text and says nothing. That is the issue's defect in reverse: the case reads other text with every assertion green.

- `test_the_template_is_the_record_the_check_reads` at `tests/skills/test_chain_check.py:6795`. The docstring states "no table above the findings". The old cut was `text.split(chain.FINDINGS_HEADING)[0]`, which is bound to the check's own constant. The new `opening(text, "# Review round <N>: <work-item-id>")` holds a table under a new heading above `## Findings`. The probe shows this.
- `the_order()` at `tests/text/test_the_rules_have_one_owner.py:909`. The old cut ended at `### The frame is read against the issue at the spawn`. Its callers assert `"spawns the inspector only once" not in order` at line 1005, and three more `not in order` assertions at lines 2169 to 2186.

`frame/plan.md` A2 chose `opening` for a cut that ran to a named subsection, and the build followed it. A2's failure scenario weighs a renamed heading only, and an inserted heading is not weighed. The fix keeps `opening` and A2. It adds the one assertion the old cut held implicitly: the next heading is the named one. This repeats the way `tests/behaviour/test_the_set_a_work_item_always_has.py:122-124` reads which heading follows *Overlap with the release*. The other `opening` callers read positive assertions only, so the fix owes them nothing: `tests/text/test_a_moved_rule_leaves_its_definition.py:707`, `tests/text/test_a_segment_feeds_the_flow_log.py:93`, `tests/text/test_broad_gate_rule.py:236`, `tests/text/test_the_rules_have_one_owner.py:2005` and `tests/behaviour/test_chain_hooks_hardening.py:351`.

```python
# tests/skills/test_chain_check.py, test_the_template_is_the_record_the_check_reads
# (`reader` is `lib/lines.py`, loaded at line 103):
    head = opening(text, "# Review round <N>: <work-item-id>")
    # `## Findings` is the heading under the title, so HEAD is all the text
    # the check reads above the findings.
    titles = [line for _, line in reader.headings(reader.readable(text))]
    assert titles[1] == chain.FINDINGS_HEADING, titles
    assert all(tables.table_cells(line) is None for line in reader.readable(head))

# tests/text/test_the_rules_have_one_owner.py
LINES = load_lib_module("lines.py", "lines_for_the_rules_have_one_owner")  # NAME NOT IN TREE: add beside the module's constants


def the_order():
    """`skills/implement/orchestration.md` *Orchestrator: the order inside a
    ticket*, flattened, up to the subsection under it, which is asserted to
    be *The frame is read against the issue at the spawn*."""
    text = read(*ORCH_IMPL)
    order = "## Orchestrator: the order inside a ticket"
    heads = [line for _, line in LINES.headings(LINES.readable(text))]
    assert heads[heads.index(order) + 1] == (
        "### The frame is read against the issue at the spawn"
    ), heads
    return flattened(opening_of(text, order))
```

```iadd
verdict: fixed f5992b10e
answer: The paste-ready fix was applied in its own shape, with one change read against the code: the module `tests/text/test_the_rules_have_one_owner.py` holds no `lines` loader, so `LINES = load_lib_module("lines.py", "agentic_lines_owner")` is added beside `fields`. Each case now asserts the heading after the one `opening` was asked for: `test_the_template_is_the_record_the_check_reads` asserts `titles[1] == chain.FINDINGS_HEADING` over the headings `reader.headings(reader.readable(text))` lists, and `the_order()` asserts the heading after `## Orchestrator: the order inside a ticket` is `### The frame is read against the issue at the spawn`, which covers its callers' `not in order` assertions. The class, by the callers of `opening` in the tree (`git grep -n "opening(\|opening_of(" -- tests`): the other callers assert positive phrases only, as the finding lists (`test_a_moved_rule_leaves_its_definition.py`, `test_a_segment_feeds_the_flow_log.py`, `test_broad_gate_rule.py`, the verifying-round case at `test_the_rules_have_one_owner.py`, `test_chain_hooks_hardening.py:351`), so a heading inserted above the named one fails each loudly and they owe nothing; the frame's fold 02e716d04, `frame/design.md` Scope In paragraph, Scope items 3 and 4 and `frame/plan.md` A2, states the rule and names the two cases. Seen red, each with only its guard's cause: `agentic mutate templates/records/sdd-round.md` inserting `## Extra` with a table under the title fails `test_the_template_is_the_record_the_check_reads` at the new line with `assert '## Extra' == '## Findings'`; `agentic mutate skills/implement/orchestration.md` inserting `### Inserted` under the order's heading fails `test_a_decision_after_the_frame_is_folded_into_it` at `the_order()` with `assert '### Inserted' == '### The frame ... at the spawn'`. Each tool restored its file, and `git status` read clean for them.
```

### 3. Four of the seven pairs the duplicate report prints in Test_opening carry no reason in the class docstring

```iadd
severity: should
kind: unforeseen defect
location: `tests/test_conftest.py:295-302`
evidence: executed `bin/agentic layout --pairs` (lines for `tests/test_conftest.py::Test_opening` print seven pairs); read `CONTRIBUTING.md:261-266`, `CONTRIBUTING.md:320-326`, `tests/test_conftest.py:255-302`
```

Why it matters: `CONTRIBUTING.md` *The test layout* says each pair that `bin/agentic layout --pairs` prints "carries its reason in its class's docstring: one sentence stating the input its two cases differ by". The report prints seven pairs in `Test_opening`. All four accepting cases have equal bodies, so their cases pair across groups as well. The docstring states three of the seven pairs: the fence pair, the stop pair and the refusal pair. It gives no reason for the cross pairs: the fenced copy against the subheading, the fenced copy against the higher heading, the fenced body heading against the subheading, and the fenced body heading against the higher heading. The same file's threshold rule counts a pair whose class docstring states no input as a ground to write the module's tests anew. So this docstring makes `tests/test_conftest.py` look like it is due for a rewrite. `Test_section` avoids this with one sentence that covers every pair, "The three pairs call `section` alike and differ by their texts".

```python
class Test_opening:
    """`opening` stops at the next heading of any level, where `section`
    stops at one of its own level, and finds its heading as `section` does.
    The accepting cases call `opening` alike and differ by their texts: a
    fenced copy of the heading above the live one, a fenced heading line
    inside the body, a subheading under the heading, and a higher heading
    below it. The refusing pair differs by its text too: a longer heading
    that begins with the asked one, and the asked one twice."""
```

```iadd
verdict: fixed f5992b10e
answer: `Test_opening`'s class docstring now says the four accepting cases call `opening` alike and differ by their texts, which are a fenced copy of the heading above the live one, a fenced heading line inside the body, a subheading under the heading and a higher heading below it, and that the refusing pair differs by its text too. That covers the seven pairs `bin/agentic layout --pairs` prints for the class (the six between the accepting cases, the fence-body case among them, and the refusing pair), the form `Test_section`'s docstring uses. `bin/agentic layout --check` exits 0 and `bin/test tests/skills/test_test_layout.py -q` passes. No case changed, so no case was seen red.
```

## Confirmations

What matched: nothing was carried from an earlier round, since this is the first. Every verdict here was reached at `5d9e9e7e6`. The pushed branch tip and HEAD are the same commit (executed: `git rev-parse HEAD origin/test/1598-cases-cut-a-section-by-splitting-on-a-heading`). The crafters said that phases 1 and 3 rewrote only commits that were not yet pushed. I have no record of the earlier pushed refs, so I could not check that from the tree, and the row under `## Not judged` names it.

What matched: H1, word for word, at `tests/conftest.py:919-931`. `opening(text, heading)` takes HEADING whole at any level and leaves the heading line out. It returns the lines up to the next heading of any level, or to the end, through `_LINES.headings(shown)`. It finds the heading through the shared `_place` (`tests/conftest.py:884-890`), so a fenced heading neither opens nor ends it. The assertion message names HEADING. `section` keeps its signature and its result: the `_place` refactor moves its first three lines and nothing else (read, the diff of `tests/conftest.py`). `bin/test tests/test_conftest.py -q -k "Test_opening or Test_section"` printed 13 passed (executed).

What matched: U3's cases can fail, by reading each expected value against the mutant phase 1 names (`trail/phases/phase-1.md:7`). With `gfm_lines` in place of `readable`, `test_refuses_to_end_at_a_heading_quoted_in_a_fence` would end at the fenced `## B`. With a stop at the asked level only, `test_accepts_the_text_up_to_a_subheading` would return `### A1` and what follows it. With a stop deeper than level 2 only, `test_accepts_the_text_up_to_a_higher_heading` would run past `# Top`. The refusal pair fails under the weakened count. I read these and did not run them again.

What matched: U2 over the build's own modules. `bin/test` over the 32 Python files the diff changes printed 1226 passed (executed). `uvx ruff check` and `uvx ruff format --check` over the same files passed (executed). For each rewritten cut of a document, I compared the old end with the new end by listing the document's headings through `lib/lines.py` (executed: a `readable` and `headings` listing of each document the cuts read). Every old end falls on the heading where the new end falls, with these exceptions. The cuts that ran to the end of the file are `docs/forms/the-inspection.md` *The inspection*, `docs/releasing/release-checklist.md` *The release pull request* and `skills/settle/rule-changes.md` *Rule changes*. The cuts that started above their section are the text above *Branch names* and the two openings that held front matter. The case pins of each still stand in the new text, and each is named either in `frame/design.md` *Scope* item 6 or in a phase record's list for `pr.md`. *Scope* item 6 does not list the checklist case or the rule-changes case, but `trail/phases/phase-3.md:30` and `trail/phases/phase-2.md:22` name them. U4 has `pr.md` read both the item and the phase records, so the orchestrator writing `pr.md` loses nothing, and this is no finding.

What matched: the issue's sample search, `git grep -n -E '\.split\("## |\.split\(heading|text\.split\(f?"#' -- 'tests/*.py'`, prints nothing at the target (executed, exit 1). This is *Scope* item 5.

What matched: the `## Removes` row. `tests/text/test_a_release_milestone_names_the_release.py` no longer defines `section`, and its three cases call `tests/conftest.py#section` over `read(path)`, flattened as before (read, the diff). Its regex stopped at the next `## ` and so stopped at a fenced one. No heading of `docs/releasing/issues-and-milestones.md` stands in a fence, so the text is the same (executed, the headings listing).

What matched: phase 3's claim that *Scope* item 4 misnames a cut. `test_the_template_is_the_record_the_check_reads` reads `templates/records/sdd-round.md` whole (`tests/skills/test_chain_check.py:6781`), not a composed record. The build took `opening` of the template's title, which is what *Scope* item 4 asks of "the record's title". The frame's word "composed" is wrong. But no reader of *Scope* item 4 does anything different because of it. The orchestrator names the case in `pr.md` from `trail/phases/phase-3.md:28`, and the inspector reads the same record. So I open no finding against the frame. What that cut does with an inserted heading is finding 2.

What matched: phase 3's fill of `rows_of` in `tests/github/test_release_report.py:85-97`. The frame names `### Against <tag>` and gives the helper no tag, so no other party or later phase breaks on the choice, and I judge it as code. Reading the heading from the report's first line and asserting that it opens `### Against ` changes no caller. It fails loudly where the report gains a line above its heading. It holds the end the old `partition("### Test files")` held, because `### Test files against <tag>` is a heading of the same level. I agree with the fill. `test_no_older_tree_prints_the_four_column_table` replaced `"\n\n" + HEADER + "\n\n" in table` with `table.startswith("\n" + HEADER + "\n\n")`. This asserts the same two blank lines and fixes the header sentence's place too (read, `tests/github/test_release_report.py:586-587`).

What matched: phase 2's record says its second search printed one member the frame does not list. The search also prints `tests/behaviour/test_chain_hooks_hardening.py:207`, and the record does not account for it (executed, the search in finding 1). That account lives in a phase record, which no later step acts on. The defect it hid is finding 1.

What matched: the frame placed `opening` in `tests/conftest.py` beside `section` (`frame/plan.md` A5, chosen), and the diff puts it there and nowhere else (read, the diff stat). `frame/plan.md` A10 is held too: the composed body's reader in `tests/skills/test_pr_body.py:413-422` keeps its stop at the fold's lines, and the release note's reader in `tests/github/test_publish_release_note.py:273-282` keeps its stop at `<details>` (read).

One weakness outside the findings: `statement()` in `tests/behaviour/test_whether_a_line_is_live_is_asked_by_what_the_line_does.py:246-259` no longer stops at a `###` heading inside *The fold, and what tells it from a deletion*. The frame's *Scope* item 3 asks for exactly this, "up to the next bold line", and the section holds no subheading today. The case's assertion that the statement holds no spelling reads more text, not less, so it pins no less than before.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the ruff lint, the ruff format check and the full suite over the tree at the target. This round ran the 32 changed Python files only, under contract rule 2. | `gaps.md` `## Not verified` | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| Cuts of a section in spellings that neither this round's two searches nor G3's walk reach, such as a loop that compares a line with a heading held in a parameter. This round's `ast` walk took names bound to a heading literal and names that carry `HEAD` or `SECTION`, and its `git grep` took regex and `startswith` spellings and line equality with a heading. That is a sample over spellings. | `tests/` | the fix pass of finding 1, which owes the class, and the orchestrator's fold of *Scope* item 3 |
| Whether the rewrites of phase 1's and phase 3's commits with `filter-branch` and `--amend` touched only commits that were not pushed. The tree holds no record of the earlier remote refs. | `5d9e9e7e6` | the orchestrator, from its push log |
| `run` in `test_the_orchestrators_run_judgments_are_rows_of_the_plan` and `the_order()` read text where the next heading is a level-3 subsection, and I did not judge whether a level-4 heading added inside either would be wanted in the text. No such heading stands today. | `tests/text/test_the_rules_have_one_owner.py:2005` | the fix pass of finding 2 |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/test_tmp_round1_probe.py -q` (in the round's clone) | 4 passed. Through `opening` of `# agentic`, the title paragraph of `README.md` and of `README.ko.md` is the old cut's. Through `section` of each edition's heading, the network passage is the old cut's. The old `find("\n#")` end drops a fenced `agentic settle` that `section` keeps. `opening` of the round template's title leaves out a table placed under a new heading above `## Findings`, which the old `split(chain.FINDINGS_HEADING)` held. |
| `bin/agentic layout --pairs` (in the round's clone) | 7 pairs under `tests/test_conftest.py::Test_opening` and 3 under `Test_section` |
| `bin/test` over the 32 Python files `git diff --name-only origin/release/next...HEAD -- 'tests/*.py'` lists | 1226 passed |
| `uvx ruff check` and `uvx ruff format --check` over the same files | All checks passed; 32 files already formatted |
| `bin/test tests/test_conftest.py -q -k "Test_opening or Test_section"`, `bin/test tests/behaviour/test_chain_hooks_hardening.py -q`, `bin/test tests/skills/test_test_layout.py -q` | 13 passed; 23 passed; 95 passed |
