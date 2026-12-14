# Review round 3: 1797253037-the-crafter-drops-effect-assertions-and-polls-its-run

```iadd
target: c9e1bda1c against 99a5f12ed
```

This is the last round of the route of three. It answers round 2's close and reads what came after round 2's target, `a4cd3cd64..c9e1bda1c`. That range holds the fix of round 2's finding 1 (`12b595954`, closed at `faeff9adb`), the orchestrator's close of S6 and S6a in `gaps.md` (`d55124b0d`), the framer's answer to the two readings that fired, with phase 2 and a correction row (`47bd63aa2`), and phase 2's build and record (`99a283cec`, `c9e1bda1c`). The range holds no merge of the base: `git log --merges a4cd3cd64..c9e1bda1c` prints nothing. The round worked in a `git clone --no-local` of the branch's worktree under its scratch directory, written `<scratch>` below. It opened round 2's record first. Then it read #1926's body and its five comments, the code diff of the range and the texts that diff touches or that cite the changed row, and it ran its probes. It reached its answers to stage 1 before it opened the other records. It then read the two correction rows of `frame/plan.md` *Judgments of the run*, then `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md`, `trail/phases/phase-2.md`, `trail/rounds/round-1.md` and `trail/rounds/round-2.md`, each whole at the target. The repository declares no `agentory/parity.json` and no `File length` key. No case the range adds or changes drives a window or a process it does not own: each case reads a text file of the tree.

Carried, not re-established: the framer's readings G1, G2, G5 and G6 of `frame/design.md`, as rounds 1 and 2 carried them, and G13's weights and minutes, which stand on the S6 crafter's transcript. The closes of S6 and S6a in `gaps.md` are the orchestrator's executed runs, and this round did not run them again. The round re-derived the one fact of G13 that phase 2 stands on, the S6 crafter's reading of the seams' row. It read the phase record of that build, `<S6>`'s `trail/phases/phase-1.md:59`, where `<S6>` is the clone the S6 crafter built in, at `dd50b668`. That line says that mutants 8, 9 and 12 were broken at the base through the scratch index of contract rule 22, survived there, and got no case because "the change narrowed nothing of theirs".

The seams of the range, listed from its code diff: `12b595954` adds one fact to `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` and rewrites its docstring. `99a283cec` adds two sentences to the seams' row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* and two facts to `tests/text/test_a_builder_breaks_the_seams_its_change_touches.py#test_the_seams_have_one_list_in_a_row_of_the_verify_skill`. Neither commit splits a module or removes, moves or narrows an assertion, so the range touches no seam (*Confirmations*).

`chain_check.py --worktree` at `c9e1bda1c`, run before this record was written, read round 2's finding 1 as owing the inspector's confirmation and no verifying round, since the commits after it are small by count. This round confirms the close itself (*Confirmations*).

The implementer's account, checked against the code. Two claims differ from what the round found, and neither opens a finding.

- Claimed in round 2's close of finding 1: the case "now holds the example wait command whole". Found: the fact pinned at `tests/text/test_broad_gate_rule.py:362-363` begins at `until`. The example at `skills/verify/SKILL.md:248-250` begins with `i=0; `, and no case holds that part. The round's break that took `i=0; ` out survived, and so did the break that turned it into `i=540; ` (*Probes*). The wait without `i=0; ` still ends at its bound under bash and under zsh. Bash prints one "integer expression expected" line on the first test (*Probes*). The wait with `i=540; ` ends at once while the PID stands, so a party that copied it would take one call after another. The three ends that round 2's finding named are each held, and the docstring at `tests/text/test_broad_gate_rule.py:306` that says "whole" is read only by whoever next edits the case. So the gap stays in this sentence.
- Claimed in `trail/phases/phase-2.md`, the two mutation claims under **Each new assertion seen red alone**: the last line each command printed was `red: AssertionError: the seams' row lost '...'`. Found: the first claim's command, run as typed, prints `red: the cases failed against the mutation (exit 1) (0.4s)` and then pytest's output. Among those lines is `AssertionError: the seams' row lost 'whether or not a case at the base failed on the same break'`, and the last line is `1 failed, 3 passed in 0.02s` (*Probes*). The claim's verdict and the line it fails on hold. Only the second line of the claim's block is not a line the command printed.

## Findings

This round opens no finding.

## Confirmations

```iadd
confirms: round-2#1
```
What holds: the case at `tests/text/test_broad_gate_rule.py:361-363` holds the example wait command from `until` to `done` as one fact. The case joins the paragraph's lines, so the fact matches across the paragraph's line breaks at `skills/verify/SKILL.md:248-250`. The round broke the example three ways in one `agentic mutate` run: the `|| ! kill -0 "$(cat <pid file>)" 2>/dev/null` check removed, the `|| [ "$i" -ge 540 ]` bound removed, and the `[ -f <exit file> ] ||` check removed. The case failed on each (executed, *Probes*). The first two are the breaks that survived round 2's run. The close's class search, `git grep -n -F 'sleep 5; i=$((i+5))' c9e1bda1c -- skills tests agents docs templates`, prints the paragraph and the case alone, and both carry the same form (executed). The fix changed no mechanism, it is no race's fix, and its own mutation run left no survivor to hand on. The one path out of the case is its read of the *Scope: cheap and often, broad and once* section, which the run above exercised. The init `i=0; ` that the case does not hold is named in the prose above.

What matched: the range does what #1926 asks. The issue was reopened because a crafter's build lost a blind review for cutting effect assertions that no other case held. S6's crafter, built under phase 1's texts, broke three calls of a split at the base, saw them survive there, and kept no case for them (read, `<S6>`'s `trail/phases/phase-1.md:59`). The seams' row at `skills/verify/SKILL.md:315` now owes a kept or a written case for each break no case left after the change fails, "whether or not a case at the base failed on the same break". It also says that "No party breaks a seam at the base to decide whether a case is owed", which removes the runs at the base that #1926's cost reading counts. Round 2's finding 1 is answered by a case that fails when the example loses any of its three ends (executed, *Probes*).

What matched: what worked before still works. The builder's paragraph at `skills/implement/SKILL.md:421-423` still owes a kept or a written case where no case fails on a break. The round's paragraph at `skills/code-review/SKILL.md:257-259` still makes a break no test fails on the *Regression test* row's finding. Both cite the row and state none of its list, and the new sentences agree with both. No text of `agents`, `skills`, `docs` or `templates` has a party break a seam at the base: `git grep -n -i -E "at the base|against the base|base (held|failed)" -- agents skills docs templates CLAUDE.md CONTRIBUTING.md` prints the seams' row and passages about the broad gate's comparison and contract rule 22's run of a failing file, none of them about a seam (executed). The narrow runs of the five test modules that read the changed texts passed (executed, *Probes*).

What matched: the tests protect the range. Each of the two new sentences of the seams' row, deleted alone, failed `tests/text/test_a_builder_breaks_the_seams_its_change_touches.py#test_the_seams_have_one_list_in_a_row_of_the_verify_skill`. So did a rewording of the first into "where no case at the base failed on the same break", the reading S6's crafter took. Each break of the example's three ends failed the wait case (executed, *Probes*).

What matched: the range touches no seam. It splits no module and removes, moves or narrows no assertion. `12b595954` adds a fact and rewrites a docstring, and `99a283cec` adds two sentences and two facts (read, `git diff a4cd3cd64 c9e1bda1c -- . ':!agentory'`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad run over the tree at the target, the `Broad gate` key's command of `agentory/config.json`, with the repository-wide lint and format check. The suite is `unverified` here, as contract rule 2 leaves it | `gaps.md` `## Not verified`, row 1 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| What the seams' row's new sentence saves a crafter: no run at the base, and no seam left unheld for want of a case at the base. No crafter run of phase 2's texts was taken (`frame/plan.md` *Phases* row 2) | `gaps.md` `## Not verified`, the row opening "What the seams' row's new sentence saves a crafter" | the repository owner, at the first measured run after the release that holds a crafter phase whose change splits a module |
| What the round saves by reading a claimed break as a claim | `gaps.md` `## Not verified`, the row opening "What the round saves" | the repository owner, at the first measured run after the release that holds a round over a diff the build broke seams of |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` | exit 0, 64 passed |
| `bin/test tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` | exit 0, 54 passed |
| `bin/agentic mutate skills/verify/SKILL.md` with eight `--replace` pairs, written in `<scratch>/test_tmp_round3.sh`: (1) `\|\| ! kill -0` and the line break and `"$(cat <pid file>)" 2>/dev/null ` removed; (2) ` \|\| [ "$i" -ge 540 ]` removed; (3) `until [ -f <exit file> ] \|\| ` turned into `until `; (4) `i=0; until` turned into `i=540; until`; (5) `i=0; until` turned into `until`; (6) `, whether or not a case at the base failed on the same break` removed; (7) ` No party breaks a seam at the base to decide whether a case is owed.` removed; (8) `whether or not a case at the base failed on the same break` turned into `where no case at the base failed on the same break`; `--tests "bin/test tests/text/test_broad_gate_rule.py tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_review_axes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -x -p no:xdist"` | baseline passed; `agentic mutate: 8 mutants, 6 red, 2 SURVIVED, 0 with no verdict`. Mutants 4 and 5, the init of the example, survived. The clone's `git status --porcelain` printed nothing after |
| `bash -c` and then `zsh -c` running the example's loop with no `i=0; `, over the shell's own live PID, a missing exit file and a bound of 10 | each ended at the bound, `i=10` after 10 s; bash printed `bash: line 0: [: : integer expression expected` once |
| Phase 2's first mutation claim as typed: `bin/agentic mutate skills/verify/SKILL.md --replace ", whether or not a case at the base failed on the same break. No party" ". No party" --tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py -q -p no:xdist -x"` | exit 0; first line `red: the cases failed against the mutation (exit 1) (0.4s)`, then pytest's output with `AssertionError: the seams' row lost 'whether or not a case at the base failed on the same break'`, last line `1 failed, 3 passed in 0.02s`; the clone's `git status --porcelain` printed nothing after |
