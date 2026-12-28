# code-review, the broad run the orchestrator takes

The orchestrator opens this file where `Test runner` reads `local` or is
absent: before `agentic gate --record` is started, when a gate run ends, and
when a merge of the base follows a broad run. It holds what the broad run
beside the inspector's spawn takes and leaves, how that run is read, and
what a later merge of the base owes it. "The audited commit" here is the
commit the inspector is spawned at, as `skills/code-review/preflight.md`
gives it, and `<item>` is the work item's directory.

## Orchestrator: the broad run beside the inspector's spawn

No other run of the suite and no build runs beside the gate, and the
inspector does. The gate takes the one broad pass now that the build and any
review rounds have ended and, on a run that passed or on one whose failures
are all in files the base fails too, appends its run block to
`trail/gate.md`. *Orchestrator: what the broad run covers and how it is
read* below says what the run covers and what each word beside a failing
file means. Send its output to `<scratchpad>/<work-item-id>/gate.log`,
making the directory first. The command that starts the run first removes a
`gate.exit` an earlier run of the work item left there, then writes to
`gate.pid` beside the log the PID of a process that stays alive until the
exit code is written, and as its last act writes the gate's exit code, a
decimal number alone, to `gate.exit`. With `<dir>` for
`<scratchpad>/<work-item-id>`, `rm -f <dir>/gate.exit; (agentic gate --base
<base> --record <item> >"<dir>/gate.log" 2>&1; echo $? >"<dir>/gate.exit") &
echo $! >"<dir>/gate.pid"` is such a command. Spawn the inspector once
`gate.pid` stands, and name in its prompt the PID the file holds, as a
number, and no path of `gate.pid`, `gate.exit` or `gate.log`. Once the run
ends, as `gate.exit` or the PID's absence shows, read the whole log and the
exit code from `gate.exit` directly. The inspector audits the work against
the issue and the tree, waits for the gate's run to end on the PID its
prompt names, reads the gate's record once, before its verdict, and writes
`inspection.md` (`docs/forms/the-inspection.md` *The inspection*); it runs
nothing broad. Where the run beside it ends with no run block at the audited
commit, it writes no verdict and hands back with nothing written
(`skills/code-review/gate-record.md`); where its prompt named no PID, a
record with no run block at the audited commit comes back `Verdict: withheld
reason: no broad run at HEAD`. A spawn that no gate runs beside, as after a
merge of the base, after an `Answered` line where no broad run is owed or
after a run that ended, names no PID, and the inspector reads the record at
once. **Commit `trail/gate.md` once
the gate has written it, and `inspection.md` once the inspector has**, in
one commit. Where the verdict is `withheld reason: no broad run at HEAD` and
the gate has since recorded a run at the audited commit, passed or failed
only in files that fail at the base, start the inspector again at HEAD,
which reads the gate's record and the earlier verdict's reasons as
`skills/code-review/later-inspection.md` *The inspection covers HEAD, and a
re-run audits what came after* states. Where `gate.exit` holds `0` and the
inspector beside the run handed back with no verdict, as where it opened
another path than the one the gate wrote, start it again at the audited
commit naming no PID, and its step 5 reads the record at once. Each spawn of
this paragraph follows the preflight, as `skills/code-review/preflight.md`
states in the paragraph opening **Every spawn of the inspector follows the preflight**.

**On the broad run's exit 1 spawn nothing more.** Stop the inspector beside
it: the run recorded nothing at the audited commit, and its exit code has
told the orchestrator so, which no verdict needs to repeat. Where the
inspector's spawn still runs, stop it before any repair, expect no verdict
block for that run and commit none. An inspector that reached its step 5
before the stop writes nothing to `inspection.md` and hands back
(`skills/code-review/gate-record.md`), and its report decides nothing. The
same holds where `gate.exit` holds any number other than `0`, or where the gate's
process is gone and no `gate.exit` stands, as after a kill. A session that
resumes and finds at HEAD neither a verdict block for the audited commit nor
a run block takes the order again from the preflight. An inspector of an
earlier release that wrote `withheld reason: no broad run at HEAD` beside
the failed run has its block committed and answered as the paragraph opening
**Commit `trail/gate.md` once the gate has written it** states. Where nobody
attends the session, the orchestrator stops no inspector, on exit 1 or on
exit 2, in place of the stop above: it reads `gate.exit` once the inspector
has handed back, and then goes on as this section gives for that exit. Where
a failing file reads `new?`, or the command left no record, *Orchestrator:
what the broad run covers and how it is read* below says what the
orchestrator runs and writes, and then it runs the gate again with
`--on-base-by-hand <path>` for each file and `--keep-output` with a
directory under `<scratchpad>/<work-item-id>/`, and starts and spawns as the
paragraph opening **Run `agentic pr-body <item> --records` on the working
tree** of `skills/code-review/preflight.md` states, naming that directory in
the inspector's spawn. Where the failure form ends with the line
`skills/verify/scripts/broad_gate.py#LINES_UNCOMMITTED` gives, the run wrote
a line into `trail/gate.md` for each file it read `failing in one run of
two` and appended no run block: commit that file alone, in a records commit
of its own, before the orchestrator spawns anything or runs the gate again,
so that no later party's commit carries it. What the word beside each
failing file tells the orchestrator, and what it does at each word, are
*Orchestrator: what the broad run covers and how it is read*'s. A failing
suite that names no file and counts sessions that stopped part-way, at exit
0 too, had a pytest session at `HEAD` stop before its end: `records/` in the
kept output says what stopped it, and a stop the branch added is this work's
to repair. A repair of the failure takes one of the three readers the
paragraph opening **Commit `inspection.md`; a verdict other than `cleared`
opens no pull request.** of `skills/code-review/after-the-inspection.md`
gives it. The inspector spawned beside the next run reads `inspection.md` as
its step 2 states, after a preflight at the audited commit (the paragraph
opening **Every spawn of the inspector follows the preflight** of
`skills/code-review/preflight.md`): where the file holds no verdict block,
it audits as a first run does, and where it holds one, as an earlier
inspection of the work item or an inspector of an earlier release beside the
failed run left it, it reads that block and the commits since, the repair's
among them, as `skills/code-review/later-inspection.md` *The inspection
covers HEAD, and a re-run audits what came after* states. On the broad run's
exit 2 nothing ran, and the inspector beside it is stopped as at exit 1; a
refusal about the key goes to a person, as `skills/code-review/preflight.md`
says under *A refusal about the `Broad gate` key*.

## Orchestrator: what the broad run covers and how it is read

**It belongs to the orchestrator.** No agent runs it: `agentic gate --base
<base> --record <item>` is the command the orchestrator types, with no other
run of the suite and no build beside it but the inspector, spawned at the
same commit; `skills/code-review/preflight.md` *Orchestrator: from the
preflight to the inspector's spawn* owns when. The run judges no failure and
fixes none; the inspector reads its record before its verdict, and what it
inspects is `docs/forms/the-inspection.md` *The inspection*. `agentic gate
--preflight`, which the orchestrator runs before the broad run, is not this
run: it runs the gate's record arms, runs no suite, and writes nothing.

**An expensive suite argues for this placement, not against it.** A run that
takes fifteen minutes is a finding about the run and deserves its own ticket.
Moving it ahead of the rounds means paying it twice.

**Which base, and it is the one the merge is judged by.** The gate resolves
`--base` once, before anything runs, to the ref CI will read, in the order
`docs/running/the-broad-gate.md` *What the gate runs* gives with its reason.
Every check it runs takes that one commit: the chain check's baseline, the
scratch worktree the base comparison checks out, and `trail/gate.md`. Where
resolving moves the answer the gate prints one line naming both
refs, both commits and the distance, and runs anyway; where the two agree it
prints nothing. It never fetches, so a remote-tracking ref is only as fresh
as the last fetch, which is why the gate's report names the ref beside the
commit on the `base` row rather than the commit alone, and the `BROAD GATE
PASSED` line names it as `<ref> @ <commit>`.

A full suite carries failures that were already there. Attributing them to
this work is a wrong finding; passing over them is a silent pass. Both are
avoided the same way: read the run against the base commit.

**That comparison is reactive.** A baseline answers whose failure this is, so
it is taken only once an unexplained failure appears. The base's run does not
meet the load `HEAD`'s run met, so the gate first runs its whole command a
second time at `HEAD`. A file one of the two runs failed and the other holds
passing reads `failing in one run of two`, and the suite passes where the
second run passes and its record holds passing each file the first run
failed. The gate then runs its whole command once more at the base for the
other failing files alone, and reads each of them against that run.
`templates/setup/config.md` *What the gate reads when a test fails* states
each run and each word. A file run at the base by hand runs as
contract rule 22 states, in the forms of
`skills/agent-contract/another-commits-code.md`.

- **`failing on base too`** (`skills/verify/scripts/gate_compare.py#ON_BASE`):
  not this work's finding: the base's record holds failing every case a run at
  `HEAD` failed in the file (`templates/setup/config.md` *What the gate reads
  when a test fails* says how a case is named), so a case the branch added
  or broke in a file the base fails keeps the file from this word. Where each
  failing file of the run reads this or `failing in one run of two`, or is one
  the orchestrator named by hand, the
  gate records the run: it exits 0 and appends a run block with an `on-base:`
  line, and with an `on-base-by-hand:` line for the files named by hand. The
  orchestrator commits the record as after a run that passed, gives each such
  file's failure the home `docs/running/the-run.md` *The run* gives a leftover
  finding, and names the files in its report to the person. The run is no
  return and asks for no second run of the gate.
- **`new`** (`skills/verify/scripts/gate_compare.py#NEW`): both runs at
  `HEAD` failed it and the base did not, so this work broke it, the failures
  that show only under the whole run's order or load among them. A file the
  base fails reads `new` too where a run at `HEAD` failed in it a case the
  base's record does not hold failing, a case with no node id among them,
  and the report names each such case. The orchestrator returns the work to
  the implement and review loop.
  `skills/code-review/after-the-inspection.md` *Orchestrator: once the
  inspector hands back* says what follows the repair's round and when the
  broad gate runs again.
- **`failing in one run of two`**
  (`skills/verify/scripts/gate_compare.py#ONE_OF_TWO`): one of the two runs
  at `HEAD` failed the file and the other's record holds it passing, so no
  run the gate took pins the failure on the tree, and it goes to no base.
  The word alone is no return to the implement and review loop. On every run
  that reads such a file, passing or failing, the gate names it in its
  report, and under `--record` writes a line for it into `trail/gate.md`:
  below the run block on a run that passed or that the gate recorded
  (`skills/verify/scripts/gate_file.py#once_line`), and at the end of the
  file, naming the run, on any other run that failed, which appends no run
  block (`skills/verify/scripts/gate_file.py#failed_line`). The inspector
  reads each such line against the diff (`skills/verify/one-run-of-two.md`),
  and the orchestrator names the files in its report to the person. On a run
  that failed, *Three returns and stop* of `skills/verify/orchestration.md`
  *The broad gate* says what else follows.
- **`new?`** (`skills/verify/scripts/gate_compare.py#NOT_MEASURED`), with a
  reason, means nothing at the base measured it: no pytest
  the `Broad gate` command ran left a record, because the command started
  no pytest, none it started loaded the gate's recorder, or the one that
  did could not write its record and warned in `suite.txt`, so the file is
  named only by a `FAILED` line and the base was not run; no pytest the
  command ran at the base left a record, for any of those three causes, a
  part before the runner failing at the base among them; or the command's
  run at the base exited non-zero before any pytest collected the file,
  which is also how a file the branch added reads where the base's command
  already fails; or a
  session of the base that ended non-zero left tests or collections out of
  every list, a test whose xdist worker died in its setup among them, so
  the record cannot say the file passed. A session of the base that
  stopped part-way reads the same way: its record holds no `end` line,
  because the process died, which plain pytest does on a test that calls
  `os._exit`, or its recorder stopped writing; or its `end` line names a
  stop pytest made, which an interrupt, any `pytest.exit()`, `-x`,
  `--maxfail` and a plugin's stop all leave, or an exit outside 0, 1 and 5.
  So does a base whose record holds a line that did not parse as the
  recorder's, which the gate counts and passes over. It is a question about the
  file, not a finding either way; open the kept `suite-at-base.txt` and the
  `records/` beside it, and run the file at the base by hand before calling
  it either of the two above.
  A test with no file of its own is in no list at all, nor is a failed
  collection of the whole session or a report a plugin built without its
  path; the failure form says how many there were. Nor, where a session at
  `HEAD` stopped part-way, is the test it stopped in, nor a test named on a
  line of the record that did not parse; the failure form counts both too.
  `templates/setup/config.md` *What the gate reads when a test fails* says
  which commands the gate cannot measure and how a command earns the
  measured word. The gate exits 1 and appends no run block over such a file
  until it is named. The orchestrator then runs each failing file at the base's
  code and at `HEAD` as contract rule 22 states, with a way of
  `skills/agent-contract/another-commits-code.md`. A file that passes at the
  base is `new`, and the work returns to the implement and review loop. Where
  each case that fails in the file at `HEAD` fails at the base's code too, the
  orchestrator writes one row of
  `frame/plan.md` *Judgments of the run* for each: the `Judgment` cell names
  the question, which home the failure of that file at the base takes, and its
  answer, and the `Grounds` cell holds the command it ran at the base's code
  and the last line it printed, then the same for the run at `HEAD`. It
  commits the records and runs the gate again with
  `--on-base-by-hand <path>` for each such file and `--keep-output` naming a
  directory under `<scratchpad>/<work-item-id>/`, where the command's output at
  `HEAD` is the file `suite.txt`, and it names that directory in the
  inspector's spawn. The inspector runs each file again
  (`skills/verify/failing-on-base.md`). A later run of the gate in the same
  work item names the same files again.

Without the comparison, every failure that was already there is triage the
author cannot act on and is not allowed to fix.

**Nothing outside the work item's records is edited between the broad run
and the pull request.** The tree that passed is the tree that ships. One
more small fix outside those records after the run makes the run stale, and
the gate is paid for again. What a commit after the run owes is stated in
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens
once the work item is cleared*.

## Orchestrator: a merge after the newest broad run

**A merge after the newest broad run owes the broad run again, unless the
pull request's checks stand in for it.** They stand in where three
conditions hold. The pull request is open. Its `pull_request` run runs each
check the `Broad gate` command runs, which the orchestrator judges in the
workflow files at HEAD as `skills/verify/SKILL.md` *The answerer has to
exist* judges an answerer. And `agentic pr-wait <N>` exits 0 at HEAD, where
HEAD is the merge commit or a commit after it that changes only the work
item's records, and `gh pr checks <N>` lists as passed, not skipped, each
job the orchestrator judged to run those checks, because the wait's exit 0
counts a skipped check as one that passed. The stand-in applies whatever the
command `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of
the base into the branch* gives names. A commit of the branch's own after
the newest broad run that changes a path outside the records owes the broad
run all the same, as the broad gate arm reads it. Under `stop before the
pull request`, before the pull request opens, or where the run reads less
than the `Broad gate` command, the orchestrator runs the broad gate again
and commits its record.
