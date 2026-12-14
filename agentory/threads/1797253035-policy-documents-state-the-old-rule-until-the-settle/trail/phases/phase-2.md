# Phase 2: 1797253035-policy-documents-state-the-old-rule-until-the-settle

## What this phase found

The frame held as its correction rows leave it, and none stand. Rows A1 to A6, A12 and A13 of `frame/design.md` *User scenarios & acceptance* were built as written, with H1's line named by step 4 of `skills/settle/SKILL.md`.

**How the build wrote this work's own operations, judged against `frame/design.md` *Scope* item 5 and row D5 of `frame/plan.md` *Alternatives considered*.** A probe in `<scratch>`, the crafter's scratch directory of contract rule 17, parsed `frame/design.md` with `skills/settle/scripts/rule_changes.py#parse` and placed each operation with `rule_changes.py#apply_op` over the documents of `docs/`, the operations in the order the design lists them. The parse returned no error and no line not read, and each `from` was found once in its section. Each `to` is one line, so the build then re-wrapped each paragraph the probe changed to 88 display columns, which `tests/behaviour/test_docs_line_wrap.py` holds. The re-wrap changes more lines of a paragraph than the operation's own text, as `frame/design.md` G13 says it would. No operation could not be kept as stated.

**Choices the build took from a `left to the build` row, each judged against the row it names.**

- Row D12, the other places that state the settle as the writer of a design's operations. The build ran the search of G10 again and one with the spellings `settle writes`, `settle places`, `written at the settle`, `reach the policy root` and `policy root only`, over the tree outside `agentory/threads`, `tests`, `docs/experiments` and `evals`. It is a sample, since the fact has no one spelling. It found no place beyond *Scope* items 1 to 4 and `## Rule changes` that states the settle as the writer of a `to`. It read and left these: the `settled` docstring of `skills/code-review/scripts/chain_check.py`, which says the settling session writes each section in its own words and holds; the comment of `rule_changes.py#copies` on the words `--draft` places around a `to`, which holds; the docstrings of `rules.py` and `rule_changes.py` on a pending `remove`, which hold while no build has written the `remove` (`frame/design.md` G10); and the rows of `docs/running/what-a-script-gates.md` and `docs/layout/the-record-layout.md`, which G10 names as holding. The proofer of the round reads this list against the tree.
- Row D13, the existing cases that pin a sentence *Scope* items 1 to 4 rewrite. The build ran the files that name a text the phase changed (the files `git grep -l` lists for those paths under `tests/`) and found four, all in `tests/skills/test_chain_check.py`, the cases of `Test_check_lines_in`: they pin `CHECK_LINE_SAYS`, the refusal's message. Their constant and two docstrings now say the build writes the `to`, and the message of `chain_check.py` says the same (row A12). The wrap check, the check that no passage stands in two files and the cases of `tests/skills/test_settle.py` failed at the first draft of the text and were met by rewriting the text, not the cases.
- Where a sentence the build wrote repeated a run of 15 words of another file, `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused it. The `docs/` row of `skills/implement/SKILL.md` *Document layout* said what the first operation of `frame/design.md` says in the words that operation gives, so the row now says that the settle leaves a section as it stands where it states the decision. The `Policy root` row of `skills/config/SKILL.md` and its row in `templates/setup/config.md` shared a run, so the first says that a work item's build and the settle write the documents, in words the second does not use.

**Gaps of the frame filled.** None. Where the frame names a sentence, the text states it; where it names a place, the place holds it.

**The sentence step 4 adds beyond rows A5 and A6, and why.** `frame/design.md` row A6 has step 4 say the settling session leaves a section that states the group's latest decision and writes one where an operation was not written or the code has moved past it. Phase 1's record says the draft's `already written` line can name an operation whose `to` stands only as words another sentence also holds. Step 4 therefore also says that such a line hides an operation no build wrote and that the session reads that line's section for the rule and not for the words. This follows `skills/settle/draft.md`, which phase 1 wrote, and the proofer reads it against that guide.

**Statements HEAD contradicts.** None in `routing.md` or in a frame line the builder does not write. `skills/settle/SKILL.md` step 4 and `skills/settle/scripts/settle.py`'s heading for the dry run, which phase 1 noted as differing for a span, now say the same.

**seen red.** The three cases added to `tests/text/test_settle_reads_before_it_removes.py` read `skills/implement/SKILL.md`, `skills/settle/rule-changes.md` and `skills/settle/SKILL.md` at HEAD and fail against the three files of the commit before this phase:

```
bin/agentic red --from 84cdd5426 --tests "bin/test tests/text/test_settle_reads_before_it_removes.py -q -p no:cacheprovider -k 'build_writes or korean_editions or reads_each_section'" skills/implement/SKILL.md skills/settle/SKILL.md skills/settle/rule-changes.md
agentic red: red (exit 1 with the paths as 84cdd5426 holds them, exit 0 at HEAD 7b77b0570; 0 of 3 paths did not stand at 84cdd5426, and 0 files of HEAD's were taken out; 13.1s)
```

The refusal's message of row A12, pinned by the four cases of `Test_check_lines_in`, fails against the old `chain_check.py`:

```
bin/agentic red --from 84cdd5426 --tests "bin/test tests/skills/test_chain_check.py -q -p no:cacheprovider -k Test_check_lines_in" skills/code-review/scripts/chain_check.py
agentic red: red (exit 1 with the paths as 84cdd5426 holds them, exit 0 at HEAD 7b77b0570; 0 of 1 paths did not stand at 84cdd5426, and 0 files of HEAD's were taken out; 10.4s)
```

The first run of the first command at `7b77b0570` read a case that also asserted the old reason, "for the settle, so that work items running side by side", absent from the row. That assertion was never shown red on its own, so the next commit took it out, and the three cases stand as the runs above read them.

**Mutation.** None. The phase adds no unit that adds behaviour: it rewrites the text of documents, the message of one refusal and the docstrings of two modules, and the new cases read text. `agentic red` is each new case's seen-red run.

**Suites run, each executed**, at the tree `7b77b0570` holds:

```
bin/test tests/skills/test_chain_check.py tests/skills/test_settle.py tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_this_repository_passes_its_own_checks.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py tests/skills/test_rule_changes.py tests/skills/test_rules.py tests/behaviour/test_first_setup_asks_once.py tests/text/test_settle_reads_before_it_removes.py -q -p no:cacheprovider
1091 passed, 1 warning in 43.43s
```

The cell's set, with the two files `test_rules.py` and `test_first_setup_asks_once.py` that name the files the phase changes. The warning is `test_every_near_miss_in_the_tree_is_reported` naming `skills/code-review/SKILL.md:499`, a file this phase does not change. The files under `tests/` that name a document the phase changed (the same `git grep -l`, 50 files) ran in one command at that tree: `2603 passed, 22 skipped`. The one file changed after it, `tests/text/test_settle_reads_before_it_removes.py`, ran again at `6599bf4c6`: `17 passed`. `uvx ruff check` and `uvx ruff format --check` on `skills/code-review/scripts/chain_check.py`, `skills/settle/scripts/rules.py`, `tests/skills/test_chain_check.py` and `tests/text/test_settle_reads_before_it_removes.py` passed. The cell's set names no file under `tests/` the phase had to run in a suite it does not name.

**The run on the real path.** `bin/agentic settle --released-at HEAD` in this worktree at `6599bf4c6` exited 0 and printed a line for each of this design's operations. Each of the 13 ends `from not found, to found`, where the `from` is the text the operation took out and the `to` stands in its section. The lines are the design's coordinates `frame/design.md:152` to `:207`. That is row A13. The cases that read `skills/implement/SKILL.md`, `skills/settle/rule-changes.md` and `skills/settle/SKILL.md` are the reading that holds the rule before the merge.

**What the build did not take, and who takes it.** The first build of a work item whose design holds an operation, under the release that carries this work, is the first run of the rule by a builder. Its builder takes it, and its round reads the diff against the operations. `gaps.md` `## Not verified` names it.
