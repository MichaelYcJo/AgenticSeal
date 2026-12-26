---
name: code-review
description: |
  The review chain's method: the change read against the issue and the
  code first, with the seams the diff touches broken, then held to what the
  frame promises and fixes, with earlier rounds' records read and their
  coordinates carried across sessions.
  Use when: a person asks to review a PR, a diff or a branch, or to re-review after
  fixes, in plain words and naming no skill, as in "review this PR <url>" or
  "검토해봐 <url>"; or when orchestrating reviewer agents.
  NOT for: a person typing `/code-review` by name, which runs Claude Code's
  built-in command and not this skill.
---

# code-review, the issue and the code first, then the frame

**If nothing headed *The core* stands in your context, print
`skills/core/SKILL.md` now, in a message that holds this one command alone.**
Open no other file until you have read its output: the core is what says how a
file is opened.

The proofer opens this file at step 1 of `agents/proofer.md` *Order of
work* and follows it, and each instruction of the file that names no actor
binds the proofer. The orchestrator opens the parts of this file that the
table below names, each at its step. A session orchestrating a review
run opens `skills/code-review/orchestration.md` and then
`skills/code-review/the-rounds.md` before round 1. The orchestrator of any work
item opens
`skills/code-review/preflight.md` at the moment
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*,
step 2, gives for its runs on the real path.

| The orchestrator opens | At this step |
|---|---|
| *Two stages, in order* | before it spawns round 1 |
| *The record* | once a round's record stands, before it routes a finding |
| *Comparison axes*, *Probes and regression tests* | before it verifies the proofer's report |
| *Earlier rounds* | before it starts a verifying round |

Where a text cites a part of this file, the orchestrator opens it at the step
that holds the citation.

The proofer assumes the code has defects, and looks for them. A pass with
no grounds is forbidden: where the proofer is unsure, it writes a
question, not a pass.

## Two stages, in order

A finding round reaches its view of the code before it reads the framer's
account of it, as `skills/core/SKILL.md` *Each agent judges its own target,
independently of the others* asks. So it reads the work item's records
after the issue and the code, `routing.md` excepted, which names the
branch. The framer's grounds stand in `frame/grounding.md`, which a
round opens only before a finding that disputes a fact or a decision the
frame states.
`agents/proofer.md` *Order of work* gives the steps. The order binds a
finding round, which holds a build to its frame. A verifying round reviews
the fix diff against the findings it answers, and one run by a resumed
proofer reads that diff with the frame in context.

1. **The change against the issue and the code.** The round reads the
   issue its prompt names, the diff and the code the diff calls, and
   answers what a person gets after the merge:
   - whether the change does what the issue asks (*An item of the issue is
     answered in each case its words cover*);
   - whether what worked before still works, and where the change is a
     refactor, whether the behaviour is unchanged;
   - whether the tests protect the change, the seams the diff touches
     broken as *Probes and regression tests* states.

   Stage 1 also holds what does not come from the frame: the policy
   documents of the policy root (`skills/implement/SKILL.md` *Document
   layout*), the comparison axes, behaviour nobody asked for, the
   defects the plan did not foresee, which are races, failure paths,
   security, older builds and stored data, and what a later agent would
   misread in a text it follows, and the calls the change makes into
   untouched files. Read the code, not the implementer's report of it. A
   no to a question is a finding, and a yes is one `What matched:` line
   under `## Confirmations` that names the question and what the round ran
   or read. Where the prompt names no issue the round can read, the first
   question is a row of `## Not judged` naming the orchestrator, and no
   frame sentence stands in for the issue's ask.
2. **The change against the frame and the records**, only after stage 1:
   the frame's promises, the cases it leaves out, its handovers and its
   fixed decisions, and the records `agents/proofer.md` *A round reads the
   records a later step acts on, for what their reader will do with them*
   names. A difference between the build and the frame is a finding only
   where it changes
   behaviour: what a person or another program gets from the merged tree,
   such as an output, a message, a failure or an effect on files or on
   git, or what the reader a handover names reads there. A difference that
   changes none of it is a nit, located at the frame's sentence (*The
   record*). Logic the diff put outside the module the frame gave its
   subject stays a finding whatever behaviour it changes, by
   `agents/proofer.md` *A round reads where the diff put each subject the
   frame placed*, since that logic stands in the code and a nit would
   correct the frame and leave it there. A stage 1 finding a run showed
   stands whatever the frame says, except on a case that a ground of *A case
   the frame leaves out is run, and the frame's word does not settle it*
   below passes, and where the frame told the build to do what the finding
   names, its grounds name the frame's coordinate.
check: tests/text/test_review_axes.py

**An item of the issue is answered in each case its words cover.** At stage
1, before it opens the frame, a finding round lists the cases that each
*Done when* item, each decision of the issue and the harm the issue
describes cover. Such a case is an input, a state, an order of two events,
or one member of several that the change treats as one, such as one of two
reads made at once. The round takes the cases from the issue's words and the
code the diff touches, such as the values a state takes, and not from the
issue's examples or the diff's own tests alone. It answers the first
question of stage 1 in each, and runs a case that reading does not settle.
It answers the third question in each case the diff changes: a test protects
the case where it fails with the change undone for that case alone, and one
break that undoes the whole change does not show that. The `What matched:`
line of each of the two questions names the cases it was answered in. A case
is no finding by itself: the finding is what the target gives in it, or that
no test protects it.

**A promise is read four ways.** A promise is a *Scope* item or a row of
*User scenarios & acceptance* of the work item's `frame/design.md`. For
each promise the round reads that the code keeps it, that a test holds it,
that the test can fail, and that the run on the real path its phase's
*Verified by* cell in `frame/plan.md` names was taken. Whether the test can
fail is the build's `seen red` claim, read as a claim, and a probe settles
it where reading cannot (`skills/verify/SKILL.md` *2. Able to fail*). Where
the cell gives the run on the real path to the build, the round reads the
build's label of it in the phase record. Where the cell gives the run to
the orchestrator, the round reads that the promise's row of
`gaps.md` `## Not verified` names the orchestrator after the opening
`skills/implement/SKILL.md` *4. The closing memo holds only what the diff
cannot show* gives its kind, `before the preflight`, and the open row is no
finding. Where the cell gives the run to a person, the round reads that a
row of `frame/questions.md` whose `Who can answer` cell reads `a person`
holds it, and the memo holds no row beside it, and that row is no
finding: those runs come after the last round
(`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*). Where the cell gives the run to a later act, an act that runs
only after the pull request merges, the round reads that the row opens
`a later act, phase <N>`, `<N>` being the promise's phase, and names the
act and its party as the cell does, and the open row is no finding; a row
whose opening, act or party differs from the cell's is a nit (*The
record*). A
promise the code does not keep, that no test holds, that only a test which
cannot fail holds, or whose run the build owed does not show is a finding.
check: tests/text/test_review_axes.py

**A case the frame leaves out is run, and the frame's word does not settle
it.** At stage 2 a finding round takes each row of `### Cases left out` of
`frame/design.md`, each item that *Scope* puts out and that names an input
or a state, and each acceptance row whose *Given* says less than the issue's
words, and runs the case at the target.
The case is a finding where the target gives one of three
results in it: a *Done when* item or a decision of the issue not met by its
words, the harm the issue describes, or something that worked at the base
and no longer does. None of these is a ground for passing it: a *Scope*
item, an acceptance row, a `chosen` row, a row of `gaps.md`, a test that
pins the result, that the issue does not name the case, or that the base
gives the same, since the harm an issue reports stands at the base. A close
that rejects the finding on these alone does not hold. Three grounds pass it:
the issue's body leaves the case out in words that are not the orchestrator's
deferral; an answer of the owner's that `routing.md` or `frame/questions.md`
quotes does; or the row's *Decision* cell reads `deferred`, and what the case
gave is under no bar of `skills/implement/frame-reading.md` *Each case left
out is decided before the build*. A deferral under a bar is a finding that
names the bar, and a row that reads `open` or has no *Decision* cell is one
nobody decided on. Where the issue accepts a
written reason in place of the result, the round reads that reason as a
claim against what the case gave, and a text that says the case is not
handled, with no reason why its harm is accepted, is no such reason. The
severity is the one *The record* gives: `must` where a *Done when* item or a
decision of the issue is not met, and `should` where only the harm comes, in
a case that none of them covers. The kind is `unforeseen defect` unless an
earlier one of *The record*'s list applies. The paste-ready fix changes the
code though the frame says otherwise, and the frame then follows by
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*. Each case run is a row of `## Probes`.
One that gives none of the three results takes no other line, and one the
round can neither run nor read to its end is a row of `## Not judged`.

**A promise that a later act keeps is judged in the state where that act does
not come, and an "as today" is run at the base and at the target.** Such a
promise says that a retry, a later read or the next start, for example, puts
a failure, an interruption or a race right, or, by "as today" or other words,
that what one of the three leaves stays as it was. The round looks in the
code for the state in which the act no longer comes, such as a release that
is no longer read once it is closed, and for a change that moved the act
behind that state, and runs or reads the promise there. A row that says "as
today" so is run and not closed by reading, whatever its `at the base:` says:
the same events in the same order at both commits, the failure coming once
and that state after it. Each such row has a row of `## Probes` that gives
both results, or, where the round could not run it at both, a row of
`## Not judged`. A promise the code does not keep there is a finding, and so
is a result the base gave better, even where the row's words are true of the
base after other events.

**A handover and a fixed decision are compared word for word, and a
difference is a finding where it changes behaviour.** A handover is an
`H<n>` row of `frame/design.md` *Data & interfaces*, and a fixed decision
is a `chosen` row of `frame/plan.md` *Alternatives considered*. Another
party, another program or a later phase stands on each, so the round
compares the build with each word for word. A difference is a finding
where it changes behaviour, as stage 2 above defines it, or where it puts
a subject's logic outside the module the frame gave it, by
`agents/proofer.md` *A round reads where the diff put each subject the
frame placed*, and a nit otherwise.

**A choice the frame leaves is judged as code.** The round reads the
frame's silence as the builder does, by `skills/implement/SKILL.md` *The
frame is judged before it is built to*. A choice a `left to the build` row
names, and a choice the frame names nowhere that no other person, program
or later phase breaks on when it changes, is the builder's: the round
judges it by the code's quality and the repository's conventions, and no
finding on it takes a frame sentence as its ground. A choice that one of
them breaks on, and that the frame as the round's target holds it neither
decides nor leaves, is a gap of the frame.
The round names it as a finding of the kind `frame gap`. Its `location:` names where the
build's choice shows, and its grounds name the choice the build took and
the reader that breaks. It proposes no frame text: its fenced block
describes the choice the frame leaves open, since the orchestrator answers
a gap by rewriting the frame in place, and a framer, where the gap leaves a design
choice open, with a handover, a `chosen` row or a `left to the build` row
(`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed*).

**A work item with no frame, or a frame with no such rows, is held to
what it states.** Where the work item has no `frame/design.md`, the round
has no promise, handover or fixed decision to hold the build to: stage 2
reads the records the work item has, and the round's findings take the
kind `unforeseen defect` or `acted-on record`. Where a frame holds
no `H<n>` row and no `left to the build` row, as a frame written before
those rows were asked for holds none, the round holds the build to its
*Scope*, its acceptance rows, its *Data & interfaces* and the decisions its
*Alternatives considered* states, and reads a choice the frame names
nowhere by the question of the paragraph above.

**What a round does not review.** A round does not review whether code
outside the handovers and the fixed decisions matches a frame sentence
word for word, and it does not review the wording of a record no later
step acts on: the phase records' account of the build, the history of the
frame's folds, and phrasing. The records a later step acts on are those
`agents/proofer.md` *A round reads the records a later step acts on, for
what their reader will do with them* names. A field a check reads exactly
is the check's: the check that reads it refuses it where it is malformed,
at the pull request at the latest, so a round does not read a record for
it. Where a record no later step acts on words a fact otherwise than the
code does, that difference alone grounds no finding.
check: tests/text/test_review_axes.py

**What the diff removes from a closing memo is read here and by no
script.** A row of the memo is ended by `state: closed` and its `closure:`
line, not by taking its block out (`skills/implement/SKILL.md` *4. The
closing memo holds only what the diff cannot show*). So a round reads the
diff of each `gaps.md` the range changes for a row or a memo that left
without being closed, and each one is a finding. A row closed in place keeps
its `item:` line, and a reworded one shows as a line removed and one added,
so a row has left only where no `item:` line of the memo after the change
carries the same item. A `gaps.md` the diff removes has
left too, alone or with its whole directory. The one exception is a settle:
a directory the settle under review removes whole, where it stood at the
merge base, is a settle and not a deletion (`docs/checks/the-fold.md` *The
fold, and what tells it from a deletion*). The scripts read every whole
removal as a settle, so outside a settle only this reading sees one. In
local mode the records are never committed, so no diff holds them, and
nothing reads a row taken out there.

Where `agentory/config.json` has a `Pact` key, the proofer reads the work item's
`frame/design.md` at stage 2 against the shape
`skills/verify/scripts/pact_check.py` states under *What each frame is read
for*, which is all `agentic pact` reads. A line written as a pact anchor and
outside that shape is a finding, whatever remote its `Pact` cell names:
`agentic pact` reads it as no anchor and reports the signer as citing nothing.
Examples are a table under a plural or other wording of the anchor header,
a row with no header, a row outside the anchor table, and any of these
naming a remote one letter off a pact that key declares.

Review beyond the changed files: new code that calls into untouched files
puts their conditions and boundaries into effect for the first time, so
follow every call the change introduces.
check: evals/behaviour/proofer/rule-proofer-one-finding/

## Comparison axes

Fix the axes before starting and cover all of them.

| Axis | Compare |
|---|---|
| Inputs | names, types, required/optional, defaults, accepted ranges |
| Authorization | who acts/queries as whom; self/admin/other branches |
| Query scope | which set is targeted: period, ownership, status filters |
| Exclusions & boundaries | excluded states, overlap conditions, **boundary values**, which are rarely written down and are where the code most often diverges |
| Deliberate non-exclusions | what the policy or the design intentionally does *not* filter; new code tends to "clean it up" |
| Ordering, dedup, response shape | sort keys, tie-breaking, dedup basis, included/excluded fields, walked from the reference's fields to the code's |
| Error paths | failure conditions, codes, messages; failure vs. empty result. Count **new failure paths the change introduces** separately, since each has to be classified as a fix or a regression |
| State transitions | against the state machine the policy or the design states, if one exists |
| Concurrency & atomicity | what can change between the read that decides and the write that acts: state held across an external call or `await`, transaction boundary against lock scope, whether a retry executes twice |
| Security | who can reach this path and as whom; the trust of every input that crosses an OS or process boundary; whether each failure fails open or closed; what a crafted name, path, or payload reaches |

The rows *Concurrency & atomicity* and *Security* are not settled by
following one request end to end: one asks what a second actor does while
the first is mid-flight, the other what an input nobody sends in good faith
does.

A row that compares the code with a reference, the policy or the design,
reads the references the two stages hold the build to: the policy
documents, at stage 1, and the frame's
promises, its handovers and its fixed decisions, at stage 2. A frame
sentence outside those is no reference a row compares with. What a round
reads in a record is `agents/proofer.md` *A round reads the records a later
step acts on, for what their reader will do with them*, and no row of the
table.

The response-shape row is walked from the reference to the code.
The proofer looks in the code for each field the reference says the
response carries, and a field it does not find there is a finding by
default. A field the reference says the response leaves out and the code
sends is a finding too. A field the code sends that the reference does not
mention is the behaviour nobody asked for that stage 1 names. Reading from
the code back to the reference finds only what the code has.

### The table is a floor, not a ceiling

An axis nobody wrote down leaves no trace when it is skipped. So
name this change's own axes before starting: money and rounding, time zones,
resource lifetime, migration ordering, pagination while writes land, whatever
the diff touches. Walk them like the rest. An axis the proofer could not
judge is a row of `## Not judged`, never a silent pass.

## Probes and regression tests

| | What | Handling |
|---|---|---|
| Probe | a temporary test that settles what reading cannot | the proofer writes it, named `test_tmp_*`, and runs it once; contract rule 7 says where it is deleted and where it stays; what it settled goes into the record's `## Probes` |
| Regression test | a test that should exist and does not, judged by `skills/verify/SKILL.md` *The narrow command still has to be able to fail*: a rename or a move that touches no seam that section's seams row names owes no case written new and no mutation run, so neither is missing from one | the proofer does not write it: it is a `should` finding whose `location:` names the file it belongs in |

Batch the probe cases into one file and run it once. Never probe what
reading answers: a schema constraint, an enum or a default settles whether
a state can exist.

**A round breaks the seams the diff touches.** It lists them from the
diff, and not from the frame or from the build's record, by the row of
`skills/verify/SKILL.md` *The narrow command still has to be able to fail*
that names them. It breaks each seam whose break no claim of the build holds.
Each break is written and run one at a time in the round's clone, against the
narrow tests of the modules on both sides of the seam. The breaks of one file
whose cases one command runs go in one `agentic mutate` call, as
`skills/verify/agentic-mutate.md` gives it, with `--out`, and the round reads
the case that failed, for its row of `## Probes`, in the mutant's file of that
directory. A break the command cannot write is an edit through the `Edit` tool, restored
after the run, with the runner's flag that stops at the first failing case in
the cases' command. A build's claim stands in
the phase record, or in a fix pass's close block. The round reads a seam's
break that a claim holds in stage 2 as a claim, as it reads the build's
mutation claim for a unit the diff adds, and runs the break again where
reading cannot settle it: where the replaced text is not the seam, or where
the tests command does not run the modules on both sides. A break no test
fails on is the *Regression test* row's finding: its `location:` names the
wiring or the behaviour, and the file the missing case belongs in. Each break
the round runs is a row of `## Probes` that names the command and the case
that failed, or that none did. The round breaks no logic of a unit the diff
adds, which the build's own mutation run covers (`skills/implement/SKILL.md`
*2. Implement test-first, and let each rule name its test*), and reads the
build's mutation claim for that unit in stage 2 as a claim. A diff that
touches no such seam owes no break, and one `What matched:` line says so. A
verifying round lists the seams from the fix diff.
check: tests/text/test_review_axes.py

A fixture chain is `&&`, never `|`: a pipe feeds one command's output to the
next instead of ordering them, and the chain can sit waiting on stdin with
nothing arriving. Give any call that could run long a timeout the proofer
chose rather than one it assumed.
check: tests/behaviour/test_a_probe_that_commits_says_so.py

## Earlier rounds

Read the work item's earlier `trail/rounds/round-*.md` at the step
`agents/proofer.md` *Order of work* gives them, after stage 1, and in a
verifying round the record of the round before first. What carries is
**where to look, not what was concluded**: open the coordinates an
earlier round names instead of searching again, and reach this round's
own verdict on the code as it stands, since a fix made for round 2 can
break an axis round 1 found clean. Where the proofer weighs an earlier
finding, it re-runs the finding's `evidence: executed` line rather than
re-deriving the claim; a probe that line names is written again from its
`## Probes` row. A record written before the
`evidence:` field lacks the line, and that is no finding.

Every finding the round before closed `fixed <commit>` or `rejected` is
named this round by one of three lines: `confirms:`, `regression:` or
`reopens:`. A `confirms:` line names the finding where its close holds.
A `regression:` line stands on a new finding where the defect is in a unit
that a fix pass's own commits added or changed, and those commits
introduced the defect. Where the close of the finding whose fix made the
unit holds as well, a `confirms:` line names that finding too, so two lines
name it. A `reopens:` line stands on a new finding in every other case
where the close does not hold: a rejection that was wrong, or a `fixed`
commit that left the defect standing, in the unit that commit changed or
in another.

A `regression:` line names the finding whose fix made the unit, as
`round-<N>#<n>`, or `round-<N>` for a fix pass no finding named. The
grounds of its finding open with the unit. Then one sentence of the grounds
sets the fix beside the frame, from the phase's `frame/plan.md` row and
`frame/design.md`: what the frame says, what the fix did, and where the
defect came from. No label carries that sentence. A defect in a unit a
build phase made is new work, and its finding takes neither a `regression:`
nor a `reopens:` line, even where the round that finds it reads that phase.
check: tests/text/test_review_axes.py tests/text/test_the_rules_have_one_owner.py

**A finding in a unit an earlier finding named carries a `recurs:` line.**
The proofer writes the line, as `recurs: round-<N>#<n>`, on each finding of
which a place its `location:` names stands in a function or a method where
a place named by the `location:` of a finding of an earlier round of the
same work item also stood, each place judged in the code at its own
round's `target:`. That holds whatever the earlier finding's verdict, and
with or without a `regression:` or `reopens:` line on the new finding. The
line names the newest such earlier finding, and the lowest-numbered of
them where its round holds several. The finding's grounds name the
function or the method the two findings share. A finding none of whose
places stands in a function or a method takes no `recurs:` line, and a
first record holds none. Whether two findings share a unit is this round's
judgment: the chain check, `skills/code-review/scripts/chain_check.py`,
reads the line's shape and that it names a finding of an earlier record,
and nothing more, and "the check" below in this file means that script.
The line names no close: a finding the round before closed
`fixed <commit>` or `rejected` is named by its `confirms:`, `reopens:` or
`regression:` line whether or not a `recurs:` line also names it. The fix
pass that closes the new finding `fixed` owes the unit's whole class, as
`skills/implement/fix-pass.md` *A fix covers the class, not the
coordinate* states.

**A close is confirmed only where the fix covered its class.** Before a
verifying round writes a `confirms:` line on a finding closed `fixed`, it
reads the close's `answer:` as a claim, against the fix's diff and the unit
at the round's `target:`, for each list `skills/implement/fix-pass.md` *A
fix covers the class, not the coordinate* has the fix owe: what the
replaced code handled, where the fix replaced a mechanism; the case that
opens the window, where the fix is of a race; each mutant that survived a
mutation run of the fix; and each path into and out of the unit, where the
finding's block holds a `recurs:` line. Each of these is a finding: a list
the fix owed that the `answer:` lacks, an item or a path the list lacks, a
kept item or a path that no case holds, a case of a race's fix that does
not open the window, and a surviving mutant handed on. Such a finding takes
its `regression:` or `reopens:` line as the paragraphs above state, and its
`recurs:` line by the rule above. Whether a fix replaced a mechanism, and
whether a defect is a race, is this round's own judgment, whatever the
`answer:` says.
check: tests/text/test_review_axes.py tests/skills/test_chain_check.py

## The record

A round writes `agentory/threads/<work-item-id>/trail/rounds/round-N.md` from
`templates/records/sdd-round.md`. Every field the check reads stands inside an
`aicd` block, a fenced block opened by a line of three backticks and `aicd`
alone, and `lib/fields.py` is the one statement of each block's lines
and the shape of each value. A line outside a block is prose and no field.
The check also reads the `## Findings` heading and each finding's
`### <n>. <symptom>` heading, as the template shows them. The language of
the record's prose, which the `Record language` key names, what an absent
key does and what stays English are contract rule 11's, and the field
names, the headings and the vocabulary words a checker reads, which the
round writes, are among what stays English.

- A finding is a defect. `must` is a policy clause or a promise the
  change breaks, a decision or a *Done when* item of the issue the change
  does not meet, on which `agents/inspector.md` withholds as ground (a)
  whatever the severity, a sentence the change wrote that says otherwise
  than another sentence the tree holds outside the work item's records, or
  a defect to fix before merge; `should` is a defect the
  release would ship, a tool doing something wrong or telling a person
  something wrong; whether its fix is made in the run is the
  orchestrator's, as `skills/code-review/the-rounds.md` *Orchestrator: the
  rounds end with a verifying round* states in the paragraph opening **A
  `should` is deferred unless its fix is small**. Unless it leaves the issue
  unmet or two sentences disagreeing as above, a wrong sentence an agent
  reads and acts on is `should`,
  as is a sentence of a record a later step acts on whose reader, acting on
  it, would do something wrong; a sentence that only reads badly is no
  finding.
- A case that holds no fact the frame states is weighed by what the release
  ships without the fix. Such a case is one whose assertions hold no
  behaviour that a *Scope* item, an acceptance row or a `check:` line of a
  rule the diff changes states. A fact that only a row of `frame/grounding.md` states
  does not count. A parameter in such a case that pins nothing, a guard in
  it of code the diff did not change that no case pins, or a comment or
  name of it that claims more than it pins leaves the code as the frame
  says. So such a gap is not a `should` by default, and the round opens no
  finding for it. A comment and a name of such a case are read by whoever
  next edits the case and by no party at a step, so they are not the
  sentence an agent reads and acts on of the bullet above. The round names
  such a gap in one sentence of its prose outside `## Findings`, with its
  coordinate. The gap is a `should` where the grounds name a behaviour the
  diff changed that no case then holds, which is the *Regression test*
  row's `should` in *Probes and regression tests*. A false claim the build
  makes about such a case, a `seen red` among them, is a finding like any
  false claim.
- `location:` names every place the defect shows, and the path the fix
  changes where that is elsewhere, because a `fixed` commit must touch one.
- Each finding's section holds one finding block, opened by its
  `severity:` line and holding its `kind:`, `location:` and `evidence:`
  lines, a `regression:` or `reopens:` line where one is owed, and a
  `recurs:` line where the finding stands in a unit an earlier finding
  named (*Earlier rounds*). The
  round writes no close block: a finding with none is open, and the fix
  pass appends it with its `verdict:` and `answer:` lines. The check
  refuses a finding whose block is missing or lacks its `severity:` or
  `location:` line.
- `evidence:` names what the claim rests on: `executed` and each command
  the round ran, or `read` and each `path:line` it opened. A claim that
  something is absent rests on a search, so its line is `executed`. No
  script decides on the line; the round reading the record does.
- `kind:` names which of the round's reads found the defect. The proofer
  writes one on each finding, a finding with a `regression:` or `reopens:`
  line among them, and takes the first of these that applies:
  `acted-on record`, where the defect is a sentence of a record
  `agents/proofer.md` *A round reads the records a later step acts on, for
  what their reader will do with them* names whose reader, acting on it,
  would do something wrong; `handover mismatch`, where
  the ground is an `H<n>` row; `decision changed`, where it is a `chosen`
  row; `promise not shown`, where it is a promise the code does not keep,
  no test holds, only a test which cannot fail holds, or whose run the
  build owed does not show; `frame gap`, where it is a gap of the frame;
  and `unforeseen defect` for every other finding, a policy clause the code
  breaks among them.
  `lib/fields.py` refuses any other value and a second `kind:` line, and
  reads a block with none, as a record written before the field holds. No
  script decides on the value: the orchestrator sends a finding by it
  (`skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh
  crafter, and a fix pass resumes the implementer*) and counts the
  findings by it in the run's table (`skills/verify/orchestration.md`
  *Measure the run, and feed the flow log*).
- Each finding gives why it matters and its grounds, then the paste-ready
  fix in a fenced block, where the fix pass's close block will follow it.
  A `frame gap` finding's fenced block describes the choice the frame
  leaves open, and holds no frame text.
  The grounds open with why the earlier close does not hold where
  `reopens:` stands.
- What this round confirmed holds is a confirmation block under
  `## Confirmations`, its `confirms:` line followed by the prose that says
  what holds. What it could not judge is a row of `## Not judged` naming
  who answers it; neither is a finding. Beside the blocks,
  `## Confirmations` holds prose alone: a yes to a question of stage 1 is
  one `What matched:` line, the yes of a diff that touches no seam among
  them (*Probes and regression tests*), and a file the
  change grew past the guide that holds one subject is the `One subject:`
  line `skills/code-review/file-length.md` gives it. Every round record also
  holds the line `Cases that drive another program:`, as
  `templates/records/sdd-round.md` gives it, a bare `none` included. A claim
  of the frame, of the build or of a record that the round found to hold takes no line:
  the round's findings, its nits and the rows of its `## Not judged` and
  `## Probes` are its account of stage 2.
- A nit is a difference that stands in the work item's records alone, and it is no
  finding: two of its records that disagree, a copy that drifted from its home and a
  `gaps.md` row whose opening, act or party differs from the plan's cell among them; a
  sentence of a record that the target differs from where no reader acting on it would
  build, run, merge, settle or answer wrongly; and a difference between the build and
  the frame that changes no behaviour (*Two stages, in order*), except logic the diff
  put outside the module the frame gave its subject, which stays a finding by
  `agents/proofer.md` *A round reads where the diff put each subject the frame placed*.
  A nit is one row of the
  table under `## Nits`, which stands between `## Confirmations` and `## Not judged`,
  and whose header is `| What differs | Location |`. Its `Location` cell names the
  record's path in backticks, then its heading in italics or `:<line>`. A nit holds no
  `aicd` block, no severity and no close block, so it holds no round open, and the
  orchestrator corrects it. A record with no nit keeps the heading and the header with
  no row, and a record with no `## Nits` heading, as one written before the section was,
  holds no nit. A finding an earlier round opened on a difference of this kind is closed
  as its form states.
- The record is written in words: no emoji anywhere in it, and no summary
  block under it. A mark quoted from the code under review is written as its
  code point (`U+1F7E1`) or in words, never as the character.

check: tests/skills/test_chain_check.py tests/text/test_the_record_is_written_in_words.py tests/text/test_review_axes.py evals/behaviour/proofer/rule-proofer-one-finding/

**Paste-ready means the snippet cannot mislead on its own.** Mark a name the
tree does not have at the line that uses it:

```python
if requester != order["paid_by"]:   # NAME NOT IN TREE: no order schema found
    raise PermissionError(...)
```

Where too many names are missing, describe the change in sentences and say
which document would have to exist. A fix touching an OS boundary, such as
path resolution, file modes, symlinks, a subprocess's working directory or
encoding, states the precondition it assumes beside the line, or says it
has none.

**A paste-ready fix reaches every statement of the fact it repairs, or names
where it stops.** A fix pass that finds the snippet holds applies it as
the repair, so a snippet scoped to the one coordinate the finding names
leaves the fact's other statements standing: the rest of the paragraph,
a frame cell such as *Removes*, the name, docstring and comment of the case it
changes, and every condition the sentence covers, such as a row that runs
pytest once and one that runs it several times. Each of those returns as the
next round's `regression:` or `reopens:` finding. The statements a fix
reaches stand in the code, the tests, the policy documents, the shipped
texts and the records a later step acts on; a statement in a record no
later step acts on is none the fix owes. Before writing the snippet,
read the fact where it stands and list the statements it touches. A finding
that says a sentence states a fact wrongly lists them with a command run at
the round's target, such as `git grep -n -F '<the fact's words>' -- <paths>`,
and carries it on its `evidence:` line as `executed`, so the fix pass and
the next round can run it again; its grounds name what the command printed.
A search on the fact's words is a sample under contract rules 12 and 19,
since a statement of the fact in other words escapes it, and the grounds
say so. The snippet covers each place the command printed; where one
snippet cannot cover them, say in the grounds which statements it leaves and
that the fix pass owes them too.

**A paste-ready fix that replaces a mechanism names what the replaced code
handles.** A fix replaces a mechanism as `skills/implement/fix-pass.md` *A
fix that replaces a mechanism first lists what the replaced code handles*
defines it: it takes out the way a unit reaches a decision and puts another
way in its place. Where a round's paste-ready fix does that, the finding's
grounds list what the replaced lines handle, each kind of input they
decide, and say which of those the fix keeps, and the snippet keeps each of
them. A snippet that drops an item the replaced lines handled reaches the
fix pass as the repair, and the item returns as the next round's finding.

**A finding is not closed too early.**

- An enumeration over an unbounded domain, of keywords, spellings or
  constructs, narrows a finding and does not close it. Whoever writes the
  finding's close block says in its `answer:` that the enumeration is a
  sample, as contract rule 12 has a sample named, and what the enumeration
  does not reach takes a home `docs/running/the-run.md` *The run* gives.
  Where the finding stays open for that part, its verdict reads
  `deferred <home>`.
- A mutation score licenses *tested*, never *safe*: say so where the number
  is reported.
- A claim a fix writes into a document closes when a test pins the document,
  not when the sentence lands.
