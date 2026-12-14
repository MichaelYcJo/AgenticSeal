# Review round 1: 1797253037-the-crafter-drops-effect-assertions-and-polls-its-run

```iadd
target: a3016514f against release/next
```

A finding round over the whole build, `99a5f12ed..a3016514f`. The base is `release/next` at `99a5f12ed`, which is also the merge base, so the range holds no merge of the base. The round worked in a `git clone --no-local` of the branch's worktree under its scratch directory, written `<scratch>` below. It read #1926's body and its five comments, the last one the reopening, then the diff and the texts the diff cites, and reached its answers to stage 1 before it opened the frame. It then read `frame/plan.md` *Judgments of the run* (no row opens as a correction row), `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` whole at the target. No earlier round exists. The repository declares no `agentory/parity.json` and no `File length` key. No case the diff adds drives a window or a process it does not own: each case reads a text file of the tree.

Carried, not re-established: the framer's readings G1, G2, G5 and G6 of `frame/design.md`. They stand on the blind reviews, A2's clone and transcripts, and the full IADD run on the machine that measured #1940, which this round did not open. The round re-derived G3, G4, G9 and G10 from the tree.

The implementer's account, checked against the code. Claimed in `trail/phases/phase-1.md`, the paragraph opening **What this phase did not write**: "No other file stated ... the unconditional rename sentence", from a search on three spellings. Found: `skills/code-review/SKILL.md:240` states the same fact in other words, which finding 1 names. Claimed in the paragraph opening **Each negative guard seen red**: the three `agentic mutate` runs are "the builder's breaks of the seams of *Scope* item 1". Found: each run puts a removed sentence back and shows a new negative guard red. None makes a narrowed case's removed assertion false, such as "splits" taken out of the seams' row. The round ran those breaks itself, and every one went red (*Probes*), so the narrowed cases' behaviour is held and no finding stands on the claim.

Each new case was read against its group. `tests/text/test_a_builder_breaks_the_seams_its_change_touches.py` declares no `TARGET`. No other file holds the facts it holds: `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` holds the mutation paragraph's lead and its citation, and not the seams. One assertion of `test_the_crafter_cites_the_seam_rule_by_the_start_of_its_lead` (`tests/text/test_a_builder_breaks_the_seams_its_change_touches.py:87`) compares two constants of the test file with each other, so it pins nothing of the tree. The two assertions above it hold S1's citation, so this is no finding.

The verify skill's seams row (`skills/verify/SKILL.md:307`) says "a case that holds only the extracted unit does not hold the call". That is the fact `skills/implement/framing.md:279-280` states for the framer. The two parties open different files, and the words differ, so `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passes them. The round weighed this against `skills/core/SKILL.md` *The rule a mechanism is kept against* ("A fact has one source"). It opens no finding, since neither party opens the other's file today.

The operation of `## Rule changes` was read before the merge, as S7 gives the round. Its `from` stands as a substring of the second cell of the `agentic mutate` row at `docs/running/what-a-script-gates.md:110`. Its `to` names the builder's seams by citing the verify skill's section and restates no list.

## Findings

### 1. The review skill's *Regression test* row still says a move owes no mutation run, which the change made false for a move that touches a seam

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/SKILL.md:240`
evidence: executed `git grep -n -F 'no mutation run' a3016514f -- . ':!agentory'`, which prints only `skills/code-review/SKILL.md:240`, and `git grep -n -i -E 'owes? no (case|run|mutation)|renamed or moved|rename or a move|only renamed' -- agents skills docs templates evals tests`; read `skills/verify/SKILL.md:306-307`, `skills/implement/SKILL.md:396-402`, `frame/design.md` *Scope* item 2 and `## Removes`
```

Why it matters: the proofer reads this row whenever it judges whether a test is missing (*Probes and regression tests*). It still reads: "a rename or a move owes no case written new and no mutation run, so neither is missing from one". After this change, the *Names or places only* row at `skills/verify/SKILL.md:306` owes no `agentic mutate` run only "where the move touches no seam of the next row". The seams row at `skills/verify/SKILL.md:307` has a case written where a break of a split's call survives. So for a move out of a module it splits, the review skill and the verify skill now say opposite things about whether a run and a case are owed. A round that follows line 240 would hold that a split's move owes the build no break. It would then raise no *Regression test* finding where the build ran none. The diff narrowed the two other statements of this fact, which `## Removes` names (`skills/implement/SKILL.md:399-400` and `skills/verify/SKILL.md:306`). It left this third one, which `frame/design.md` G4 does not list among the producers. The phase record's search used three spellings and missed it. The search above is a sample under contract rules 12 and 19, since a statement in other words escapes it. It printed this line alone outside the work item's records.

```markdown
| Regression test | a test that should exist and does not, judged by `skills/verify/SKILL.md` *The narrow command still has to be able to fail*: a rename or a move that touches no seam that section's seams row names owes no case written new and no mutation run, so neither is missing from one | the proofer does not write it: it is a `should` finding whose `location:` names the file it belongs in |
```

### 2. The one wait on a background run cannot wait out a run longer than one call, and at the call's bound the harness backgrounds the wait instead of ending it

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/SKILL.md:241-250`, `tests/text/test_broad_gate_rule.py:352-362`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/frame/plan.md:31`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/frame/design.md:76`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/frame/design.md:99-100`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/frame/design.md:110`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/gaps.md:8`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/changelog.md:6`
evidence: executed `until [ -f <scratch>/probe-exit-2 ]; do sleep 1; done` as a foreground Bash call with a 5,000 ms timeout (*Probes*), and `git grep -n -i -E 'second call|one foreground call|more than one call waits|two calls wait|bound is the call' a3016514f -- skills tests agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run`; read `skills/verify/SKILL.md:237-250`, `frame/design.md` G6 and G8
```

Why it matters: the rewritten paragraph is for "a run that lasts longer than the harness lets one call run". It has the party wait for the exit-code file "with one foreground call" and says "No second call waits on the same run". It also says the foreground call runs at most 600,000 ms. So where the run still has more than ten minutes to go when the party starts its wait, the one wait it is allowed cannot outlast the run. That is the case the paragraph exists for. G6 of `frame/design.md` names one: A2's first timing run was started in the background with a 15-minute bound.

The paragraph then says that "a run killed before its last act leaves no file and ends the call at that bound". The round's probe shows the harness does something else. A foreground call that reaches its timeout is moved to the background, not ended, and the `until` loop runs on until the file appears. After a run killed before its last act, the file never appears. The loop then keeps running until the agent's final response ends it (G8), and the paragraph does not have the party stop it (contract rule 17). Where the run is still alive, the call returns with no file, the same as after a kill. The text gives the party no way to tell the two apart, and it forbids the second wait that would tell them. A crafter that follows it reads a run still in progress as killed. A crafter that does not follow it breaks the rule, and S6's reading **The wait** at `frame/design.md:110` ("Two calls wait on one run") reopens the design on it.

The frame told the build to do this. The `chosen` row at `frame/plan.md:31` says "the wait runs to its bound. The bound is the call's timeout, which the party sets", and the build followed it. The probe ran in this round's own harness, a subagent of Claude Code. Whether `claude -p` moves a call to the background the same way is a row of `## Not judged`.

The search above is a sample under contract rules 12 and 19. It printed the statements of the one-wait fact that the fix reaches. Those are the paragraph, its pin at `tests/text/test_broad_gate_rule.py:357-359`, and the frame's `chosen` row and Scope item 4 bullet. It also printed S5 and S6, the reading **The wait**, the S6 row of `gaps.md` and the `changelog.md` bullet. The frame's sentences are the framer's, so the orchestrator sends them to a fold. The snippet below covers the paragraph, and the fix pass owes the pin and the records too.

```markdown
A run that lasts longer than the
harness lets one call run goes in the background, and the party may start any
other run there to work while it runs: a suite, a timing script and a probe
are examples. The command that starts a run in the background
writes its exit code to a file under the scratch directory as its last act,
and the party records the run's PID (contract rule 17). The party waits for
that file with a foreground call whose command ends by its own bound, under the
600,000 ms the harness lets one call run, such as
`i=0; until [ -f <exit file> ] || [ "$i" -ge 540 ]; do sleep 5; i=$((i+5)); done`,
and never for a line of the run's output, which a run that dies first never
prints. The bound stands in the command and not in the call's timeout, since
the harness moves a call that reaches its timeout to the background and does
not end it. Where the call ends with no file and the run's PID still stands,
the party starts the next such call; where the PID is gone, the run was killed
before its last act. No call waits on a run while another call waits on it.
```

Precondition of the snippet: a POSIX shell, as contract rule 21 asks, and the PID read with `kill -0 <pid>`, which needs no process listing. The pin at `tests/text/test_broad_gate_rule.py:359` then reads "No call waits on a run while another call waits on it" in place of "No second call waits on the same run". The frame's reading **The wait** reads "Two calls wait on one run at the same time".

### 3. The rewritten wait paragraph no longer forbids reading a run's output before it ends, and `## Removes` says the exit-code wait replaces that ban

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/SKILL.md:241-250`, `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/frame/design.md:137`
evidence: executed `git grep -n -i -F 'reads its output before' a3016514f -- . ':!agentory'`, which prints nothing; read `git diff 99a5f12ed a3016514f -- skills/verify/SKILL.md`, `frame/design.md` G7 and `## Removes`, and #1926's comment *The reading of Asked 1*, the row of the phase boundary set
```

Why it matters: the paragraph at the base said "No call polls a run or reads its output before it ends: each such call pays the party's whole context again". #1926's reading of Asked 1 found that cost the largest share of the crafter's extra calls. In R1, 20 calls "started, polled or read a run in the background". The new paragraph keeps a ban on waiting: "never for a line of the run's output" and "No second call waits on the same run". It holds no ban on reading. A `tail` or `cat` of the output while the run goes on is not a wait, so after the merge a crafter may read the output as often as it likes, each read at its whole context. That is the cost the issue is about. The `## Removes` row at `frame/design.md:137` takes out the whole sentence. Its ground, "It had two readings (G7)", covers only the poll: G7 shows two readings of "polls" and none of "reads its output before it ends". Its last cell says the exit-code wait "replaces it", and that holds for the poll alone. An owner who reads the pull request body, where `agentic pr-body` copies `## Removes`, would take the read ban as replaced when it has been dropped.

```markdown
No call waits on a run while another call waits on it, and no call reads the
run's output before the file stands: each such call pays the party's whole
context again.
```

The sentence goes at the end of the paragraph. Where finding 2's snippet is not taken, it follows "No second call waits on the same run." in place of its first clause. The fix pass also owes a pin of "no call reads the run's output before the file stands" in `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once`, shown red with only that sentence removed. The `## Removes` row's last cell then says that the read ban stays.

### 4. *Operational impact* states no failure direction, prompt budget or untested platform for a change that narrows what a review round runs

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797253037-the-crafter-drops-effect-assertions-and-polls-its-run/frame/plan.md:58`
evidence: read `CONTRIBUTING.md` *What a change to a gate must carry*, `frame/plan.md:28`, `frame/plan.md:56-58`, `skills/core/SKILL.md` *The first value: efficient development through the IADD process* ("the proofer's findings and the inspector's verdict gate a pull request"), and the *Operational impact* of `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/plan.md` and `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/plan.md`
```

Why it matters: the round's findings gate a pull request, so the round's seam rule is part of a gate. *Scope* item 3 narrows it: a break the build claims is no longer run again where reading settles it. `CONTRIBUTING.md` *What a change to a gate must carry* has such a change state whether it makes the gate block more or allow more, what it asks of a person, and which platforms were not tested. The same section says a work item's frame holds those answers in *Operational impact*, which `agentic pr-body` copies into the body. This *Operational impact* holds one sentence about migrations and the added `agentic mutate` calls. The failure direction is known: the `chosen` row at `frame/plan.md:28` names it ("A build's break whose replaced text misses the seam reads as held"). It does not reach the body. Earlier work items that changed what a round or the inspector runs state it, for example the two named on the evidence line. The owner who reads the body would merge a change that lets more through, and that body would not say so. The wait paragraph also prescribes a shell form, which `bin/test.cmd` users on Windows type otherwise, and the section names no platform.

```markdown
- **No migration, environment variable or dependency.** A crafter phase or fix pass whose diff removes, moves or narrows a case, or splits a module, runs one more `agentic mutate` call for each file of seams.
- **Failure direction.** The round allows more: it reads a seam's break the build claims as a claim, and runs it again only where reading cannot settle it. A wrong allow is a claimed break whose replaced text misses the seam, which the round reads as held, and the inspector, which re-runs a claim, is the next party to read it. The builder's breaks block more, at the build, on a case the frame had it remove.
- **Prompt budget.** The change puts no question to a person.
- **Platforms.** The wait on a run's exit-code file is written for a POSIX shell, and the build's machine is macOS. Windows was not run.
- **What it removes.** `frame/design.md` `## Removes`.
```

## Confirmations

What matched: the change does what #1926's reopening asks, apart from findings 2 and 3. The reopening names two defects. A2 cut assertions no other case held and left three miswirings unheld. It also waited on its run with an `until … sleep` loop. `skills/implement/SKILL.md:416-433` now has the builder break each seam its diff touches, the calls a split wires in and the behaviours a removed or narrowed case held. Where no case fails, it keeps the case. `agents/crafter.md:74-78` sends the crafter there at step 6. `skills/verify/SKILL.md:237-250` replaces the sentence with two readings by a wait on an exit-code file (read).

What matched: what worked before still works, apart from findings 1 and 3. The round's paragraph at `skills/code-review/SKILL.md:246-266` still lists the seams from the diff on its own and keeps its finding, its `## Probes` rows and its `What matched:` line. A rename whose cases are only re-pointed still owes no run (`skills/verify/SKILL.md:306`). `evals/behaviour/crafter/rule-crafter-rename/` is unchanged (read; executed, the narrow run under *Probes*).

What matched: the tests protect the change. The narrow run of the three changed test modules passed at the target. Each break of the behaviours the two narrowed cases held, and of the new citations, went red: nine of nine, under *Probes* (executed).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `claude -p`, under which a headless run's crafter works, also moves a foreground call that reaches its timeout to the background, as this round's harness did in finding 2's probe | `skills/verify/SKILL.md:247-250` | the orchestrator, at its run of S6, from the changed crafter's transcript |
| The broad run over the tree at the target: `bin/test tests/text tests/behaviour -q`, the repository-wide lint and the typecheck. The suite is `unverified` here, as contract rule 2 leaves it | `gaps.md` `## Not verified`, row 1 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| S6 and S6a, the changed crafter's run on owlery#1044 part 1 and its cost, which spawn an agent | `gaps.md` `## Not verified`, rows 2 and 3 | the orchestrator, after the last round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py -q -p no:xdist` | exit 0, 58 passed |
| `bin/agentic mutate skills/verify/SKILL.md` with five `--replace` pairs: "a call that wires in a unit the change moves out of a module it splits" cut to "a call that wires in a unit"; "removes, moves or narrows" cut to "removes" in the seams row; "No second call waits on the same run." removed; "and never for a line of the run's output, which a run that dies first never prints" removed; "goes in the background, and the party" turned into "starts, and the party"; `--tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -x -p no:xdist"` | `agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict`. The first two are the behaviours `tests/text/test_review_axes.py#test_a_round_breaks_the_seams_the_diff_touches` no longer holds at the round's paragraph, now failing `test_the_seams_have_one_list_in_a_row_of_the_verify_skill`. The last three are the wait facts `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` narrowed, failing that case |
| `bin/agentic mutate skills/code-review/SKILL.md` with two `--replace` pairs: the citation ", by the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* that names them" removed; "It breaks each seam whose break no claim of the build holds," cut to "It breaks each seam,"; `--tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_review_axes.py -q -x -p no:xdist"` | `agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict` |
| `bin/agentic mutate agents/crafter.md` with two `--replace` pairs: " and each seam your change touches" removed from step 6; the citation of *Break each seam the change touches* removed; the same `--tests` | `agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict` |
| `until [ -f <scratch>/probe-exit-2 ]; do sleep 1; done` as a foreground Bash call of this round's harness with a 5,000 ms timeout, the file absent | the call returned at 5 s with "Command did not complete within its 5s timeout and was moved to the background". The loop ran on until the round wrote the file, and the harness then reported the background command completed with exit 0. A foreground `until … sleep` wait is not refused by the harness: the same loop over a file already written returned `0` at once |
