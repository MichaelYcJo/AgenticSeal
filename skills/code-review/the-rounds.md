# code-review, the rounds

The orchestrator opens this file before round 1 is spawned. It holds how the
rounds end with a verifying round, how a regression is routed, and what the
orchestrator verifies in the proofer's report before it acts on it.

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
`skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh
crafter, and a fix pass resumes the implementer* gives, since the rounds do
not end on a fix that the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives to a
round; that line gives the count of the commits after the record, or why the
check has none. Where it names a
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
pass, and the orchestrator opens `skills/code-review/preflight.md`.

**Where `frame/design.md` `## User flow` says the work changes a flow a
user follows, the builder draws that flow from the code once no round
follows, and before the inspector's spawn.** The orchestrator obtains the
drawing before its run of `agentic pr-body <item> --records` that step 2 of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives, so that run reads the drawing's lines and a line the body
would refuse is repaired before the inspector reads it. It resumes the
implementer for it, as the paragraph opening **A fix pass resumes the
implementer** of `skills/code-review/orchestration.md` *Orchestrator: a phase
is a fresh crafter, and a fix pass resumes the implementer* resumes it for a
fix pass, since its context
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
  the orchestrator's** of `skills/code-review/orchestration.md`
  *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the
  implementer*). It commits a fix only where the commits after the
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
records at the points** of `skills/implement/orchestration.md` states. A repair that the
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
| The record | the orchestrator appends a close block to every open finding, its `verdict:` reading `deferred the frame` and its `answer:` naming the regression that sent the work item back, and every such block waits uncommitted for the commit before the redesign's `crafter` spawn, the next point (the paragraph opening **The orchestrator commits its records at the points** of `skills/implement/orchestration.md`) |
| The framer | spawned again with the run's round records as its input; they are in the tree, so the prompt names them and carries nothing else. It rewrites `plan.md` (new phase rows; a closed phase keeps its commit) and `frame/design.md` where the scope moves, and adds the `Reframed` line under the `Framed` line, spelt as `docs/running/the-run.md` *The run* spells it. Where `routing.md` answers `Automation` with `yes`, the spawn asks nobody |
| The redesign | the orchestrator approves it when it spawns `crafter` for it; the spawn is the approval. It is then built and reviewed, and its first finding round starts the count again |

## Orchestrator: verify the proofer's report before acting on it

Before the orchestrator routes a finding of the proofer's record to a fix
pass or a fold, or relays one to a person, or takes a finding round as having
left nothing open, it opens these coordinates itself:

1. The coordinates behind every highest-severity finding, because those are
   the heaviest to act on and the hardest to retract.
2. Every claim that a state can occur, because a constraint, an enum or a
   default may forbid the state.
3. Citations of a policy's or a design's clauses, because clause numbers move
   while a review runs.
4. Test-pass claims: run them, and count the skips, which read as passes.
5. In a finding round's record, the row of `## Probes` or of `## Not judged`
   that `skills/code-review/SKILL.md` *A promise that a later act keeps is
   judged in the state where that act does not come, and an "as today" is run
   at the base and at the target* asks for, for each acceptance row that says
   "as today" so. Where one is missing, the orchestrator resumes the proofer
   to run it and complete the record.

The orchestrator also reads whether HEAD moved during the review. Where
source changed, it starts the round again on the new HEAD, as the paragraph
opening **A verifying round and an inspection after the work item's first
each resume one agent** of `skills/code-review/orchestration.md` gives for a
round of its kind, whose `target:` line
names that commit.

**An orchestrator whose context has compacted works from the round record,
not from its summary.** A compacted context holds a summary of what it
read, and an orchestrator that acts on a summary either re-reads what the
summary dropped or trusts it. The record carries the target, the verdicts
and the probes as the proofer wrote them, so before the orchestrator
routes a finding, verifies a report or writes a spawn prompt, it opens the
record and the coordinates the record names rather than the summary.
