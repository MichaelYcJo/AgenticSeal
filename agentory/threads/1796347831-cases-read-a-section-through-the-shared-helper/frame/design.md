# Design: cases read a section through the shared helper (#1598)

## Grounding

The tree as read at `4c36f7c4c`.

| Policy clause | What it fixes for this work |
|---|---|
| Issue #1598 *Done when* (executed: `gh issue view 1598`, `comments: 0`) | The class and its two results: no case under `tests/` cuts a Markdown section by splitting on a heading string, and each case reads the section through the shared helper or a parser's result and keeps its assertion; where the text differs, the pull request names the case and why it still holds its fact (*Scope* items 2 to 6). |
| `seal/threads/1795432997-cases-copy-facts-whose-source-is-code/frame/plan.md` *Alternatives considered*, rows A12a and A12b, and the same work item's `frame/design.md` *Scope*, read at `ef776317b` (`git show`) | #1580 kept the inline cuts out and filed them as this issue, and kept out two helpers whose end is not only the next heading: the composed pull request body's section reader and the reader of the order inside a ticket. This work takes both in where they find a heading by its string (`frame/plan.md` A6 and A3). |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | No check is added that refuses a heading cut by its spelling: a script carries no list of the spellings a construct is written in (`frame/plan.md` A8). |

- **G1. #1581 is closed** (executed: `gh issue view 1581`, `CLOSED 2026-11-24`). The issue's condition to wait for it, or to leave its modules out, no longer holds, so `tests/skills/test_chain_check.py` and the other modules it rewrote are in the class like any other.
- **G2. The issue's sample search prints 17 lines at `4c36f7c4c`** (executed: `git grep -n -E '\.split\("## |\.split\(heading|text\.split\(f?"#' -- 'tests/*.py'`, and its `-P` form, both 17 lines). Each line is a member of the class and stands in *Scope* item 2, 3 or 4.
- **G3. How the class was listed** (executed: an `ast` walk, `test_tmp_enumerate.py` under the framer's scratch directory, over every file `git ls-files 'tests/*.py'` lists). It took every call of `str.split`, `rsplit`, `partition`, `rpartition`, `index`, `find` and `rfind`, and of `re.split`, `search`, `match`, `fullmatch`, `findall`, `finditer`, `compile` and `sub`. It printed each call whose first argument is a literal that opens with a heading marker, or a regex holding `#`, and each call whose first argument is no literal; each of those was read. A `git grep` for line loops and patterns that match a heading (`startswith("#`, `== "#`, `^#{`, `^##`, `\n##`, `(?=^#`) was read beside it. The list is whole over those call kinds. Over other spellings it is a sample (contract rule 12): a loop that compares a line with a heading held in a name, or a construct none of the calls above makes, was not reached, and the round reads the diff's modules for one.
- **G4. The shared helper** (read: `tests/conftest.py`, the function `section` and the `lib/lines.py` functions it names). It places headings by `readable`, `headings` and `sections`, so a heading line inside a fence neither opens nor ends a section, and a longer heading that begins with the same words is another heading. It returns the lines after the heading line, which it leaves out, up to the next heading of the same level or higher, or to the end. It fails the case where the text holds the heading nowhere or more than once.
- **G5. What the shared helper gives against each inline cut of a document** (executed: `test_tmp_compare.py` under the framer's scratch directory, which reproduces `section` over the tree's own `lib/lines.py` and compares, whitespace folded, the text each cut of *Scope* items 2 to 4 that reads a file of the tree gives with the text the helper gives). Every heading the rewritten cases name stands once, outside a fence. Each cut gives the same body, but for those *Scope* item 6 names. Where a cut ran to a named subsection or read a document's opening, `section` gives more text and the helper of H1 gives the same.
- **G6. The checks that read the whole tree** (read: `agentory/config.json` `Broad gate`, `CONTRIBUTING.md` *Running the checks*). They are the ruff lint, the ruff format check and the suite. No check limits the length of a test module or of `tests/conftest.py`. A module's cases run with `bin/test tests/<file> -q`, and `bin/test tests/text tests/behaviour -q` holds the tree-wide files.

## Scope

**In.** Each item names a file and what each of its cuts reads, by the document and the heading. "Through `section`" means the case asks the shared helper for that heading, written whole as the document spells it, and reads the text it returns, flattened where the case flattened before. A cut that started at a lead inside a section reads from that lead within the section's text. A cut that ran to the end of the file reads the section alone. What a cut read after its section, such as a step's text or a fence, it now reads from the section's text.

1. **`tests/conftest.py` holds `opening` beside `section`** (H1), and `tests/test_conftest.py` holds its cases beside those of `section`.
2. **The cuts under `tests/text/`:**
   - `tests/text/test_a_language_section_of_writing_style_opens_alone.py`: `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, through `section`; the first paragraph under each language heading of `skills/writing-style/SKILL.md`, which the module found by the heading's line, from that heading's `section`.
   - `tests/text/test_a_moved_rule_leaves_its_definition.py`: *Order of work* of `agents/crafter.md`, `agents/tracer.md`, `agents/inspector.md` and `agents/proofer.md`, each cut from that heading to *Never*, the cuts that split it into steps among them; `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, the cut of its first paragraph among them; and `agents/tracer.md` *Rules*, which ran to the end of the file. All through `section`. The text of `skills/implement/SKILL.md` above its first `## ` heading, through `opening` of its title.
   - `tests/text/test_a_segment_feeds_the_flow_log.py`: the text of `skills/verify/SKILL.md` above its first `## ` heading, through `opening` of its title.
   - `tests/text/test_broad_gate_rule.py`: `skills/verify/orchestration.md` *The broad gate*, through `section`; the text of `skills/code-review/SKILL.md` above *Two stages, in order*, through `opening` of its title.
   - `tests/text/test_review_axes.py`: `skills/legacy-parity/SKILL.md` *Recording the comparison* and *The migration config*, and `skills/code-review/SKILL.md` *Earlier rounds*, through `section`.
   - `tests/text/test_settle_reads_before_it_removes.py`: `skills/settle/SKILL.md` *The settling session's procedure*, both cuts and the step 5 read from one, and `skills/settle/local-mode.md` *In local mode*, through `section`.
   - `tests/text/test_the_mode_is_a_row_and_a_command.py`: `README.md` *Shared or local* and `README.ko.md` *shared 인가 local 인가*, through `section`.
   - `tests/text/test_the_rules_have_one_owner.py`: in `skills/code-review/orchestration.md`, *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, *A regression is routed by comparing the fix with the frame* and *Orchestrator: the pull request opens once the work item is cleared*, through `section`, and *Orchestrator: the run ends with a verifying round* up to its subsection, through `opening`; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, through `section`; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* up to its subsection, which the module's reader of the order gives every case that reads it, through `opening`; in `skills/implement/SKILL.md`, the text from the lead **The frame is judged before it is built to.** to the next heading, from the lead within *1. Read the documents that outrank the code first*, and *4. The closing memo holds only what the diff cannot show* up to the lead the case stops at, through `section`; `templates/records/sdd-gaps.md` *Not done*, through `section`.
   - `tests/text/test_the_suite_runs_with_gh_logged_out.py`: `CONTRIBUTING.md` *Running the checks*, through `section`.
   - `tests/text/test_every_file_the_plugin_reads_or_writes_names_its_encoding.py`: `CONTRIBUTING.md` *House rules*, through `section`.
   - `tests/text/test_a_release_milestone_names_the_release.py`: its own section reader, a regex that stops at the next `## `, goes (`## Removes`), and its cases read `docs/releasing/issues-and-milestones.md` *A release milestone names the release while it is built* and `skills/implement/orchestration.md` *Orchestrator: what needs a person is asked in one batch, before the first edit* through `section`, flattened.
3. **The cuts under `tests/behaviour/`:**
   - `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py`: `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of one unit, one break at a time*, which ran to the end of the file.
   - `tests/behaviour/test_a_signer_declares_its_pact.py`: `skills/implement/multi-repository.md` *Orchestrator: a work item that commits in more than one repository*, which ran to the end of the file.
   - `tests/behaviour/test_chain_hooks_hardening.py`: `skills/implement/bootstrap.md` *Orchestrator: Bootstrap*; the paragraph of `skills/code-review/orchestration.md` from **That contract binds the orchestrator too** to the next *Orchestrator:* heading, from the lead within *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* up to its step 2.
   - `tests/behaviour/test_first_setup_asks_once.py`: `templates/setup/agentory-README.md` *Export rules*.
   - `tests/behaviour/test_release_hygiene.py`: `skills/update/SKILL.md` *Output*.
   - `tests/behaviour/test_settle_applies_rule_changes_in_place.py`: `skills/settle/rule-changes.md` *Rule changes*, its first fence read from the section.
   - `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`: `agents/inspector.md` *Order of work*; `skills/agent-contract/SKILL.md` *4 Label what was executed apart from what was read*, which the case named by its number alone and now names whole.
   - `tests/behaviour/test_the_inspector_inspects.py`: `docs/forms/the-inspection.md` *The inspection*; the one call of the module's between-helper whose end is *Order of work*, from **You work in the clone** within `agents/inspector.md` *Job*.
   - `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`: `skills/commit-pr-convention/SKILL.md` *Branch names*; the text above it, through `section` of *The language is the repository's, and it says so in a file*, where the citation the case reads stands.
   - `tests/behaviour/test_the_rules_command_reads_each_rule_off_its_test.py`: `skills/settle/rule-changes.md` *A rule has one shape*.
   - `tests/behaviour/test_the_set_a_work_item_always_has.py`: `templates/records/sdd-plan.md` *Technical context*, *Judgments of the run* and *Overlap with the release*, through `section`; the heading that follows *Overlap with the release*, from the list of headings `lib/lines.py` gives, a parser's result.
   - `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`: `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*; `README.md` *What runs on your machine* and `README.ko.md` *내 컴퓨터에서 도는 것*.
   - `tests/behaviour/test_waiver_decided_at_start.py`: `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, in each case that cut it to the next `## ` and in the module's reader that cut it to the next heading; `skills/implement/routing-question.md` *Orchestrator: the two language keys*.
   - `tests/behaviour/test_whether_a_line_is_live_is_asked_by_what_the_line_does.py`: the statement of `docs/checks/the-fold.md` from its bold opening, from the lead within *The fold, and what tells it from a deletion*, up to the next bold line.

   Each of these reads through `section`, unless the entry says otherwise.
4. **The cuts under `tests/skills/` and `tests/github/`, of a document or of Markdown a program composes:**
   - `tests/skills/test_chain_check.py`: `agents/proofer.md` from step 7 to *Never*, from step 7 within *Order of work*; `skills/code-review/SKILL.md` *The record*, which the case cut from a prefix of the heading to the end of the file, through `section`; the composed round record's text above `## Findings`, through `opening` of the record's title.
   - `tests/skills/test_payload_meter.py`: the rendered payload's text above `## probe`, which holds the session's table, through `section` of `## session`. The assertion that the hook's row stands above `## probe` is an order of two strings and stays.
   - `tests/skills/test_pr_body.py`: the module's reader of a composed body's section, from a heading line to the next `## ` line or the fold, reads through `section`, keeps its stop at the fold's lines, and keeps the heading line first in what it returns, so that each caller's expected list holds as written.
   - `tests/github/test_publish_release_note.py`: `docs/releasing/release-checklist.md` *The release pull request*, which ran to the end of the file, through `section`; the module's reader of the `- ` lines under a heading of the composed note reads through `section` and keeps its stop at `<details>`.
   - `tests/github/test_release_report.py`: the printed release table above `### Test files against <tag>`, in the module's reader of its rows and in the case that reads the table, through `section` of `### Against <tag>`.
5. **The issue's sample search prints nothing over `tests/`** once the build ends (U1).
6. **The cases where the shared helper gives other text than the inline cut** (G5). The pull request names each, with the reason it still holds its fact (U4):
   - `tests/behaviour/test_the_inspector_inspects.py`, `docs/forms/the-inspection.md` *The inspection*: the cut ran to the end of the file, through *The three states*. Both phrases the case pins stand in the section (executed, G5).
   - `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`, the text above *Branch names*: the cut held every section above it, and the case now reads the one section that holds the citation it pins (executed, G5).
   - `tests/text/test_a_segment_feeds_the_flow_log.py` and `tests/text/test_broad_gate_rule.py`, the opening of `skills/verify/SKILL.md` and of `skills/code-review/SKILL.md`: the cut held the front matter and the title line, and `opening` gives the text under the title. The phrase each case pins stands there (executed, G5).
   - The cuts that kept the heading line, since `section` and `opening` leave it out. The tracer's *Order of work* in `tests/text/test_a_moved_rule_leaves_its_definition.py` was asserted to begin with the heading's words and then step 1's; it now begins with step 1's, the same fact. G5 compared bodies, not each pinned phrase against the heading line, so a case among these whose pin only the heading line held is the build's to name (`frame/plan.md` L1).
   - `tests/skills/test_chain_check.py`, `tests/skills/test_payload_meter.py` and `tests/github/test_release_report.py`: the text no longer holds the title line, or the heading line above the table. Each case reads table rows or table cells, and neither line is one.

**Out.** Each of these splits text at a heading for something other than reading a section's text, and stays as it is (`frame/plan.md` A9):

- **The order of two strings**, with no span read, such as in `tests/skills/test_pr_body.py`, `tests/skills/test_payload_meter.py`, `tests/github/test_release_report.py`, `tests/github/test_publish_release_note.py`, `tests/skills/test_settle.py`, `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py` and `tests/behaviour/test_first_setup_asks_once.py`.
- **A heading's line number** in a fixture or an output, in `tests/skills/test_pr_body.py`, `tests/skills/test_rule_changes.py` and `tests/skills/test_chain_check.py`.
- **A list of the headings that stand**, read for their order or presence: in `tests/behaviour/test_waiver_decided_at_start.py` around *A small change*, `tests/text/test_review_axes.py` around the fix pass's class heading, `tests/text/test_a_language_section_of_writing_style_opens_alone.py`, `tests/behaviour/test_unverified_rows_close.py`, `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py`, `tests/github/test_publish_release_note.py` and `tests/skills/test_session_cost.py`.
- **A reader of a document's outline by a heading pattern**, whose subject is the outline: `tests/behaviour/test_a_section_marked_for_one_role_reaches_only_that_role.py`, `tests/behaviour/test_both_editions_carry_the_same_folds.py`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, whose cases test the contract's `## <N>` numbering, and `tests/text/test_every_agent_reads_the_contract.py`, whose cases test each definition's shape. `section` takes one heading named whole and cannot give a map of every heading.
- **Spans of a composed body moved or removed to build a stale body**, in `tests/skills/test_pr_body.py`.
- **Text that is not Markdown**: `agentic settle`'s dry-run labels in `tests/skills/test_settle.py`, the `==> <path>` heads of `tests/skills/test_range_read.py`, the comment lines of a workflow file in `tests/behaviour/test_first_setup_asks_once.py`, and hook commands split at ` || `.
- **A paragraph or a rule cut at a blank line, a bold lead, a step's number or a `check:` line**, whose start and end are no heading, as across `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_waiver_decided_at_start.py` and `tests/behaviour/test_the_inspector_inspects.py`.
- **`evals/`**, which stands outside `tests/`, where the issue bounds the class.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| U1. No case cuts a section by hand | Given the built tree, when the issue's sample search runs over `tests/`, then it prints nothing, and each member *Scope* items 2 to 4 list reads through `section`, `opening` or `lib/lines.py`'s headings | The search in phase 3's *Verified by* cell; the round reads the diff against *Scope* items 2 to 4 for the members no spelling finds (G3) |
| U2. Each case keeps its assertion | Given the built tree, when each rewritten case runs over the tree's documents and the programs' output, then it passes, and asserts each fact it asserted before | The `bin/test` command of each phase's *Verified by* cell; the round reads each changed assertion against *Scope* item 6 |
| U3. `opening` reads headings as `section` does | Given a text whose heading also stands in a fence above it, with a subsection under it, when a case asks `opening` for that heading, then it returns the lines under the live heading up to the subsection; and given a text that holds the heading nowhere, or twice, then the case fails naming the heading | `bin/test tests/test_conftest.py -q`, each case seen red with only the guard it names removed |
| U4. The pull request names each case whose text changed | Given the pull request body, then it names each case of *Scope* item 6 and each case a phase record adds under the row L1 of `frame/plan.md`, with why it still holds its fact | The orchestrator's `pr.md`; the inspector reads it against this design and the phase records |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `tests/conftest.py` defines `opening(text, heading)`. HEADING is a heading line written whole as the text spells it, at any level. It returns the lines of TEXT after that heading line, up to the next heading of any level, or to the end, joined with a newline, the heading line left out. It finds the heading as `section` does (G4): a heading line inside a fence neither opens nor ends it, and a longer heading that begins with the same words is another heading. It fails the case naming HEADING where TEXT holds it nowhere or more than once. `section` keeps its signature and its result. | The cases of phases 1 and 3 that read a section's text above its first subheading or a document's opening (*Scope* items 2 and 4); `tests/test_conftest.py` |

## Rule changes

- nothing
  why: the work changes test cases and a test helper, and no rule of the policy root states how a case reads a section.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The module's own section reader, a regex that stopped at the next `## ` | `tests/text/test_a_release_milestone_names_the_release.py#section` | `tests/conftest.py#section`, which its cases call (*Scope* item 2) |

Framed 2026-12-04 by framer, before the build.
