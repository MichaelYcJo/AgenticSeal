# Phase 1: 1797253035-policy-documents-state-the-old-rule-until-the-settle

## What this phase found

The frame held as its correction rows leave it (none stand). Rows A7 to A11 and H1 of `frame/design.md` *User scenarios & acceptance* were built as written.

**Choices the build took, each judged against `frame/design.md` rows A7 to A11, H1 and `frame/plan.md` rows D8 and D10.**

- The reading of whether a `to` stands is one function, `reading` in `skills/settle/scripts/settle.py`. `facts`, which the dry run calls over the working tree, now calls it, and `draft` calls it over the text the earlier operations left in memory. Row D10 gives the ground: one question asked of one document has one reading, so the dry run's `to found` and the draft's `already written` cannot differ for one operation.
- The test needs no clause for `remove`. A `remove` has no `to`, `reading` gives no `to` entry for it, and the draft applies it as before. Row A9 holds without a branch of its own.
- The count line reads `placed P of N operations in docs/, W already written`, with the number written given on every run, zero included, so a reader finds the field in one place. Five existing cases pinned the line without the clause and now pin it with it.
- The dry run's group heading (`GROUPS_HEADING`), the module docstring and the `--draft` help of `settle.py` state who writes a section as row A6 gives it. This is the `settle.py` part of *Scope* item 4, which `frame/plan.md` *Phases* assigns to phase 1. `skills/settle/SKILL.md` step 4 still states the old sentence until phase 2 rewrites it, so for that span the script's heading says the settling session reads each section before it writes, and the skill's step does not yet say so.
- `DRAFTED`, the draft's last sentence, now sends the settling session to the sections of operations named `already written` as well as to those it wrote. The frame names no text for it. Phase 2's text of step 4 names the line `already written` (H1) and may cite `DRAFTED`.
- `skills/settle/draft.md` states the line, the three cases it covers (a written `add`, a `change` whose `to` holds its `from`, an `add` with no `section` whose document holds the `to`), that a `remove` whose text is gone stays `not placed` because the script cannot tell a `remove` a build wrote from one whose text another change reworded, and a second run's result. It adds to the judgments left to the settling session: whether the `to` of an operation named written stands as that rule and not as words another sentence also holds.

**What the real run showed that the frame's rows predicted.** The short-`to` failure of row D8 is real in the draft's own reading: in `test_draft_judges_a_to_over_the_text_the_earlier_operations_left`, a second `add` whose `to` is a sentence of the first's `to` is named `already written` on the first run, and nothing is written for it. Phase 2's step 4 must send the settling session to read each such line, which `skills/settle/draft.md` already says for it.

**seen red.** The cases of the phase fail against the old `settle.py`:

```
bin/agentic red --from 1f1fe6643 --tests "bin/test tests/skills/test_settle.py -q -k draft" skills/settle/scripts/settle.py
agentic red: red (exit 1 with the paths as 1f1fe6643 holds them, exit 0 at HEAD ea5e35c19; 0 of 1 paths did not stand at 1f1fe6643, and 0 files of HEAD's were taken out; 9.6s)
```

Nine cases failed against the old code: the four cases of rows A7 to A11, `test_draft_still_names_a_place_that_is_not_there_whatever_the_to_holds`, and four existing cases whose pinned count line changed. The tip of the branch at that run had one more commit to come, which only drops a redundant clause and rewrites one case.

**Mutation.** `agentic mutate` over `draft` and `reading`, at the commit after the last edit of `settle.py`, five mutants of one batch:

```
bin/agentic mutate skills/settle/scripts/settle.py --replace 'if dict(reading(texts[op.file], op, rules)).get("to"):' 'if False:' --replace '...get("to"):' '...get("from"):' --replace 'reading(texts[op.file], op, rules)' 'reading(read_text(root, op.file), op, rules)' --replace '                written += 1' '' --replace 'for field, value in (("from", op.old), ("to", op.new))' 'for field, value in (("to", op.new),)' --tests "bin/test tests/skills/test_settle.py -q -x -k draft"
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (17.8s)
```

The mutants take out the branch, read the `from` for the `to`, read the working tree for the in-memory text, drop the count, and drop the `from` from the reading. The case `test_draft_judges_a_to_over_the_text_the_earlier_operations_left` is the one that fails for the mutant that reads the working tree, by its second operation.

**Suites run, each executed.**

```
bin/test tests/skills/test_settle.py tests/skills/test_rule_changes.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q
464 passed, 1 warning in 26.84s
```

`uvx ruff check` and `uvx ruff format --check` on `skills/settle/scripts/settle.py` and `tests/skills/test_settle.py` both passed. The warning is `test_every_near_miss_in_the_tree_is_reported` naming `skills/code-review/SKILL.md:499`, a file this phase does not change.

**The run on the real path.** In `git clone --no-local` of the worktree at `d8c3c3159`, under `<scratch>`, the crafter's scratch directory of contract rule 17, the clone's own `bin/agentic`:

```
bin/agentic settle --draft --released-at HEAD
placed 52 of 53 operations in docs/, 0 already written
```

The first draft's result was committed in the clone. Then `bin/agentic settle --released-at HEAD` printed `to found` on 50 operations and `to not found` on 2. Then the first command again:

```
bin/agentic settle --draft --released-at HEAD
placed 1 of 53 operations in docs/, 50 already written
```

It printed 50 `already written` lines, the number of `to found` lines of the dry run between the two, and `git diff --stat` read one file changed, one insertion. The insertion is the `add` of `1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame`, whose `to` the dry run read as `to not found` because a later operation of the first run rewrote it, the case row A11 says is written again. The other `to not found` is a `change` of `1797112445-an-owners-correction-stays-in-one-machines-memory` whose `from` is gone too, and it stays `not placed` as in the first run. The clone is the tree at `d8c3c3159`, which holds this work's own design, so the 53 operations include its 13.

**Gaps of the frame filled.** None. Rows D12 and D13 of `frame/plan.md` are phase 2's, since the cases that pin a sentence of *Scope* items 1 to 4 outside `settle.py` belong to the texts phase 2 rewrites. The one existing case this phase had to change beyond the count line is `test_the_dry_runs_headings_say_who_decides`, which pinned the old sentence of `GROUPS_HEADING`.

**What phase 2 needs.** H1's line is `already written  <kind>  <work item id>  <records root>/threads/<id>/frame/design.md:<line>`, two spaces between fields. `skills/settle/draft.md` and `settle.py`'s `DRAFTED` are the texts step 4 may cite. The census of other texts that state the settle as the writer (D12) is not begun.
