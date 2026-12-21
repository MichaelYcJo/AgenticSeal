# Phase 1: 1797814042-a-fact-stands-in-one-record

## What this phase found

In the commands below, `<paths>` is the list `git diff --name-only fc17044f1 HEAD -- . ':!tests'` printed at the phase's last code commit, the 27 files the phase changed outside `tests/`, and `<scratch>` is the crafter's scratch directory.

**The frame holds for this phase**, as `frame/design.md` H1, *Scope* items 1 to 5 and 13 and operations 1 to 12 of `## Rule changes` state it, judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*. Each operation's `to` stands in the policy document as the design writes it. Operation 8's `to` shares a run of 15 words with the rule file, so the rule file's sentence is worded otherwise, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` holds.

**Gaps of the frame filled**, each read by the proofer of the round that reads this phase:

- **The lead of the paragraph that replaces the correction row's reading.** H1 gives the reading and *Scope* item 2 says the paragraph gives way to it, and neither gives the lead the three readers cite it by. I took `**The frame is what HEAD holds.**` in `skills/implement/SKILL.md` *Document layout*. The crafter's step 1, the proofer's rule *A round reads the records a later step acts on* and the inspector's step 4 cite it.
- **The lead of the fold paragraph.** H1 has the orchestrator hand a decision to a framer in the spawn prompt and leave no row uncommitted. I took `**The orchestrator hands a decision to a framer in the spawn prompt, and commits the fold before the next spawn or resume.**` in place of `**The orchestrator writes its row before it sends a decision, ...**`.
- **Where S5's rule stands.** S5 says the orchestrator of this release rewrites in place each statement a correction row of an earlier plan corrects, and leaves the rows. I took one paragraph for it in `skills/implement/decisions-after-the-frame.md`, `**A plan written under an earlier release keeps its correction rows.**`, and `skills/implement/SKILL.md` *Document layout* cites that file for it.
- **`tests/behaviour/test_waiver_decided_at_start.py` is a case *Scope* item 13 does not list.** Its case pinned the plan template naming a row for an answer after the batch and the paragraph's sentence on the row beside the questions row. It pins the new sentence and the template's absence of the row.
- **Removals the frame did not name.** The kind word `a correction row` goes from the list of words a report leaves out in `skills/implement/orchestration.md`, and from the list, the example and the pattern of `tests/text/test_the_person_is_told_where_each_issue_stands.py`, since the plugin no longer has that kind of record. The constants `CORRECTION_OPENING`, `CORRECTION_LEAD` and `CORRECTION_RULE` of `tests/text/test_the_rules_have_one_owner.py` go with the cases that read them.

**The choice taken from the `left to the build` row on places outside the policy root.** The places beyond those G8 printed that state a fact this phase changes: the paragraph *A row the orchestrator writes names a judgment and gives no inventory of a change* of `skills/implement/orchestration.md` (its words `a decision's row` and a fold's row), `skills/implement/agentic-route.md` *Under agentic* (Scope 5), `skills/implement/frame-reading.md` (a defect that is also a decision), and the two comments of `skills/implement/scripts/close_blocks.py`. The search was `git grep` over `skills agents docs templates lib hooks README.md` for `correction row`, `leftover`, `frame statement` and `Judgments of the run`, a sample as contract rule 12 calls one: a statement of the fact in other words may stand in a file the search did not print. Each census case that listed the command or the kind word was changed in the commit that removed it. The other two `left to the build` rows belong to phase 3. The reader is the proofer.

**A statement HEAD contradicts in a frame line the builder does not write.** *Scope* item 2 lists "the `frame/plan.md` row" of *3. The SDD file set* among the places that state a correction row. That row holds no such statement at `fc17044f1` and stays as it is. The orchestrator rewrites the item in place.

**Decision: the crafter reads no correction row.** Step 2 of `agents/crafter.md` no longer names the correction rows of *Judgments of the run*, and step 3 judges the frame as HEAD holds it. Grounds: H1 has no row correct the frame, so no row stands to read before it. Judged against `frame/design.md` H1 and S3, and `skills/implement/SKILL.md` *Document layout*.

**Seen red.** The new and changed cases of the commit `1c86b923f`, shown red with the paths as `fc17044f1` holds them and green at HEAD.

```
bin/agentic red --from fc17044f1 --tests "bin/test tests/text/test_the_rules_have_one_owner.py tests/text/test_review_axes.py tests/behaviour/test_the_inspector_inspects.py tests/skills/test_agentic.py -q -p no:xdist -k 'in_place or head_holds_it or spawn_prompt or removed_correct or rewrite_in_place'" <paths>
agentic red: red (exit 1 with the paths as fc17044f1 holds them, exit 0 at HEAD 1c86b923f; 0 of 27 paths did not stand at fc17044f1, and 0 files of HEAD's were taken out; 5.3s)
```

```
bin/agentic red --from fc17044f1 --tests "bin/test tests/text/test_a_choice_left_to_the_build_owes_no_fold.py tests/text/test_a_fix_of_a_symptom_names_its_producer.py tests/text/test_a_frame_names_what_the_build_fills.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_rule_reaches_the_copies_it_names.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist" <paths>
agentic red: red (exit 1 with the paths as fc17044f1 holds them, exit 0 at HEAD 1c86b923f; 0 of 27 paths did not stand at fc17044f1, and 0 files of HEAD's were taken out; 2.1s)
```

The two cases of `d2ce3b601`, on S3, S5, S6 and S7:

```
bin/agentic red --from fc17044f1 --tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k 'no_agent_definition or leftovers_home'" <paths>
agentic red: red (exit 1 with the paths as fc17044f1 holds them, exit 0 at HEAD d2ce3b601; 0 of 27 paths did not stand at fc17044f1, and 0 files of HEAD's were taken out; 1.5s)
```

In the first run, `test_a_removed_correct_command_is_listed_nowhere_and_refused_at_exit_2` failed at its first assertion, that `agentic --help` lists no `correct`; the second assertion, the exit 2 of `agentic correct <item> <file>`, was not reached against the old code, so its red is not shown.

**Seam broken.** `skills/implement/scripts/agentic.py#TOOLS`, the registry the removed `correct` entry stood in, committed at `1c86b923f` before the run. The break registered a `correct` tool again, and the case of `tests/skills/test_agentic.py` that holds the command's absence, `test_a_removed_correct_command_is_listed_nowhere_and_refused_at_exit_2`, went red:

```
bin/agentic mutate skills/implement/scripts/agentic.py --replace '    "close-row": (' '    "correct": ("skills/implement/scripts/close_row.py", "x"), "close-row": (' --tests "bin/test tests/skills/test_agentic.py -q -p no:xdist -x -k 'removed_correct or accepts_each_tool or lists'" --out <scratch>/mutants-agentic
1 failed, 20 passed, 374 deselected in 0.11s
```

The phase adds no unit that adds behaviour, so no other mutation run was owed.

**Commands of the phase's *Verified by* cell, run at `d2ce3b601`, and their results.** `bin/test tests/text tests/behaviour -q` ended `2310 passed, 25 skipped, 1 warning`, exit 0, and `bin/test tests/skills/test_agentic.py tests/skills/test_close_blocks.py -q` ended `449 passed`, exit 0. The `git grep` of the cell over `.` without `agentory/threads` and `tests` printed nothing and exited 1. `bin/agentic --help` printed no `correct` line, and `bin/agentic correct a b` exited 2 with `invalid choice: 'correct'`. The command of the `Fast checks` key ended exit 0.

**What the records arm read of this work item's records at `d2ce3b601`.** `python3 skills/verify/scripts/gate_records.py --base fc17044f1` exited 1 on two kinds of line. The row of `gaps.md` spelt `before the preflight` is refused until the orchestrator takes its run and closes it, which the row's cell says. Operations 13 to 19 of `frame/design.md` `## Rule changes`, which phases 2 and 3 write into the policy root, each print a line that says the operation's `to` is not in its document; operations 1 to 12 print no line.
