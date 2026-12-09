# Phase 1: 1796769428-a-crafter-on-an-issue-as-frame-has-no-answer

## What this phase found

**The frame held against the tree.** The paths, the headings and the sentences its *Scope* names stand where it says. The paragraph opening `Where routing.md's Implementation row reads crafter` stands in `agents/inspector.md` step 4 as the frame describes it.

**Each new case was shown red against the tree before the change.** The files the cases read were unchanged between the commit the frame read and the build's start (`git diff 6157e1c45 HEAD --stat` listed three files, all under this work item's `frame/`). So the tree before the first edit was the tree the frame names, and each case ran at it as HEAD, with no other commit's code. The run of the six cases in `tests/behaviour/test_waiver_decided_at_start.py` and the one in `tests/behaviour/test_the_inspector_inspects.py` printed seven failures, each on the line that names the guard:

- the S1 case failed on `an issue that fixes the change stands as no frame` missing from the row;
- the S2 case on the row, `` `agents/inspector.md` step 4 `` missing, and the inspector case on `step_4.index(opening)`, the paragraph absent;
- the S3 case on `no row where the item needs no frame` standing in the bullet;
- the ladder case on `an item a crafter builds writes ...` missing from the section;
- the *What the answer writes* case on the row of the table missing from the paragraph;
- the S5 case on step 4 reading `Where routing.md declares a framer`.

The *What the answer writes* case first failed on a lookup of its paragraph by the wrong opening, so its first run was no red of the guard. The lookup was corrected to the paragraph opening `It is a record, not a box`, and the case was run again before the edit: it failed on the row's absence. The case that pins the Planning bullet's phrase about two languages passed before and after, as the frame said it would.

**No mutation run.** No unit adds behaviour in code: `lib/routing.py` changed in its docstring alone, and the rest is rule text. Contract rule 15's alternative stands, the case run with the sentence it pins absent.

**A gap of the frame, filled.** *Scope* item 4 names the ladder and the *When* cell of the `frame/plan.md` row. `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* also states that the second rung's work item holds a `frame/plan.md` of its judgments alone. Left as it stood, it contradicts the new sentence for an item a crafter builds on that rung. I added `where no crafter builds the item` to its opening sentence. The reader is the proofer, in the round, and the cases read neither sentence.

**A statement the build leaves standing, and why.** `templates/records/sdd-gaps.md`'s placeholder for `## Scope confirmation` says the plan holds its title and *Judgments of the run* alone. It is the placeholder for second-rung work with no crafter, which the sentence of `skills/implement/SKILL.md` above now says, and `tests/text/test_the_rules_have_one_owner.py` pins its words, so I left it.

**One statement of the frame HEAD contradicts, which the crafter does not write.** `frame/design.md` *Grounding* cites commit `043efef44` bare, a commit of #1902's branch that no release ref holds. `tests/text/test_a_cited_commit_outlives_the_squash.py` fails on that line. The fold of the frame is the orchestrator's or the framer's, not this phase's.

**This spawn ran under the installed release's `agents/crafter.md`.** The tree's new step 4 was written to the frame and not applied to this build.
