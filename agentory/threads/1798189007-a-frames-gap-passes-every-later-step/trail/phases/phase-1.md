# Phase 1: 1798189007-a-frames-gap-passes-every-later-step

## What this phase found

**The frame holds.** Judged at `07031ecea`, before the first edit. H1 to H5 are written as *The wording* gives them.

**A further statement outside R1 to R4, rewritten.** `skills/code-review/SKILL.md` *Two stages, in order*, stage 2, listed what the round holds against the frame and did not name the cases it leaves out. It now does. Taken from the `left to the build` row on further statements, judged against H4's second paragraph.

**Choices taken from the other `left to the build` rows.**

- The module has one case for each of A1 to A6 and one for H5. For D5 it holds the first three kinds in one spelling in both files and the fourth in each file's own words, since H1 and H4 word it differently and both texts are fixed. The proofer reads this as the form of D5's case.
- The policy rule's paragraph states the decision, #1922 as #2146 reports it as its ground, and cites H2's first rule and H4's second paragraph.
- The paragraphs of H2 and H4 carry no `check:` line. The line stands in the policy document's rule, as `## Rule changes` names it.

**The suites.** `bin/test tests/text tests/behaviour/test_the_frame_is_cut_by_reader.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/behaviour/test_the_inspector_inspects.py tests/evals -q` printed `1261 passed, 1 warning`, executed. The warning names `skills/code-review/SKILL.md` as holding a contract citation the check does not read, in a paragraph this phase did not change. The `Fast checks` command exited 0.

**Each new case was seen red** against the texts before the change. `<scratch>` in the blocks of this record is this spawn's scratch directory.

```
bin/agentic red --from 07031ecea --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist" templates/records/sdd-design.md skills/implement/framing.md skills/implement/frame-reading.md skills/code-review/SKILL.md agents/proofer.md docs/running/the-agent-set.md
agentic red: red (exit 1 with the paths as 07031ecea holds them, exit 0 at HEAD 822290f58; 0 of 6 paths did not stand at 07031ecea, and 0 files of HEAD's were taken out; 0.8s)
```

The template's seams were broken and each break was seen red: the level of the heading that ends the section `agentic section` prints, the level of the `### Cases left out` heading, and the fourth kind of a case.

```
bin/agentic mutate templates/records/sdd-design.md --replace "## User scenarios & acceptance *(mandatory)*" "#### User scenarios & acceptance *(mandatory)*" --replace "### Cases left out" "## Cases left out" --replace "or one of several members the change handles together" "or a thing" --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist -x" --out <scratch>/m-template
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.8s)
```

The review skill's seams were broken and each break was seen red: the citation in the first question of stage 1, the lead of H4's third paragraph, and the fourth kind of a case.

```
bin/agentic mutate skills/code-review/SKILL.md --replace "answered in each case its words cover*);" "answered*);" --replace "**A promise that a later act keeps is read" "**A promise that a later act holds is read" --replace "or one member of several that the change treats as one" "or a thing" --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist -x" --out <scratch>/m-review
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.9s)
```

**The account of the search** for each fact the change removed or changed.

R1 to R4, what the frame's word settles, where a frame states what is out, how the orchestrator reads a frame and what stage 1's first question asks:

```
git grep -n -E "word is grounds|leaves it open" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "whatever the frame says" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "what is out|out of scope" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "weaker than the" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "does what the issue asks" -- agents skills templates docs tests CONTRIBUTING.md
```

- `tests/text/test_a_case_the_frame_leaves_out_is_run.py`: its lines hold the new texts, or assert that the *Scope* placeholder is not printed by the table's command.

What stage 2 of a round holds against the frame:

```
git grep -n -E "promises, its handovers|handovers and its|fixed decisions, at stage 2" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "stage 2" -- agents skills docs/running templates
```

- `skills/code-review/SKILL.md`, the paragraph on a comparison axis that names "its fixed decisions, at stage 2": it lists the references a row compares the code with, and a case left out is run and is no reference.
- `skills/code-review/SKILL.md`, **A work item with no frame**: it speaks of a frame without handovers or `left to the build` rows, and H4's second paragraph says which part of such a frame passes no case.
- `skills/code-review/SKILL.md`, the other lines naming stage 2, and `agents/proofer.md` and `skills/settle/rule-changes.md`: each names the stage and lists nothing of it that this work changes.
