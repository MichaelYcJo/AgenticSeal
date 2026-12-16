# Review round 3: 1797320447-the-pr-path-has-no-lanes

```iadd
target: 842529b1, fixes 757d2542..842529b1
```

This verifying round reads every commit after round 2's target `757d2542`. Round 2 left no finding open, so no `confirms:` line is owed. The range holds a merge of the base, `45de06bb`, so the round read it as `skills/code-review/merge-round.md` states. The branch's own commits up to `53dfd914` touch only the work item's records: the crafter's `user-flow.md` in `37d4dff8`, the prefix row in `c4b9e361`, and the closes of runs (a) and (b) in `72c1e6f5` and `53dfd914`. After `a44439c8`, which records the broad run and the withheld inspection, the repair changes code. `f5793304` makes `run_path.py#_mermaid_form` declare a lane only where it holds a node, and adds a case. `55d89117` rewords the case's docstring. `58744d03` closes `gaps.md` row 8 again. `be8972c3` rewraps two docstrings and the Korean README row. `783f3338` rewrites the sentence of `docs/forms/the-inspection.md`. `842529b1` redraws `user-flow.md`. The correction rows stand in `3edeec7a` and `b0158329`.

The prompt names `0facd5c8` as the commit that holds the correction row for the policy sentence's "three lanes". HEAD does not descend from `0facd5c8`. The commit on the branch is `b0158329`, with the same subject. Its reflog entry reads `commit (amend)`, and the two differ only in the rewritten `to:` cell. The branch has no remote ref, and no record names either commit, so the amend left no coordinate in a record.

Carried and not re-derived: round 1's and round 2's stage-1 answers on the lanes' order and titles, the classes of a decision, step 2's drawing on every route, and the untouched text form of `agentic path`. The fix diff changes none of them, apart from whether a lane with no node is declared. `<clone>` stands for this round's `git clone --no-local` of the branch at `842529b1`, in the proofer's scratch directory, and every break ran there through the clone's `bin/test`.

Commit `be8972c3` says it wraps the two docstrings. Two of the rewrapped lines still pass the width of their neighbours: `pr_body.py:120` is 100 columns and `run_path.py:1283` is 93. No check reads a docstring's width, and both files already hold longer lines, so this changes nothing a reader or a check acts on.

## Findings

## Confirmations

What matched: the inspection's withheld reason is repaired in the code. `_mermaid_form` appends a lane's `subgraph`, its nodes and its `end` only where the lane holds a node (`skills/code-review/scripts/run_path.py:1320-1323`). Every node, every decision and every `end` is put into the lane of its step before that loop (`run_path.py:1290-1315`), so no edge names a node the block does not declare. `section` and `draw` both call this function (`run_path.py:1375`, `:1401`). So the body's section and `agentic path --mermaid` both leave out a lane with no node, and the inspector's case is covered: a work item with no `frame/design.md` and a round that found nothing. The class is every place that writes a `subgraph` line. `git grep -n subgraph 842529b1 -- skills lib` prints that one loop and docstrings alone, so the fix covers the class. Executed through the break in `## Probes`, and read at the lines above.

What matched: whether the change does what the issue asks. The issue asks for lanes for who acts, so that a reader sees the parties that check built nothing. A drawing that leaves out a lane where no party of that kind took a step still shows every step in its party's lane, and drops no step. Read at `run_path.py:1287-1323` against the issue's *Asked* item 2.

What matched: whether what worked before still works. A drawing whose three lanes all hold a node is the same line for line. The guard adds no line where a lane holds a node, and `test_accepts_one_flowchart_lr_of_three_lanes_in_their_order` is unchanged. The changed fixture of `tests/skills/test_pr_body.py:233-236` loses only the two lines of the empty person lane, because its work item has no `routing.md` and no judgment. The refusal line it pins moves from `88` to `86` for the same reason (`tests/skills/test_pr_body.py:3222`). Read.

What matched: whether the tests protect the seam the fix diff touches. That seam is `run_path.py#_mermaid_form`, which `pr_body.py` composes and `--check` compares. No claim of the repair holds a break of it, since no phase record or close block covers the repair. So this round broke the guard. The new case `Test_draw::test_refuses_to_declare_a_lane_that_holds_no_node` failed, and so did 14 cases of `tests/skills/test_pr_body.py` `Test_main` that compose and check a body (`## Probes`).

What matched: the merge `45de06bb` changed nothing in its resolution. `git show --cc 45de06bb` prints no hunk. This work item's sentences in `agents/inspector.md` step 4, `skills/implement/orchestration.md` step 2 and `skills/code-review/orchestration.md` were read against the merged text. That text includes #2007's fourth kind of open row and #2002's third. None of them contradicts the merged text, and none of the records a later step acts on does. Two items had to merge first, as `frame/plan.md` *Overlap with the release* names them. The merged base holds #2007, which closes #2005, and #2008, which closes #1554 with no agent text changed. Read.

What matched: the records a later step acts on agree with the target. The correction row on H1 (`frame/plan.md:83`) states what `run_path.py:1320-1323` does. The correction row on the policy sentence (`frame/plan.md:84`) states the `to:` that `frame/design.md:104` now holds, and that `to:` stands in `docs/forms/the-inspection.md` with whitespace collapsed (`## Probes`). The prefix row (`frame/plan.md:82`) names lanes by kind as the code draws them. `changelog.md:3` says "up to three" lanes and that a lane with no step is not drawn. The closed `gaps.md` row 8 holds at the target. Executed and read.

The new case is read against its group `Test_draw`. It is the one case whose work item holds no step of a kind, and it checks both the body's section and `agentic path --mermaid`. No other case of the group covers that.

## Nits

| What differs | Location |
|---|---|
| The drawing sends a design that owes no drawing (`none`, line 7) to `inspect` by the edge at line 37. The next decision then asks "Is user-flow.md missing", and its `yes` leads to `Verdict withheld`. A reader who follows the edges reads that an absent `user-flow.md` is withheld even where the frame owes none. `agents/inspector.md:144-146` says such a design "owes no drawing, and no reason names its absence". The same edge also skips the `agentic pr-body --records` run, which step 2 of `skills/implement/orchestration.md` takes on every route. Step 4 of `agents/inspector.md` reads this file for a decision that HEAD contradicts, so the drawer should redraw the `no` branch before the inspector runs again | `agentory/threads/1797320447-the-pr-path-has-no-lanes/user-flow.md:37` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| How GitHub draws the lanes and the flow section, and whether the body draws withheld inspections | `frame/questions.md` Q1 and Q2; `gaps.md` *Not verified*, the open first row | the owner, at this pull request |
| The suite, the repository-wide lint and the typecheck at `842529b1`. The broad run at `53dfd914` predates the repair, which changes `run_path.py`, `pr_body.py`'s docstring and two test files. This round ran only the two modules of its break | `agentory/config.json` `Broad gate` | the orchestrator's broad run |
| Whether `user-flow.md` as redrawn in `842529b1` holds against HEAD and the issue in every node. This round read it for the nit above alone | `agents/inspector.md` step 4 | the inspector |

## Probes

| Command | Result |
|---|---|
| Break: `if nodes[lane]:` made `if True:` in `<clone>/skills/code-review/scripts/run_path.py:1322`, through the `Edit` tool; `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -q -p no:cacheprovider` in `<clone>` | exit 1, 15 failed, 408 passed: `Test_draw::test_refuses_to_declare_a_lane_that_holds_no_node`, and 14 cases of `tests/skills/test_pr_body.py` `Test_main`, `test_accepts_a_body_with_the_path_section_written_and_checked` among them; restored, and `git -C <clone> status --porcelain` printed nothing |
| `git grep -n subgraph 842529b1 -- skills lib` | `run_path.py:1323`, the one line that writes a `subgraph`, plus docstrings at `run_path.py:172`, `:319`, `:1281` and `pr_body.py:118` |
| A `python3` heredoc in the worktree that collapses whitespace in each `to:` of `frame/design.md` `## Rule changes` and looks for it in `docs/forms/the-inspection.md` | the four `to:` texts on that file, the rewritten one among them, each found |
| `git show --cc 45de06bb` | no hunk: the merge's resolution changed nothing |
| `git merge-base --is-ancestor 0facd5c8 HEAD`; `git reflog -n 20` | exit 1; `b0158329 HEAD@{2}: commit (amend)` over `0facd5c8` |
