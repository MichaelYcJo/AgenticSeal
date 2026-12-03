# Phase 2: 1796282373-each-agent-text-carries-what-its-step-acts-on

## What this phase found

**The frame holds for this phase.** Judged against `frame/design.md` *Scope* items 3, 4, 9 and 10, H2 and H5, read at `772583a2d` and checked against the tree before the first edit. The three rules and the sentence of step 7 stood in `agents/proofer.md` as the frame names them, `skills/code-review/orchestration.md` held the one citation of the merge rule's lead, and the one case that read it was `tests/behaviour/test_the_proofer_reads_a_merge_round.py`. No `chosen` row and no handover was left unkept, so the phase records no *no* of the frame.

**Moved whole, and shown whole.** A script flowed the whitespace of `agents/proofer.md` at `c43a7b8f6^` and looked for the span of each moved rule in the new files (executed). The two `File length` rules stand in `skills/code-review/file-length.md` word for word. The merge rule stands in `skills/code-review/merge-round.md` with one difference, the reference H2 allows: "the rule opening **A round reads the records a later step acts on**" now reads "the rule of `agents/proofer.md` opening **A round reads the records a later step acts on**". Judged against `frame/design.md` A18 and H2.

**Choices from `left to the build` row A23.** The words of each sentence that sends the proofer to a file, each file's title and opening paragraph, and the placement of the sentence in the verifying round's rule.
- The verifying round's rule ends: "Where the round's range holds a merge of the base, open `skills/code-review/merge-round.md` before you review, and review as it states." Step 7 ends: "Where the run prints one, open `skills/code-review/file-length.md` and weigh it as that file states." Each names the path and the condition (A1). The first commit passed `tests/text/test_no_passage_is_pasted_into_a_second_file.py` with the files tracked, which phase 1 found it reads only tracked files, so the pointers were worded apart from the moved text before the first commit.
- Each file opens with a paragraph naming the proofer and the place of the definition that opens it (H5). `skills/code-review/file-length.md` also cites `templates/setup/config.md` *File length* for what the key holds, and `skills/code-review/merge-round.md` cites `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* for who spawns such a round. No issue number stands in either file (G13).
- Who reads these: the proofer of the round after this phase, against H2 and H5.

**Cases written test-first, and seen red.** Three new cases in `tests/text/test_a_moved_rule_leaves_its_definition.py`: the three leads stand in the new file and not in the definition; the verifying round's rule and step 7 name the file's path and the condition; each file opens by naming its reader and the place. Run against the tree at `772583a2d` with the cases added and the files absent: 3 failed (executed). The first fails at the assertion that the lead is not in the definition, which is the guard it names. The other two fail at the missing path, since the file did not stand. Three cases re-pointed to the file that holds the words, with their docstrings (R13): `test_the_proofer_judges_each_file_grown_past_the_guide` and `test_the_proofer_finds_each_refusal_of_the_key_and_each_exception_nobody_decided` in `tests/text/test_review_axes.py` now read `skills/code-review/file-length.md`, `test_step_seven_sends_each_line_on_the_key_to_the_rules_that_weigh_it` there holds the path and the condition in step 7 in place of the two italic citations, and `tests/behaviour/test_the_proofer_reads_a_merge_round.py` reads `skills/code-review/merge-round.md`. The re-pointed cases were not shown red: each is a move of an existing pin, held by the first new case through the mutation below.

**Mutation over the units that add behaviour.** The units are the sentence of the verifying round's rule, step 7's sentence and the two files' openings. `bin/agentic mutate agents/proofer.md` with three `--replace` pairs (the condition "holds a merge of the base" to "is read", "Where the run prints one" to "Always", and the merge file's path to `skills/code-review/orchestration.md`), `--tests` over the new cases and `tests/text/test_review_axes.py`: 3 mutants, 3 red, 0 survived. `bin/agentic mutate skills/code-review/merge-round.md` with the opening's "The proofer opens this file" and the lead's "a merge of the base reviews" changed: 2 mutants, 2 red. `bin/agentic mutate skills/code-review/file-length.md` with "at step 7 of" changed: red at `test_each_file_the_proofer_opens_names_its_reader_and_the_step`. `git status --short` showed nothing changed after each (executed). The moves add no behaviour and owe no mutation; the census below is their proof.

**Census of the units only moved.** The existing cases that prove the moved rules at their new place, run at `9ca832531`: `tests/text/test_review_axes.py`, `tests/behaviour/test_the_proofer_reads_a_merge_round.py`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py` (a citation of a lead stands; it read the new files only once they were tracked, and refused the citation in `skills/code-review/orchestration.md` before that), `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, `tests/text/test_the_rules_have_one_owner.py`.

**Runs, and which are not here.** Executed at `c43a7b8f6` and again at `9ca832531`:
- `bin/test tests/text tests/behaviour -q`: 1071 passed, 19 skipped, nothing failed, both times.
- `xargs bin/test -q < <list>` over the 24 files `git grep -l -e proofer -e merge-round -e file-length -e code-review -- tests ':!tests/text' ':!tests/behaviour'` lists: 2481 passed at both commits. Every file belongs to a suite `bin/test` runs, so no command the cell leaves out is named missing.
- `uvx ruff format` and `uvx ruff check` over the three changed test files: one reformatted, then clean. The repository-wide lint is the broad gate's.

**S1 for this phase, quoted.** The command of `frame/design.md` G1: `git archive 25c8efa25 agents skills` extracted under the phase 1 scratch directory, then `python3 .github/scripts/release_report.py --against 25c8efa25 --at <that extract> --root <a git clone --no-local at c43a7b8f6>`. The `preload` rows:

| Row | At `25c8efa25` | At `0ba3d9d9e` | At `c43a7b8f6` |
|---|---|---|---|
| crafter | 31,483 | 31,005 | 31,005 |
| inspector | 40,548 | 39,690 | 39,690 |
| tracer | 26,669 | 26,259 | 26,259 |
| proofer | 39,020 | 38,367 | 34,994 |
| framer | 47,628 | 52,832 | 52,832 |

The proofer's row reads fewer bytes than at the commit before the phase (-3,373) and than at `25c8efa25` (-4,026), which is this phase's cell. The commit after, `9ca832531`, rewraps one sentence of `skills/code-review/orchestration.md`, a file no row counts, and changes a comment of a case. The framer's row is phase 3's.

**Further places that cite or state what this phase moved (A24), by commands run at `c43a7b8f6`.** A sample: each search reads a spelling at a time.
- `git grep -n -e 'grew past the guide' -e 'a merge of the base reviews' -e 'exception nobody decided' -e 'rules below' -e 'File length' -- agents skills/code-review/SKILL.md skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md skills/verify/SKILL.md skills/verify/orchestration.md templates/records docs` printed the remaining mention in `agents/proofer.md` step 7 (the sentence this phase rewrote), the re-pointed citation in `skills/code-review/orchestration.md`, and `templates/records/sdd-round.md`'s `One subject:` line, which names the guide and no rule and stands.
- `git grep -n -e "merged tree" -e "merge's resolution" -- . ':!agentory/threads'` printed the two words in `skills/code-review/orchestration.md`, `skills/verify/SKILL.md`, the cases and the moved text; none cites the proofer's definition for the rule.
- `git grep -n -e 'proofer.md' -- tests` for step 7 found citations of step 7 in `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` and `tests/skills/test_chain_check.py`; step 7 keeps its number and still runs the chain check, so they stand.
Not reached: a citation in other words than these spellings. The round's read stands on the list.

**The account of the read (`skills/implement/SKILL.md` *The account of that read quotes its commands and describes no read in other words*).** The commit the read ran at is `9ca832531`, the last build commit.
```
bin/agentic range agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on --from 772583a2d --out <scratch>/phase-2/range2.txt
agentic range: 772583a2db76eaae98b30f924e9de8d8a3c25e9a..9ca832531dd1d12c9ae8f5e4c324db3056ca91df
wrote: <scratch>/phase-2/range2.txt, 806 lines
bytes: 97678 in the file, 29035 in its hunks, 68433 in its records
```
A first read at `c43a7b8f6` made a file of 804 lines with `bound: 40 lines, printed hunks cut at it: 0` and `not printed: .../changelog.md, absent`. `diff` of the two files, with the three header lines removed, showed only the index lines, the rewrapped hunk of `skills/code-review/orchestration.md` and the one comment line of the case. The read of that first file reached its last line in these commands: `sed -n 1,60p` for the first hunk, and `sed -n 60,523p range.txt | grep -E '^(==>|[+-][^+-])'` for the added and removed lines of every other hunk, which the first command's whole print of the first hunk shows has no context the filter dropped that a statement depends on. Lines 524 to 804 hold `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md` and `gaps.md` whole at HEAD, which the builder read whole with the `Read` tool at the start of the phase; this phase writes `gaps.md` and the Status cell afterward, and re-reads each below. No hunk was cut by the bound.

Each statement the read leaves standing: the frame's *Phases* row 2 and its cells hold at `9ca832531`, except that its Status cell, which this phase fills, was empty. `frame/design.md` *Scope* item 4 says step 7 "says that the proofer opens that file where the run prints one", which HEAD agrees with. H2 says each file "differs ... only by a reference to 'the rule opening' or to a rule 'below' written as `agents/proofer.md` and that rule's lead"; the merge file differs by one such reference, and the opening paragraph each file begins with is the A23 choice above. `gaps.md` stated that the proofer's row was phase 2's; this phase rewrote that row and the *Not done* sentence that said so.

**A gap of the frame, filled.** None found.

**Left for phase 3.** `agents/framer.md` and `skills/implement/fold-and-reframe.md` are unchanged in this range. No contradiction between two sentences was found beyond those the frame names.
