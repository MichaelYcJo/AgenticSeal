# Review round 2: 1797320447-the-pr-path-has-no-lanes

```iadd
target: 757d2542, fixes 0607ba6a..757d2542
```

This verifying round reads the fix diff `0607ba6a..757d2542`. That diff holds `run_path.py`, step 2 of `skills/implement/orchestration.md`, two new cases, `changelog.md`, the three correction rows of `frame/plan.md` *Judgments of the run* and round 1's close blocks. Round 1's stage-1 answers are carried as coordinates and not re-derived here. Those answers cover the lanes and their order, the body's `## User flow` section, the untouched text form of `agentic path`, and the breaks of `read_item` and of the forward edge. This round re-derived what the fix diff changed: the classes of a decision, step 2's sentence, and the records the diff wrote. `<clone>` stands for this round's `git clone --no-local` of the branch at `757d2542`, in the proofer's scratch directory. Every probe and break ran there through the clone's `bin/test`.

## Findings

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `_mermaid_form` now colours a decision as a pass only where `(question, answer)` is in `PASSES` (`skills/code-review/scripts/run_path.py:1307-1310`, the constants at `:342-343`). The answers a decision can carry are a closed set. A round's decision is `findings?` with `yes` or `no` (`run_path.py:663`). An inspection's decision maps `cleared` to `yes` and `withheld` to `no`, and passes `undecided` through as itself (`run_path.py:772`, the verdict words at `lib/fields.py:102-104`). So `REFUSALS` and `PASSES` together hold every answer but `undecided`, and the fix covers the class. The fix adds a branch and replaces no mechanism, as its `answer:` says. Round 1's probe, written again as `test_tmp_undecided_inspection_class` and run at the target, printed `class d4 pass` and no class line for `dinspection1` (`## Probes`). A second case of the same probe showed that a `withheld` inspection before an `undecided` one stays `refusal` and the `undecided` one takes no class. The body's section draws no inspection, so no body composed before the fix differs from one composed after it. The close's mutation claim is read and holds. With `elif` made `else`, the new case `Test_draw::test_accepts_an_undecided_inspection_in_neither_class` fails on `held == []`. Without `(FINDINGS_QUESTION, "no")`, its last assertion fails on `d4`. Without `(CLEARED_QUESTION, YES)`, `test_accepts_a_pass_and_a_refusal_in_two_classes` fails on `dinspection2` (`tests/skills/test_run_path.py:2835-2891`). The docstring (`run_path.py:181-186`), the comment (`run_path.py:338-341`) and `changelog.md:3` state the three cases. The frame's H1 and S3 still say "answered otherwise" (`frame/design.md:76`, `:93`). The first correction row corrects both, and the build follows that row.

```iadd
confirms: round-1#2
```
What holds: the second correction row (`frame/plan.md:80`) names the implementer as the drawer. It is the crafter that made the last build phase or the last fix pass, resumed below the threshold of the paragraph opening **A fix pass resumes the implementer** (`skills/code-review/orchestration.md:44`), a fresh crafter handed the phase records at or above it, and the orchestrator itself under `the session`. That is what the paragraph at `skills/code-review/orchestration.md:275-295` says at the target. The row opens with the words of a correction row, so *Scope* item 6 and rows A5 and A6 no longer state the drawer. The third correction row also names *Scope* item 6 and stands lower in the table. It corrects only where the step stands, and it cites the same paragraph for who draws, so the two rows do not disagree.

```iadd
confirms: round-1#3
```
What holds: step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* (`:81-87`) has the orchestrator obtain `user-flow.md` where `## User flow` owes it, "on every route, `straight to the PR` among them". It is obtained after the prefix row and before the `agentic pr-body <item> --records` run, and the step cites the paragraph opening **Where `frame/design.md` `## User flow` says the work changes a flow** for who draws it and how it is committed. That is what the third correction row states. The order matches the cited paragraph's own, which puts the drawing before the same `--records` run (`skills/code-review/orchestration.md:277-281`). The class of round 1's finding was each moment an orchestrator with no round must obtain a drawing. There are two: before the inspector, and after a `withheld` verdict over the drawing. The cited paragraph holds both (`skills/code-review/orchestration.md:290-292`, the sentence opening "Where an inspector's `withheld` verdict names `user-flow.md`"), and step 2 sends the orchestrator to that paragraph, so the fix reaches both. Round 1's `git grep` on `user-flow` and `User flow` over `skills/implement/orchestration.md` and `skills/code-review/gate-to-pull-request.md` was run again. At `0607ba6a` it printed nothing, and at the target it prints `skills/implement/orchestration.md:81`, `:82` and `:85`. The new case `TestDefinition::test_step_2_of_the_ticket_obtains_the_drawing_on_every_route` pins the step's three phrases, the drawing's place before the `--records` run and the cited paragraph's opening. A break of that opening failed it (`## Probes`). The close's mutation claim covers the step's three phrases and is read as a claim.

What matched: whether the change does what the issue asks, for the part the fix diff changed. The issue asks for colour "for a pass or a refusal". At the target only a pass and a refusal are coloured, and an inspection waiting on a person is drawn without either colour. Executed through the probe in `## Probes`, read at `run_path.py:1307-1310`.

What matched: whether what worked before still works. A round answered `yes` or `no` and an inspection answered `withheld` or `cleared` keep the classes they had at `0607ba6a`. `test_accepts_a_pass_and_a_refusal_in_two_classes` is unchanged, and the probe's `withheld` inspection stays `refusal`. The body's section, which draws rounds and no inspection, is unchanged. Step 2's other sentences are unchanged in the diff.

What matched: whether the tests protect the seams the fix diff touches. The fix diff touches two seams. The first is `_mermaid_form` with its `PASSES` constant, whose break the close's mutation claim holds; this round read that claim and did not run it. The second is step 2's citation with the paragraph it cites in `skills/code-review/orchestration.md`. No claim of the fix pass breaks the cited paragraph's side, because its mutation run changed only `skills/implement/orchestration.md`. So this round broke that side, and two cases failed (`## Probes`).

Each new case was read against its group. `test_accepts_an_undecided_inspection_in_neither_class` stands in `Test_draw` beside the pass-and-refusal case and holds the one answer that case does not hold. `test_step_2_of_the_ticket_obtains_the_drawing_on_every_route` stands in `TestDefinition` beside `test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector`. That case pins the cited paragraph, and the new case pins step 2, which no case held before.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Phase 3's runs (a) and (b) on the real path, which the phase's *Verified by* cell gives to the orchestrator after the last round | `gaps.md` *Not verified*, the rows of phase 3's runs (a) and (b) | the orchestrator |
| The prefix row of `frame/plan.md` *Judgments of the run*, which step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* has the orchestrator write after its runs | `frame/plan.md` *Judgments of the run* | the orchestrator |
| Whether GitHub's Mermaid renderer draws the three lanes readably, an empty lane among them, and whether the body draws withheld inspections; no renderer ran this round | `frame/questions.md` Q1 and Q2; `gaps.md` *Not verified*, its first two rows | the owner, at this pull request |
| The suite, the repository-wide lint and the typecheck, labelled `unverified` by the fix pass as contract rule 2 has it; this round ran none of them | `agentory/config.json` `Broad gate` | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round2.py -p no:xdist -s -q` in `<clone>`, two cases run once: `test_tmp_undecided_inspection_class`, round 1's probe written again, and `test_tmp_withheld_then_undecided` | 2 passed. A lone `undecided` inspection printed `class d4 pass` and no class line holding `dinspection1`. A `withheld` then `undecided` pair printed `class dinspection1 refusal` and `class d4 pass`, with `dinspection2` in no class |
| Break: the opening of the cited paragraph in `skills/code-review/orchestration.md` changed from "says the work changes a flow" to "states the work changes a flow", through the `Edit` tool; `bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:cacheprovider` in `<clone>` | 2 failed, 40 passed: `TestDefinition::test_step_2_of_the_ticket_obtains_the_drawing_on_every_route`, on its assertion that the cited paragraph stands, and `TestDefinition::test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector`; restored |
| `git grep -n -F -e "user-flow" -e "User flow" 757d2542 -- skills/implement/orchestration.md skills/code-review/gate-to-pull-request.md`, round 1's finding 3 evidence run again at the target | exit 0; `skills/implement/orchestration.md:81`, `:82` and `:85` |
