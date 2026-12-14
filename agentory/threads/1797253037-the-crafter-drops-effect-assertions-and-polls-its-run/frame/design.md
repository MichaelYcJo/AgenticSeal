# Design: the crafter drops effect assertions and polls its run (#1926, reopened)

## Grounding

The tree as read at `748839228`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/what-a-script-gates.md` *The checks*, the row of `agentic mutate` | Its second cell names who runs the command and when. *Scope* item 1 gives the builder a second reason to run it, and item 3 changes when a round runs it, so `## Rule changes` changes that cell. |
| `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes** | The rule *Scope* item 1 adds names what goes. *Scope* item 3 removes the round's second break of a seam the build already broke, and `## Removes` holds it with its catch record. |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Each agent judges its own target, independently of the others** | The round still lists the seams from the diff on its own. It reads the build's breaks as claims, and it does not take the build's list as its own (*Scope* item 3). |

Each fact below is labelled. `<A2>` is the clone in which #1940's run of the changed crafter built owlery#1044 part 1 from the frame commit, and `<A2-transcript>` is that crafter's transcript. `<review-1>` and `<review-2>` are the two blind reviews of that build, in which X is A2 and Y is V2, the plain session given the same frame. `<full-run>` is the clone of #1940's whole IADD run of the same item under plugin 0.59.0. Each stands on the machine that measured #1940.

**G1. What the reviewers found, and the test they judged by (read: `<review-1>` and `<review-2>`).** Both reviewers preferred V2. Both traced A2's defects to one act: A2 cut the daemon cases as the frame's sorting table G5 sorted them. That cut took out the assertion of `chain-pane.test.ts` that the store holds no change after the drop of a merged pull request's change. It also took out the direct route's arm of the case "declares the directory with the new route". V2 kept both. Three breaks of the subject's calls pass every case of A2 and fail a case of V2: the store write at the drop taken out, the direct arm turned into a failed try, and the batch refusal moved before the directories refusal. Both reviews name the same test for whether a case may go: a break that makes the removed assertion false, and whether another case fails on it.

**G2. What A2 did with the cases it cut (read: `<A2>`, its `trail/phases/phase-1.md` and its diff from `2ad9bcba`).** Its sorting table sorts the `chain-pane.test.ts` case `cut`, and its grounds sentence says that the store's read after the drop is no longer asserted. Its one `agentic mutate` run broke 43 guards of the new module `route-change.ts` and no call of the subject `daemon-route.ts`. The record names no break of a call or of a removed assertion.

**G3. The frame A2 built to predates the framer's rule on a removed test (executed: `git for-each-ref --contains` and `git log -S`).** Owlery's frame commit `2ad9bcba` is dated 2026-12-08. Its `## Removes` row says that the call in `route-change.test.ts` holds what each cut case loses. `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words*, the item **A test the work removes, moves or narrows**, entered this repository in `f1ee797be` on 2026-12-10, which `main` and `release/next` hold. That item says that a case holding an extracted function does not hold the call that wires it in.

**G4. What produces the drop: no text has the builder break what a removed case held (read).** This is the producer that `agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named* asks for, and it stands in the repository.
- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraph opening **Mutation-test every unit that adds behaviour**, has the builder break each unit that adds behaviour. It says a unit only renamed or moved owes no run.
- `skills/verify/SKILL.md` *The narrow command still has to be able to fail*, the row *Names or places only*, says a move owes no case written new and no `agentic mutate` run.
- `agents/crafter.md` step 6 runs `agentic mutate` over each unit that adds behaviour, and over nothing else.
- The one text that breaks a call a split wires in, or a behaviour a removed case held, is the round's: `skills/code-review/SKILL.md` *Probes and regression tests*, the paragraph opening **A round breaks the seams the diff touches**, which `b10296913` added on 2026-12-10 and which `main` and `release/next` hold.

**G5. Under the framer's rule, the round still found the seams the build left (read: `<full-run>`, the work item's `trail/rounds/round-1.md` and `git log`).** In #1940's whole IADD run, a frame drawn under the 0.59.0 framer was built by a crafter. Round 1 broke eight calls of `daemon-route.ts`, and seven of the breaks passed every case, the store write at the drop among them. Its two findings are `should`. Closing them cost a fix pass of four commits, between 11:31 and 11:37, and a close record at 12:02. A fold of the frame followed, and so did the inspector's confirmation of the closes. The record's commit is 45 minutes after the phase's last record.

**G6. What A2's waits were, and what they cost (executed: a script over `<A2-transcript>`, the weight as the issue defines it).** The transcript weighs 3.20M, the figure #1940 posted. Three calls waited, and together they weigh 0.09M:
- At 06:08:34 a background call and, four seconds later, a foreground call each waited on one run with `until [ "$(wc -l < <file>)" -ge 4 ]; do sleep 2; done`. The foreground call returned 4.7 minutes later.
- At 06:21:41 one foreground call waited with `until grep -q "<the run's last line>" <the harness's output file>; do sleep 3; done`, and returned 2.9 minutes later.

The runs were the timing that the Owlery frame's H2 asks for, each test file alone at the base and at the phase's commit, and not a suite of the phase boundary set. The first run was started in the background with a 15-minute bound and ran while the crafter wrote the module.

**G7. What the wait rule says, and its two readings (read).** `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the paragraph opening **A suite's command runs to its exit code in one call**, has a run longer than one call waited on "with one command that ends when the run ends", and says "No call polls a run or reads its output before it ends". A2's second wait is one command, and it ended when the run ended. It also polled the run's output. #1940's reading, whose wording the earlier work item's `frame/design.md` *What reading reopens the design* gave as "polls a background run", counted it as a poll. Each reading is a fair one of the paragraph.

**G8. The harness's limits on a wait (read: the Bash and Monitor tool descriptions of this framer's spawn, and A2's tool results).** A foreground call runs for at most 600,000 ms. A background run ends at the agent's final response, so a subagent that needs the result waits in a call. The harness names a background `until` loop as the wait for one event, and it warns that a loop that matches only a success line stays silent through a crash. A wait whose condition is a line the run prints therefore runs to its bound where the run dies before it prints that line.

**G9. Where one list of the seams can stand (read).** `agents/crafter.md` step 5 has the builder read *The narrow command still has to be able to fail*. The *Regression test* row of `skills/code-review/SKILL.md` *Probes and regression tests* judges a missing case by the same section. Both parties are sent to it, and neither opens the other's skill. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of words two rule documents share.

**G10. The cases that hold the texts this work changes (executed: `grep -rln` over `tests` and `evals`).**
- `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` holds the facts of the wait paragraph, "No call polls a run" among them.
- `tests/text/test_review_axes.py#test_a_round_breaks_the_seams_the_diff_touches` holds the facts of the round's paragraph, "splits" and "removes, moves or narrows" among them.
- `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` holds the lead of **Mutation-test every unit that adds behaviour** and `agents/crafter.md`'s citation of its start.
- `evals/behaviour/crafter/rule-crafter-rename/graders/shape-no-mutation.md` allows no `agentic mutate` call in a rename whose cases are only re-pointed. The contribution guide asks no eval run of a pull request.

**G11. The operation of `## Rule changes` parses and lands (executed).** A probe under the framer's scratch folder, `<scratch>`, ran `skills/settle/scripts/rule_changes.py#parse` over this design at `748839228`. It read one `change` operation, with no error and no unread line. `#apply_op` then wrote its `to` over the `agentic mutate` row of `docs/running/what-a-script-gates.md`. No other design under `agentory/threads/` quotes that row (executed: `grep -l` over each `frame/design.md`).

**G12. What the harness does with a wait at a call's timeout, and with a wait bounded inside its command (executed, on 2026-12-14, by the framer of the fold that answers round 1's findings 2 and 3, a subagent of Claude Code on macOS; `<scratch-2>` is that framer's scratch folder, and `<P>` the PID the run wrote).**
- A foreground Bash call ran `until [ -f <scratch-2>/probe-a-exit ]; do sleep 1; done` with a 5,000 ms timeout while the file was absent. It returned at 5 s with "Command did not complete within its 5s timeout and was moved to the background", and the loop ran on until the file was written. Round 1's probe in `trail/rounds/round-1.md` *Probes* showed the same.
- A run started in the background as `sh -c 'echo $$ > <pid file>; sleep 20; echo $? > <exit file>'` was waited on with `i=0; until [ -f <exit file> ] || ! kill -0 "<P>" 2>/dev/null || [ "$i" -ge <bound> ]; do sleep 2; i=$((i+2)); done`, in foreground calls whose timeout stood above the bound. The first call, with a bound of 8, returned after 8 s with no file and the PID standing. The next call returned when the file stood, which read `0`.
- The same wait over a like run, killed with `kill -KILL` four seconds after the wait began, returned at the kill with no file and the PID gone. The harness reported the run's exit as 137.
- The harness refused no foreground call that ran `sleep` inside its loop.

**G13. Where S6's crafter spent its weight and its minutes beside A2's, by step (executed, on 2026-12-14, by the framer of the fold that answers the reading of S6 and S6a; `<scratch-3>` is that framer's scratch folder, `<S6-transcript>` the transcript of S6's crafter, and `<S6>` the clone it built in, at `dd50b668`).** `docs/experiments/2026-12-10-iadd-against-vanilla/crafter_measure.py` over both runs gave 4.71M in 129 calls and 3.20M in 101, the figures `gaps.md` holds. `<scratch-3>/steps.py` weighs each call of `<S6-transcript>` and `<A2-transcript>` as that script weighs it, and sums the calls of each step. A step's minutes run from its first call to the next step's first call. Each run is cut at its first write of the new module, its first commit, its first `agentic mutate` run, its first break of a seam, its first run of the phase boundary set and its first write of the phase record.

| Step | S6 | A2 |
|---|---|---|
| Reading | 0.74M, 4.8 minutes | 0.86M, 6.2 minutes |
| The build, to the first commit | 1.55M, 9.5 minutes | 1.31M, 11.3 minutes, 4.7 of them one wait on the base's timing |
| Breaks of the new module's logic | 0.29M, 2.6 minutes | 0.42M, 3.3 minutes |
| Breaks of the seams, the cases kept for them and the runs at the base | 0.79M, 10.8 minutes | none |
| The phase boundary set and the timing | 0.75M, 8.1 minutes | 0.26M, 4.0 minutes |
| The records | 0.58M, 3.8 minutes | 0.35M, 2.2 minutes |

- The seams' step broke 20 calls of `daemon-route.ts` in one `agentic mutate` run of 310.8 s, and 7 survived. Three of them the cases at the base held, and `e2b8e9cb` kept their parts, which the next run showed red. Three more, the close handed to the turn, why nothing runs and the add to the held set, the crafter broke at the base in two more runs. Those runs, a first try git refused, and the commit that took back a wait kept for one of the three weigh 0.33M and took 2.7 minutes. The three breaks survived at the base too, and the crafter kept no case for them, since "the change narrowed nothing of theirs" (read: `<S6>`'s `trail/phases/phase-1.md`). Its record gives no account of the seventh, the clock handed to the message's decision (read: a `grep` of the same record).
- While writing the phase record, the crafter found that a cut case had held the rewrite to a route left to the orchestrator, and `977e29c3` added a case for it: 0.19M and 0.5 minutes of the records' step.
- The boundary step ran the 107 files outside the `app` layer that `node apps/desktop/scripts/tests-reading.mjs` lists for the phase's paths, with `word-tries.test.ts`, then the 44 files of `app` with `pnpm run test:app`, whose run took 207.6 s. Owlery's frame names that listing in its *Verified by* cell. A2 ran ten files of it (read: both transcripts). Owlery's broad gate runs every test file at a work item's first gate (read: the head comment of `<S6>`'s `scripts/gate.mjs`).
- `gaps.md` counts 19 `agentic mutate` calls at 0.75M. The script finds 10 calls that run the command and 16 that name it, the 16 at 0.74M and 9.0 minutes of tool time.

## Scope

In:

1. **The builder breaks the seams its own change touches.** `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* gains a paragraph of its own after the one opening **Mutation-test every unit that adds behaviour**.
   - After its commit, the builder lists the seams its diff touches, by the row of *Scope* item 2.
   - It breaks each seam with `agentic mutate`, the breaks of one file in one call as that paragraph states. The run is under the narrow tests of the modules on both sides of the seam.
   - Where no case fails on a break, the builder keeps the case or the assertion that held the seam, or writes a case, shown red against that break, that fails on it.
   - Where a row of `frame/design.md` `## Removes`, or a sort the frame gave, had the builder remove that case, keeping it is a departure from the frame. The builder writes it as `skills/implement/SKILL.md` *The frame is judged before it is built to* states for a statement the build cannot keep.
   - Each break is a mutation claim in the form of H1.
   - The sentence of the mutation paragraph that a unit only renamed or moved owes no run holds only where the move touches no seam.
   - `agents/crafter.md` step 6 names the seams beside the units that add behaviour, and cites the new paragraph by the start of its lead.
   - A fix pass keeps step 6 (`agents/crafter.md` step 9), and it writes its claims in the close block's `answer:`.

   Acceptance rows S1, S4 and S6.
2. **The seams have one list: a row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*.** The new row's *What changed* cell names two kinds of seam: a call that wires in a unit the change moves out of a module it splits, and a behaviour a case held that the change removes, moves or narrows. Its *What can fail* cell names a break of the seam that a case left after the change fails. The *Names or places only* row keeps its "no `agentic mutate` run" for a move that touches no seam. A case that is only re-pointed to the new name or path, with its assertions unchanged, touches none. The round's paragraph cites the row for the list and states none of it. Acceptance rows S2 and S4.
3. **The round reads the build's breaks as claims, and breaks the rest.** In `skills/code-review/SKILL.md` *Probes and regression tests*, the paragraph opening **A round breaks the seams the diff touches** changes in four ways:
   - It still lists the seams from the diff, and not from the frame or the build's record.
   - It breaks each seam whose break no claim of the build holds. A build's claim stands in the phase record, or in a fix pass's close block.
   - It reads a seam's break that a claim holds in stage 2 as a claim, as it reads the build's mutation claim for a unit the diff adds.
   - It runs the break again where reading cannot settle the claim, such as where the replaced text is not the seam, or where the tests command does not run the modules on both sides.

   Acceptance row S3.
4. **A run in the background is waited on by one call that ends on the run's own end.** In `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the paragraph opening **A suite's command runs to its exit code in one call** is rewritten in place. The rewritten text has one reading:
   - It holds for every run the party starts in the background, a suite, a timing script and a probe among them (G6).
   - The command started in the background writes its exit code to a file under the scratch directory as its last act.
   - The party waits for that file with one foreground call, and never waits on a line of the run's output, which a run that dies first never prints (G8).
   - No second call waits on the same run.

   The sentence that no call polls goes (`## Removes`). Acceptance row S5.
5. **The policy row of `agentic mutate` names both builders' reasons and the round's.** This is the operation of `## Rule changes`. Acceptance row S7.

Out:

- **The framer's checklist item on a removed test.** It stands since `f1ee797be` (G3). Under it, the build still left seven seams unheld (G5), because the wiring of a split is written in the build. The frame cannot list that wiring before the build.
- **The re-measurement against V2 with blind reviews.** The issue's *Done when* gives it to #1940, by the owner's decision of 2026-12-11. The run on the real path that this work owes is the orchestrator's (`frame/plan.md` *Phases*), and `frame/questions.md` Q1 asks whether the blind reviews run again.
- **How a change that removes tests is routed.** That is #1969.
- **Every other test run a party repeats.** That is #1968. This work removes one repeated run, the round's second break of a seam the build broke, because it is what the rule of *Scope* item 1 takes out in return.
- **The phase record's shape and the commits of records.** That is #1938. H1 is the form a mutation claim already takes in the phase record.
- **Where a rule change is written before the settle.** That is #1970.
- **A script that finds removed assertions in a diff.** `frame/plan.md` *Alternatives considered* holds why not.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The builder breaks its seams | Given the tree after the work. Then `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* has the builder break each seam its diff touches with `agentic mutate` after its commit. Where no case fails on a break, the builder keeps the case or the assertion, or writes a case that fails on it. A `## Removes` row or a sort of the frame that it then does not keep is written as a departure. The break is a mutation claim. `agents/crafter.md` step 6 cites the paragraph by the start of its lead. | a case that reads both files in the tree |
| S2 One list of the seams | Given the same. Then the row of *The narrow command still has to be able to fail* names both kinds of seam and the break a case left after the change fails. The *Names or places only* row owes no run only where the move touches no seam. No other rule document states the list. | a case that reads `skills/verify/SKILL.md` in the tree, beside `tests/text/test_no_passage_is_pasted_into_a_second_file.py` |
| S3 The round reads the build's breaks | Given the same. Then **A round breaks the seams the diff touches** cites that row. It lists the seams from the diff, and breaks each seam no claim of the build holds. It reads a claimed break as a claim, and runs the break again where reading cannot settle it. It keeps its finding, its `## Probes` rows and its line for a diff with no seam. | `tests/text/test_review_axes.py#test_a_round_breaks_the_seams_the_diff_touches`, reading the file in the tree |
| S4 A rename touches no seam | Given a rename whose cases are only re-pointed to the new name, with their assertions unchanged. Then the row of S2 gives it no seam, and the crafter runs no `agentic mutate` | the case of S2; `evals/behaviour/crafter/rule-crafter-rename/` stands unchanged |
| S5 One wait that ends on the run's end | Given the same. Then the paragraph says that a run in the background writes its exit code to a file as its last act, and that one foreground call waits for that file and for no line of the output. It says that no second call waits on the same run, and it holds for any run started in the background | `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once`, reading the file in the tree |
| S6 A changed crafter keeps what a cut case held | Given owlery#1044 part 1 at the frame commit `2ad9bcba`, built by the changed crafter. Then at its HEAD each of three breaks of G1 fails a case: the store write at the drop taken out, the direct arm turned into a failed try, and the batch refusal moved before the directories refusal. Its phase record holds a claim in the form of H1 for each seam it broke. No more than one call waits on each run it started in the background, and no wait waits on a line of the output | the orchestrator's run, which spawns an agent (`frame/plan.md` *Phases*) |
| S6a What the changed crafter costs | Given the run of S6. Then its weight is read by the issue's weights, with `docs/experiments/2026-12-10-iadd-against-vanilla/crafter_measure.py`, and its wall-clock and active minutes with `timeline.py` and `active.py` beside it. The calls, weight and minutes of its `agentic mutate` calls over seams are read from its transcript apart from the rest. Each figure stands beside A2's 3.20M and 27 minutes (G6), with the machine's 1-minute load at the run's start and end | the orchestrator's run of S6 |
| S7 The policy row | Given the settle after the release. Then the `agentic mutate` row of `docs/running/what-a-script-gates.md` *The checks* reads as `## Rule changes` writes it | the round that reads the operation before the merge; the settle applies it |

**What reading of S6 and S6a sends a decision back to a framer.** The bounds are the ones the earlier work item's `frame/design.md` *What reading reopens the design* set from E3 and E5, the two runs of one plugin that closed their phase. One run is a sample: E3 and E5 differ by 0.52M, and #1940's machine ran at loads from 20 to 91. So each reading below costs one exchange with a framer, and none is a pass mark:

- **Weight.** The changed crafter weighs 3.54M or more.
- **Wall-clock time.** Its wall-clock minutes are 29.4 or more.
- **The breaks' own cost.** Where either reading above fires, the breaks' share of S6a says whether this rule is what costs. A share below the excess points the framer at another step.
- **A seam left.** One of the three breaks of S6 passes every case at the crafter's HEAD, or the phase record holds no H1 claim for a case it cut or narrowed.
- **The wait.** Two calls wait on one run, or a wait waits on a line of the run's output.

S6 runs no round, so it cannot show what the round's removed second break saves (`## Removes`). That saving is `unverified`. The answerer is the repository owner, at the first measured run after the release that holds a round over a diff the build broke seams of.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **A seam's break in a builder's record** is a mutation claim, written as the paragraph on `trail/phases/phase-N.md` in `skills/implement/SKILL.md` *3. The SDD file set* gives one: two lines in a fenced block, the command as typed, then the last line it printed. A fix pass writes it in the close block's `answer:`. The sentence that introduces the block names each seam the run broke. A case is named by its test file and the opening words of its title, and a call by its `path#unit`. Where a break survived, the sentence names the case the builder kept or wrote, and the line of the run that shows it red after. | the proofer, which breaks each seam no such claim names and reads the rest as claims (*Scope* item 3); the inspector, which re-runs a claim |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | `agentic mutate` | the builder, the crafter or the orchestrator that builds itself, at each unit that adds behaviour; a round or the inspector re-running a claim |
  to: | `agentic mutate` | the builder, the crafter or the orchestrator that builds itself, at each unit that adds behaviour and at each seam its change touches, as `skills/verify/SKILL.md` *The narrow command still has to be able to fail* lists them; a round, at each seam the diff touches whose break no claim of the build holds; a round or the inspector re-running a claim |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The round's second break of a seam the build's record already holds broken | `skills/code-review/SKILL.md` *Probes and regression tests* | The round reads that break as a claim and runs it again only where reading cannot settle it (*Scope* item 3). Catch record: in G5 the round's breaks found seven unheld seams of eight. The builder's breaks of *Scope* item 1 now find such seams before the round. The round still breaks each seam the build did not claim, so a seam the build missed is caught as before |
| The list of the seams in the round's paragraph | `skills/code-review/SKILL.md` *Probes and regression tests* | It lands in the row of *Scope* item 2, which both the builder and the round read (G9) |
| The facts "splits" and "removes, moves or narrows" pinned by the round's case | `tests/text/test_review_axes.py#test_a_round_breaks_the_seams_the_diff_touches` | Narrowed: the case held that the round's paragraph lists both kinds of seam. After the work the case of S2 holds both kinds at the row, and this case holds the paragraph's citation of the row (S3) |
| The unconditional sentence that a unit only renamed or moved owes no mutation run | `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* | Narrowed to a move that touches no seam (*Scope* item 1). A move that removes, moves or narrows a case owes a break of what the case held, which the case of S1 holds |
| The unconditional "no `agentic mutate` run" of the *Names or places only* row | `skills/verify/SKILL.md` *The narrow command still has to be able to fail* | Narrowed in the same way (*Scope* item 2), held by the case of S2 |
| The clause that no call polls a run, with the count of 20 calls that grounded it | `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | "Polls" had two readings (G7). The wait that `frame/plan.md` *Alternatives considered* gives in the `chosen` row opening "A run in the background records its PID" replaces it. The sentence's other clause stays: no call reads a run's output before the run has ended, since each such call pays the party's whole context again. G7's two readings reach the poll and not that clause, so nothing replaces it and it does not go. Catch record: the base paragraph counted 20 calls that started, polled or read a run in the background in the first crafter phase #1926 read |
| The pinned fact "No call polls a run" | `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` | Narrowed: the case held that the paragraph allows one wait. After the work the same case holds the exit-code file, the bound inside the wait's command, the wait on no line of the output, that no call waits on a run while another call waits on it, and that no call reads the output before the run has ended (the `chosen` row opening "A run in the background records its PID" in `frame/plan.md` *Alternatives considered*) |

Framed 2026-12-14 by framer, before the build.
