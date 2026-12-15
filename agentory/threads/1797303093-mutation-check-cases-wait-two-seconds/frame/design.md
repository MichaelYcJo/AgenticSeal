# Design: 1797303093-mutation-check-cases-wait-two-seconds

## Grounding

The tree as read at `ead72190`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/code-review/when-a-case-acts.md` *A case of this class is read for when it acts, besides what it asserts.* | The second form it names, a state awaited on a deadline shorter than the harness's own bound, is the defect of the issue. Its closing paragraph says that a case that waits for its state to stand holds on any machine, which is what the decision of `frame/plan.md` *Alternatives considered* builds each case in scope to. |
| `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words*, the item **A test the work removes, moves or narrows.** | Each case in scope keeps every assertion it makes, and *Scope* item 3 holds what the bound held for a run that ends. So `## Removes` writes no row. |

**G1, executed: the harness gives a case no bound of its own.** `grep -rn "pytest-timeout\|faulthandler_timeout\|pytest.mark.timeout" tests lib skills .github` printed nothing, and `tests/requirements.txt` lists no package that bounds a case. The only bound on a run of the suite is each CI leg's `timeout-minutes` in `.github/workflows/test.yml`, which is 5 minutes for the Linux legs and 10 for the Windows and macOS legs (`grep -n "timeout-minutes\|timeout:" .github/workflows/test.yml`). So "the harness's own bound" of the issue is a leg's budget in minutes, and a local run has none.

**G2, read: what produces the failure.** In `skills/verify/scripts/mutation_check.py`, one call of the command takes one bound, and every run of that call is awaited under it: the baseline run and each mutant's run alike. So a case that gives the call a bound of one or two seconds, so that one run of it is timed out, also bounds each run it needs to end, and each run the case reads a state of. Such a run is a fresh interpreter's start-up and a read of the target. Where it takes longer than the bound, its verdict is `timed out`, and the case fails on an assertion that names nothing the command did. The producer stands in the repository, in the cases' own argument, and it is what the issue asks to change (`agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named*, its third item).

**G3, executed: how long such a run takes on the framing machine.** A probe ran a batch of the test file's stand-in through the module from a clone at `ead72190`, three times each way: `python3 <scratch>/test_tmp_wait_probe2.py <scratch>/clone`, where `<scratch>` is the framer's scratch directory. Each run took 0.03 s with the machine idle, and 0.04 s to 0.05 s with 24 processes spinning on its 12 processors. The failure the issue names was not reproduced here. How long a run takes on a slower or more loaded runner, such as a Windows leg under `-n auto`, was not measured, since no such runner is reachable from the framing environment. The decision does not turn on that figure: under it, no run that a case needs to end is bounded at all.

**G4, executed: a case can hold back the bound without leaving the module's own wait.** The module keeps its one wait on a run's process as a function of its own, and its docstring says this is so that a case can replace it. Cases of the test file already replace it on the module object they call. The probe of G3 replaced that wait on the module object with one that recorded the bound handed to it and then called the module's own wait. The replacement reached every run of a batch called directly and every run of a call of the command's entry point: four runs each time, each handed the call's bound (`2` and `2.0`). A replacement that handed the bound on only to the run that hangs gave that run `timed out` at 2.0 s, while the other runs ended in 0.03 s. A run that hangs and is awaited with no bound gave a verdict (`red`) when the stand-in's own 30-second sleep ended, at 30.0 s. So a case whose bound does not reach the hanging run ends with a named failed assertion within the fixture's own hang.

**G5, read: where a replacement reaches.** In `tests/skills/test_mutation_check.py`, the helper that the single-pair cases call the command through loads the module afresh on each call. A replacement set on another module object does not reach the runs of that call. The cases that replace the wait today hold the module object they call. So a case in scope that calls through that helper takes the module object it calls into its own hands, as those cases do. `skills/verify/scripts/revert_check.py` loads the module once and calls its run through that module object, and `tests/skills/test_revert_check.py` already replaces the run on that object. So a replacement of the wait set on the same object reaches both runs of an `agentic red` call.

**G6, executed: the bounds the test file gives the command.** `grep -n "timeout" tests/skills/test_mutation_check.py` at `ead72190` lists each bound the file hands the command, as a keyword argument of the batch or as `--timeout` in an argument list. Read with the case around each line, they are:

- 2 s: the batch case that holds a run with no verdict and the pair after it, which hands the batch the bound directly. Its baseline and its first and third mutants must end.
- 2 s: the shared helper that builds a call of the command's entry point for the batch cases of the entry point. Four cases call it: the batch whose every mutant is red, the batch with a survivor or a run with no verdict (three variants, two of them with a hanging mutant), the batch with a pair that cannot land, and the batch whose baseline fails. Each run but the hanging mutant must end. The hanging mutant must write its log line, which the case counts.
- 1 s: the case that holds a run past the bound timed out with nothing it started left alive (two variants). In the variant where the mutant hangs, the baseline must end. In both variants, the hanging run must write its child's process id, which the case reads.
- 1 s: the case that holds a process outside the group not holding the verdict back. Its baseline must end.
- 1 s: the case that holds what the cases wrote during a baseline with no verdict put back, in its two timed-out variants. The hanging baseline must write the file and its log line, which the case reads.
- 1 s: the case that holds every verdict removing the copy, in its timed-out variant. Its baseline must end.
- 0 s: the case that holds a bound of zero as no bound. No run is bounded.
- -1 s: the case that holds a negative bound refused. No run starts.
- 20 s: the case that holds cases leaving a child on the output read red at once. Its two runs must end.
- 10 s: the case that holds `--out` writing each mutant's line and output. Its baseline and its first and third mutants must end, and its hanging mutant must print.

The same grep, with `grep -n "wait_for(\|gone_within(\|communicate(timeout\|wait(timeout\|timeout=60\|elapsed <" tests/skills/test_mutation_check.py`, lists the limits the cases set on their own waits: a poll for a file at 20 s, polls for a process gone at 5 s, waits on the command started as a process of its own at 30 s and 60 s, and ceilings on elapsed time at 10 s and 15 s.

**G7, read: the 10-second bound was decided by #1968's round.** Finding 3 of #1968's round 1 (`git show v0.60.0:agentory/threads/1797253033-each-run-spends-most-of-its-time-repeating-test-runs/trail/rounds/round-1.md`) found the `--out` case bounding every run at two seconds. Its fix raised that case's bound to 10 s, as a deadline above a loaded runner's start-up, and left the two cases of this issue for an issue of their own.

**G8, read: the cases in scope run on two platforms.** The batch case of the first item of G6, and the four cases of the helper in its second item, carry no mark that skips a platform. So CI's Windows legs run them, besides the Linux leg and the framing machine's macOS. So does the 2-second case of `tests/skills/test_revert_check.py` (G9). The cases at 1 s of G6 carry the marks that hold the process-group bound on POSIX alone. The decision applies on each platform the same way: it changes which runs a case hands the bound to, and leaves how the module ends a run to the module.

**G9, executed: the cases across `tests/` whose bound reaches the module's wait.** The list is built from what produces the defect, the bound a call hands the module's run of the cases (contract rule 12, its first method), in three steps at `ead72190`:

1. The callers of that run. `git grep -n "run_cases\|_wait(\|mutation_check\b" ead72190 -- skills lib bin` prints, outside the module, one caller of the run: `skills/verify/scripts/revert_check.py`, the script of `agentic red`, which hands both of its runs, the run at HEAD and the run at the commit, the one bound of its call. So the commands whose bound reaches the module's wait are `agentic mutate` and `agentic red`.
2. The test files that run either command. `git grep -ln "revert_check\|mutation_check\|agentic red\|agentic mutate\|\"red\"\|\"mutate\"" ead72190 -- tests` lists them.
3. The bounds in each listed file: `grep -n "timeout"` over every file of step 2 but G6's. `tests/skills/test_revert_check.py` gives a command a bound of its own, `--timeout 1` and `--timeout 2` in two cases, and sets case-side waits at 60 s and 120 s. `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py` reads the default bound. `tests/test_conftest.py` sets waits at 60 s and 120 s. The other files name `timeout` only in prose, in a case's id or not at all.

Read with the case around each line, the two bounds of `tests/skills/test_revert_check.py` are:

- 2 s: the case that holds a run past its bound putting the paths back. Its stand-in exits at once at HEAD, so the run at HEAD must end under the bound. The run at the commit writes a file named `started`, then waits for a release the case never gives, so the bound times that run out.
- 1 s: the case that holds a run at HEAD past its bound writing nothing. Its stand-in sleeps at HEAD, so the one run of the call is the run the bound times out. No run under the bound must end, and the case reads no state the run writes. It asserts the verdict, the line saying the run was at HEAD, and the tree unchanged, which hold however late the run's interpreter starts.

Step 2 matches the commands by their scripts' names and by the words a case types to run them. That is the list's edge: a case that ran either command under a spelling step 2 does not match stands outside the list, unread.

## Scope

In:

1. Each case of `tests/skills/test_mutation_check.py` that G6 lists at 2 s or at 1 s, and the 2-second case of `tests/skills/test_revert_check.py` that G9 lists. In each of them, a run that the case needs to end is awaited on its end, with no bound, as `frame/plan.md` *Alternatives considered* decides. This covers the baseline, a mutant whose cases pass or fail, and the hanging run's start-up up to the state the case reads of it. Row S1.
2. In each of those cases, the bound the case gives reaches the one run the case needs timed out, through the module's own wait. It reaches that run only once the run has reached the state the case reads of it: a log line, a written file or a child's process id. The replacement of the module's wait is defined once, in `tests/skills/test_mutation_check.py`, and `tests/skills/test_revert_check.py` imports it by its name, as `CONTRIBUTING.md` *The test layout* places a helper two test files use. Where a case's fixture writes no such state before it hangs, the fixture gains one. Rows S2 and S3.
3. Each of those cases asserts that every run of the call handed the wait the bound the case gave. This holds what the bound held for a run that ends, now that no run that ends is awaited under it. Row S2.
4. Each of those cases keeps every assertion it makes as it stands at `ead72190`. The one exception is a number of seconds an assertion reads from the bound, which follows the bound. Row S2.

Out:

- Each limit of G6 and G9 at 10 s or more: the 20-second and 10-second bounds the cases give the command, and the limits of their own waits at 10 s, 15 s, 20 s, 30 s, 60 s and 120 s. #1968's round took 10 s as above a loaded runner's start-up (G7), and this work does not argue that decision again.
- The 5-second polls for a process gone. Each waits for the system to reap a process the bound or a signal killed, which takes no interpreter's start-up. Its limit has to stay below the 30 s that the fixture's child lives, or a child that nothing killed would pass it.
- The cases of G6 at 0 s and at -1 s, which bound no run.
- The module, `skills/verify/scripts/mutation_check.py`. Its bound is right: the bound the cases give it is the defect (G2).
- The 1-second case of `tests/skills/test_revert_check.py` that G9 lists. It is not of the class: the one run its bound covers is the run the case needs timed out, and the case reads no state that run writes, so a late start of the run's interpreter changes nothing it asserts.
- A case that runs `agentic mutate` or `agentic red` under a spelling step 2 of G9 does not match. The list stops at that edge, and nothing beyond it was read.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a machine where each run a case in scope needs to end takes longer than the bound the case gives, when the case runs, then it passes. At `ead72190` the same case fails there. | The run of the *Verified by* cell of phase 1 that lowers each case's bound below the time its runs take |
| S2 | Given a break of the module that a case in scope fails on at `ead72190`, when the case runs against the broken module after the change, then it fails. A break that hands a run a bound other than the one the call gave fails it too, by *Scope* item 3. | `agentic mutate` on `skills/verify/scripts/mutation_check.py`, its tests the cases in scope, and on `skills/verify/scripts/revert_check.py`, its tests the case of that command in scope, each at `ead72190` and after the change |
| S3 | Given a module whose bound does not reach the run that hangs, when a case in scope that holds a timed-out run runs, then it fails on an assertion that names the verdict. It ends within the span the fixture's hang lasts, and not at the CI leg's budget. | The pair of the S2 run that drops the bound from the wait, whose run time the claim's line prints (G4) |

## Data & interfaces

The work has no handover: it is one phase, and no other program or person reads what it changes.

## Rule changes

- nothing
  why: the work changes cases of two test files, and no rule of the policy root states the bound a case gives a run.

## Removes

- nothing
  why: no case is removed or moved, and each keeps its assertions (*Scope* item 4). The bound held, for a run that ends, that the run reached a verdict rather than `timed out`. *Scope* item 3 holds that each such run is handed the call's bound, and the module's own wait with that bound is unchanged and held by the cases that give the default bound.

Framed 2026-12-15 by framer, before the build.
