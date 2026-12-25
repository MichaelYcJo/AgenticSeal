# code-review, the orchestrator's half

This file is the orchestrator's: the session that spawns the proofer and the
crafter for each round, verifies what they report and opens the pull request.
It holds the procedure for **running** a review run: spawning each phase's
crafter, obtaining a fix pass, ending the rounds, saying when the pull request
opens, and verifying the proofer's report. The steps from the preflight to
the open pull request are `skills/code-review/gate-to-pull-request.md`'s, a
merge of the base into the branch is
`skills/code-review/merge-of-the-base.md`'s, and the pull request body's
first part is `skills/code-review/pr-first-part.md`'s, each opened where a
step of this file or of `skills/implement/orchestration.md` names it.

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
`skills/implement/reports-and-lessons.md` *Orchestrator: what the person is told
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
to the next, and a resumed crafter would pay for the context of its earlier
turns, as `skills/core/SKILL.md` *A document is cut by who opens it and at
which step, so a party opens only what its step needs* states, to hold what
the record already holds.

**Where `routing.md` answers `Implementation` with `the session`, the
orchestrator builds each phase itself, as the builder of
`skills/implement/SKILL.md` *Procedure*, and spawns no crafter for it.**

**A fix pass resumes the implementer, and is a fresh `crafter` spawn only
in the cases the next paragraph names.** The implementer is the orchestrator
where `routing.md` answers `Implementation` with `the session`. In every
other route it is the crafter that made the work item's last build phase or
fix pass, also where a fix the orchestrator wrote after the last round came
later. A resumed implementer's context already holds the files it wrote,
the tests it ran and the grounds it recorded.

A fix pass takes a fresh spawn where the implementer's session no longer
exists, on a new day or another machine, and where the work item's cost
reading has been posted, by the last case of the paragraph below. The
orchestrator hands the fresh crafter the round record and the phase records.
An orchestrator in a new session reads the routing from the work item's
`routing.md` and asks nothing again before the spawn.

**A verifying round and an inspection after the work item's first each
resume one agent.** A verifying round resumes the proofer that wrote the
round record the round answers. An inspection after the work item's first,
by `skills/code-review/gate-to-pull-request.md` or by
`skills/code-review/merge-of-the-base.md`, resumes the inspector that ran
last for the work item. Each agent belongs to the work item, so two work
items run side by side resume none of each other's. A fresh spawn is owed
in these cases, and in no other:

- A finding round is a fresh proofer: the work item's first round, and the
  first round that reviews a new design, which *Orchestrator: the rounds end
  with a verifying round* below names.
- An agent the harness can no longer resume, on a new day or another
  machine.
- A fix pass, a verifying round or an inspection after the work item's cost
  reading has been posted. The posting names each transcript by its file and the release
  posts a segment that ran after the comment (`skills/verify/orchestration.md`
  *Measure the run, and feed the flow log*), so a slice run in a file the
  comment already names is posted by neither, and a fresh spawn writes a
  file the release posts.

A new phase stays a fresh crafter, as the first paragraph of this section
states. What a text of the plugin means where it calls a later round, fix
pass or inspection spawned is `docs/running/the-run.md` *The run*'s.
check: tests/text/test_a_later_round_resumes_its_agent.py

**Where `routing.md` answers `Implementation` with `the session`, the
orchestrator makes each fix pass itself, by
`skills/implement/fix-pass.md`.** The implementer's resume and fresh spawn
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

- A `frame gap` finding goes to the orchestrator's rewrite in place, or to
  a framer where it leaves a design choice open, as
  `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
  made after the frame is committed* states, and never to a fix pass. The
  orchestrator commits the
  rewrite, with the framer's answer where one was sent, and the fix pass
  appends the finding's close block as for a finding located in a frame
  file: `fixed <that commit>`, with a `location:` line naming
  the frame file the rewrite changed.
- An `acted-on record` finding, located in a record `agents/proofer.md`
  *A round reads the records a later step acts on, for what their reader
  will do with them* lists, goes to the party that keeps that record, as
  the rest of this bullet names it. A
  sentence of `frame/design.md`, or of `frame/plan.md` outside *Judgments
  of the run*, goes to the orchestrator's rewrite in place, or to a framer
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
  goes to the orchestrator's rewrite in place, as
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
frame file the orchestrator rewrites itself in place, as it
corrects a statement of what the build changed
(`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*, the paragraph opening **A decision made
after the frame is committed**). A nit on a handover or a `chosen` row that leaves a
design choice open goes to a framer with the round's decisions, by the
paragraph of the same section that opens **A framer answers a decision**.
No nit gives the inspector a `withheld` reason: a record that only
describes the run is a note there, by `agents/inspector.md` *Rules*.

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
whole, and rewrites in place each frame statement and repairs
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
finding to the framer, commits the fold, or the
row that records the framer's rejection, and resumes the fix pass, or
spawns it fresh where the paragraph opening **A fix pass takes a fresh
spawn** above gives a fresh spawn. **On the hand-back that leaves no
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

## Orchestrator: the rounds end with a verifying round

A round's findings are closed after it ends, by whoever writes the fixes. Every
round but the last has a reader for those fixes: the round that follows, which
answers each of its verdicts. The last round's fixes have none unless a round
is spawned for them, except a fix pass that the row *No fix that no round
reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party*
gives to the inspector: no round follows that pass, and the chain check,
`skills/code-review/scripts/chain_check.py`, passes its `fixed <commit>` in
the last record. "The check" below in this file means that script, and
"the pull request's check" keeps its own name.

So the rounds end with a **verifying round**, and three things define it.

| Property | What |
|---|---|
| When | **after the fixes** for the previous round are committed, never before, or it reviews what has already been reviewed; no round follows a fix pass that the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives to the inspector |
| Target | the **diff of those fixes**, not the branch, for the code it reviews. That is what keeps it bounded, and bounded is not cheap: a verifying round run by a fresh proofer pays the frame, the inherited records and the probes, so it runs close to a finding round, and one run by a resumed proofer pays its held context instead. `agents/proofer.md` *Rules* states the bound, in the rule opening **A verifying round answers the closed findings**, and the read that stands beside the bound in `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them* |
| Job | the answers, not new findings. The round answers each finding the previous round closed `fixed <commit>` or `rejected`, as `skills/code-review/SKILL.md` *Earlier rounds* states |

**Whether a round follows a fix pass is read off the chain check, not
judged by eye.** Once the pass has left the round record, the
orchestrator runs the read the proofer runs before it hands back,
`python3 skills/code-review/scripts/chain_check.py --baseline <base>
--root <the branch worktree> --worktree`. Where its output names that
record with the words
`skills/code-review/scripts/chain_check.py#VERIFYING_ROUND`
holds, "a verifying round is owed", a round reads the pass, and the
orchestrator starts it, as the paragraph opening **A verifying round and an
inspection after the work item's first each resume one agent** of
*Orchestrator: a phase is a fresh crafter, and a fix pass resumes the
implementer* above gives, since the rounds do not end on a fix that the row
*No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not
licence to skip a party* gives to a round; that line gives the count of the
commits after the record, or why the check has none. Where it names a
finding of that record with the words
`skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED` holds, "the
inspector's confirmation is owed", the commits after the record are small
by count, and the row gives the pass to the inspector, which confirms each
close in `inspection.md`. Before the orchestrator leaves it there, it
weighs the two judged clauses of `skills/implement/start-of-a-run.md` *A
small change* against the pass's diff: where either fails, it starts the
verifying round as above, since a pass the inspector withholds over a clause costs
a second inspection with a repair, and a round besides where the second judged
clause failed. Where a line names that record with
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
it, and the inspector reads it at step 4 of `agents/inspector.md` and names a
step HEAD contradicts as a note, which is no ground. Where the inspector
names the drawing as a note and the orchestrator judges that the person
who reads it in the body would act on it wrongly, the orchestrator obtains
the repair the same way, and the inspector runs again. For any
other design the orchestrator asks for no drawing. A drawing committed
after a `cleared` verdict lapses the inspection, since `user-flow.md` is no
closing record (`docs/forms/the-inspection.md` *The inspection*).

**A `should` is deferred unless its fix is small, and no round stands only
to read a `should`'s fix.** A `must` gets its fix pass, and its verifying
round unless the row *No fix that no round reads* of `skills/core/SKILL.md`
*Judgment is not licence to skip a party* gives that pass to the inspector.
Every other finding takes a home that costs no round, or a fix that the
same row gives to the inspector. This paragraph is the one statement of
that rule, and each other text cites it. A finding showing that a sentence
of the change and another sentence of the tree say different things is a
`must` by `skills/code-review/SKILL.md` *The record*, so it is fixed in the
work item's own pull request and never closed `deferred`: the issue's change
ends with no two sentences that disagree. The person gave that correction on
2026-12-21, after a round of #2082 had closed two such findings `deferred
#2084`.

- **The default.** Before any fix of a round, the orchestrator appends to
  each open `should` that the exception below does not hold its close
  block, the `verdict:` reading `deferred #<N>` and the `answer:` saying
  why, at rung 2 or rung 3 of the homes `docs/running/the-run.md` *The run*
  gives. At rung 3, the `should`
  findings one round defers go to one new `from-review` issue for that
  round, each finding a numbered item of it, and each close names that
  issue; several closes may name one issue. Rung 3 as an
  `agentory/follow-up.md` row holds only where a round is still to come
  after the row's commit or the core's row gives that commit to the
  inspector, since its commit after the last round otherwise costs a round
  (`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows
  before the broad run, and keep the records*).
- **The exception.** A `should` whose fix the orchestrator judges small,
  before the fix, is fixed: a fix that touches the work item's records
  alone, or one that holds the three clauses of
  `skills/implement/start-of-a-run.md` *A small change*, the counted clause
  judged on the finding's paste-ready fix.
- **A round with no open `must`.** No round follows, so the fix is the
  orchestrator's (the paragraph opening **Two commits after the build are
  the orchestrator's**). It commits a fix only where the commits after the
  round's `target:` stay small by count with it. A `should` whose fix would
  pass the bound is closed `deferred #<N>`, and its edit is undone before
  any commit. After the commit, `lib/small_change.py` reads the count
  through the check, and the inspector confirms each close.
- **A round with an open `must`.** A `should` judged small rides in the
  `must`'s fix pass, and the verifying round that pass owes reads it. Every
  other `should` is deferred.
- **A misjudged fix.** Where the check still owes a verifying round after
  a `should`'s fix, the round runs.
- **A regression or a reopened finding.** A `should` that carries a
  `regression:` or a `reopens:` line takes the same rule. Only a `must`
  takes a route of *A regression is routed by comparing the fix with the
  frame* below.
- **Past a chain's third finding.** The paragraph opening **A chain of
  findings that reaches its third finding stops the fixes** holds, and gives
  no fix.

The default is a step before any fix, and the close blocks of that step
reach the branch together at the next point, the commit before the
preflight, as the paragraph opening **The orchestrator commits its
records at the points** of `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* states. A repair that the
inspector's withheld verdict asks for is no finding and takes no close, so
this rule does not reach it. A round reads that repair where the reason says
that a verifying round reads the pass, and otherwise unless the core's row
gives it to the inspector.

**The signals that a run is not converging** are what *A regression is
routed by comparing the fix with the frame* below and the paragraph opening
**Where the signal is one mechanism** read, and no count of rounds weighs
them:

| | What |
|---|---|
| The signals that the run is not converging | a round finds as many findings as the one before it, or more; a finding carries a `regression:` line; a finding carries a `recurs:` line; one kind of finding returns with a new instance, each fix pass having fixed the coordinate it was handed; a fix adds a mechanism, a check, a mark or a grammar rule, in place of removing a cause; a chain of findings joined by `reopens:` or `recurs:` lines reaches its third finding, which stops the fixes (*A chain of findings that reaches its third finding stops the fixes* below) |

**A chain of findings that reaches its third finding stops the fixes, and the
orchestrator weighs nothing to stop them.** A finding joins the finding its
`reopens:` line names and the finding its `recurs:` line names, and the
chain it ends runs back through those joins; a `regression:` line joins
nothing. The length of a chain is a fact of those lines, so the read the
paragraph opening **Whether a round follows a fix pass is read off the chain
check, not judged by eye** has the orchestrator run, `chain_check.py` with
`--worktree`, prints it (`lib/finding_chain.py#notices`). Once the
orchestrator has the round's record, and before any fix of that round is
made, it runs that read and looks in its output for the words
`lib/finding_chain.py#REACHED` holds, "a chain of findings joined by
reopens: or recurs: lines has reached its third finding", at that record.
The notice lists the chain's findings, oldest first. That read, before the
fix, is what spares a commit the stop would take back, since `agentic close`
refuses the close only after the fix is committed.

A chain counts the findings of the counted rounds: the rounds numbered at or
above the round that a row of `frame/plan.md` *Judgments of the run* names,
whose `Judgment` cell opens with `Which round starts the chain's count
again:` and then holds `` `round-<N>` ``, the highest such round where more
than one row stands, and every round where none stands. The orchestrator
writes that row at the first finding round that reviews a new design, of
either kind *The run* names, a reframe or a new phase the owner approved. A
chain with fewer than three counted findings stops nothing.

At the round that holds a chain's third finding, and before any finding of
that round is closed, the orchestrator writes the stop row in
`frame/plan.md` *Judgments of the run*: its `Judgment` cell opens with
`Which chain of findings stops the fixes:` and holds the chain's third
finding as `` `round-<N>#<n>` ``, and its grounds name the chain's
findings. From that round on, an open
`must` gets its fix pass, and its verifying round unless the core's row
gives that pass to the inspector. The orchestrator closes every other open
finding, a `should` by the form, with `deferred #<N>`, where `#<N>` is an
issue that owns the ground or a new one: rung 2 or rung 3 of the homes *The
run* gives, never a fix. The stop binds a fix whoever makes
it: a fix pass the orchestrator obtains, one it makes itself, and an edit it
makes outside a fix pass, and the fix that the row *No fix that no round
reads* of `skills/core/SKILL.md` gives to the inspector is no exception.
`agentic close` holds the stop: from that round on, it refuses with exit 1 a
`fixed` close of a `should` finding, and any close of one while the plan
holds no stop row naming the chain's third finding, each refusal a line that
names the finding and the chain. A commit made for a finding the stop then
refuses is taken out by a new commit that reverts it, and the finding is
closed `deferred #<N>`. A chain's second finding, a first reopen among them,
gets its fix pass as any finding does. Only a design change ends the stop.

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
reads no edge the release did not have. A `recurs:` line marks this signal
for one unit where no `regression:` line stands: the finding stands in a
function or a method that an earlier finding named, as
`skills/code-review/SKILL.md` *A finding in a unit an earlier finding named
carries a `recurs:` line* has the round write it. The fix pass that closes
such a finding `fixed` owes the unit's whole class by
`skills/implement/fix-pass.md` *A fix covers the class, not the
coordinate*, whether or not the orchestrator's prompt names it. The
orchestrator routes nothing on the line, and weighs the unit's return as
this paragraph weighs a mechanism's edges.

The rounds do not end on the condition that a round found nothing, since no
number of rounds is sure to meet it. A verifying round that raises a
`should` finding the crafter closes `rejected`, with its grounds, has
opened nothing needing a fix.
Its record is still not the last one: the check refuses a `rejected`
finding in the last record, and a `fixed` one that the row *No fix that no
round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a
party* gives to a round, so one more verifying round
reads that answer alone, and answers it as `skills/code-review/SKILL.md`
*Earlier rounds* states. A finding of that round that carries a `reopens:`
line takes the rule of the paragraph opening **A `should` is deferred unless
its fix is small**, by its severity: a `must` gets its fix pass, and one more
verifying round unless the core's row gives that pass to the inspector; a
round carrying a `regression:` line is routed as the section below says,
and where the work item returns to its framer the run goes on with the
redesign. The rounds end
only on a round whose record holds no finding without a close block, no
`rejected` one, and no `fixed` one the core's row gives to a round, and
whose `target:` commit is HEAD, or is followed only by commits the core's
row gives to the inspector (a verifying round, or the round whose open
findings took their homes), since the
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
*The run*). Only a `must` takes a route below, and any other regression takes
the rule of the paragraph opening **A `should` is deferred unless its fix
is small**:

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
merge without the broad gate* and on *No pull request without a
cleared inspection*. Until the pull request, what the run only prints is
held by the inspector, at steps 1 and 4 of `agents/inspector.md` *Order of
work*, and by the orchestrator following this section. In local mode,
where the check judges no work item, the inspector and the orchestrator
hold all four rows.

**A merge of the base into the branch is weighed in a file of its own.**
The orchestrator first opens `skills/code-review/merge-of-the-base.md`
*Orchestrator: a merge of the base into the branch* in three cases: where
it is about to merge the base into the work item's branch; once a work item
that this item's `frame/plan.md` *Overlap with the release* orders it after
has landed, before the branch's next round, or before its broad run where
no round is to follow; and where it is about to hand over or merge a pull
request whose branch holds such a merge. That file states when and how a
conflict with the base is integrated, and what the merge owes a round, the
broad run and the inspector.

**A commit after the newest broad run that changes only files under
`agentory/threads/<work-item-id>/` owes no broad run.** Where
`agentory/config.json` names a check in `Test runner`, no broad run is
taken and no commit owes one, since the check runs again at each push and
`agentic pr-wait` reads it at HEAD, and the sentences below on the broad run
read where the key reads `local` or is absent. Where such a commit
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
merge, which `skills/code-review/merge-of-the-base.md` *Orchestrator: a
merge of the base into the branch* holds to its own rule. What a `Broad gate`
command that reads the records misses then is `templates/setup/config.md`
*Broad gate*'s.

**A dispatch of the repository's CI on the work item's branch reads a
failing leg before the inspector's verdict.** Under `stop
before the pull request` the orchestrator pushes nothing and dispatches
nothing, whatever `Test runner` reads. A dispatched run cannot have a pull
request's merge commit, and it does not start the `hygiene` workflow, which
starts only on a `pull_request` event. The result of a dispatched run is
recorded as `skills/implement/before-the-preflight.md` *Orchestrator: the
runs on the real path* records each run the orchestrator takes: each
`gaps.md` row the run answered closes through `agentic close-row` on the
command that read the run's result, which is `gh run watch <run>
--exit-status`, a command that waits for the run to complete and exits
non-zero where it failed. A platform on which the run reached none of a
row's cases, a case it lists as skipped there among them, stays open in a
row of its own, a person's row of `frame/questions.md`, where the
orchestrator's machine lacks that platform too. The dispatch writes no
record of its own.

**Where `Test runner` names a check, files decide whether to dispatch, and
no judgment of risk does.** The key names a check where it holds any value
but `local`, and an absent key reads as `local`. The orchestrator reads the
files under `.github/workflows/` for a job of the key's name, which is the
job's `name:`, or its key where it has none. Where exactly one of those
files defines such a job, that file declares `workflow_dispatch`, as
`skills/verify/SKILL.md` *The answerer has to exist* reads a trigger, and
`routing.md` reads `Destination` `open the pull request`, the orchestrator
pushes the work item's branch and runs `gh workflow run <that workflow>
--ref <branch>` at HEAD: once the build's last phase closes, and again once
each fix pass ends, whether a verifying round follows the pass or not.
Where no file defines the job, more than one does, or the file that does
declares no `workflow_dispatch`, the orchestrator dispatches nothing and
names that in its report, and the pull request's checks are the first full
run.

**The newest dispatched run is waited on before the runs on the real path,
and gates each spawn of the inspector.** The orchestrator
finds it with `gh run list --workflow <that workflow> --branch <branch>
--event workflow_dispatch --json databaseId,headSha`, which is also how a
session that resumes after a stop finds it, and it dispatches again where
none stands at HEAD. It waits with `gh run watch <run> --exit-status`
before it takes the runs on the real path that
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*, step 2, places. Before it spawns the inspector, that run has passed
at HEAD, or at a commit that only commits changing files under
`agentory/threads/<work-item-id>/` follow, which `git diff --name-only
<run's commit> HEAD` lists, unless a paragraph below leaves the inspector
unheld on it. Where a later commit changes another path, such
as the orchestrator's own fix of a `should`, a row committed to
`agentory/follow-up.md` or a merge of the base, the orchestrator dispatches
again and waits before the spawn. A run that a newer dispatch on the same
branch has superseded is left to finish and decides nothing, and each work
item reads only its own branch's run.

**A dispatched run passes where it completed with the conclusion `success`
and lists a job of the key's name that concluded `success`**, as `gh run
view <run> --json conclusion,jobs` reads them. On a run that failed, the
orchestrator first lists the jobs of the newest attempt that neither succeeded
nor were skipped, and opens a log only after it:

```
gh api --paginate 'repos/{owner}/{repo}/actions/runs/<run>/jobs?per_page=100' --jq '.jobs[] | select(.conclusion != "success" and .conclusion != "skipped") | {name, conclusion, runner_id, steps: (.steps | length)}'
```

No runner took a job whose `conclusion` is `cancelled`, whose `runner_id` is
the number 0 and whose `steps` is 0, and a `runner_id` of null is another
state. A job cancelled while queued, by a person or a newer run, holds the
same three values and is treated the same, at the cost of one rerun. Such a
job names no defect of the work, so no log of it is opened, it goes to no fix
pass, and it counts as no return of `skills/verify/orchestration.md` *The
broad gate*'s *Three returns and stop*. Where every listed job is such a job
or needs one, directly or through another job, by the `needs:` of the
workflow file, the orchestrator opens no log, reruns once with `gh run rerun
<run> --failed`, waits on the same run again with `gh run watch <run>
--exit-status`, and holds the inspector until that wait ends. A failed job
that does not need it has its log read and judged as the next paragraph
gives: where it goes to a fix pass, the run is not rerun, since the dispatch
after the pass runs every leg again, and where the diff does not reach the
failing file, the one `gh run rerun <run> --failed` serves both jobs. A leg
that the rerun gave a runner and that failed there is read as a first failure
of that leg, so the rerun for want of a runner does not use up the one rerun
of a failure in a file the diff does not reach. Where the rerun's list again
holds a job no runner took, the orchestrator reruns no more for it, names the
job in its report, and does not hold the inspector on it. Where `gh` refuses
the list, the failed jobs' logs are read as the next paragraph gives. Where
`gh` refuses the rerun and the run is already running again, as where the
repository's own workflow reran it, the orchestrator waits on that attempt,
and where `gh` refuses it otherwise, it names the job in its report and does
not hold the inspector on it.

**Every other failure of the run is read as a failed check of the pull
request is**, by the row of exit 1 of the table in
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*: the orchestrator reads its log and
reruns a failure in a file the diff does not reach once with `gh run rerun
<run> --failed`. A failure for a defect of the work goes to a fix pass before
any inspection: the fix pass of the round in progress where that pass is still
to be spawned, and otherwise a repair of its own. That repair takes no close
block, a round reads it unless the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives it to
the inspector, and the orchestrator dispatches again after it. The failure is
a return of `skills/verify/orchestration.md` *The broad gate*'s *Three returns
and stop*.

**Where no run can be read, and once the pull request is open, no dispatched
run holds the inspector.** Where `gh` refuses the dispatch, no run of the
branch at HEAD can be found, or the run lists no job of the key's name or
lists it skipped, the orchestrator says so in its report and spawns the
inspector without holding it on that run, and `agentic pr-wait` stays the
gate at the pull request. Where `Test runner` names a check and the pull
request has opened, the orchestrator dispatches nothing, since a repair's
push starts the pull request's own checks. The inspector's next spawn waits
for the run of the workflow that defines the job at the pushed HEAD to pass:
the orchestrator finds it with `gh run list --workflow <that file> --commit
<HEAD> --event pull_request --json databaseId`, waits with `gh run watch
<run> --exit-status`, and reads a pass and a failure as a dispatched run's
above. Where no single file defines the job, or no such run is found, the
inspector is not held on it. The spawn does not wait for `agentic pr-wait
<N>` to exit 0, since the pull request's check of the records refuses the
lapsed inspection and the body until the inspector has cleared HEAD and the
body is written again. `agentic pr-wait <N>` runs once the inspection and the
body's write are pushed, as
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* gives.

**Where `Test runner` reads `local` or is absent, dispatch only where the
work's risk is platform-specific, before the broad run.** Line endings, the
shell and the Python version are such risks. The run is a dispatch of the
repository's workflow that runs its tests on the other platforms. The
orchestrator reads in that workflow's file whether it declares
`workflow_dispatch`, as above. Under `stop before the pull request` it names
the platform risk in the hand-back, for whoever opens the pull request.
Under `open the pull request`, where that workflow declares
`workflow_dispatch`, the orchestrator pushes the branch once the build's
last phase closes, runs `gh workflow run <that workflow> --ref <branch>`,
and reads that run's result before it takes the broad run. A leg that fails
there is a defect like any a round finds, and it is repaired before the
runs on the real path. Under `open the pull request`, where the repository
has no such workflow, or that workflow declares no `workflow_dispatch`, the
orchestrator dispatches nothing and names the platform risk in its
hand-back.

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
source changed, it starts the round again on the new HEAD, as the paragraph
opening **A verifying round and an inspection after the work item's first
each resume one agent** gives for a round of its kind, whose `target:` line
names that commit.
