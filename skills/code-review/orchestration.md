# code-review, the orchestrator's half

This file is the orchestrator's: the session that spawns the proofer and the
crafter for each round, verifies what they report and opens the pull request.
It holds the part of **running** a review run that spawns each phase's crafter
and obtains a fix pass. Its other parts each have a file, opened at the
step named here: how the rounds end, how a regression is
routed and how the proofer's report is verified in
`skills/code-review/the-rounds.md`, opened before round 1 is spawned; when the
pull request opens and the dispatch of the repository's CI in
`skills/code-review/dispatch-and-opening.md`, opened when the build's last
phase closes. "The check" in this file means
`skills/code-review/scripts/chain_check.py`. What runs from the preflight
until the pull request is open stands in three files:
`skills/code-review/preflight.md` up to the inspector's spawn,
`skills/code-review/after-the-inspection.md` for the verdict, and
`skills/code-review/open-pull-request.md` for the pull request itself. A merge
of the base into the branch is `skills/code-review/merge-of-the-base.md`'s,
and the pull request body's first part is
`skills/code-review/pr-first-part.md`'s, each opened where a
step of this file or of `skills/implement/orchestration.md` names it.

`skills/code-review/SKILL.md` is the other half and holds the review itself:
the two stages, the comparison axes, the probe rules, the cross-session
records and the findings format. Which parts of it the orchestrator opens,
and at which step, the table in the opening of that file says. The proofer
opens that one at its first step and never opens this one.

**Under `agentic`, a route of this file, of
`skills/code-review/the-rounds.md` or of
`skills/code-review/dispatch-and-opening.md` that ends at a person, or at a
row of `frame/questions.md` that a person answers, is taken on the row's default,
and the run goes on.** A finding the orchestrator relays to a person is a
line of its report and no question. `skills/implement/agentic-route.md`
*Under agentic* states what the orchestrator writes for each answer it gives
and what it does with what only a person can give. Each report to the
person that this file, `skills/code-review/the-rounds.md` or
`skills/code-review/dispatch-and-opening.md` names, a finding relayed among
them, is worded as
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
by `skills/code-review/preflight.md` or by
`skills/code-review/merge-of-the-base.md`, resumes the inspector that ran
last for the work item. Each agent belongs to the work item, so two work
items run side by side resume none of each other's. An agent whose cache has
expired since it handed back is resumed too, for the grounds
`docs/running/the-agent-set.md` *What a spawn costs* gives. A fresh spawn is
owed in these cases, and in no other:

- A finding round is a fresh proofer: the work item's first round, and the
  first round that reviews a new design, which
  `skills/code-review/the-rounds.md` *Orchestrator: the rounds end with a
  verifying round* names.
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

**A round record that does not answer for the cases that drive another program
goes back to its proofer.** Before it routes a finding or commits the record,
the orchestrator reads the record's line `Cases that drive another program:`
beside the builder's statement and the list of paths the round's range adds or
changes: `git diff --name-only --diff-filter=d <base>...<target>` for a finding
round, and `git diff --name-only --diff-filter=d <a>..<b>` for a verifying
round, whose target names `fixes <a>..<b>`. It resumes the proofer that wrote
the record in three cases: the record holds no such line; the line holds no
item for a case the builder's statement names; or the line leaves out a test
file of the list, one that only a merge of the base brought in excepted. The
message names what is missing. No script reads the line or the list. The
proofer adds its answer, and any finding it yields, to the same record at the
same target. The orchestrator asks once, and the answer that comes back
stands.
check: tests/text/test_a_record_states_what_each_case_waits_for.py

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
scratchpad does not hold it, as `skills/code-review/preflight.md`
*Orchestrator: from the preflight to the inspector's spawn* has it written
for the inspector. The round reads the issue before the frame
(`agents/proofer.md` *Order of work*), and a prompt that names neither
leaves the round's first question unanswered.

**That contract binds the orchestrator too**, by the rules step 1 of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* names, which is where the orchestrator opens it. The same step
states how the orchestrator holds the core.
