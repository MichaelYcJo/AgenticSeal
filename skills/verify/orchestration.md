# verify, the orchestrator's half

This file is the orchestrator's: the session that spawns the crafter, the
proofer and the inspector, and that takes the one broad run after the last
review round, beside the inspector's spawn, where `Test runner` reads `local`
or is absent. It holds the two acts of the verify protocol that no agent takes:
the broad gate, and the measurement of each run posted on its pull request.

`skills/verify/SKILL.md` is the other half: the four conditions every claim
meets, the hand-back's labels, the scope rule and the counterfeits. The
orchestrator reads both. An agent is sent to a section of that one, or
cites one, as its opening names them, and no agent opens this one, because
contract rule 2 gives the broad gate to the orchestrator and contract rule
6 withholds posting from every agent. Each report to the person that this
file has the orchestrator write, one after a failed broad run among them, is
worded as `skills/implement/reports-and-lessons.md` *Orchestrator: what the person
is told during a run* states.

## The broad gate

**It fires once the build and any review rounds have ended, never before
that.** At the handoff to review the one run over the tree is the `Fast checks` key's
command, which is no part of this gate; nothing else broad runs, and the hand-back carries the suite as
`unverified`, and that label is what keeps the narrow scope honest.
`skills/verify/SKILL.md` *Scope: cheap and often, broad and once* holds the
reason: a run taken before the rounds is spent by the first finding. Findings
are the expected case rather than the exception.

**A record shows that the build and any review rounds have ended.** Which
record, for a work item with rounds and for one with none, is stated by
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*, step 2. The phrase "once the build and any review rounds have
ended" names no clock time and no particular record: a work item has build
phases with a progression of their own and may have a review chain with its
own, so a reader who reaches for a moment has to guess, and one who reaches
for the record does not.

**Where `agentory/config.json` names a check in `Test runner`, no broad run is
taken.** The check passing on the pull request's head is the broad gate's
evidence, `agentic gate --record` is not run, and the inspector is spawned with
no PID (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*). The rest of this section describes the
recorded run, which stands where the key reads `local` or is absent, and
*Three returns and stop* below counts the declared check's failure as well.

**It belongs to the orchestrator.** No agent runs it:
`agentic gate --base <base> --record <item>` is the command the orchestrator
types, with no other run of the suite and no build beside it but the
inspector, spawned at the same commit;
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* owns when. The run judges no failure
and fixes none; the inspector reads its record before its verdict, and what
it inspects is `docs/forms/the-inspection.md` *The inspection*.
`agentic gate --preflight`, which the orchestrator runs before the broad
run, is not this run: it runs the gate's record arms, runs no suite, and
writes nothing.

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
contract rule 22 states.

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
- **`new`** (`skills/verify/scripts/gate_compare.py#NEW`): both runs at `HEAD`
  failed it and the base did not, so this work broke it, the failures that
  show only under the whole run's order or load among them. A file the base
  fails reads `new` too where a run at `HEAD` failed in it a case the base's
  record does not hold failing, a case with no node id among them, and the
  report names each such case. The
  orchestrator returns the work to the implement and review loop.
  `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request* says what follows the repair's round
  and when the broad gate runs again.
- **`failing in one run of two`**
  (`skills/verify/scripts/gate_compare.py#ONE_OF_TWO`): one of the two runs
  at `HEAD` failed the file and the other's record holds it passing, so no
  run the gate took pins the failure on the tree, and it goes to no base.
  The word alone is no return to the implement and review loop. On every
  run that reads such a file, passing or failing, the gate names it in its
  report, and under `--record` writes a line for it into `trail/gate.md`:
  below the run block on a run that passed or that the gate recorded
  (`skills/verify/scripts/gate_file.py#once_line`), and at the end of the
  file, naming the run, on any other run that failed, which appends no run block
  (`skills/verify/scripts/gate_file.py#failed_line`).
  The inspector reads each such line against the diff
  (`skills/verify/one-run-of-two.md`), and the orchestrator
  names the files in its report to the person. On a run that failed,
  *Three returns and stop* below says what else follows.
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
  code and at `HEAD` as contract rule 22 states. A file that passes at the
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

**Three returns and stop.** This counts the returns the broad gate's
reading sends to the implement and review loop, not the review chain's
rounds. A `new` file of a failed gate run is a return, a failure of the check
`Test runner` names that sends the work back to the loop, as
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* gives, is one too, so is a failure of
the dispatched run that `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared* sends
to a fix pass or to a repair of its own, and so is the
inspector's `withheld` over a file a gate run read `failing in
one run of two`, where the diff reaches that file or the code its tests
exercise (`skills/verify/one-run-of-two.md`). Before it reads
a failed run by its words, the orchestrator opens the output of the
command's second run at `HEAD`, where the failure form names it with that
run's exit on the line `skills/verify/scripts/gate_report.py#AGAIN_LINE`
gives. Where that run failed on a part of the command that no file's word
covers, such as a lint or a type check after the tests, the run is read as
a failing check that names no file, and a failure the branch brought there
is a return. A run the gate recorded over files that read
`failing on base too` exited 0 and is no failed run. Otherwise, a failed run
whose files read only `failing in one run of two` or `failing on base too`
shows no breakage the
narrow scope missed, so it sends nothing back and is no return: the
orchestrator commits what the run wrote to `trail/gate.md`, as
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* states, and runs the gate again as that
section starts it, with no other run of the suite and no build beside it.
Where that run
fails the same way, the suite does not hold on this machine under the
repository's own command, which is the person's under rule 1 of
`templates/setup/config.md` *The criterion for choosing a value*, and the
orchestrator names the files in its report to the person rather than run
the gate a third time. A fourth return is not another bug: it means the
narrow scope misses a class of breakage. The question it raises, whether
the structure should change, is the architecture question of the three-fix
rule `skills/implement/SKILL.md` *2. Implement test-first, and let each
rule name its test* states, and the orchestrator puts it to the person.

**Nothing outside the work item's records is edited between the broad run
and the pull request.** The tree that passed is the tree that ships. One
more small fix outside those records after the run makes the run stale, and
the gate is paid for again. What a commit after the run owes is stated in
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens
once the work item is cleared*.

## Measure the run, and feed the flow log

When a work item's run ends, the orchestrator measures it once with
`skills/verify/scripts/session_cost.py`, typed as `agentic cost`, and posts the
numbers, and what they say, as one comment, and the paragraph below says
where. Which place is not a filing detail: a reading put on the wrong one is
a reading nobody finds.

**There are two places, and the difference is kind rather than scope.** A
reading of what one run cost (its segments' spans, calls and tokens, its
orchestrator's, and what those say) goes on the work item's own pull request, the newest open
one of the branch its `routing.md` names, else the newest merged one, else
the newest closed one, and the release's note gathers it from there. A
branch with no pull request, as a run that hands the branch back leaves it,
gets no comment. Readings that span versions (a rate held against an earlier
version's baseline, or an observation that a later measurement answers)
belong to the durable `flow-baseline` log, which is maintained rather than
accumulated. A repository declares it with a label on an issue, and it keeps
one invariant: exactly one open. It is not named by number, because a number
goes stale the moment its issue closes. Where no issue has ever carried
`flow-baseline`, the repository has no durable log, and a cross-version
reading stays in the record that would have cited it.

**The run ends when the work item's last segment has handed back**, the
inspector's where one runs. The orchestrator first reads the run, and the read
posts nothing:

```
agentic cost --work-item <the work item's directory>
```

It prints the rows the post will carry, an `orchestrator <n>` row and its
lines for each session that spawned a segment naming the work item, a session
whose segments are all in the log among them, any `Contract rule 6` line below
them, and on a line of its own the pull request it would post on, or why it
would post on none. The orchestrator writes the `--says` file from
that reading, then posts it with the same command:

```
agentic cost --work-item <the work item's directory> --post --says <file>
```

The read comes first because the posting form sends the reading into the
comment and shows the terminal only one state line. The `--says` file holds
the orchestrator's sentence on what the readings say, read against the work
item's records, then the run's table below, whose rows carry the counts of
the reading at the spawn. What each segment cost goes into this one
comment, and no segment gets a comment of its own. The command finds the
work item's segments by their spawn prompts naming its directory or the
branch its `routing.md` names. A segment whose prompt also names another
work item, as a framer's
prompt names the release's other items (`skills/implement/merge-order.md`),
is counted for each, and the reading names it with those items. Which run
it belongs to is the orchestrator's judgment, written in the `--says`
sentence. An `orchestrator <n>` block covers the calls
`docs/running/measuring-a-run.md` *The unit is a segment, and a segment has
its own transcript* gives, and its last line names the other work items its
window holds, so the share that is this work item's is the orchestrator's
judgment too. The command posts one row per segment that no comment on the
destination names, each segment's file named on a `# <file name>` line inside its
fence, and where no segment transcript on the machine names the work item,
the comment says so. A reading that spans versions takes
`--label flow-baseline` on both the read and the post, and goes on that
issue in place of a pull request. Every comment the command posts opens with
the line `<!-- agentic-cost-reading -->`, which the release note's gathering
reads, and `--post` with neither `--work-item` nor `--label` is refused.

The release runs the posting command for each work item it ships
(`docs/releasing/release-checklist.md` *The release pull request*), and for
this work item it then posts nothing, except a segment that ran after this
comment. The table is not a third destination: it goes into this comment,
and not into the pull request body, whose first part holds no sentence of
the orchestrator's own account (`skills/code-review/pr-first-part.md`
*Orchestrator: the pull request body's first part*). The
orchestrator posts without asking, never as a question. The log is a log, not a decision, the same way the completion
claims of `skills/verify/SKILL.md` are not asked about before they are made.
The meter's other modes, `--latest`, `--spawns`, `--segments` and `--json`,
and how to read their columns, are stated in `session_cost.py`'s module
docstring and on the pages they print.

**Each exit of the posting command prints one line naming its state, and
its code says what the orchestrator does next.**

- **Exit 0**: one comment was posted, or nothing was due. Nothing is due
  where every segment of the work item is already named on the log, where
  the branch holds no pull request, or where `gh` could not run. With
  `--label`, nothing is due either where no issue has ever carried the
  label. In each the post is a no-op: nothing is posted, nothing fails,
  and nothing asks. The read still runs there, because it is where the
  orchestrator sees a `Contract rule 6` line. Exit 0 needs nothing more.
- **Exit 1**: nothing was posted. The comments of the pull request or the
  log could not be read, the comment failed, `--says` gave an empty
  reading, or with `--label` the label has a history and nothing is open or
  more than one issue is open. An empty reading is
  the orchestrator's to write and run again. Every other exit 1 is named in
  the run's hand-over with the line the command printed. The orchestrator
  opens no log, because opening one is not a session's act, and
  `docs/running/measuring-a-run.md` *Where a reading goes* holds the
  reasoning. Where more than one log is open, it names them rather than
  guessing which one is current.
- **Exit 2**: the command line was refused before any lookup, such as
  `--post` without `--says`, `--post` with neither `--work-item` nor
  `--label`, or `--work-item` beside another reading. The
  orchestrator corrects the line and runs it again.

**A `Contract rule 6` line in the reading means an agent spawned another
agent**, which contract rule 6 withholds from every agent whatever its own
definition says. The read without `--post` prints it where a segment's own
transcript holds an `Agent` call, and names that segment's file and its
count, and the posted comment carries the same line inside its fence. The line
is about the agent's conduct rather than its cost, so the orchestrator gives
it the home that `skills/implement/reports-and-lessons.md` *Orchestrator: where a
decision or a lesson is written* gives a lesson about how an act is done.
Any other lesson about an agent's conduct, such as a broken spawn rule, takes
that home when the orchestrator sees it, and the run's comment carries what
the run cost.

**The run's table is one table, this run beside the last run measured, with
the same rows in the same order every time**, so two runs read side by side
without re-deriving either. A run is every segment plus the rounds and the
commits between them, and no segment's numbers say what the run cost.

| Row | Taken from |
|---|---|
| Rounds, finding and verifying | the round records |
| Wall clock, routing commit to last record, build and chain apart | `git log` of the branch |
| Commits, by kind | `git log --format=%s` |
| Findings by severity | the `severity:` line of each finding block in the round records |
| Findings by `Location`: record, code or tests, and docs | the `location:` line of each finding block. A record is anything under `agentory/threads/`, the work item's own documents, because a finding in one is about the run's own paperwork rather than about the tool. That path, not the whole of `agentory/`: every file the root holds outside `threads/`, each named in `docs/layout/the-record-layout.md` *agentory/*, is the repository's own and belongs under `docs` |
| Findings by kind | the `kind:` line of each finding block in the round records: one count for each value of `lib/fields.py#FINDING_KINDS` that a block carries, and one count, named `no kind`, of the blocks that carry no such line, as a record written before the field does |
| Findings with a `regression:` line, and with a `recurs:` line | those two lines of each finding block in the round records: one count of the blocks that carry a `regression:` line and one of the blocks that carry a `recurs:` line, a block that carries both being counted in each |
| Reading at the spawn: proposals, agreed, agreed with a change, rejected | the four numbers of each row of `frame/plan.md` *Judgments of the run* that `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* gives a reading, summed where the plan holds more than one; `no reading: the session framed` where no framer drew the frame, and `no row` where a framer drew it and the plan holds no such row |
| Departures of the frame from the issue found after the spawn: by a round, by the inspector | the rows of `frame/plan.md` *Judgments of the run* that `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* gives a defect whose cause is a frame that departs from the issue: one count of those naming a round's finding, and one of those naming the inspection |
| Closes the inspection confirmed in place of a verifying round, and reopened | the `confirms:` lines of the verdict blocks of the work item's `inspection.md`: one count of them, and one of the `withheld` verdicts whose reason names a finding of the last round record. The settle weighs the row *No fix that no round reads* of `skills/core/SKILL.md` by these two counts |
| Records' share of the diff | `git diff --numstat` against the base, the record paths above counted apart |
| Model turns, output tokens, cache write and cache read | `session_cost.py`'s token line over the run's main transcript, the `*.jsonl` directly under the project directory and never one under a `<session-id>/subagents/`, given by path |
| Segments: count, minutes and tokens per kind | the rows of `agentic cost --work-item`, one per segment and one per slice of a resumed agent's transcript, which `skills/verify/scripts/session_cost.py#resume_cuts` cuts at each coordinator message; never a count of the subagent transcripts, which counts a resumed agent once, and never a count of the completion notices, which a message sent to a running agent does not add to. An `orchestrator <n>` row is no segment and is left out |
| Broad gate: whether it has run, how many times, and at what SHA | the work item's `trail/gate.md`, which holds one `aicd` block per full-suite run it recorded, the newest last, each a `run:` line naming the tree and the base it was compared against; the count is the number of blocks, read off the file rather than remembered |

**The tokens are counted, not estimated, and counted the same way every
time.** `agentic cost <the run's main transcript>` prints the token line,
which sums `output_tokens`, `cache_creation_input_tokens` and
`cache_read_input_tokens` over every `usage` block in that transcript and in
every file under its `<session-id>/subagents/` directory. The line also says
how many transcripts it covered, and that count is what a reader checks the
number against.

**A comparison against a run whose transcript covered only part of its branch
says so in the prose under the table**, never as a column. A resumed session
or a segment spawned through another harness leaves the token row covering
less than the branch, and a smaller number with nothing said about it reads as
a run that cost less.

**The table carries no verdict.** What a row meant on this branch, such as
why the rounds ran long, goes in the orchestrator's sentence beside the
table, never in a column of it.
