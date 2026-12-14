# Phase 1: 1797253037-the-crafter-drops-effect-assertions-and-polls-its-run

## What this phase found

**The frame holds, read against the tree at `770f6c01e`.** Each path `frame/plan.md` *Technical context* names stands there, and each text the design's *Scope* quotes was open at the place it names: the mutation paragraph of `skills/implement/SKILL.md`, the *Names or places only* row of `skills/verify/SKILL.md`, the wait paragraph, the round's paragraph in `skills/code-review/SKILL.md` and step 6 of `agents/crafter.md`. The one correction row of the plan's *Judgments of the run* is not a correction row (its `Judgment` cell does not open with `Which frame statement this corrects:`), and the frame as committed holds its answer. No `chosen` row or handover was left unkept, and no gap of the frame was filled.

**Choices taken from the `left to the build` row of `frame/plan.md` *Alternatives considered*.** The reader of each is the proofer.

- *The new paragraph's lead and where it stands.* The lead is `**Break each seam the change touches, and keep a case that fails on the break.**`, and the paragraph follows the one led by **Mutation-test every unit that adds behaviour** in `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*. Its `check:` line names the new test file. `agents/crafter.md` step 6 cites it as *Break each seam the change touches*, the start of the lead, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` allows where the whole lead would not be.
- *The row's place and words.* The row stands after the *Names or places only* row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*, opening `A seam the change touches:`. Its second cell adds that a call a split wires in is held by the cases of the modules on both sides, and that a case holding only the extracted unit does not hold the call, the sentence of `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words* put in the terms of a break.
- *The rewritten wait paragraph.* It holds the exit-code file, the one foreground wait and the wait on no line of the output, and it adds the foreground call's 600,000 ms bound (design G8), so the party sets that call's timeout to the bound it chose for the run. The second sentence of the old paragraph, that a run longer than one call goes in the background, stays in the first sentences, with the addition that a party may start any other run there to work while it runs (G6's first run).
- *Which test file holds each case.* S1, S2 and S4 are in one new file, `tests/text/test_a_builder_breaks_the_seams_its_change_touches.py`, with no `TARGET`, as `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` stands, since its cases hold a rule across `skills/implement/SKILL.md`, `skills/verify/SKILL.md` and `agents/crafter.md`. S3 narrows `tests/text/test_review_axes.py#test_a_round_breaks_the_seams_the_diff_touches`, and S5 narrows `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once`, each as the design's `## Removes` rows give. Judged against `frame/design.md` *User scenarios & acceptance*.

**What this phase did not write.** The operation of `## Rule changes` is the settle's to apply, since the work item's subject is the code (`skills/implement/SKILL.md` *Document layout*), so `docs/running/what-a-script-gates.md` stands as it was. The *Names or places only* eval, `evals/behaviour/crafter/rule-crafter-rename/`, stands unchanged, as S4 says, and its grader's no-mutation shape reads as the row now reads for a rename of re-pointed cases. No other file stated "No call polls a run", "20 calls" or the unconditional rename sentence (executed: a search of `skills`, `agents`, `docs`, `tests`, `evals`, `templates` and `lib` for the three spellings, run after the edits and printing only the sentences the edits kept or narrowed).

**Each new case seen red.** The cases of S1 to S5 were run against the four texts and the paths as the commit before the change holds them, with `agentic red`:

```
agentic red --from 770f6c01e --tests "bin/test tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/text/test_a_builder_breaks_the_seams_its_change_touches.py -q -p no:xdist" agents/crafter.md skills/code-review/SKILL.md skills/implement/SKILL.md skills/verify/SKILL.md
agentic red: red (exit 1 with the paths as 770f6c01e holds them, exit 0 at HEAD c99443885; 0 of 4 paths did not stand at 770f6c01e, and 0 files of HEAD's were taken out; 1.0s)
```

Seven cases failed there, and each fails on its own sentence: the five of the new file, the narrowed case of the round's paragraph and the narrowed case of the wait paragraph.

**Each negative guard seen red with only its guard broken.** A case that asserts a sentence is not stated passes against the old text, so each such guard was broken alone with `agentic mutate`, and the case failed on its line. Each break is a seam of this change: the list of the seams in a second file, and the pinned sentence that went.

```
agentic mutate agents/crafter.md --replace "each seam your change touches, as" "each seam your change touches, a call that wires in a unit, as" --tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py -q -p no:xdist -x"
red: the cases failed against the mutation (exit 1) (0.5s)
```

```
agentic mutate skills/code-review/SKILL.md --replace "that names them. It breaks each seam whose" "that names them. It breaks each call that wires in, each seam whose" --tests "bin/test tests/text/test_review_axes.py -q -p no:xdist -x -k seams"
red: the cases failed against the mutation (exit 1) (0.3s)
```

```
agentic mutate skills/verify/SKILL.md --replace "waits on the same run. A foreground" "waits on the same run. No call polls a run. A foreground" --tests "bin/test tests/text/test_broad_gate_rule.py -q -p no:xdist -x -k waited_on_once"
red: the cases failed against the mutation (exit 1) (0.4s)
```

These are the builder's breaks of the seams of *Scope* item 1 applied to a change of texts, whose cases read the files, so no call is wired in. The case of the rename row had a second negative guard, the sentence `no `agentic mutate` run, because` standing no longer, that the positive guard beside it already holds. It was removed, since it could not be shown red alone.

**The narrow run.** `bin/test tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` passed. A run of each file under `tests/text` and `tests/behaviour` that names a changed text passed except `tests/behaviour/test_docs_line_wrap.py` for `skills/implement/SKILL.md`, which the mutation paragraph's rewrapped line then fixed, and `tests/behaviour/test_chain_hooks_hardening.py#test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for the work item's `changelog.md` that the same commit as this record adds.
