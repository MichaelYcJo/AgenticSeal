# Phase 3: 1796282373-each-agent-text-carries-what-its-step-acts-on

## What this phase found

**The frame holds for this phase, with the two findings below.** Judged against `frame/design.md` *Scope* items 2, 8, 9 and 10, H1 and H5, and `frame/plan.md` A18, A20 and A23, read at `dab57ef4f` before the first edit. `dab57ef4f` merges the release branch at `0a2350132`, which holds #1718, so the wait *Overlap with the release* gives this phase is met. The three citations of `skills/implement/fold-and-reframe.md` that item 9 and R12 name stood there as #1718 leaves them. Every part item 2 names stood in `agents/framer.md` as H1 maps it. No `chosen` row and no handover was left unkept.

**Moved whole, and shown whole.** A script under the scratch directory set the parts of `agents/framer.md` at `dab57ef4f` that item 2 names beside the text of `skills/implement/framing.md` from its step 1 on, both flowed to one line, and printed each word-level difference (executed). The differences are these and no other:
- the step numbers H1 re-points: steps 3 to 7 and 9 as 1 to 6, "a question of step 7" as step 5, "steps 4 to 6" as 2 to 4, "(step 10)" as step 7, and "steps 4 and 5" in **Bound each call** as 2 and 3;
- each reference to a rule "above" or "below" that the move separates, written as the rule's file and lead: `agents/framer.md` *A design states its rule changes* twice, `agents/framer.md` *A question a command answers is answered by running it* twice, "the guide above" as the guide of `agents/framer.md` *A frame states the plan and leaves the code to the build*, and "the `routing.md` of step 1" as step 1 of `agents/framer.md` *Order of work*;
- the sentence that opens step 7, and the heading `## Rules`.
One re-point is of the same kind as H1 names without the word "above": the checklist rule's "on the first ground of the guide" names the guide by its file and lead, because the guide stays in `agents/framer.md`. Judged against H1 and A18.

**References the move separated inside `agents/framer.md`, re-pointed by item 9.** *Job*'s sentence "Every step below is written to this question" now names each step of `skills/implement/framing.md` *Order of work* beside the steps below. The guide's table cites the checklist rule by `skills/implement/framing.md`. The probe rule cites step 4, the residue rule step 5, and **A design states its rule changes** step 3, each of `skills/implement/framing.md` *Order of work*. The paragraph R3 names is gone, and step 3 holds its fact.

**Choices from `left to the build` row A23.** The proofer of the round after this phase reads these against H1 and H5.
- Step 3 of `agents/framer.md` reads: "Where your spawn asks you to draw the frame, open `skills/implement/framing.md` and follow its *Order of work*. Where your spawn sends you a fold, or a routed `regression:`, open `skills/implement/fold-and-reframe.md` in its place, and open `skills/implement/framing.md` only where a decision has you write what one of its rules governs: a phase's row, a search cell or a fact of the checklist." It names both paths and each condition, as item 2 asks.
- The new file is titled "implement, a first frame's order and rules". Its first paragraph names the framer and step 3 of `agents/framer.md` *Order of work*, and says that step tells which spawn follows the file whole and when a fold opens it. The paragraph does not state the conditions again, so step 3 is their one home. No issue number stands in the file (H5, G13).
- Step 7's opening sentence reads: "A first frame's report, which you hand back at step 5 of `agents/framer.md` *Order of work*, holds this list." The moved sentence "The report stands without a file opened beside it:" follows it unchanged.

**A sentence the build finds to read two ways (`frame/design.md` *Scope*, Out: named here and changed by no phase).** H1 puts the writing-style read at step 4 of `agents/framer.md`, after step 3, while the write it precedes is step 6 of `skills/implement/framing.md`, which a first frame reaches inside step 3. The step's own words, "Before writing", give the order. A reader who takes the numbered order instead opens the section after the frame is written. Who reads this: the orchestrator, which sends it to the framer's fold if it judges the step should move.

**A gap of the frame, filled with nothing: a list of the policy root does not name the files cut for a step.** `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* names the files "cut from those for the step that opens them" whose change asks for a `### Process changes` table. At `803dcc100` the list names `skills/implement/fold-and-reframe.md` among others, and none of `skills/implement/framing.md`, `skills/code-review/merge-round.md`, `skills/code-review/file-length.md` and `skills/verify/one-run-of-two.md`, which phases 1 to 3 cut. A later work item that changes only one of those four is not asked for the table. The frame's checklist leaves no further place in the policy root to the build, so the phase changes nothing there. Who reads this: the orchestrator, which sends it to the framer's fold as an operation of `## Rule changes`. No check reads the list (`git grep -n fold-and-reframe` outside `tests/` and the work items prints it in prose alone, executed).

**A frame statement the tree refuses, which this phase does not write.** `tests/text/test_a_cited_commit_outlives_the_squash.py` fails on `frame/design.md` G24, which cites `f736789b2`, a commit of #1718's branch that no `main` or release ref holds since that branch was squashed into `0a2350132` (executed, the case's failing line names the coordinate). The phase leaves `frame/design.md` unchanged (`git diff --quiet HEAD` on it exited 0, executed), so the case fails the same way at `dab57ef4f`. Who reads this: the orchestrator, which folds G24 to cite the squash commit or the path at HEAD.

**Cases written test-first, and seen red.** Four new cases in `tests/text/test_a_moved_rule_leaves_its_definition.py`, the group that holds the rules a definition no longer carries:
- `test_the_framer_keeps_no_rule_or_step_of_a_first_frame`: each of the five leads stands in `skills/implement/framing.md` *Rules* and not in the definition, and each moved step's opening words stand in that file's *Order of work* and not in the definition.
- `test_the_framers_step_3_sends_each_kind_of_spawn_to_its_file`: step 3 names both paths and each condition.
- `test_framing_opens_by_naming_its_reader_and_the_step` (H5).
- `test_the_mark_rule_leaves_what_a_design_owes_to_the_repositorys_policy` (item 8 and R12).
Shown red against the tree at `dab57ef4f` with the cases added and nothing else changed: 4 failed (executed). The first fails at the assertion that the first lead is not in the definition, the guard it names. The second fails at the assertion for the path of `skills/implement/framing.md` in step 3. The third fails opening the file, which did not stand. The fourth fails at the assertion for item 8's sentence. The fold file's half of the fourth was shown red by the mutation below.

**Mutation over the units that add behaviour.** The units are step 3, the mark rule's new sentence, the new file's opening and the fold file's re-pointed citation (executed, each run):
- `bin/agentic mutate agents/framer.md` with five `--replace` pairs: the fold file's path, the condition "only where", "the repository's policy", the routed `regression:`, and the path of the file a frame follows. Result: 5 mutants, 5 red, 0 survived.
- `bin/agentic mutate skills/implement/framing.md` with three pairs: the step named in the opening, the party named in it, and the lead of **Bound each call**. Result: 3 mutants, 3 red.
- `bin/agentic mutate skills/implement/fold-and-reframe.md` with the citation of *A removal is named once, at the frame* broken: red at the line that pins it.
`git status --short` printed nothing after each run. The move itself adds no behaviour and owes no mutation (`skills/verify/SKILL.md` *The narrow command still has to be able to fail*). The census below is its proof.

**Census of the units only moved, and the cases re-pointed (R13).** These cases proved the moved text in `agents/framer.md` before the phase. Each now reads the file that holds the words, with its docstring or comment naming the new place. All passed at `baae9f4d7`:
- `tests/text/test_a_frame_names_what_the_build_fills.py`: the checklist rule, its four items, and the judging step;
- `tests/text/test_the_rules_have_one_owner.py`: rule 36 of `RULES`, the bounded reads, *Grounding*, the residue rule's citation, the report's list, the real-path paragraph's three cases, the fold's citations and the batch's citation;
- `tests/text/test_review_axes.py`: the parity config at step 2;
- `tests/text/test_the_handoff_before_round_one.py`: the bound on each call;
- `tests/behaviour/test_waiver_decided_at_start.py`: the framer's half of the frame reading;
- `tests/text/test_a_question_says_who_can_answer_it.py`: a docstring only.
`tests/behaviour/test_a_cited_section_stands_in_its_file.py` and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passed with `skills/implement/framing.md` tracked; the first refused two citations in a case module until they were re-pointed.

**Runs, and which are not here.** Executed at `baae9f4d7`, and the three changed modules again at `803dcc100`:
- `bin/test tests/text tests/behaviour -q`: 1081 passed, 19 skipped, 1 failed. The failure is `test_every_cited_commit_outlives_the_squash` on `frame/design.md` G24, above.
- `xargs bin/test -q` over the 10 files `git grep -l -e framer -e framing -e fold-and-reframe -e sdd-design -e sdd-plan -e 'implement/orchestration' -- tests ':!tests/text' ':!tests/behaviour'` lists: 1439 passed. Every file belongs to a suite `bin/test` runs, so no command the cell leaves out is named missing.
- `uvx ruff format` and `uvx ruff check` over the seven changed test files: unchanged, clean.

**S1 for this phase, quoted.** The command of `frame/design.md` G1: `git archive 25c8efa25 agents skills` extracted to `<scratch>/at-25c8efa25`, then `python3 .github/scripts/release_report.py --against 25c8efa25 --at <scratch>/at-25c8efa25 --root <scratch>/clone-baae9f4d7`, the clone a `git clone --no-local` of the worktree at `baae9f4d7`. The `preload` rows:

| Row | At `25c8efa25` | At `baae9f4d7` | Change |
|---|---|---|---|
| crafter | 31,483 | 31,412 | -71 |
| framer | 47,628 | 38,944 | -8,684 |
| inspector | 40,548 | 40,097 | -451 |
| proofer | 39,020 | 35,401 | -3,619 |
| tracer | 26,669 | 26,666 | -3 |

Each row reads fewer bytes than at `25c8efa25`, which is this phase's cell. `803dcc100` changes two comments of case modules, which no row counts.

**What phase 4 meets in these rows.** The merge of the release branch brought #1718's rule 19 into `skills/agent-contract/SKILL.md`, which every row counts: the file is 14,032 bytes at `9ca832531` and 14,439 at `dab57ef4f`, and between those commits it is the one file under `agents/`, `skills/core/` and `skills/agent-contract/` that changed (executed, `wc -c` and `git diff --stat`). At `c43a7b8f6` the crafter's row stood 478 bytes under its bytes at `25c8efa25`, the tracer's 410 and the inspector's 858 (`frame/design.md` G25). At `baae9f4d7` the margins are 71, 3 and 451. A rewrite of the contract or the core in phase 4 that adds 4 bytes or more puts the tracer's row over its bytes at `25c8efa25`, and S1's row then names it as a part of the frame that does not hold.

**Further places that cite or state what this phase moved (A24).** A sample: each search reads one spelling at a time.
- `git ls-files | xargs grep -n -E 'framer\.md'`, outside `agents/framer.md`, at `dab57ef4f` (executed). Beyond item 9's list it printed the case modules re-pointed above, and `tests/text/test_a_question_says_who_can_answer_it.py`, whose docstring named the report's split, re-pointed. The rest cite the guide, *Job*, *Never*, the probe rule or rules that stay, and stand.
- A script under the scratch directory that flows each tracked file outside `agentory/threads/` to one line and matches a step number after `agents/framer.md`, "step N of `agents/framer.md`", "framer's step N", the old lead "Before you answer a decision to fold", and each moved lead or the mark rule's lead after `agents/framer.md` (executed at the build commit). It printed the new file's own citations of steps 1 and 5 of `agents/framer.md` and the new cases, and nothing that cites an old place.
- `git grep -n -i -e 'search you write into a cell' -e 'verified by its suites' -e 'fact of the checklist' -e 'Bound each call' -e 'reading of the frame is answered' -e 'first frame.s'` outside the work items, `tests/` and the new file printed the four re-pointed citations alone.
- `git grep -n -i framer -- docs CONTRIBUTING.md` filtered for a step, *Order of work* or a moved rule printed `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, whose sentence "the framer's half is `agents/framer.md`" the first operation of `## Rule changes` corrects.
Not reached: a citation in other words than these spellings. The round's read stands on the list.

**The account of the read.** It stands in the crafter's hand-back, as `skills/implement/SKILL.md` *The account of that read quotes its commands and describes no read in other words* states. The read ran at `803dcc100` with `bin/agentic range agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on --from dab57ef4f --out <scratch>/range2.txt`.
