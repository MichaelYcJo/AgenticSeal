# Phase 1: 1797320447-the-pr-path-has-no-lanes

## What this phase found

**The frame holds for this phase, as its correction rows correct it (the plan holds none).** Read against HEAD: `skills/code-review/scripts/run_path.py`'s Mermaid form was one `flowchart TD` block with no `subgraph` (G2), its kinds of step are those of G3, `skills/code-review/scripts/pr_body.py` places the section whose lines it copies as `DRAWN` and `Listed` (G4), and the work item named in the phase's *Verified by* cell stands in the tree with a round record and both inspections. No `chosen` row or handover was kept differently than stated.

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.** The row on lane titles, `subgraph` ids and `classDef` names took these: the lane ids are `lane_person`, `lane_build` and `lane_check`, and their titles `The person and the orchestrator`, `The parties that build` and `The parties that check`; the classes are `refusal` and `pass`, styled `fill:#fdd,stroke:#a33` and `fill:#dfd,stroke:#383`; the marked step keeps `now`. Each is a constant of `run_path.py`, and the body's comparison composes them with the same code, so no program matches them by spelling. The row on further places that state the drawing's form took these: `README.md` and `README.ko.md`, in their row of `agentic path`, now say the block is drawn in three lanes with a decision's pass and refusal in two colours. The other places of the search stand as they are: the docstring of `lib/mermaid_label.py`, which says only that the body carries a fenced `mermaid` block; `docs/running/what-a-script-gates.md`'s row of `agentic path`, whose sentence says the flowchart draws each step's number and kind, which still holds; and `PATH_FROM` and `PATH_SUMMARY` of `pr_body.py`, whose words say a flowchart and its steps and stay true.

**Gaps of the frame filled.**

- *The `undecided` answer of an inspection.* H1 puts a decision answered `yes` to `findings?` or `no` to `cleared?` in one class and one answered otherwise in the other. An inspection answered `undecided` is answered otherwise, so it is in the pass class, as the sentence reads. Who reads it: the proofer, and the owner's look at the pull request (`frame/questions.md` Q1). A body composed by `agentic pr-body` draws no inspection, so the case arises only in `agentic path --mermaid`.
- *The step `phases`, drawn where the plan's table was refused.* G3 does not list it. It stands in the lane of the parties that build, with `phase`, since the table it stands for is the plan's phases. Who reads it: the proofer.
- *An `end` node after a step with no decision.* A question that is the last step of a drawing leads to `end`, and H1 says the node stands in the lane of the decision it follows. It stands in the lane of that step, the person's. Who reads it: the proofer.
- *A lane that holds no node.* H1 declares three `subgraph` blocks for every drawing, so the lane of the person and the orchestrator stands empty in a drawing of a work item with no `routing.md`, and a fixture of `tests/skills/test_pr_body.py` that draws no routing holds one. Whether GitHub draws an empty `subgraph` was not run; it is part of the owner's look (`frame/questions.md` Q1, and `gaps.md` *Not verified*).

**What the next phase needs.** `tests/skills/test_run_path.py#read_flow` reads the Mermaid form by the edges between the nodes, from the node no edge leads to, because the lanes group the nodes by kind and no longer by step. Phase 2's cases of `pr_body.py` that read the path's block through it keep working. `tests/skills/test_pr_body.py` holds the lane form in its `EXPECTED` body and a line coordinate of the changelog case (`88 + SHIFT`) that moves with the number of lines the fixture's drawing holds. The cases of the lane form stand in `Test_draw`, since the layout check refuses a class that names no function of the file.

**Seen red.** Six cases of `Test_draw` in `tests/skills/test_run_path.py` hold the lane form: `test_accepts_one_flowchart_lr_of_three_lanes_in_their_order`, `test_accepts_each_kind_of_step_in_the_lane_of_its_party`, `test_accepts_a_fix_a_decision_and_the_end_in_the_lane_of_their_step`, `test_accepts_a_pass_and_a_refusal_in_two_classes`, `test_accepts_the_marked_step_in_its_own_class` and `test_accepts_the_bodys_section_in_the_same_lanes_with_no_gate`. Each is seen red against `run_path.py` as `f0ad3b7a` holds it. The existing cases `Test_flow` and `Test_draw` read the form through `read_flow`, which now follows the edges, and the `EXPECTED` body of `tests/skills/test_pr_body.py` holds the lane form, so a drawing in the old column fails them.

```
bin/agentic red --from f0ad3b7a --tests "bin/test tests/skills/test_run_path.py -q -p no:cacheprovider -k 'Test_draw and (lane or two_classes or its_own_class)'" skills/code-review/scripts/run_path.py
agentic red: red (exit 1 with the paths as f0ad3b7a holds them, exit 0 at HEAD cc68c597; 0 of 1 paths did not stand at f0ad3b7a, and 0 files of HEAD's were taken out; 21.2s)
```

**Mutation claims.** The batch broke the units `LANE_OF`, `REFUSALS`, the flowchart's opening line, the declaration order of `LANES`, the marked step's class and the decision's lane in `skills/code-review/scripts/run_path.py`, with the cases of `tests/skills/test_run_path.py` and `tests/skills/test_pr_body.py` that cover them: `Test_draw`'s lane cases, which stood in a class of their own, `Test_lanes`, at that run and were moved to `Test_draw` with no change of a body, and the body's `EXPECTED` fixture. Nine mutants, each red: `fix` in the lane of the parties that check, `(CLEARED_QUESTION, YES)` for `(CLEARED_QUESTION, "no")` in `REFUSALS`, `REFUSALS` without its `findings?` entry, `flowchart TD` for `flowchart LR`, `judgment` in the lane of the parties that build, `inspection` in the person's lane, the marked step's class not written, the lanes declared in reverse, and a decision's node in the lane of the parties that build.

```
bin/agentic mutate skills/code-review/scripts/run_path.py --replace '    "fix": BUILD_LANE,' '    "fix": CHECK_LANE,' --replace <the eight others> --tests "bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -x -q -p no:cacheprovider" --out <scratch>/mutants-run_path
agentic mutate: 9 mutants, 9 red, 0 SURVIVED, 0 with no verdict (413.3s)
```

The seam the diff touches is the one between `run_path.py#section` and `pr_body.py#_path`, which copies the section's lines with their sources. Three breaks, each red: the source of every line read as `DRAWN` in place of `Listed` for a line of the list, the line `PATH_FROM` changed by a space, and the section keeping a step that has not ended.

```
bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '*((line, DRAWN if rel is None else Listed(rel)) for line, rel in drawing),' '*((line, DRAWN) for line, rel in drawing),' --replace '        _fixed(PATH_FROM),' '        _fixed(PATH_FROM + " "),' --tests "bin/test tests/skills/test_pr_body.py -x -q -p no:cacheprovider" --out <scratch>/mutants-pr_body
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (59.6s)
```

```
bin/agentic mutate skills/code-review/scripts/run_path.py --replace '        if step.ended' '        if True' --tests "bin/test tests/skills/test_run_path.py -x -q -p no:cacheprovider -k Test_section" --out <scratch>/mutants-section
red: the cases failed against the mutation (exit 2) (13.5s)
```

`<scratch>` is the crafter's scratch directory for this phase.

**Suites.** The commands of the phase's *Verified by* cell, run at `cc68c597`, each in the worktree:

```
bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/lib/test_mermaid_label.py -q
788 passed in 61.11s (0:01:01)
bin/test tests/text tests/behaviour -q
1439 passed, 24 skipped, 1 warning in 36.64s
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 223 check lines in 75 rule files hold.
```

The `Fast checks` command exited 0. A first run of `tests/text tests/behaviour` before the lane cases moved into `Test_draw` failed one case, `test_accepts_this_repositorys_tests`, over a class that named no function of the file, repaired in the commit that moved them. No file of the phase's set belongs to a suite the cell does not name. The broad gate was not run, as contract rule 2 states.

**The run on the real path.** For S1, S2 and the issue's second *Done when* item, in the worktree at `cc68c597`, over the work item of #1985, which holds a round record and a `withheld` inspection followed by a `cleared` one:

```
bin/agentic path --mermaid agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run
exit 0
bin/agentic pr-body --body <scratch>/body.md agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run
exit 0, wrote: <scratch>/body.md
bin/agentic pr-body --check --body <scratch>/body.md agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run
exit 0, matches: <scratch>/body.md is `pr.md` above `## From the records` and the records' text below it
```

The command's block opens `flowchart LR`, declares the three lanes in order, and holds `gate 1`, `gate 2`, `inspection 1` and `inspection 2` with their two decisions in the lane of the parties that check, with `inspection 1` answered `no` in the refusal class and `inspection 2` answered `yes` in the pass class. The body's block holds the same lanes with the steps that ended and no run of the gate and no inspection, and ends at `end` after round 4's decision. `agentic path` printed on stderr that HEAD's history does not hold the commit the `target:` line of round 1 names, so it drew no `frame changed` step, as `run_path.py` states. How GitHub draws the lanes is not run (`frame/questions.md` Q1).
