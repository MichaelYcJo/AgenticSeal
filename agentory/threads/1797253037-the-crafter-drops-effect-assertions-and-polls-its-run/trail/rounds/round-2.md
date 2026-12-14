# Review round 2: 1797253037-the-crafter-drops-effect-assertions-and-polls-its-run

```iadd
target: a4cd3cd64, fixes a3016514f..a4cd3cd64
```

A verifying round over the fixes after round 1's target: the fold `a72236e97`, the fix commits `56c95e6aa` and `65defd0cf`, and the record commit `a4cd3cd64`. The range holds no merge of the base (`git log --merges a3016514f..a4cd3cd64` prints nothing). The round worked in a `git clone --no-local` of the branch's worktree under its scratch directory, written `<scratch>` below. It opened round 1's record first. Then it read #1926's body and its five comments and the fix diff outside the records, and it ran its probes. It reached its answers to stage 1 before it opened the records. It then read the correction row of `frame/plan.md` *Judgments of the run* (the last row, the one row that opens with `Which frame statement this corrects:`), then `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, each whole at the target. The repository declares no `agentory/parity.json` and no `File length` key. No case the fix diff adds or changes drives a window or a process it does not own: each case reads a text file of the tree.

Carried, not re-established: the framer's readings G1, G2, G5 and G6 of `frame/design.md`, as round 1 carried them. The round re-derived G12, the harness's handling of a wait bounded inside its command, by its own runs of the paragraph's command (*Probes*).

The fix diff's seams, listed from the diff: the case `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` is narrowed. It no longer holds "waits for that file with one foreground call", which the correction row replaces on purpose. It holds the other three facts it dropped in their new words: the exit-code file written as the last act, no second wait on the same run, and no wait on a line of the output. The round broke each of the three in the paragraph, and the case failed on each break (*Probes*). The round also broke the new clause of the review skill's *Regression test* row, and the new case failed on it.

The implementer's account, checked against the code. Finding 2's close claims that the case "holds each fact" of the rewritten paragraph. Found: the case holds each sentence of the paragraph's prose and none of the example command that the paragraph gives a party to copy. Finding 1 below names what follows from that.

Two smaller points, which open no finding. First, a wait that starts before the start command's first act reads an absent PID file as a gone PID: `cat` fails, `kill -0 ""` fails, and the loop ends at once with no file (*Probes*). The paragraph then reads this as a kill. The window lasts from one call's start to the next call's start, and the start command's first act writes the file, so no run of the round hit it. Second, the docstring of `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` still says "the one call and the one wait for a suite" (`tests/text/test_broad_gate_rule.py:304-305`), and the case's name says "waited on once". The paragraph now has a party wait in one call after another while the PID stands. Only whoever next edits the case reads the docstring and the name, and no party acts on them at a step.

## Findings

### 1. No case holds the example wait command, so a break that removes its PID check or its bound passes, and the example then waits as round 1's finding 2 described

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/SKILL.md:249-251`, `tests/text/test_broad_gate_rule.py:352-367`
evidence: executed `bin/agentic mutate skills/verify/SKILL.md` with eight `--replace` pairs under `--tests "bin/test tests/text/test_broad_gate_rule.py tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_review_axes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -x -p no:xdist"` (*Probes*), whose mutants 7 and 8 SURVIVED; read `skills/verify/SKILL.md:244-258`, `tests/text/test_broad_gate_rule.py:347-374`, `frame/plan.md` *Alternatives considered*, the rows opening "A run in the background records its PID" and "The value of the wait command's bound"
regression: round-1#2
recurs: round-1#2
```

Why it matters: the paragraph gives a party one command to copy: `i=0; until [ -f <exit file> ] || ! kill -0 "$(cat <pid file>)" 2>/dev/null || [ "$i" -ge 540 ]; do sleep 5; i=$((i+5)); done`. A crafter waits by copying that example, not by composing a loop from the sentence above it. The fix pass wrote this example and its pin together, in `56c95e6aa`. The pin holds the prose: "the exit-code file stands, the run's PID is gone, or a bound the command holds". It holds no part of the example. The round broke the example twice, and no case failed. One break took out `|| ! kill -0 "$(cat <pid file>)" 2>/dev/null`. The copied wait then holds a killed run to the bound of 540 seconds, and the fold's `chosen` row rejected that form for this reason ("A run killed before its last act holds each call to its bound"). The other break took out `|| [ "$i" -ge 540 ]`. The copied wait then has no bound inside its command, and a live run reaches the call's timeout. Round 1's probe and G12 show that the harness then moves the call to the background and does not end it. That is the defect round 1's finding 2 named. After either break the paragraph contradicts itself, and the reader who copies the example gets the broken form.

The defect is in the case that the fix pass of round 1's finding 2 changed. The frame's correction row and its `chosen` row say that the bound stands inside the command and that the PID is read inside the loop. The `left to the build` row gives the bound's value, the interval and the PID command to the build, and it says that "the fix pass writes the paragraph and its pin together". The fix pass wrote the command into the paragraph and left it out of the pin. The fix pass's mutation run, as its close reports it, broke the paragraph's prose and not the example. The close of finding 2 holds as well (*Confirmations*).

The fix adds the example to the facts the case holds. The case joins the paragraph's lines with single spaces, so the example is matched across its line breaks. The round applied this snippet in its clone and ran the two surviving breaks against it again, with a third break that took out the file check. All three failed the case, and the case passed against the paragraph as it stands (*Probes*). Where a later change edits the bound's value or the interval, it edits this pin in the same commit.

```python
        "below the 600,000 ms that one call may run",
        # The example a party copies ends at each of the three.
        'until [ -f <exit file> ] || ! kill -0 "$(cat <pid file>)" 2>/dev/null '
        '|| [ "$i" -ge 540 ]; do sleep 5; i=$((i+5)); done',
        "The call's timeout stands above that bound",
```

```iadd
verdict: fixed 12b595954
answer: The case `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once` now holds the example wait command whole, in the snippet's form, as one fact matched across the paragraph's line breaks. Each break was shown red alone with one `agentic mutate skills/verify/SKILL.md` call of three `--replace` pairs and `--tests "bin/test tests/text/test_broad_gate_rule.py -q -p no:xdist -x -k waited_on_once"`: the `|| ! kill -0` check removed, the `|| [ "$i" -ge 540 ]` bound removed, and the file check removed. The last line it printed was `agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.7s)`, and the two mutants that survived the round's run are among them, each failing on the example's fact since no other fact of the case names the example. The case's docstring said it holds "the one call and the one wait for a suite", which the paragraph no longer states, so I rewrote it to say the case holds the one call for a suite and, for a run in the background, a wait bounded inside its command whose example it holds whole; the name stands. The class is each place that states the example: `git grep -n -F 'sleep 5; i=$((i+5))' HEAD -- skills tests` prints the paragraph and the case, and both now carry the same form. A later change to the bound's value or the interval edits the paragraph and the pin in one commit.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the *Regression test* row at `skills/code-review/SKILL.md:240` now says that "a rename or a move that touches no seam that section's seams row names owes no case written new and no mutation run". This agrees with the *Names or places only* row at `skills/verify/SKILL.md:314` and with the seams row at `skills/verify/SKILL.md:315`. The round ran the close's class search again at the target, `git grep -n -i -E "no mutation run|owes? no (case|run|mutation)" HEAD -- agents skills docs templates evals`. It prints the fixed row alone, and the search the close names adds `skills/implement/SKILL.md:400` and `skills/verify/SKILL.md:314`, each of which says "where the move touches no seam". The new case `tests/text/test_a_builder_breaks_the_seams_its_change_touches.py#test_the_reviews_regression_test_row_owes_a_move_no_run_only_where_it_touches_no_seam` failed on both of the round's breaks of the row (executed, *Probes*).

```iadd
confirms: round-1#2
```
What holds: the wait no longer rests on the call's timeout. The round ran the paragraph's command in this harness against a run started in the background as `echo $$ > <pid file>; sleep 25; echo $? > <exit file>`. The wait returned 25 seconds later with the file standing, and the file read `0`. Against a like run that killed itself with `kill -9 $$` before its last act, the wait returned at the kill with no file, and `kill -0` on the recorded PID failed. With the bound cut to 10 and the PID standing, the wait returned at 10 seconds. No call was moved to the background, and the harness refused no `sleep` inside the loop (executed, *Probes*). The fix replaced the mechanism of the wait. Its `answer:` maps each fact of the replaced paragraph to its new form, though no heading names that list: the exit-code file written last, the end of a killed run (now at the PID's end and not at the bound), the one waiting call (now one at a time), and the ban on waiting for a line of the output. Each of these is held by a case that the round's breaks turned red, apart from the example command that finding 1 names. The single survivor of the fix pass's own mutation run was handed on to `65defd0cf`, and the case now refuses "sets that call's timeout". The records that the close corrected, the S6 row of `gaps.md:8` and the fourth *Changed* bullet and the *Process changes* row of `changelog.md`, state the wait the paragraph states. Round 1's row of `## Not judged` on `claude -p` and a call's timeout no longer bears on the paragraph, since the bound stands below the call's timeout. *Operational impact*, the item **Platforms**, names `claude -p` as not run.

```iadd
confirms: round-1#3
```
What holds: `skills/verify/SKILL.md:256-258` reads "No call reads the run's output before the run has ended, as its file or its PID's absence shows: each such call pays the party's whole context again". The case holds that sentence. The round's break that turned it into "A call may read the run's output before the run has ended" failed the case (executed, *Probes*). The `## Removes` row at `frame/design.md:143` now says that this clause stays and that nothing replaces it, so the body that `agentic pr-body` copies says the read ban stays.

```iadd
confirms: round-1#4
```
What holds: *Operational impact* at `frame/plan.md:63-71` now states the failure direction and why the allow is the cheaper mistake, what the builder blocks and its wrong deny, the prompt budget, what a gate reads, the platforms probed and not probed, and what the work removes. These are each item `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to a gate. The repository's pull request template asks nothing more of such a body (read).

What matched: the fixes do what #1926's reopening asks of the wait. The reopening counted A2's `until … sleep` wait on a line of a run's output as the reading *The text did not act*. The paragraph now has a party wait in one bounded foreground call on the exit-code file or the PID's end, and on no line of the output. It keeps the ban on reading the output before the run has ended, the cost #1926's reading of Asked 1 counted (read `skills/verify/SKILL.md:237-258`; executed, the wait probes under *Probes*).

What matched: what worked before still works. The review skill's *Regression test* row still has a rename whose cases are only re-pointed owe no case and no run, and the round's paragraph at `skills/code-review/SKILL.md` *Probes and regression tests* is unchanged in the fix diff. The narrow run of the four test modules the fixes touch or that read the changed texts passed (executed, *Probes*).

What matched: the tests protect the fixes, apart from finding 1. Each break of a behaviour the narrowed wait case dropped and then held again in new words failed it, and so did both breaks of the new review-row case: eight of eight (executed, *Probes*).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad run over the tree at the target, the `Broad gate` key's command of `agentory/config.json`. The suite is `unverified` here, as contract rule 2 leaves it | `gaps.md` `## Not verified`, row 1 | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| S6 and S6a: the changed crafter's run on owlery#1044 part 1, its waits under a headless `claude -p` run among them, and its cost. They spawn an agent | `gaps.md` `## Not verified`, rows 2 and 3 | the orchestrator, after the last round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` | exit 0, 64 passed |
| `bin/agentic mutate skills/verify/SKILL.md` with eight `--replace` pairs: (1) "No call waits on a run while another call waits on it" turned into "A call may wait on a run while another call waits on it"; (2) ", and no wait waits on a line of the run's output, which a run that dies first never prints" removed; (3) "writes the run's exit code to a file under it as its last act" turned into "writes the run's output to a file under it"; (4) "No call reads the run's output before the run has ended" turned into "A call may read the run's output before the run has ended"; (5) "The call's timeout stands above that bound." turned into "The call's timeout is that bound."; (6) "the party takes the next such call" turned into "the run was killed"; (7) `\|\| ! kill -0 "$(cat <pid file>)" 2>/dev/null` removed from the example; (8) `\|\| [ "$i" -ge 540 ]` removed from the example; `--tests` as on finding 1's `evidence:` line | `agentic mutate: 8 mutants, 6 red, 2 SURVIVED, 0 with no verdict`. Mutants 7 and 8 survived (finding 1) |
| `bin/agentic mutate skills/code-review/SKILL.md` with two `--replace` pairs: "a rename or a move that touches no seam that section's seams row names owes" cut to "a rename or a move owes"; "owes no case written new and no mutation run, so neither" cut to "owes no case written new, so neither"; `--tests "bin/test tests/text/test_a_builder_breaks_the_seams_its_change_touches.py tests/text/test_review_axes.py -q -x -p no:xdist"` | `agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict` |
| A background Bash call running `echo $$ > <scratch>/run-a.pid; sleep 25; echo $? > <scratch>/run-a.exit`, then a foreground call with a 600,000 ms timeout running the paragraph's command over those files, bound 540 | the wait returned 25 s after it began, `i=25`, with the exit file standing and reading `0` |
| The same with `sleep 12; kill -9 $$` before the last act | the wait returned 15 s after it began, `i=15`, with no exit file, and `kill -0` on the recorded PID failed with "no such process" |
| One foreground call running the paragraph's loop twice: over a PID file that does not exist, and over the call's own live PID with the bound cut to 10 | the first loop ended at once (`i=0`) after `cat` reported no such file; the second ended at the bound (`i=10`) |
| Finding 1's snippet applied to the case in the clone through the `Edit` tool, then `bin/agentic mutate skills/verify/SKILL.md` with three pairs (mutants 7 and 8 above, and `[ -f <exit file> ] \|\|` removed) under `--tests "bin/test tests/text/test_broad_gate_rule.py -q -x -p no:xdist -k waited_on_once"`, then `git restore` of the case | baseline passed; `agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict`; the clone's `git status --porcelain` printed nothing after the restore |
