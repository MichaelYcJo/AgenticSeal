# code-review, the orchestrator's half

This file is the orchestrator's: the session that spawns the proofer and the
crafter for each round, verifies what they report and opens the pull request.
It holds the procedure for **running** a review run: spawning each phase's
crafter, obtaining a fix pass, ending the run, writing the pull request
body's first part, and verifying the proofer's report. The steps from the
preflight to the open pull request are
`skills/code-review/gate-to-pull-request.md`'s.

`skills/code-review/SKILL.md` is the other half and holds the review itself:
the two stages, the comparison axes, the probe rules, the cross-session
records and the findings format. The orchestrator reads both. The proofer
opens that one at its first step and never opens this one.

**Under `agentic`, a route of this file that ends at a person, or at a row of
`frame/questions.md` that a person answers, is taken on the row's default,
and the run goes on.** A finding the orchestrator relays to a person is a
line of its report and no question. `skills/implement/agentic-route.md`
*Under agentic* states what the orchestrator writes for each answer it gives
and what it does with what only a person can give. Each report to the
person that this file names, a finding relayed among them, is worded as
`skills/implement/orchestration.md` *Orchestrator: what the person is told
during a run* states.

Every `##` heading here opens with `Orchestrator:`.

## Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer

**Where a crafter builds, each phase of a work item is built by a fresh
`crafter` spawn, and the orchestrator never resumes a crafter across a
phase boundary.** The
orchestrator hands the fresh crafter the phase records the earlier phases
wrote, `trail/phases/phase-N.md`, and a brief in the shape of
`docs/running/the-run.md` *The handoff*: coordinates rather than prose,
each fact labelled. A phase record is written to carry what one phase found
to the next, and a resumed crafter pays its whole earlier context again on
every turn to hold what the record already holds.

**Where `routing.md` answers `Implementation` with `the session`, the
orchestrator builds each phase itself, as the builder of
`skills/implement/SKILL.md` *Procedure*, and spawns no crafter for it.**

**A fix pass resumes the implementer only while the implementer's largest
per-turn context is below 806,241 tokens, and is a fresh `crafter` spawn
otherwise.** The implementer is the orchestrator where `routing.md` answers
`Implementation` with `the session`. In every other route it is the crafter
that made the work item's last build phase or fix pass, also where a fix
the orchestrator wrote after the last round came later. Before the fix
pass, the orchestrator runs
`agentic cost --segments <the implementer's agent-*.jsonl>` on the
implementer's own transcript, the file the harness's task output named, and
reads the largest value of its `context` column. Below the threshold, the
orchestrator resumes the implementer, whose context already holds the files
it wrote, the tests it ran and the grounds it recorded. At the threshold or
above it, the orchestrator spawns a fresh crafter and hands it the round record
and the phase records. The column reads the largest turn, so a compaction
that shrank the implementer's context does not lower the reading: the
orchestrator then spawns fresh where a resume was possible, which costs
calls and never a wrong tree.

A fix pass also takes a fresh spawn where the implementer's session no
longer exists, on a new day or another machine, and the orchestrator hands it
the same records. An orchestrator in a new session reads the routing from
the work item's `routing.md` and asks nothing again before the spawn.

**Where `routing.md` answers `Implementation` with `the session`, the
orchestrator makes each fix pass itself, by
`skills/implement/fix-pass.md`.** The resume threshold and the fresh spawn
above do not apply. The orchestrator appends the close blocks of its own
pass, as `skills/implement/fix-pass.md` *The close blocks, last* states.

**Every close block the orchestrator writes reaches the record through
`agentic close`, whatever `routing.md` answers.** Those of its own fix
pass, and those of a finding it closes with no fix pass, at the stop, at
a rung's home and on the framer's route, go into a closes file that the
command places, as `skills/implement/fix-pass.md` *The close blocks,
last* gives it.

**A round's findings go where their `kind:` line sends them, before the
fix pass.** The orchestrator reads each open finding's `kind:` line, whose
values `skills/code-review/SKILL.md` *The record* defines, before it
obtains the fix pass. It also reads each open finding for one cause no
`kind:` value names: a frame that departs from the issue. For a finding
of that cause it writes the row
`skills/implement/frame-reading.md` *The frame is read against the issue
at the spawn* gives the defect, whatever the finding's `kind:` line reads.

- A `frame gap` finding goes to the orchestrator's correction row, or to
  a framer where it leaves a design choice open, as
  `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed* states, and never to a fix pass. The
  orchestrator commits the
  row, with the framer's answer where one was sent, and the fix pass
  appends the finding's close block as for a finding located in a frame
  file: `fixed <that commit>`, with a `location:` line naming
  `frame/plan.md`, where the row stands.
- An `acted-on record` finding, located in a record `agents/proofer.md`
  *A round reads the records a later step acts on, for what their reader
  will do with them* lists, goes to the party that keeps that record, as
  the rest of this bullet names it. A
  sentence of `frame/design.md`, or of `frame/plan.md` outside *Judgments
  of the run*, goes to the orchestrator's correction row, or to a framer
  where it leaves a design choice open, as a round finding that says a
  frame sentence no longer holds does. A row of `frame/questions.md` goes
  to the party that opened it, or to the party the row names where the
  defect is in its answer. A sentence of `routing.md` or of *Judgments of
  the run* is the orchestrator's, which commits the repair before the fix
  pass. A sentence of `gaps.md`, of
  `changelog.md` or of a keep file goes to the fix pass.
- A finding of any other kind, and a finding whose block holds no `kind:`
  line, as a record written before the field holds, goes where its
  `location:` sends it. One located in a record the bullet above names
  goes as that bullet sends it. One located elsewhere in a frame file
  goes to the orchestrator's correction row, as
  `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed* sends a round finding located in a
  frame file. Any other goes to
  the fix pass, as this section states.

**A nit obtains no fix pass, no round and no spawn.** A nit is a row of a
round record's `## Nits`, a difference that stands in the work item's
records alone, as `skills/code-review/SKILL.md` *The record* defines it.
It holds no finding block, so the check holds nothing open on it, and a
record that holds nits and no open finding owes the orchestrator no fix
pass. The orchestrator reads each row once the round has written the record,
and corrects the record the row names before the broad run, in the commit
of the next point, which touches the work item's records alone. The row *No fix
that no round
reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party*
gives such a commit to the inspector, so it owes no round. A nit in a
frame file the orchestrator corrects itself by a correction row, as it
corrects a statement of what the build changed
(`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*, the paragraph opening **A decision made
after the frame is committed**). A nit on a handover or a `chosen` row that leaves a
design choice open goes to a framer with the round's decisions, by the
paragraph of the same section that opens **A framer answers a decision**.
No nit gives the inspector a `withheld` reason: it reads only the records
step 4 of `agents/inspector.md` lists, as `agents/proofer.md` *A round
reads the records a later step acts on, for what their reader will do
with them* states.

**The crafter's fix pass appends one close block to each open finding of
`trail/rounds/round-N.md`, and it edits nothing else in the record**
(`docs/forms/the-round-record.md` *The round record*); it writes no
`trail/phases/phase-N.md` and no `plan.md` row.
**The orchestrator writes no close block of a finding the fix pass answers
where a crafter makes the pass, and its fix-pass prompt leaves every such
block to the crafter.** A close the
orchestrator doubts goes into the verifying round's spawn prompt, since that
round weighs every close. Where the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives the
pass to the inspector and no round follows it, the doubt goes into the
inspector's spawn prompt, since the inspector reads that close at step 4 of
`agents/inspector.md`. The orchestrator does not rewrite the block.

**Two commits after the build are the orchestrator's, not the crafter's**:
a fix written after the last round, and the commit that integrates a
sibling's squash. Each one that changes what the work item ships brings the
work item's `changelog.md` along, the way the crafter's fix pass does.
`docs/layout/the-record-layout.md` *A commit after the build brings its changelog
fragment along* owns that rule. A fix written after the last round makes the
reading `skills/implement/fix-pass.md` *The narrow set, then the read of the
range* binds, before the round or the inspector that reads the fix.

**The fix pass then finds what the fixes left standing.** A fix repairs the
coordinate a finding named, and the fact the finding was about is usually
stated in more than one place, so the other statements survive and arrive as
a later round; that is contract rule 12. A crafter's hand-back carries
the account of its read of its range and the work item's records that
`skills/implement/fix-pass.md` *The narrow set, then the read of the range*
states, each frame or `routing.md`
statement that read names, and the sample of statements across the tree,
as contract rule 12 asks of the party that fixes. The
round that follows reads that account as a claim. Where the hand-back names
a frame or `routing.md` statement HEAD contradicts, which the fix pass does
not edit, the orchestrator reads each file that holds such a statement
whole, and writes a correction row for each frame statement and repairs
`routing.md`, as `skills/implement/decisions-after-the-frame.md`
*Orchestrator: a decision made after the frame is committed* states,
committed before it spawns
the verifying round, and before the close that names it `fixed` where one does,
so the round and the next crafter read one rule. A
difference the hand-back names as no statement to fold stays in the close
block's `answer:`, by the paragraph opening **A name is not folded** of
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*. Last, the fix pass
appends the close block of every finding it answered, after its fix
commits and the corrections its read made, because a `fixed` verdict names
a commit that already exists, and leaves the round record uncommitted. A
hand-back that leaves a finding open for the fold, as
`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold* has it, ends no pass: the orchestrator sends the
finding to the framer, commits the fold with its correction row, or its
row that records the framer's rejection, and resumes the fix pass, or
spawns it fresh by the threshold above. **On the hand-back that leaves no
finding open for a fold, and at the end of its own pass where it leaves
none open, the orchestrator reads whether a round
follows the pass on the working tree, and changes none of the round record's
lines.** The record as the pass left it reaches the branch once for the whole
pass, in the commit of the next point, as the paragraph opening **The
orchestrator commits its records at the points** of
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*
states.

**The orchestrator types only the half of a spawn prompt that changes
between rounds.** `skills/agent-contract/SKILL.md` reaches every agent
the orchestrator spawns at startup, through the `skills:` list in its
definition, and each agent's own half is in `agents/<name>.md`. So the
prompt holds what is specific to this round and nothing else.

**Each round's prompt names the issue, in the form `agents/inspector.md`
*Job* gives.** It names the issue's number where `gh issue view <N>` reads
it, and otherwise the file `<scratchpad>/<work-item-id>/issue.md` holding
the issue body, which the orchestrator writes before the spawn where its
scratchpad does not hold it, as `skills/code-review/gate-to-pull-request.md`
*Orchestrator: from the preflight to the open pull request* has it written
for the inspector. The round reads the issue before the frame
(`agents/proofer.md` *Order of work*), and a prompt that names neither
leaves the round's first question unanswered.

**That contract binds the orchestrator too**, by the rules step 1 of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* names, which is where the orchestrator opens it. The same step
states how the orchestrator holds the core.

## Orchestrator: the run ends with a verifying round

A round's findings are closed after it ends, by whoever writes the fixes. Every
round but the last has a reader for those fixes: the round that follows, which
answers each of its verdicts. The last round's fixes have none unless a round
is spawned for them, except a fix pass that the row *No fix that no round
reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party*
gives to the inspector: no round follows that pass, and the chain check,
`skills/code-review/scripts/chain_check.py`, passes its `fixed <commit>` in
the last record. "The check" below in this file means that script, and
"the pull request's check" keeps its own name.

So a run ends with a **verifying round**, and three things define it.

| Property | What |
|---|---|
| When | **after the fixes** for the previous round are committed, never before, or it reviews what has already been reviewed; no round follows a fix pass that the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives to the inspector |
| Target | the **diff of those fixes**, not the branch, for the code it reviews. That is what keeps it bounded, and bounded is not cheap: its cost is set by the frame, the inherited records and the probes, so it runs close to a finding round. `agents/proofer.md` *Rules* states the bound, in the rule opening **A verifying round answers the closed findings**, and the read that stands beside the bound in `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them* |
| Job | the answers, not new findings. The round answers each finding the previous round closed `fixed <commit>` or `rejected`, as `skills/code-review/SKILL.md` *Earlier rounds* states |

**Whether a round follows a fix pass is read off the chain check, not
judged by eye.** Once the pass has left the round record, the
orchestrator runs the read the proofer runs before it hands back,
`python3 skills/code-review/scripts/chain_check.py --baseline <base>
--root <the branch worktree> --worktree`. Where its output names that
record with the words
`skills/code-review/scripts/chain_check.py#VERIFYING_ROUND`
holds, "a verifying round is owed", a round reads the pass, and the
orchestrator spawns it, since the run does not end on a fix that the row
*No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not
licence to skip a party* gives to a round; that line gives the count of the
commits after the record, or why the check has none. Where it names a
finding of that record with the words
`skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED` holds, "the
inspector's confirmation is owed", the commits after the record are small
by count, and the row gives the pass to the inspector, which confirms each
close in `inspection.md`. Before the orchestrator leaves it there, it
weighs the two judged clauses of `skills/implement/orchestration.md` *A
small change* against the pass's diff: where either fails, it spawns the
verifying round, since a pass the inspector withholds over a clause costs
an inspection and then the round. Where a line names that record with
other words, the check could not read the record as the pass left it.
The orchestrator has the party that wrote the named line repair it, the
fix pass where the line is a close block and the proofer where it is
the finding's own block, and runs the read again. Where no line of its
output names that record, or each that does holds the words of
`CONFIRMATION_OWED` and both judged clauses hold, no round follows the
pass, and the orchestrator opens
`skills/code-review/gate-to-pull-request.md`.

**Where `frame/design.md` `## User flow` says the work changes a flow a
user follows, the builder draws that flow from the code once no round
follows, and before the inspector's spawn.** The orchestrator obtains the
drawing before its run of `agentic pr-body <item> --records` that step 2 of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives, so that run reads the drawing's lines and a line the body
would refuse is repaired before the inspector reads it. It resumes the
implementer for it, as the paragraph opening **A fix pass resumes the
implementer** of *Orchestrator: a phase is a fresh crafter, and a fix pass
resumes the implementer* above resumes it for a fix pass, since its context
already holds the code, and spawns a fresh crafter where that paragraph
spawns one, handing it the phase records. Where `routing.md` answers
`Implementation` with `the session`, the orchestrator draws it itself. The
builder writes `user-flow.md` from `templates/records/sdd-user-flow.md` and
commits it in a commit that changes no other path, so no round is owed for
it, and the inspector reads it at step 4 of `agents/inspector.md`. Where an
inspector's `withheld` verdict names `user-flow.md`, the orchestrator
obtains the repair the same way, and the inspector runs again. For any
other design the orchestrator asks for no drawing. A drawing committed
after a `cleared` verdict lapses the inspection, since `user-flow.md` is no
closing record (`docs/forms/the-inspection.md` *The inspection*).

**The orchestrator ends the rounds when they stop paying.** Which rounds
count, the finding round at which the weighing is owed, by default and for a
work item routed for one review, which is no cap, and where the count starts
again are `docs/running/the-run.md` *The run*'s. At that point, and at any
round where a signal below shows, the
orchestrator weighs what the next round can catch against what it costs:

| | What |
|---|---|
| The signals that the run is not converging | a round finds as many findings as the one before it, or more; a finding carries a `regression:` line; a finding carries a `recurs:` line; one kind of finding returns with a new instance, each fix pass having fixed the coordinate it was handed; a fix adds a mechanism, a check, a mark or a grammar rule, in place of removing a cause; a chain of findings joined by `reopens:` or `recurs:` lines reaches its third finding, which stops the fixes with no weighing (*A chain of findings that reaches its third finding stops the fixes* below) |
| What the next round can catch | what the diff of the last fixes can break, because that diff is the round's target (the *Target* row above), and a sentence of a record a later step acts on that the fixes made false. A fix that changes no assertion, such as a test's comment or its name, can be caught out only on its own wording |
| What going on costs | a round close to a finding round's price, since the frame, the inherited records and the probes set it |
| What stopping costs | each open finding a home somebody acts on, by the homes *The run* gives, and a defect the release ships where the home is nobody's |

A fix that changes no assertion owes no round of its own where another fix
already owes one: it rides in that fix pass, and that pass's verifying
round reads it. This weighs what a round costs and changes no invariant.

The verifying round a regression's fix pass is owed whatever the count, and
the row of `frame/plan.md` *Judgments of the run* that each decision to go
on or to stop takes, are *The run*'s too. That round is not owed where the
row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not
licence to skip a party* gives the pass to the inspector. When the
orchestrator stops, every finding still open takes a home: the orchestrator
appends its close block, its `verdict:` reading `deferred <home>` and its
`answer:` saying why the run stopped there, and the close blocks of that
step reach the branch together at the next point, the commit before the
preflight, as the paragraph opening **The orchestrator commits its records at
the points** of `skills/implement/orchestration.md` *Orchestrator: the order
inside a ticket* states.

**A row that judges the run excessive binds every row after it.** Its
grounds name what the next round could catch and what it would cost. From
that row on, a `must` gets its fix pass, and its verifying round unless the
core's row gives that pass to the inspector. Every
other finding takes a home that costs no round: rung 2, 3 or 4 of the homes
*The run* gives, where the orchestrator appends its close block reading
`deferred <home>` and spawns no fix pass for it, or a fix that the row *No
fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence
to skip a party* gives to the inspector. Rung 3 is such a home as a new issue,
and as an `agentory/follow-up.md` row only where a round is still to come after
the row's commit or the core's row gives that commit to the inspector, since
its commit after the last round otherwise costs a round
(`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows before
the broad run, and keep the records*). A later row spends no round on
a finding that is not a `must`, whatever document it cites. The first row
of `skills/implement/before-the-preflight.md` *Orchestrator: drain the rows before
the broad run, and keep the records* and rung 1 of *The run*'s homes are
among those documents, because the stop row has already weighed that fix
against the round it costs. A finding with a `regression:` line is no
exception: from the stop row on, the orchestrator routes a `must` alone by
*A regression is routed by comparing the fix with the frame* below, and
every other regression takes a home that costs no round, as every other
finding does, never a fix pass and never the framer, whose redesign would
end the stop.
Only a design change ends the stop, and the count starts again at the
first finding round that reviews the new design. A repair that the
inspector's withheld verdict asks for is no finding and takes no row, so the
stop does not reach it. A round reads that repair unless the core's row
gives it to the inspector.

**A chain of findings that reaches its third finding stops the fixes, and the
orchestrator weighs nothing to stop them.** A finding joins the finding its
`reopens:` line names and the finding its `recurs:` line names, and the
chain it ends runs back through those joins; a `regression:` line joins
nothing. The length of a chain is a fact of those lines, so the read the
paragraph opening **Whether a round follows a fix pass is read off the chain
check, not judged by eye** has the orchestrator run, `chain_check.py` with
`--worktree`, prints it (`lib/finding_chain.py#notices`). Once the
orchestrator has the round's record, and before it obtains that
round's fix pass, it runs that read and looks in its output for the words
`lib/finding_chain.py#REACHED` holds, "a chain of findings joined by
reopens: or recurs: lines has reached its third finding", at that record.
The notice lists the chain's findings, oldest first. A chain counts the
findings of rounds from the last design change on (*The run*), so the
orchestrator reads each finding the notice lists against that start, and a
chain with fewer than three such findings stops nothing.

At the round that holds a chain's third finding, the orchestrator writes the
stop row in `frame/plan.md` *Judgments of the run*, its grounds naming the
chain's findings, and the paragraph opening **A row that judges the run
excessive binds every row after it** binds every later row. From that
round on, an open `must` gets its fix pass, and its verifying round unless
the core's row gives that pass to the inspector. The orchestrator closes
every other open finding, a `should` by the form, with `deferred #<N>`,
where `#<N>` is an issue that owns the ground or a new one: rung 2 or rung 3
of the homes *The run* gives, never rung 4 and never a fix. A chain's second
finding, a first reopen among them, gets its fix pass as any finding does.
Only a design change ends the stop.

**Where the signal is one mechanism whose edges each fix pass chased, the next
fix pass decides what the mechanism reads, and takes no further edge.** That is
the core's question for this signal (`skills/core/SKILL.md` *The rule a
mechanism is kept against*). The fix states the rule the mechanism decides by.
Where its inputs are a closed set, such as a parser's kinds or the guards of
one function, the fix enumerates them, pins each with one case, and answers
any other input by naming the form it takes. Where they are open, such as the
shapes a merge's status can take, a list of them is one more edge to chase:
the fix, and every sentence about it, states the rule and lists no kinds. A
list grows in prose as it does in code: a limits paragraph, a comment or a
record that names the shapes one by one gains one shape per fix pass, and
each shape it names is a sentence the next round contradicts with the shape
beside it. A shape that was measured is cited as an example of the rule and
named as one, and a sentence about the examples writes no count and no
universal contract rule 19 refuses. The signal shows at the first fix pass
that adds a shape, and the weighing is owed there, not at the round after.
Where deciding it is a rebuild the issue did not ask for, the mechanism leaves
as its own issue and the branch keeps the release's reading of it, so the run
reads no edge the release did not have. The row that decides either names the
next verifying round as the run's last. A `recurs:` line marks this signal
for one unit where no `regression:` line stands: the finding stands in a
function or a method that an earlier finding named, as
`skills/code-review/SKILL.md` *A finding in a unit an earlier finding named
carries a `recurs:` line* has the round write it. The fix pass that closes
such a finding `fixed` owes the unit's whole class by
`skills/implement/fix-pass.md` *A fix covers the class, not the
coordinate*, whether or not the orchestrator's prompt names it. The
orchestrator routes nothing on the line, and weighs the unit's return as
this paragraph weighs a mechanism's edges.

The run does not end on the condition that a round found nothing, since no
number of rounds is sure to meet it. A verifying round that raises a
`should` finding the crafter closes `rejected`, with its grounds, has
opened nothing needing a fix, and it does not count.
Its record is still not the last one: the check refuses a `rejected`
finding in the last record, and a `fixed` one that the row *No fix that no
round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a
party* gives to a round, so one more verifying round
reads that answer alone, and answers it as `skills/code-review/SKILL.md`
*Earlier rounds* states. A finding of that round that carries a `reopens:`
line gets its fix pass, and one more verifying round unless the core's row
gives that pass to the inspector; a round carrying a
`regression:` line is routed as the section below says, and where the work
item returns to its framer the run goes on with the redesign. The run ends
only on a round whose record holds no finding without a close block, no
`rejected` one, and no `fixed` one the core's row gives to a round, and
whose `target:` commit is HEAD, or is followed only by commits the core's
row gives to the inspector (a verifying round, or the round the
orchestrator stopped at, whose open findings took their homes), since the
check refuses a ready pull request whose last record fails one of those
conditions. A fix committed after that round that the core's row gives to
a round, a leftover whose home is the diff among them, is followed by one
more verifying round.

### A regression is routed by comparing the fix with the frame

**The orchestrator routes a regression before it obtains a fix pass for
the round that found it.** A finding's `regression:` line routes nothing
by itself. Its grounds hold one sentence comparing the fix with the frame,
as `skills/code-review/SKILL.md` *Earlier rounds* states, and the
orchestrator routes the round on that sentence (`docs/running/the-run.md`
*The run*). Once a row has judged the run excessive, only a `must` takes a
route below, and any other regression takes a home by the paragraph
opening **A row that judges the run excessive binds every row after it**:

| The sentence says | The route |
|---|---|
| the fix built the phase's `plan.md` row and `frame/design.md` as written, and the defect stands anyway | no fix pass; the work item goes back to its framer, by the steps below |
| the fix did something the frame does not say, or the defect is in how it was written, a review record's paste-ready fix applied as given among them | an ordinary fix pass, with the crafter told what the frame says; where what the fix did is add a unit the frame does not hold, the framer's fold designs the unit before that fix pass, as `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold* states |
| the unit already had a regression routed to a fix pass in this run | the signal that the frame is wrong whatever the sentence reads: the framer, by the steps below, unless the orchestrator can write, as the grounds of a row in `frame/plan.md` *Judgments of the run*, why the frame holds and the fix alone was wrong |

Each route is a judgment, and the orchestrator writes it as one row of
that table: the regression it answers and the route as the judgment, the
comparison as its grounds, and *The run* as the document.

The framer's route:

| Step | What |
|---|---|
| The record | the orchestrator appends a close block to every open finding, its `verdict:` reading `deferred the frame` and its `answer:` naming the regression that sent the work item back, and every such block waits uncommitted for the commit before the redesign's `crafter` spawn, the next point (the paragraph opening **The orchestrator commits its records at the points**) |
| The framer | spawned again with the run's round records as its input; they are in the tree, so the prompt names them and carries nothing else. It rewrites `plan.md` (new phase rows; a closed phase keeps its commit) and `frame/design.md` where the scope moves, and adds the `Reframed` line under the `Framed` line, spelt as `docs/running/the-run.md` *The run* spells it. Where `routing.md` answers `Automation` with `yes`, the spawn asks nobody |
| The redesign | the orchestrator approves it when it spawns `crafter` for it; the spawn is the approval. It is then built and reviewed, and its first finding round starts the count again |

## Orchestrator: the pull request opens once the work item is cleared

**The pull request opens ready, once the work item is cleared, and CI runs
then.** Where `Destination` reads `open the pull request`, the
orchestrator may push the branch at any point while the work is built and
reviewed: the `hygiene` workflow the plugin ships starts only on a
`pull_request` event, so a push before the pull request starts none of
it, and what else a push starts is the repository's own. Under `stop
before the pull request`
nothing is pushed, and the branch is handed back committed and unpushed.
The steps from the preflight to the open pull request are
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*'s.

The check refuses at a ready pull request, where its GitHub Actions workflow
is installed, and in `agentic gate`'s preflight and broad run whatever the pull
request's state. The rows below are those of the table of
`skills/core/SKILL.md` *Judgment is not licence to skip a party*. Before
the pull request, the gate's run refuses on *No review without a build*
and on *No fix that no round reads*, apart from a confirmation owed to the
inspector, which it prints. It prints and does not refuse on *No
inspection without the broad run* and on *No pull request without a
cleared inspection*. Until the pull request, what the run only prints is
held by the inspector, at steps 1 and 4 of `agents/inspector.md` *Order of
work*, and by the orchestrator following this section. In local mode,
where the check judges no work item, the inspector and the orchestrator
hold all four rows.

**A conflict with the base is integrated by merging the base into the
branch, never by a rebase.** `skills/implement/SKILL.md` *A work item's
branch is never rewritten, and a correction is a new commit* states the
rule and its reason. The orchestrator merges once, after the branch whose
changes conflict with this one has landed on the base. Where a work item's
`frame/plan.md` *Overlap with the release* orders this branch after another
work item, the orchestrator merges the base into this branch once that item
has landed, before this branch's next round, or before its broad run where
no round is to follow. So a round already owed reads the resolution, and
the broad run and the inspector read the merged tree once: a merge before
the newest broad run owes no broad run beyond the one ahead.

**What a merge owes a round is read from the merge commit, by what its
resolution changed.** The chain check's records arm reads each merge commit
after the last round record's `target:` that HEAD holds and the base the
arm is asked with does not
(`skills/code-review/scripts/chain_check.py#records`), through
`lib/merge_resolution.py`, which runs
`git show --remerge-diff --ignore-submodules=none --format= --name-only <merge>`.
It prints each path where the committed result differs from git's own
merge of the two parents, the merge the git running the command makes
under its own configuration: a path resolved by hand, and no path for a
clean merge or for a file that git merges the same way. A path a merge
driver or a `merge.*` setting of the machine that runs the command
resolved is one that machine's run does not print, and a git without that
driver or setting prints. The flag keeps a moved
submodule pointer in the listing. Where the command does not run, or the
merge has more than two parents, for which the command exits 0 and prints
its warning in place of a listing, the arm treats the merge as one
whose resolution changed a path outside the work item's records. Where
the command names a path outside `agentory/threads/<work-item-id>/`, the
arm refuses the last record, naming each such merge, in the words that a
verifying round is owed, whatever the count of the branch's own commits.
The orchestrator reads that answer from the step `agentic path` marks
after the merge and from the check's own refusal, and it runs no command
of its own for it. It spawns a verifying
round on the resolution before the broad run or its stand-in below. The
broad gate arm takes the branch's commits with `--no-merges` and leaves
the base's own commits out, so it reads no merge commit
(`skills/code-review/scripts/chain_check.py#follows`). The check's
inspection arm reads the same command for each merge after the
inspection's commit (`skills/code-review/scripts/chain_check.py#inspection`),
for the inspector. That round's scope
is `skills/code-review/merge-round.md` *A round after a merge of the base
reviews the branch's own commits and the merge's resolution, and holds the
work item against the merged tree*. Where the command names paths in the records
alone, no round is owed, and the inspector reads them. Where it names
nothing, no round is owed.

**A merge after the newest broad run owes the broad run again, unless the
pull request's checks stand in for it.** They stand in where three
conditions hold. The pull request is open. Its `pull_request` run runs
each check the `Broad gate` command runs, which the orchestrator judges in
the workflow files at HEAD as `skills/verify/SKILL.md` *The answerer has to
exist* judges an answerer. And `agentic pr-wait <N>` exits 0 at HEAD, where
HEAD is the merge commit or a commit after it that changes only the work
item's records, and `gh pr checks <N>` lists as passed, not skipped, each
job the orchestrator judged to run those checks, because the wait's exit 0
counts a skipped check as one that passed. The stand-in applies whatever
the command above names. A
commit of the branch's own after the newest broad run that changes a path
outside the records owes the broad run all the same, as the broad gate arm
reads it. Under `stop before the pull request`, before the pull request
opens, or where the run reads less than the `Broad gate` command, the
orchestrator runs the broad gate again and commits its record.

**The stand-in counts only while the base's tip is in HEAD, read when the
orchestrator hands the pull request over.** GitHub runs a pull request's
checks once at each push, on the head or on the head merged into the base
as the base stood at that push, and does not run them again when the base
moves. So before the
orchestrator treats the pull request as checked and ends its run, it
fetches the base and runs `git -C <root> merge-base --is-ancestor <base> HEAD`,
with `<base>` resolved as `agentic gate` resolves it
(`skills/verify/scripts/gate_base.py#resolve_base`). Exit 0 means every
run at HEAD tested the tree that merging HEAD into the base as it stands
gives. Exit 1 means the base has moved past the run, and the stand-in has
lapsed: the orchestrator merges the base again, that merge owes what this
section gives a merge after the newest broad run, and its push starts the
run that stands in, read again the same way. Any other exit code means the
base was not read, and the stand-in does not count. The merge comes after
this read: the owner's, which no read the orchestrator takes holds, or,
where the work item's `routing.md` reads `Merge` `the orchestrator`,
`agentic pr-merge`'s, which reads the base's tip again at the merge and
refuses where HEAD does not hold it
(`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*).

**A merge after the inspector's verdict owes `agentic pr-body --base <base>`
on the body file, and owes the inspector again only where its resolution
changed what the inspector read.** `<base>` is the ref the gate's report
names on its `base` row, such as `origin/<branch>` after a fetch, and not a
bare branch name, which `agentic pr-body` resolves to the local branch; so
the inspection mark is read against the base the pull request's check
reads. Where the command
above names a path other than the closing records, under
`agentory/threads/<work-item-id>/`, or the merge is one
the command cannot read, the inspection has lapsed and the inspector is
owed again. Its readers run the same command on the merge and read it so:
the inspection arm of the pull request's check refuses
(`skills/code-review/scripts/chain_check.py#inspection`), `agentic pr-body`
composes no inspection mark, and `agentic pr-merge` refuses to merge. The
pull request's check runs the command on its runner, under that git's
configuration, which holds no merge driver and no `merge.*` setting of the
orchestrator's machine. So a path such a driver or setting resolved is
named at the check and not by the orchestrator's run, the inspection arm
refuses, and the inspector is owed as for a path resolved by hand
(`lib/merge_resolution.py`); `agentic pr-body` and `agentic pr-merge`'s
read of the inspection read it with the orchestrator's git and name
nothing, and `agentic pr-merge` refuses at the pull request's checks. A
merge whose command names nothing at the check, or only closing records,
brings the base's commits, each inspected in its own pull request, and
git's own merge of them, and those readers read the work item as cleared
after it. A
broad run after the verdict, a merged base that fails a file being the likely
cause, owes the inspector again as `docs/forms/the-inspection.md` *The
inspection* states: the orchestrator compares the files its report names with
those of the block the inspector read, and spawns the inspector as for a merge
that owes one. The
orchestrator spawns the inspector where one is owed, naming the issue body
file `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* gives where `gh` cannot read the issue,
and then runs
`agentic pr-body` on the body file, after the verifying round's record is
committed where one is owed, and after the
broad run's record is committed or, where the stand-in is taken, once its
conditions above hold at HEAD. Before it spawns the inspector after a merge
past the newest broad run, the orchestrator writes one row of
`frame/plan.md` *Judgments of the run* for that merge. The row names the
merge commit, the paths the command above printed, what the merge owed,
and, where the stand-in was taken, the workflow and job whose run stood in,
with the grounds of that judgment. The inspector reads the row. A merge
after the verdict that owes no inspector writes no row, since the row's
commit of `frame/plan.md` would lapse the inspection the merge keeps. Its
record is the merge commit, on which a reader runs the command above
again, and a stand-in taken for it shows as no `trail/gate.md` run block
after the merge; which job stood in is read again from the workflow files
at the merge commit and the pull request's checks on it.

**A commit after the newest broad run that changes only files under
`agentory/threads/<work-item-id>/` owes no broad run.** Where such a commit
changes a record other than `trail/gate.md`, `inspection.md`, `pr.md` and
`pr.<lang>.md` after the inspector has written its verdict, it owes the
inspector again and then the body's write
(`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*), and the inspector reads HEAD as
`agents/inspector.md` *Order of work* states. No run of `agentic pr-body`
on a body file comes before that inspection. Those files may follow the verdict's
commit, as the inspection arm reads it
(`skills/code-review/scripts/chain_check.py#CLOSING_RECORDS` and
`#CLOSING_PATTERN`), so their commits owe neither another broad run nor
another inspector. A commit
that changes any other path owes the broad run again, after the round that
the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment
is not licence to skip a party* gives it.
The step of `agents/inspector.md` whose lead is **Read the gate's record.**
and the pull request check's broad gate arm read the same rule over the
branch's own commits
(`skills/code-review/scripts/chain_check.py#follows`), so neither reads a
merge, which the paragraphs above on merging the base hold to their own
rule. What a `Broad gate`
command that reads the records misses then is `templates/setup/config.md`
*Broad gate*'s.

**Where the work's risk is platform-specific, run the other platforms before
the broad run.** Line endings, the shell and the Python version are such
risks. The run is a dispatch of the repository's workflow that runs its
tests on the other platforms. The orchestrator reads in that workflow's
file whether it declares `workflow_dispatch`, as `skills/verify/SKILL.md`
*The answerer has to exist* reads a trigger. Under `stop before the pull
request` the orchestrator pushes nothing, dispatches nothing and names the
platform risk in the hand-back, for whoever opens the pull request.
Under `open the pull request`, where that workflow declares
`workflow_dispatch`, the orchestrator pushes the branch once the build's
last phase closes, runs `gh workflow run <that workflow> --ref <branch>`,
and reads that run's result before it takes the broad run. A dispatched
run cannot have a pull request's merge commit, and it does not start the
`hygiene` workflow, which starts only on a `pull_request` event. A leg
that fails there is a defect like any a round finds, and it is repaired
before the runs on the real path that `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket*, step 2, places. Its result is
recorded as `skills/implement/before-the-preflight.md` *Orchestrator: the
runs on the real path* records each run the orchestrator takes, before the
broad run: each `gaps.md` row the run answered closes, naming the run, and
a platform on which the run reached none of a row's cases, a case it lists
as skipped there among them, stays open in a row of its own, a person's
through `frame/questions.md` where the orchestrator's machine lacks that
platform too. Under `open the
pull request`, where the repository has no such workflow, or that workflow
declares no `workflow_dispatch`, the orchestrator dispatches nothing and
names the platform risk in its hand-back.

**The pull request body's first part is the work item's `pr.md`, opened by
its `pr.<lang>.md` where the two language keys differ, as the paragraph on
`pr.<lang>.md` below says. The orchestrator writes `pr.md` for every work
item at the moment `skills/implement/orchestration.md` *Orchestrator: the
order inside a ticket*, step 2, gives: once `inspection.md` reading `cleared`
is committed, as a report of the result.**
No review round reads `pr.md` or `pr.<lang>.md`, and no inspection reads
either: the files may follow the verdict's commit, and `agentic pr-body` reads
each quote of `pr.md` against the record its path names. Where `routing.md`'s
`Destination` row reads `stop before the pull request`, the orchestrator
writes and commits `pr.md` after the verdict as for a pull request, and a
person's row is read in `frame/questions.md` on the branch handed back.
`pr.md` holds these lines and no other quote:

- the `Closes` and `Part of` lines;
- for each row of `frame/plan.md` *Alternatives considered* that holds a
  judgment of the framer left standing against the orchestrator, after the
  exchange at the spawn or after a decision the framer rejected: the
  `Approach` cell, then the `Verdict` cell;
- where the orchestrator wrote the two language keys as a default, the
  sentence of `routing.md` *Why this way* that says so;
- the attribution line.

**`agentic pr-body` composes the quotes of two kinds of row, so `pr.md`
holds neither.** It writes them as a section of their own under the line
`skills/code-review/scripts/pr_body.py#HEADING` holds, after the
inspection mark and before the changelog's section, outside every fold and
never folded. The first kind is the orchestrator's row of `frame/plan.md`
*Judgments of the run* that says why the title takes its prefix, found by
its `Judgment` cell opening with `Which prefix the pull request's title
takes:`, the spelling `templates/records/sdd-plan.md` gives
(`lib/body_quotes.py#PREFIX_OPEN`): its `Judgment` cell, then its `Grounds`
cell. The second kind is each row of `frame/questions.md` whose `Who can
answer` cell reads `a person`: its `Question` cell, then its `Default until
answered` cell, or its `Status` cell once the row is answered. Each cell is
one line in the quote's form, with the coordinate of its row. The command
refuses a plan with no such row or with two, and an empty quoted cell, and
it names a `Who can answer` cell that is none of the three values as not
read and quotes nothing of its row. The orchestrator writes the row before
it runs `agentic pr-body --records`, and the command refuses the body
where the row is not in that spelling.

What the work removes and what a deployer must not miss are no quote of
`pr.md`: `agentic pr-body` copies `## Removes` of `frame/design.md` and
*Operational impact* of `frame/plan.md`, each whole, above the fold. `pr.md`
writes no link to a screenshot the work item committed under `screenshots/`,
because `agentic pr-body` writes one for each file git carries there at HEAD,
after those two sections and above the fold. `pr.md`
quotes no sentence of `changelog.md`, because `agentic pr-body` writes the
fragment whole under the line `skills/code-review/scripts/pr_body.py#HEADING`
holds, above the fold, so the reader meets it there and a fix to a changelog
sentence touches no `pr.md`. Nor does `pr.md` name the test files the newest
run block of `trail/gate.md` names on its `on-base:` and `on-base-by-hand:`
lines: `agentic pr-body` composes that naming, above the fold, after the
changelog's section. A quote is one line in one spelling,
``- "<the sentence>" (`<path>` <coordinate>)``, where `<path>` is the
record's path under the work item's directory and `<coordinate>` the
heading, row, finding or line that holds the sentence, and `agentic pr-body`
refuses a quote whose words, with runs of whitespace collapsed, do not
stand in the file its path names
(`skills/code-review/scripts/pr_body.py#first_part`). The orchestrator
opens that record when it writes the quote. `pr.md` holds no sentence of
the orchestrator's own account: no sentence frames a quote or joins two,
and no heading or bold lead-in of the orchestrator's stands in it. A quote
of a table row is two quote lines from that row, the cell that names what
was decided first, with no sentence joining them.
The orchestrator writes each row of *Judgments of the run* with a
`Judgment` cell that names the question the judgment answers, then its
answer, as `templates/records/sdd-plan.md` asks, and the row that says why
the title takes its prefix with the spelling above. The broad run's
printed figures, a CI run taken after the build and the run's comparison
table stand in no record that `pr.md` quotes, so none stands in `pr.md`:
the copy carries `trail/gate.md`'s `run:` line, and the table goes to the flow log's
comment alone (`skills/verify/orchestration.md` *Measure the run, and
feed the flow log*).

**Where `config.json`'s `Commit and pull request language` and `Record
language` keys name different languages, the orchestrator writes
`pr.<lang>.md` beside `pr.md` and commits the two together.** It holds
sentences rendered in `Commit and pull request language`, each followed by
its coordinate in the shape a quote of `pr.md` carries one. First comes the
sentence that opens each list item of the work item's `changelog.md`, in
the fragment's order. Then comes each line of the quotes' section that
`agentic pr-body` composes, in the section's order, with the coordinate the
line carries. Then comes each quote of `pr.md`, in `pr.md`'s order, with
the coordinate the quote carries in `pr.md`. It holds nothing else. It
renders no other sentence of the fragment, which stands whole in `Record
language` under the line `skills/code-review/scripts/pr_body.py#HEADING`
holds, above the fold, and neither of the two frame sections the copy
carries. It holds no `Closes`, `Part of` or attribution line,
which `pr.md` already holds in that language, and no sentence of the
orchestrator's own. `<lang>` is the orchestrator's spelling for the file's
own language, the commit language, such as `ko`. `agentic pr-body` writes it
above `pr.md`, so the body opens in the team's language. Where the two keys
name one language, no `pr.<lang>.md` is written.

**Where a fix pass or a fold changes a sentence that `pr.md` quotes or that
`pr.<lang>.md` renders after the orchestrator has committed them, the
orchestrator rewrites the quote and each rendering that stood on it, and
commits them before it runs `agentic pr-body` again.** A quote of `pr.md`
whose sentence changed is rewritten where `agentic pr-body` refuses it, or
earlier where a hand-back names it or the plugin's `PostToolUse` hook,
`hooks/edit-leaves-copies.py`, names it after the edit of its source.

**An orchestrator whose context has compacted works from the round record,
not from its summary.** A compacted context holds a summary of what it
read, and an orchestrator that acts on a summary either re-reads what the
summary dropped or trusts it. The record carries the target, the verdicts
and the probes as the proofer wrote them, so before the orchestrator
routes a finding, verifies a report or writes a spawn prompt, it opens the
record and the coordinates the record names rather than the summary.

## Orchestrator: verify the proofer's report before acting on it

Before the orchestrator routes a finding of the proofer's record to a fix
pass or a fold, or relays one to a person, it opens these coordinates
itself:

1. The coordinates behind every highest-severity finding, because those are
   the heaviest to act on and the hardest to retract.
2. Every claim that a state can occur, because a constraint, an enum or a
   default may forbid the state.
3. Citations of a policy's or a design's clauses, because clause numbers move
   while a review runs.
4. Test-pass claims: run them, and count the skips, which read as passes.

The orchestrator also reads whether HEAD moved during the review. Where
source changed, it spawns the round again on the new HEAD, whose `target:`
line names that commit.
