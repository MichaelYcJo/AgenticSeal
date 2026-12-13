# Phase 1: 1797112445-an-owners-correction-stays-in-one-machines-memory

## What this phase found

The frame holds against the tree as built, with one difference below. No correction row stands, and each choice below is left to the build or a gap, as stated.

**A departure from a frame statement, named as no statement to fold.** `frame/design.md` G4 says the settle's dry run prints a judgment row's `Judgment` cell and not its `Grounds` cell. At this phase's commit it printed a `grounds:` line under the row. Run in a `git clone --no-local` of the build's commit, with a probe row appended to a plan and no commit, `python3 skills/settle/scripts/settle.py --released-at HEAD` exited 0 and printed the `judged against:` line, then `frame/plan.md:118  2026-12-13  Which correction the person gave holds for the next run: test_tmp probe row.`, then `grounds: probe`. The row still groups under its `Judged against` cell and its `Judgment` cell is printed whole, so H1 and the build stand; only the sentence that the `Grounds` cell is not printed differs. The section the build wrote says "prints this cell alone" of the `Judgment` cell, which holds, since H1 asks the cell to state the correction whole. Judged against `frame/design.md` G4 and H1.

**The search the section states, run.** In the same clone, `grep -n -F 'Which correction the person gave holds for the next run:' agentory/threads/*/frame/plan.md` printed the probe row alone, at `frame/plan.md:118` of its work item, and no other line. Judged against `frame/design.md` S13 and G12.

**Choices taken from the `left to the build` row of `frame/plan.md` *Alternatives considered*.** The section's table gained a row for the correction, between the lesson rows and the row for a reading of what a run cost, and the paragraphs that follow carry the rest: which correction is kept, the row and its cells, the person's answer to the reply, the cases where no row can be written, and the two readers. The heading stays, so `skills/implement/orchestration.md`'s opening paragraph and `docs/releasing/release-checklist.md` still cite it. The search is spelt as `grep -n -F` over the files of the resolved root, since A18 rejects `git grep` for a root in local mode. The batch section's paragraph on a rule's source takes the row as its third source and keeps the sentence that a rule given for an earlier run alone binds that run alone. Neither the readers (they match the heading and H1's opening alone) nor a later phase breaks on this wording.

**Other places that state what the section changed, beyond G9's list.** `git grep -n -i 'wants to be worked\|never into a session.s local memory\|earlier run bound' -- . ':!agentory/threads'` printed only the section and the new cases. The paragraph's old closing sentence "how the person wants to be worked with" was rewritten in place, and the old sentence "A rule a person gave for an earlier run bound that run alone" in the batch section now reads "for an earlier run alone", with the third source beside it. `skills/verify/orchestration.md` line 284 cites the section by heading and holds.

**Gaps of the frame filled.** None found.

**Unit of the case and its group.** The new case file is `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py`, in `tests/text/` beside the other files that pin sentences of the implement skill (`test_a_choice_left_to_the_build_owes_no_fold.py`); no existing case covered the section's new sentences. The existing `tests/text/test_the_rules_have_one_owner.py` cases pin the template's two older openings and held unchanged.

**Seen red.** The cases hold sentences the change adds, so they were shown red against the files before the change:

```
agentic red --from 5f6a980a7 --tests "bin/test tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py -q -p no:xdist" skills/implement/orchestration.md skills/settle/SKILL.md templates/records/sdd-plan.md
agentic red: red (exit 1 with the paths as 5f6a980a7 holds them, exit 0 at HEAD fa81d631e; 0 of 3 paths did not stand at 5f6a980a7, and 0 files of HEAD's were taken out; 0.6s)
```

All nine cases failed there, each on its `_holds` line naming the missing sentences. Each case's failing line names the guard it pins, since the assertion lists the missing sentence; a case asserting a sentence stays green only where that sentence stands.

**Mutation.** None: no unit of code is added (`gaps.md` `## Not done`).

**Suites.** `bin/test tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/skills/test_settle.py -q` printed `429 passed, 1 warning`; the warning is `skills/code-review/SKILL.md:499` read as a contract citation in a spelling the check does not read, a file this phase does not change. `uvx ruff check` and `uvx ruff format --check` on the new file passed. The suite over the whole tree is the orchestrator's (`gaps.md`).
