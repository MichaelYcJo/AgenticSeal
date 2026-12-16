# Phase 2: 1797320447-the-pr-path-has-no-lanes

## What this phase found

**The frame holds for this phase** (the plan holds no correction row). Read against HEAD: `pr_body.py` composes its sections from `read_item`'s mapping and refuses a copied line through the `(rel, line)` source of each pair (G9), so a section whose lines carry that source meets every refusal with no new code, and `--check` and `--records` compose it through `_unfolded` as the write form does (G4).

**Choices taken from `left to the build` rows.** The heading of the body's section is `## User flow`, and its fixed line is `FLOW_FROM`: "Drawn by the builder from the code at HEAD after the last round, and read by the inspector against the tree and the issue: every line of `user-flow.md` after its title." The template's placeholder words are `<work item>` in the title and `<a step the user takes or a result the user sees>` in the one node, and the design template's `## User flow` holds one placeholder paragraph. Where the row on further places that state the work item's files applies, `skills/implement/SKILL.md` *3. The SDD file set* gained the row of `user-flow.md` (*Scope* item 3).

**Gaps of the frame filled.**

- *The record templates' count.* `tests/text/test_a_record_carries_no_comment.py#test_the_record_templates_are_found` pins the number of templates at nine, so the new template made it fail. The number is now ten. Who reads it: the proofer.
- *A file that holds no line after its title.* H4 copies every line after the first. Where there is none, `_flow` writes no section, as a work item with no file. Who reads it: the proofer.
- *No check of the title line.* H2 says the first line is `# User flow: <work item>`, and no script reads it: the section copies from the second line whatever the first says, as the design's own title is copied by no body section. Who reads it: the inspector, in phase 3's text.

**What the next phase needs.** The body's section stands in `_unfolded`'s list after the path's section with the place `AFTER_SHOTS`, and its folded form is its whole form, so `_folded` never shortens it; the case `test_never_folds_the_flow_where_the_body_passes_the_limit` pins that on the section's two forms, since a body long enough to fold the section itself would need every other section folded first. Phase 3's texts cite the section by its heading `## User flow`, the same words as the design's section of H3, which no body copies.

**Seen red.** Five cases of `Test_main` in `tests/skills/test_pr_body.py` hold the section: `test_accepts_every_line_after_the_title_in_a_section_of_its_own`, `test_accepts_a_work_item_with_no_flow_as_a_body_with_no_section`, and the three of `test_refuses_a_line_that_would_break_the_body_at_its_line_of_the_file`. Each is seen red against `pr_body.py` as `b466b3ce` holds it, which has no section. The case of the absent file fails there on the constant it names, so its guard is shown by a mutant below, and the case of the folded form is shown by one.

```
bin/agentic red --from b466b3ce --tests "bin/test tests/skills/test_pr_body.py -q -p no:cacheprovider -k 'user_flow or after_the_title or no_flow or break_the_body_at_its_line'" skills/code-review/scripts/pr_body.py
agentic red: red (exit 1 with the paths as b466b3ce holds them, exit 0 at HEAD 544e2542; 0 of 1 paths did not stand at b466b3ce, and 0 files of HEAD's were taken out; 2.7s)
```

**Mutation claims.** Five breaks of the unit `_flow` and its row in `_unfolded` and `read_item` of `skills/code-review/scripts/pr_body.py`, with the cases of `tests/skills/test_pr_body.py`: the section written where the file is absent (caught by `test_accepts_a_work_item_with_no_flow_as_a_body_with_no_section`), the title copied, the file left out of `read_item`, and the section standing above the fold's place. The fifth, the section's folded form holding its heading alone, first survived the case that compared the body; the case now compares the two forms and is red against it, in a call of its own.

```
bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '    if USER_FLOW not in texts:
        return []' '    if USER_FLOW not in texts:
        return [_fixed(FLOW_HEADING)]' --replace <the four others> --tests "bin/test tests/skills/test_pr_body.py -x -q -p no:cacheprovider" --out <scratch>/mutants
agentic mutate: 5 mutants, 4 red, 1 SURVIVED, 0 with no verdict (38.6s)
bin/agentic mutate skills/code-review/scripts/pr_body.py --replace 'sections.append((FLOW_HEADING, _laid(blocks), _laid(blocks), AFTER_SHOTS))' 'sections.append((FLOW_HEADING, _laid(blocks), _laid(blocks[:1]), AFTER_SHOTS))' --tests "bin/test tests/skills/test_pr_body.py -x -q -p no:cacheprovider" --out <scratch>/mutants3
1 failed, 105 passed in 4.46s
```

`<scratch>` is the crafter's scratch directory for this phase. The seam of the section with `read_item` and `_unfolded` is among the breaks above; no other seam of the diff is touched.

**Suites,** at `addbf99c`:

```
bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py -q
623 passed in 19.20s
bin/test tests/text tests/behaviour -q
1439 passed, 24 skipped, 1 warning in 13.05s
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
exit 0
```

The broad gate was not run, as contract rule 2 states.

**The run on the real path.** For S6 and S7, the case `test_accepts_every_line_after_the_title_in_a_section_of_its_own` reads `templates/records/sdd-user-flow.md` in the tree, fills its two placeholders, and composes the body with `PR.main`, then checks it with `--check`; its exit codes are 0 and, for a changed line, 1 naming `user-flow.md:5`. The issue's third *Done when* item, a body of this work item that carries the drawing, is phase 3's run (a).
