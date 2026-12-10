# Phase 2: 1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame

## What this phase found

**The frame holds for this phase, as its correction rows correct it.** It was judged against the tree at `cfcc44571` by `skills/implement/SKILL.md` *The frame is judged before it is built to*. The first correction row of `frame/plan.md` *Judgments of the run* replaces the sentence of design *Scope* item 2 that has both paragraphs leave `skills/implement/SKILL.md`. In its place stands the `chosen` row opening "What a builder does with a statement HEAD contradicts stays stated for a phase's builder", and the phase built to that row. Every place design G7 lists stood at `cfcc44571` as G7 names it. The framer's note added one place G7's search missed: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A name is not folded**, which cited the moved paragraph by its heading.

**Choices from the `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- The `chosen` row on what stays for a phase's builder leaves two things to the build: where in `skills/implement/SKILL.md` its sentences stand, and which citations are re-pointed. The sentences stand in *2. Implement test-first, and let each rule name its test*, at the place of the two removed paragraphs. They form one paragraph whose lead is **A statement HEAD contradicts is fixed where the builder writes it, and named where it does not.** The paragraph binds a fix pass's builder too, since the fix pass's read is where such a statement is most often shown. `skills/implement/fix-pass.md` cites the paragraph for that act and does not restate it. Three places cite the paragraph: step 10 of `agents/crafter.md` *Order of work*, the paragraph opening **A name is not folded**, and the fix pass's read. The reader of this choice is the round.
- The row on further places outside the policy root names the round as its reader. The search was run at `cfcc44571`, before the edit:

  ```
  git grep -n -e 'agentic range' -e 'read whole against HEAD' -e 'account of th' -e 'range_read' -e '--fix-pass' -e 'Before the builder closes' -e 'account of that read' -e 'The account of' -- ':!agentory' ':!docs/experiments' ':!CHANGELOG.md'
  ```

  A second search looked for the same fact in other words:

  ```
  git grep -n -i -e 'closing read' -e 'range file' -e 'read of the range' -e 'reads its range' -e 'read of its range' -e 'its range and' -e 'range and the work item' -- ':!agentory' ':!docs/experiments' ':!CHANGELOG.md'
  ```

  The phase changed two places beyond those G7 lists. The first is the sentence of `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* that said "The builder's range file prints the lines a range changes in a keep file". It now names a fix pass's range file. The second is the citation in `skills/implement/orchestration.md` that the framer named. The search left these places standing:
  - `docs/running/what-a-script-gates.md` *The checks*. Its row for `agentic range` is in the policy root, and the `change` operation of design `## Rule changes` has the settle write it.
  - `docs/layout/the-record-layout.md` lines 18 and 130. They say that `agentic range` prints a keep file's changed lines, which still holds for the one form.
  - `lib/gitcmd.py` line 74. It names `range_read.py#_commit`, which stands.
  - `CHANGELOG.md`, which is history.
  - `agentory/follow-up.md` lines 48 and 54, which the builder does not write. The next item covers them.

  This list is a sample. It does not reach a sentence that states the phase's read in other words without the words the two searches use.

**A failure this phase made, in a file the builder does not write.** At `328f041da`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py::test_every_cited_section_stands_in_its_file` fails on two citations. Line 48 of `agentory/follow-up.md` cites `skills/implement/SKILL.md` *The account of that read quotes its commands and describes no read in other words*. Line 54 cites `skills/implement/SKILL.md` *Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD*. Both sections now stand in `skills/implement/fix-pass.md` *The narrow set, then the read of the range*: the account keeps its lead there, and the read has the lead **Then the builder reads its range, and the records it writes, whole against HEAD.** `agents/crafter.md` names no write to `agentory/follow-up.md`, so the crafter's hand-back names the repair for the orchestrator. Line 54's row also measures the phase's read, which this work removes, and it names `--fix-pass`, which the command no longer takes.

**A departure from the frame in names alone, which is no statement to fold.** Design `## Removes`, in the "Where it lands" cells of its rows on `tests/skills/test_range_read.py`, names three cases by their names before this phase. Those names carry a flag the command no longer takes. They are now `Test_main.test_accepts_a_frame_files_hunk_and_two_records_whole`, `Test_main.test_accepts_an_absent_record_named_as_absent` and `Test_main.test_accepts_a_local_root_reading_two_records_on_disk`. That cell is not the row's coordinate, so the paragraph opening **A name is not folded** gives it no correction. The local-root case also took over two facts from the removed case `test_accepts_a_local_root_reading_the_records_on_disk`: a record whose lines end in CRLF on disk prints with LF alone, and a changed path prints as another text path. Two cases that read `routing.md` whole now read `gaps.md` in its place, since the read prints `routing.md` by its hunks alone: `test_accepts_an_uncommitted_change_named_as_not_read`, and each `test_accepts_a_submodule_by_name_and_does_not_print_it`, which reads the line that names `routing.md` as not printed whole. The help line's case keeps its name, `test_the_range_line_names_the_records_a_fix_pass_prints_whole`, as design `## Removes` names it.

**Each new case shown red, as the command typed and the last line it printed**, against the code and texts at `cfcc44571`, in this worktree:

```
bin/agentic red --from cfcc44571 --tests "bin/test tests/skills/test_range_read.py -q -p no:xdist -k test_refuses_the_fix_pass_flag_at_exit_2" skills/implement/scripts/range_read.py
agentic red: red (exit 1 with the paths as cfcc44571 holds them, exit 0 at HEAD 328f041da; 0 of 1 paths did not stand at cfcc44571, and 0 files of HEAD's were taken out; 3.8s)
```

Its failing line is `Failed: DID NOT RAISE SystemExit`.

```
bin/agentic red --from cfcc44571 --tests "bin/test tests/skills/test_range_read.py::Test_main::test_accepts_a_frame_files_hunk_and_two_records_whole tests/skills/test_range_read.py::Test_main::test_accepts_a_local_root_reading_two_records_on_disk tests/skills/test_range_read.py::Test_main::test_accepts_a_submodule_by_name_and_does_not_print_it -q -p no:xdist" skills/implement/scripts/range_read.py
agentic red: red (exit 1 with the paths as cfcc44571 holds them, exit 0 at HEAD 328f041da; 0 of 1 paths did not stand at cfcc44571, and 0 files of HEAD's were taken out; 7.8s)
```

```
bin/agentic red --from cfcc44571 --tests "bin/test tests/skills/test_agentic.py -q -p no:xdist -k test_the_range_line_names_the_records_a_fix_pass_prints_whole" skills/implement/scripts/agentic.py
agentic red: red (exit 1 with the paths as cfcc44571 holds them, exit 0 at HEAD 328f041da; 0 of 1 paths did not stand at cfcc44571, and 0 files of HEAD's were taken out; 0.9s)
```

The text cases were run with `T` set to `tests/text/test_a_moved_rule_leaves_its_definition.py`:

```
bin/agentic red --from cfcc44571 --tests "bin/test $T::test_a_phase_closes_without_the_read_of_its_range $T::test_the_builder_reads_its_range_and_the_records_whole_before_it_closes $T::test_the_builders_read_of_a_hunk_stops_at_the_bound_the_file_names $T::test_the_account_of_the_read_quotes_its_commands_where_each_builder_writes_it $T::test_the_fix_pass_follows_its_own_file_and_the_form_states_the_close_block $T::test_whoever_makes_the_fix_pass_makes_the_reading_of_the_range -q -p no:xdist" skills/implement/SKILL.md skills/implement/fix-pass.md agents/crafter.md skills/implement/orchestration.md
agentic red: red (exit 1 with the paths as cfcc44571 holds them, exit 0 at HEAD 328f041da; 0 of 4 paths did not stand at cfcc44571, and 0 files of HEAD's were taken out; 1.0s)
```

Design row A7's case, `test_a_phase_closes_without_the_read_of_its_range`, failed on its first assertion, the absence of `agentic range` in `skills/implement/SKILL.md`. That assertion is the guard the case names. Its presence assertions were shown red by mutants of the new paragraph, each with the absence holding:

```
bin/agentic mutate skills/implement/SKILL.md --replace 'named where it does not.** A phase closes with no read of its range: the' 'named where it does not.** A phase closes with a read of its range: the' --replace '...the crafter names in its hand-back' '...the crafter leaves' --replace '...`trail/phases/phase-N.md`'"'"'s' '...`trail/phases/phase-N.md`' --tests "bin/test $T -q -x -p no:xdist -k test_a_phase_closes_without_the_read_of_its_range"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.1s)
```

The absence of `--fix-pass` in the fix pass's read and two of its presence assertions were shown red the same way, with the third mutant run again under the account's case:

```
bin/agentic mutate skills/implement/fix-pass.md --replace '...--out <file>`.' '...--out <file> --fix-pass`.' --replace '...in a commit of its own before it appends the' '...in a commit of its own, --fix-pass, before it appends the' --replace 'sample did not reach stands. The crafter writes the account in its
hand-back.' 'sample did not reach stands.' --tests "bin/test $T -q -x -p no:xdist -k test_the_builder_reads_its_range_and_the_records_whole_before_it_closes"
agentic mutate: 3 mutants, 2 red, 1 SURVIVED, 0 with no verdict (1.0s)
```

```
bin/agentic mutate skills/implement/fix-pass.md --replace 'sample did not reach stands. The crafter writes the account in its
hand-back.' 'sample did not reach stands.' --tests "bin/test $T -q -x -p no:xdist -k test_the_account_of_the_read_quotes_its_commands_where_each_builder_writes_it"
red: the cases failed against the mutation (exit 1) (0.5s)
```

Its failing line was `the account's rule lost 'The crafter writes the account in its hand-back.'`. The `...` above stands for the start of each `--replace` string, which the command was typed with in full.

**Mutation of `range_read.py`, at `328f041da`.** One mutant puts the flag back. Two make each record print whole, one on each of the two reading branches. One prints only `gaps.md` whole:

```
bin/agentic mutate skills/implement/scripts/range_read.py --replace '    args = parser.parse_args(argv)' '    parser.add_argument("--fix-pass", action="store_true")
    args = parser.parse_args(argv)' --replace '            if name not in WHOLE:' '            if False:' --replace 'strict=True):
        if name not in WHOLE:' 'strict=True):
        if False:' --replace 'WHOLE = (optin.GAPS, optin.CHANGELOG)' 'WHOLE = (optin.GAPS,)' --tests "bin/test tests/skills/test_range_read.py -q -x -p no:xdist"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (83.5s)
```

**The real path, the *Verified by* cell's run**, at `328f041da`:

```
bin/agentic range agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame --from cfcc44571 --out <scratch>/range-real.txt
not printed: agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/changelog.md, absent
```

It exited 0. The file names `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md` on lines 1564 to 1567, each as `not printed whole, since the read prints it by its hunks`. It prints `gaps.md` whole from line 1568. It names `changelog.md` on its last line as `not at HEAD`, since no phase before the last writes that record.

**The phase boundary set, at `328f041da`.** The *Verified by* cell's commands ran with the same suite's other test files that read a path the phase changed. Those files were found by `git grep -lE` over `tests/*.py` for the changed paths' names, outside `tests/text` and `tests/behaviour`:

```
bin/test tests/skills/test_range_read.py tests/skills/test_agentic.py tests/e2e/teammate/test_teammate_flow.py tests/evals/test_noninferiority.py tests/hooks/test_spawn_marks_orchestrator.py tests/hooks/test_wait_for_spawned_agents.py tests/lib/test_config.py tests/lib/test_core.py tests/lib/test_gaps.py tests/skills/test_chain_check.py tests/skills/test_gate_key.py tests/skills/test_mutation_check.py tests/skills/test_passages.py tests/skills/test_payload_meter.py tests/skills/test_pr_merge.py tests/skills/test_session_cost.py tests/skills/test_settle.py -q
2071 passed, 1 skipped in 47.41s
```

```
bin/test tests/text tests/behaviour -q
1 failed, 1221 passed, 24 skipped, 1 warning in 13.49s
```

The one failure is `test_every_cited_section_stands_in_its_file`, on the two lines of `agentory/follow-up.md` above. `uvx ruff check` and `uvx ruff format` ran on each Python file the phase touched, and the check passed.

**For phase 3.** The step 10 item of `agents/crafter.md` now names each statement HEAD contradicts in `routing.md` or in a frame line, and each difference that is no statement to fold. It no longer names an account. Phase 3 rewrites the paragraph on the phase record in `skills/implement/SKILL.md` *3. The SDD file set*. That paragraph and this phase's new paragraph in *2.* both send a difference to `trail/phases/phase-N.md`'s `## What this phase found`.
