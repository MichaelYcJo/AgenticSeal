# Review round 2: 1796347831-cases-read-a-section-through-the-shared-helper

```iadd
target: d8f40083d, fixes 5d9e9e7e6..d8f40083d
```

## Findings

This round opens no finding.

The round read the whole range `5d9e9e7e6..d8f40083d`. That is the round 1 record (`2efe74bd2`), the framer's fold (`02e716d04`), the fix (`f5992b10e`) and the close (`d8f40083d`). Every hunk of the fix was read, the three that follow `tests/behaviour/test_chain_hooks_hardening.py` among them: `tests/skills/test_chain_check.py:6795-6801`, `tests/test_conftest.py:295-302` and `tests/text/test_the_rules_have_one_owner.py:44` and `:910-922`. The fix adds no test function, so no new case is read against its group.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: claimed, both cuts read through the helper as the paste-ready fix had them. Found: `tests/behaviour/test_chain_hooks_hardening.py:206` reads the title paragraph from `opening(f.read(), "# agentic")`. `network_passage` at `:468-478` reads `section(read(path), heading)` and returns the text from the sentence to the end of that section. The case at `:481-501` names `## What runs on your machine` and `## 내 컴퓨터에서 도는 것`. Both names are imported at `:23`. The module passes (executed, the narrow run in `## Probes`).

The class was searched again. Round 1's evidence search over `tests/behaviour/*.py` no longer prints either line. What it prints is fixtures, heading lists and orders that *Scope* **Out** keeps, key splits at `#`, comment lines of shell text, a docstring, and `tests/behaviour/test_the_set_a_work_item_always_has.py:124`, which reads a heading list from `lib/lines.py`. The same call spellings over all of `tests/*.py` add only orders, line numbers and composed-body spans that *Scope* **Out** keeps. A search for a bare `"\n#"` stop and one for `.index("# ` of a title line print nothing (executed, `## Probes`). These searches are a sample over spellings (contract rule 12). `gaps.md` `## Not done` now says that of the listing, and so does `frame/design.md` G3.

The fix replaced how two cuts decide where they end, and the close's `answer:` does not list what the replaced lines handled. This round made that list from the replaced lines:

- `network_passage`, old end `text.find("\n#", at.start())`. (a) It stopped at any line that opens with `#` and is no live heading, such as a comment inside a fence. That stop is dropped, and it is the defect finding 1 named. (b) It stopped at a live heading of level 1 or 2 after the sentence. That stop is kept by `section`'s end. `tests/test_conftest.py::Test_section::test_refuses_to_run_past_a_heading_above_its_level` holds it. In each README that heading is the next `##` heading, `## Commands` at `README.md:451`, whose table the docstring names as the reason for the scope. (c) It stopped at a live heading of level 3 to 6 inside the section. That stop is dropped, and the read now runs on to the section's end. The fold decided this: the *Scope* paragraph opening **In.** says a cut that started at a lead reads from that lead within the section's text, and *Scope* item 3 reads the passage "from that sentence within each section". `Test_section::test_accepts_a_deeper_heading_as_part_of_the_body` holds the helper's side of it. (d) Where no `#` line followed, it ran to the end of the file. Now it runs to the section's end, which is (b).
- The title paragraph, old cut `lines[lines.index("# agentic") + 1 :]`. (a) It took the first line equal to `# agentic`, even inside a fence. That is dropped, and it is the defect. (b) It ran to the end of the file before the paragraph was cut at its first blank line. `opening` now stops at the next heading. The result differs only where no blank line separates the paragraph from the next heading. There the old cut joined the heading line into the paragraph and failed the equality. The new read finds no blank line, so `under.index("", 1)` raises and the case fails too. (c) A missing title raised `ValueError`. Now the case fails naming the heading.

Each item is the finding's defect, a decision of the fold, or held by an existing case. A fix pass for the missing list would change no line, so the round opens no finding for it. The `## Not judged` row below puts that reading to the orchestrator.

The probe compared the old ends with the new ones over the tree's READMEs. Both editions give the same passage, and no subheading and no line opening with `#` stands between the sentence and the section's end. The title paragraph is the old cut's (executed, `## Probes`). So no case shows the new end of `network_passage` differing from the old one. The two ends differ only on inputs (a) and (c) above. Input (a) is the defect. Input (c) widens the read inside the same section and still keeps out the commands table. The positive pins of the case, `place in passage`, hold the same fact on that wider read.

```iadd
confirms: round-1#2
```
What holds: claimed, each of the two cases asserts the heading after the one `opening` was asked for. Found: `tests/skills/test_chain_check.py:6799-6800` lists the headings through `reader.headings(reader.readable(text))` and asserts `titles[1] == chain.FINDINGS_HEADING`. `the_order()` at `tests/text/test_the_rules_have_one_owner.py:910-922` asserts that the heading after `## Orchestrator: the order inside a ticket` is `### The frame is read against the issue at the spawn`, through the module's new `LINES` loader at `:44`. The callers' absence assertions at `:1013` and `:2177-2192` all read `the_order()`. The round saw both guards red in its clone, each with only the condition it names (executed, `## Probes`). With `## Extra` and a table inserted above `## Findings` in `templates/records/sdd-round.md`, the template case failed at `assert '## Extra' == '## Findings'`. With `### Inserted` placed just above `### The frame is read against the issue at the spawn` in `skills/implement/orchestration.md`, `test_a_decision_after_the_frame_is_folded_into_it` failed at `the_order()`'s assertion. In each run the failing line was the new assertion. Both files were restored with the Edit tool.

The class is every caller of `opening` that asserts a phrase is absent from what it reads. The callers were listed with `git grep -n -E 'opening(_of)?\(' -- tests/`, which finds each call by the helper's name. Beside the two above, they are `tests/behaviour/test_chain_hooks_hardening.py:206` and `:350`, `tests/text/test_a_moved_rule_leaves_its_definition.py:707`, `tests/text/test_a_segment_feeds_the_flow_log.py:93`, `tests/text/test_broad_gate_rule.py:236` and `tests/text/test_the_rules_have_one_owner.py:2013` (the `opening` of `tests/github/test_release_milestone.py` is a local function of that module). Each asserts phrases that stand in the text, or an equality, and no absence (read). So a heading inserted above the one the old cut named fails each of them loudly. The rule of the *Scope* paragraph opening **In.** is met by every caller it reaches. That also answers round 1's last `## Not judged` row. A level-4 heading added inside the order now fails `the_order()`'s assertion. Inside the verifying-round text at `:2013`, the positive pin fails wherever it falls below the new heading.

```iadd
confirms: round-1#3
```
What holds: `bin/agentic layout --pairs` prints seven pairs under `tests/test_conftest.py::Test_opening` (executed). The class docstring at `tests/test_conftest.py:296-302` names the four texts the accepting cases differ by and the two texts of the refusing pair. That covers each of the seven pairs, in the form `Test_section`'s docstring uses. `bin/agentic layout --check` exits 0 (executed). Whether a class docstring states the input a pair differs by is a reader's judgment, as `CONTRIBUTING.md` *The test layout* gives it, and no script reads it. So the close is confirmed by reading, and no case was owed. The docstring calls `test_refuses_to_end_at_a_heading_quoted_in_a_fence` an accepting case, as its body is. Its name says "refuses", and the docstring finds it by its text, "a fenced heading line inside the body". This is a name read only by whoever next edits the class, and it is no finding.

What matched: the fold leaves no sentence of the frame that the fix contradicts. The round read `frame/design.md` and `frame/plan.md` whole at the target and searched them for the earlier wording (executed: `git grep -n -i -E 'network_passage|# agentic|whole over|is whole|chain_hooks|composed round|record.s title|FINDINGS|positive'` over the frame, `gaps.md`, `changelog.md` and `routing.md`). G3 calls its listing a sample. *Scope* item 3 names both cuts of `tests/behaviour/test_chain_hooks_hardening.py` and the reads the fix took. *Scope* item 4 names `templates/records/sdd-round.md` read whole. H1's *Read by* names phases 1, 2 and 3. A2 weighs an inserted heading. Phase 2 stands on H1. The changelog's sentences hold at the target: the title paragraph is one of the cases that read "a document's text under its title" through `opening`.

What matched: *Scope* item 3 says both README cuts give the same text as the old ones. This round's probe gives the same result at the target, so neither cut is a row of *Scope* item 6.

What matched: the issue's sample search prints nothing over `tests/*.py` at the target (executed, exit 1), which is *Scope* item 5. The four changed modules pass `uvx ruff check` and `uvx ruff format --check` (executed).

What matched: carried from round 1 and not established again: the H1 word-for-word match at `tests/conftest.py`, which the fix did not touch, and the placement of `opening` beside `section` (`frame/plan.md` A5). Round 1's verdicts on phases 1 to 3 outside the fix diff were not reviewed again, since this round stays inside the fix diff. `agentory/parity.json` is absent, so no parity comparison was owed. `agentory/config.json` has no `File length` key.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the ruff lint, the ruff format check and the full suite over the tree at the target. This round ran the four modules the fix changed, under contract rule 2. | `gaps.md` `## Not verified` | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| Whether the missing list in the close of round-1#1 is owed as a finding. `skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class* calls a list the `answer:` lacks a finding. This round made the list itself under `## Confirmations` and found every item covered by the defect, a decision of the fold or an existing case. It opened no finding, since a fix pass would change no line. | `trail/rounds/round-1.md`, the close of finding 1 | the orchestrator |
| Cuts of a section in spellings this round's searches do not reach, such as a loop that compares a line with a heading held in a name. The searches are a sample over spellings. | `tests/` | the inspector, with `gaps.md` `## Not done` |
| Carried from round 1: whether the rewrites of phases 1 and 3 touched only commits that had not been pushed. The fix range is linear on `5d9e9e7e6` (executed, `git merge-base --is-ancestor`), so it rewrote nothing. | `5d9e9e7e6` | the orchestrator, from its push log |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/test_conftest.py tests/behaviour/test_chain_hooks_hardening.py tests/skills/test_chain_check.py tests/text/test_the_rules_have_one_owner.py -q` (in the round's clone at the target) | 491 passed |
| `bin/test tests/test_tmp_round2_probe.py -q` (in the round's clone) | 3 passed. In `README.md` and `README.ko.md`, the old `find("\n#")` passage equals the passage from the sentence to the end of `section`, folded. No subheading and no line opening with `#` stands after the sentence in either section. The `README.md` title paragraph from the old `lines.index("# agentic") + 1` cut equals the one from `opening`. |
| The two guarded cases, `bin/test` on `test_the_template_is_the_record_the_check_reads` and `test_a_decision_after_the_frame_is_folded_into_it`, with `## Extra` and a table inserted above `## Findings` in the template and `### Inserted` placed above the order's subsection, then both files restored | 2 failed, each at its new assertion: `assert '## Extra' == '## Findings'` and `assert '### Inserted' == '### The frame ... at the spawn'` |
| `git grep -n -E '(index\|find\|split\|partition)\(f?"\\?n?#\|\\n##\|\(\?=\^#\|startswith\("#' -- 'tests/behaviour/*.py'` (round 1's evidence search) | neither line of finding 1, and the kept items named under `## Confirmations` |
| `git grep -n -E '(index\|find\|rfind\|split\|partition)\(f?"\\?n?#' -- 'tests/*.py'`, `git grep -n -F '"\n#"' -- 'tests/*.py'` and `git grep -n -E '\.index\(f?"# ' -- 'tests/*.py'` | the first prints orders, line numbers, composed-body spans and key splits that *Scope* **Out** keeps; the other two print nothing |
| `bin/agentic layout --pairs` and `bin/agentic layout --check` | 7 pairs under `Test_opening`, 3 under `Test_section`; the check exits 0 |
| `uvx ruff check` and `uvx ruff format --check` over the four changed modules | All checks passed; 4 files already formatted |
