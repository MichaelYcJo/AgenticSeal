# Phase 1: 1797678595-orchestration-md-cut-by-step

## What this phase found

The frame holds as its sections state; `frame/plan.md` *Judgments of the run* holds no correction row. The build is commit `f481509a`. In this record `<scratch>` is the crafter's scratch directory of the work item, and every command ran from the worktree's top.

**Gap filled: the list of files whose change is a process change.** `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* names, in the paragraph opening **A change to the way of working writes its process row in its own fragment**, each file cut from an orchestration file for the step that opens it. A work item that changes one of those files ends its `changelog.md` with a `### Process changes` table. The two new files are such files, and `frame/design.md` `## Rule changes` holds no operation that adds them. The build added `skills/implement/agentic-route.md` and `skills/implement/frame-reading.md` to the list in alphabetical order, as the paragraph's own words ("one of the files cut from those for the step that opens them") point to. The orchestrator reads this: the addition is a write into the policy root that no operation states, so it owes a correction row and an operation in `## Rule changes` (`skills/implement/SKILL.md` *Document layout*, the `docs/` row). Phases 2 to 4 add their own new files to the same list.

**Gap filled: the crafter's bar on the orchestrator's files.** The opening of `skills/implement/SKILL.md` bars the crafter from `skills/implement/orchestration.md` and `skills/code-review/orchestration.md`, and tells it that a citation of either names where an act of the orchestrator's is stated. Its *3. The SDD file set* table cites the row *`crafter` building with no frame* of *Under agentic*, which now stands in `skills/implement/agentic-route.md`, a file the bar did not name. Left so, a crafter would open a file it did not open before, which *Scope* rules out ("Nothing in this work changes what a party does at a step"). The build added `skills/implement/agentic-route.md` to the bar by name. A listing showed it is the one file of the orchestrator's that `skills/implement/SKILL.md`, `skills/implement/fix-pass.md` and `agents/crafter.md` cite: each file whose third line opens "The orchestrator opens this file" was searched for in those three. The readers are the round and the orchestrator. Phases 2 to 4 add a new file to the bar where one of those three files cites it, as `skills/implement/decisions-after-the-frame.md` will be cited.

**Gap filled: a sentence the move turned into a paste across two files.** `tests/text/test_no_passage_is_pasted_into_a_second_file.py` named `skills/implement/frame-reading.md` and `skills/implement/orchestration.md` as sharing the 15-word run "a promise's run on the real path that needs a platform the orchestrator's machine lacks". Before the move, both sentences stood in one file, which the check does not read. The build changed the moved sentence to read "a promise's run on the real path whose platform the orchestrator's machine lacks too", the least change that breaks the run, and left the rule as it was. The case of `tests/behaviour/test_the_inspector_inspects.py` that pins the sentence reads the new words. The reader is the round. Phase 3 moves step 2's sentence to `skills/implement/before-the-preflight.md`, and the two files then share no such run either.

**Gap filled: an antecedent the removed sentence took away.** `## Removes` takes the sentence from "Every work item keeps the records" to "holds them" out of the paragraph opening **No route drops the inspection, the broad run or the records the checks read.** The next sentence read "owes the two when its pull request opens", and "the two" named the broad run and the cleared inspection only in the removed sentence. The build wrote "owes the broad run and the inspector's cleared inspection when its pull request opens", the words of the removed sentence, and kept the citation of the core's section after the lead, as "`skills/core/SKILL.md` *Judgment is not licence to skip a party* holds them." The narrowed case of `tests/behaviour/test_waiver_decided_at_start.py` reads the lead's citation, that the removed sentence is gone, the new words, and the sentences on #1922. The reader is the round.

**Departure: two positional assertions are rewritten, beside the one case `## Removes` narrows.** `frame/design.md` says that the one test narrowed is the case on what no route drops. Two cases asserted a heading's place that the move takes away:

- `test_the_test_of_a_small_change_is_stated_once_above_under_agentic` asserted that *Under agentic* follows *A small change*. It is renamed `test_the_test_of_a_small_change_is_stated_once_outside_under_agentic`, and asserts that *A small change* stands in `skills/implement/orchestration.md`, that *Under agentic* does not, and that `skills/implement/agentic-route.md` does not hold *A small change* (A6). Its assertions on the clauses stand as they were.
- `the_order()` of `tests/text/test_the_rules_have_one_owner.py` asserted that *The frame is read against the issue at the spawn* follows *Orchestrator: the order inside a ticket*. It now asserts that the heading after the order is *Orchestrator: what needs a person is asked in one batch, before the first edit*. The text the order's cases read grows by the paragraph opening **The spawn prompt is text an agent reads.**, which stays under the order. No assertion of those cases changes.

**Done ahead of phase 2.** The *Phases* preamble has each phase leave no citation of an old home, so the build rewrote the citations of *Under agentic* and of *The frame is read against the issue at the spawn* that stand in paragraphs phase 2 moves: the test the **Planning** row gives a decision, the exchange a rejected decision is compared with, and the reading that is no fold. Each now names `skills/implement/agentic-route.md` or `skills/implement/frame-reading.md`. Phase 2's builder moves those paragraphs as they stand, and the citation part of phase 2's *Delivers* cell is already in the tree.

**For phase 3.** The opening of `skills/implement/orchestration.md` no longer lists "the route chosen under `agentic`", and a sentence names the two new files. Phase 3 rewrites the opening as its row states. Inside `skills/implement/frame-reading.md`, the sentence of a proposal that changes which party answers a run cites step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, which phase 3 re-points to `skills/implement/before-the-preflight.md`.

**Choices taken from `left to the build` rows.**

- A19, each further place outside the policy root that cites, names or reads a moved part. The search was `python3 <scratch>/find.py <root> <phrase>...`, where `<scratch>/find.py` reads each file `git ls-files -- . ':!agentory/threads'` lists, joins a `.py` file's adjacent literals and comment lines, collapses whitespace, and prints each match with its context. It ran over the two headings and each lead of the two sections. Beyond the files *Scope* item 10 names, it listed and the build changed: `skills/implement/routing-question.md` (four citations, and H1 row 5's naming text), `skills/implement/merge-order.md`, `skills/settle/SKILL.md`, `skills/code-review/gate-to-pull-request.md`, `skills/verify/orchestration.md` (two rows), `templates/records/sdd-plan.md` (two citations), `agents/inspector.md` (three citations), and the cases and docstrings of `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_the_inspector_inspects.py`, `tests/behaviour/test_the_set_a_work_item_always_has.py`, `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py`, `tests/text/test_a_language_section_of_writing_style_opens_alone.py`, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py`, `tests/text/test_a_segment_feeds_the_flow_log.py`, `tests/text/test_review_axes.py`, `tests/text/test_the_person_is_told_where_each_issue_stands.py`, `tests/text/test_the_rules_have_one_owner.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py`. In `skills/implement/orchestration.md` it listed the references written as *Under agentic* or *The frame is read against the issue at the spawn* with "below" or "above" and no path, which the case of G6 does not read; each now names its file. The search added `tests/behaviour/test_docs_line_wrap.py`, whose `COVERED` list takes each file cut from `skills/implement/orchestration.md` at birth, as its comment over `routing-question.md` and `merge-order.md` says, and both new files are added there.
- A20, the words of each new file's title and opening. `skills/implement/frame-reading.md` is titled `# implement, the reading of the frame at the spawn`, and `skills/implement/agentic-route.md` `# implement, the route under` with `agentic` in backticks, after the titles of `skills/implement/routing-question.md` and `skills/implement/merge-order.md`. Each opening names the conditions of H1's *Opened* column and the file that holds the rest. In step 2, the sentence that named the section with "below" now reads "It opens `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* for that reading once the framer hands the frame back, and again for a finding or a `withheld` reason whose cause is a frame that departs from the issue." It is worded so that it shares no 15-word run with the new file's opening. *Orchestrator: how the work is routed* and the paragraph of `skills/implement/routing-question.md` *What each answer writes* on `agentic` each say that the orchestrator opens `skills/implement/agentic-route.md` where the answer to question 1 is `agentic`, before it writes `routing.md`.

**Smaller decisions.** Each moved heading is a `##` heading of its new file, as H1's column states; it was a `###` heading under a `##` section. In *Under agentic*, "with this subsection as the document judged against" reads "this section", and the `Judged against` cell of the raise's row names `skills/implement/agentic-route.md` *Under agentic*, since the orchestrator writes that cell from another file. In *What the answer writes*, "the grounds *Under agentic* asks for" reads "the grounds that section asks for", after a sentence that names the file.

**The operations of `## Rule changes`.** The six operations whose `to` names one of the two files are written. A run read each `to` once in its document with whitespace collapsed: the operation on `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the one on its *What a spawn costs*, the one on `docs/method/aicd.md` *The principles*, and the three on `docs/running/the-run.md` *The run*.

**The phase's suites**, over the tree of `f481509a` with `gaps.md` written:

```
bin/test tests/text tests/behaviour -q -n 6
1488 passed, 24 skipped, 1 warning in 49.07s
```

```
bin/test tests/skills tests/lib -q -n 6
5297 passed, 2 skipped in 319.94s (0:05:19)
```

The `Fast checks` command exited 0, and its last line was `agentic rules: all 227 check lines in 78 rule files hold.`

**The census of the old spellings** printed no line:

```
python3 <scratch>/find.py <root> 'orchestration.md` *Under agentic*' 'orchestration.md` *The frame is read against the issue at the spawn*' '*Under agentic* below' '*Under agentic* above' 'spawn* below' | wc -l
0
```

**The new cases of S1 to S3 were seen red** against a break of each unit the change adds. The mutants of `skills/implement/frame-reading.md` took a lead's bold off, named the framer as the file's reader, and took the second condition out of the opening:

```
bin/agentic mutate skills/implement/frame-reading.md --replace '**Each reading leaves one row of `frame/plan.md` *Judgments of the run*' 'Each reading leaves one row of `frame/plan.md` *Judgments of the run*' --replace 'The orchestrator opens this file where a framer drew the frame' 'The framer opens this file where a framer drew the frame' --replace 'departs from the issue as its cause.' 'departs from the issue.' --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -x -p no:xdist -k cut_from_an_orchestration_file" --out "<scratch>/mutants-frame-reading"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.6s)
```

The mutants of `skills/implement/orchestration.md` took step 2's condition out, put a heading *Under agentic* back, put a paragraph opening with a moved lead back, and took the new file's path out of *Orchestrator: how the work is routed*:

```
bin/agentic mutate skills/implement/orchestration.md --replace 'for that reading once the framer hands the frame back' 'for that reading' --replace '## Orchestrator: when a work item is required' '### Under agentic' --replace '**The spawn prompt is text an agent reads.**' '**Where the choice is written.** **The spawn prompt is text an agent reads.**' --replace '`skills/implement/agentic-route.md` before it writes `routing.md`: its' 'the file of the route before it writes `routing.md`: its' --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -x -p no:xdist -k cut_from_an_orchestration_file" --out "<scratch>/mutants-orchestration"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (2.6s)
```

The mutant of `skills/implement/agentic-route.md` named another answer in the opening's condition:

```
bin/agentic mutate skills/implement/agentic-route.md --replace 'is `agentic`, before it writes' 'is `complete`, before it writes' --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -x -p no:xdist -k cut_from_an_orchestration_file" --out "<scratch>/mutants-agentic-route-s2"
1 failed, 1 passed, 38 deselected in 0.08s
```

The mutant of `skills/implement/routing-question.md` took the condition out of the paragraph on `agentic`:

```
bin/agentic mutate skills/implement/routing-question.md --replace 'answer is `agentic`, the orchestrator opens' 'answer is `agentic`, it opens' --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -x -p no:xdist -k cut_from_an_orchestration_file" --out "<scratch>/mutants-routing-question"
1 failed, 2 passed, 38 deselected in 0.14s
```

**The seams the change touches were broken.** The first seam is the behaviour the narrowed case of `tests/behaviour/test_waiver_decided_at_start.py` beginning "#1929 S7: the inspection, the broad run" held, on `skills/implement/agentic-route.md` *Under agentic*. The breaks took the core's citation off the lead, put the removed sentence back, and put "the two" back. The case was kept, and each break failed it:

```
bin/agentic mutate skills/implement/agentic-route.md --replace 'read.** `skills/core/SKILL.md` *Judgment is not licence to skip a party*' 'read.**' --replace 'holds them. An item answered' 'holds them. Every work item keeps the records under `agentory/threads/`. An item answered' --replace 'owes the broad' 'owes the two' --tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -x -p no:xdist -k no_route_drops" --out "<scratch>/mutants-agentic-route-drops"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.7s)
```

The second seam is each citation of a moved section by another file, held by `tests/behaviour/test_a_cited_section_stands_in_its_file.py` beginning "every cited section stands in its file". The breaks renamed each new file's heading:

```
bin/agentic mutate skills/implement/agentic-route.md --replace '## Under agentic' '## Under the agentic answer' --tests "bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -x -p no:xdist -k test_every_cited_section_stands_in_its_file" --out "<scratch>/mutants-agentic-route-seam"
1 failed, 63 deselected in 0.59s
```

```
bin/agentic mutate skills/implement/frame-reading.md --replace '## The frame is read against the issue at the spawn' '## The frame is read at the spawn' --tests "bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -x -p no:xdist -k test_every_cited_section_stands_in_its_file" --out "<scratch>/mutants-frame-reading-seam"
1 failed, 63 deselected in 0.64s
```

The re-pointed cases read the moved sentences at their new homes with their assertions unchanged, apart from the citation's path in each pinned phrase and what this record names above. They add no behaviour and owe no run of their own beyond the phase's suites.
