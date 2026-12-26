# What a review round leaves

The proofer writes this record, the crafter closes its findings, and
`skills/code-review/scripts/chain_check.py` reads it at the pull request.

## The round record

**A round is one file the proofer writes.** `agentory/threads/<id>/trail/rounds/round-N.md`,
from `templates/records/sdd-round.md`, in the branch worktree under review: an `aicd` block holding its `target:` line, then `## Findings` with one `### <n>. <symptom>` section per finding, `## Confirmations`, `## Nits`, `## Not judged` and `## Probes`. A finding holds one `aicd` block of its fields, why it matters with its grounds, the paste-ready fix in a fenced block, and, once it is closed, its close block. The record is written in words, and no
emoji stands anywhere in it. No report file stands beside it and nothing
generates, copies or derives any part of it. Every round record holds
`## Confirmations`, since the answer for the cases that drive another program
stands there in each round, on the line `Cases that drive another program:`, a
bare `none` included. `chain_check.py` still accepts a record without the
section.
check: tests/skills/test_chain_check.py tests/text/test_the_record_is_written_in_words.py tests/text/test_a_record_states_what_each_case_waits_for.py

**The record's fields stand in `aicd` blocks, and `lib/fields.py` is the one spelling of their grammar.** An `aicd` block is a fenced block opened by a line of three backticks and `aicd`, or of three backticks and `iadd`, with nothing before or after them, outside every other fence. The readers take the two openers alike, `iadd` being the spelling of the method's former name, IADD, which every record written before the method was renamed holds, and a command that writes a block writes `aicd`. The first line of a block names its kind. `target:` opens the round's one block, which stands outside every finding and holds that line alone. `severity:` opens a finding's one block, which stands in the finding's `### <n>. <symptom>` section and holds its `location:` line and at most one each of `kind:`, `evidence:` and `recurs:`, with at most one of a `regression:` and a `reopens:` line. `verdict:` opens a finding's close block, at most one in its section, with its `answer:` line and a `location:` line where the fix went to a path the finding does not name. `confirms:` opens a confirmation's block outside every finding. Every line of a block is a field its kind takes, written `<key>: <value>` with the key exactly as the module spells it and the value matching the key's shape whole; a line that is not, a key over its count and a blank line are refused at their line, and the block is not read past it. Nothing outside a block is a field: a line shaped like one in prose decides nothing and is named by nothing, and where a field is owed its absence is refused. A finding with no close block is open. The record holds one `## Findings` heading, under which each `### <n>. <symptom>` heading opens a finding, and no two findings share a number. No `Record language` translates a key, a value's fixed words or the info string. A list of the ways a label is written grows by one row for every near miss a round finds and never converges, and a block leaves a reader nothing to guess: inside it every line is the form, and outside it none is (`skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest*).
check: tests/skills/test_chain_check.py

**A finding's `verdict:` decides it, and the orchestrator acts on its severity.** A finding with no close block is open; the fix pass's close block answers it with `fixed <commit>`, `rejected` (the finding does not hold, and `answer:` says why) or `deferred <home>`. `severity:` is `must` (fix before merge) or `should` (fixed in the
run only where its fix is small, and otherwise deferred to an issue, as
`skills/code-review/the-rounds.md` *Orchestrator: the rounds end with
a verifying round* states); the agents judge the word, and one command reads it:
past the stop of a chain's third finding, `agentic close` refuses a `fixed`
close of a finding whose word is `should`, spelt so, and names a word that
is neither `must` nor `should` as one it did not read.
`skills/code-review/the-rounds.md` *Orchestrator: the rounds end with a
verifying round* states that stop. What this round confirmed holds is a `confirms:` entry of
`## Confirmations`, and what it could not judge a row of `## Not judged`
with who answers it; neither is a finding. A wrong sentence that leaves a
decision or a *Done when* item of the issue unmet is `must`, and so is a
sentence of the change that another sentence of the tree, outside the work
item's records, contradicts, as `skills/code-review/SKILL.md` *The record*
grades each; any other wrong
sentence an agent reads and acts on is `should`. So is a wrong sentence of a work item's own
record that a later step acts on; the records a later step acts on are the
list of `agents/proofer.md` *Rules*, in the rule that opens **A round
reads the records a later step acts on**. A sentence of such a record that
restates another such record's fact and has drifted from it is a nit,
answered by removing the copy and citing the home, never by correcting the
copy; one that has not drifted is no finding, since no template holds a
place for a copy (`docs/layout/the-record-layout.md`
*agentory/threads/<work-item-id>/*). A sentence of a record no later step
acts on is no finding where its only defect is that its wording differs
from the code, and a sentence in any record that merely reads badly is not
a finding.
check: tests/skills/test_chain_check.py

**A finding's `location:` names where the defect shows, and a `fixed` commit
touches it.** Its coordinates are each place the defect shows, and the file
its paste-ready fix changes where that is elsewhere, each path from the
root. A line the check cannot read is refused whatever the verdict. A
`fixed <commit>` changes at least one named path, or a path under one;
whether a fix that touched one of three is complete is the verifying round's to judge, or the inspector's where the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives the fix to it. It errs where a commit touches a named path and fixes nothing, which that reader reads.
check: location-touched-by-fix

**A finding's `evidence:` line names what its claim rests on.** `executed`
names each command the round ran for it, and `read` each `path:line` it
opened, so a later reader repeats the act instead of trusting the prose.
A finding that says a sentence states a fact wrongly names, as
`executed`, the command that lists each place stating that fact, and its
grounds say what it printed; a search on the fact's words is a sample. A
claim resting on neither is no finding but a row of `## Not judged`. No
script decides on the line: the check takes it in any words, or a finding
without it, and `agentic pr-body` copies it with its block.
check: tests/skills/test_chain_check.py

**A claim of absence is `executed` only.** A finding that says something is
missing, that nothing catches, calls or states it, names the search that
found nothing, because no coordinate opened can show an absence. The
proofer who writes the line and the round that reads it judge whether a
claim is one of absence.

**A later round re-runs an `executed` line rather than re-deriving the
claim.** Where it weighs an earlier finding, it runs the commands the line
names again. A probe the line names stands in the earlier round's scratch directory, or was deleted from a working tree under the agent contract's probe rule, so the round writes it again from its `## Probes` row. The inspector weighs no finding: a finding's verdict is the
check's to read (`agents/inspector.md` step 3).
check: tests/text/test_review_axes.py

**The fix pass appends one close block per finding and edits nothing else in the file.** The block reaches the record through `agentic close`, which places it at the end of the finding's section, after its paste-ready fix. Every close block reaches a round record through that command, the orchestrator's among them where it closes a finding with no fix pass, so none is written into the record by hand. The command reads the record through the pull request check's own reader, refuses a close of a finding the record does not hold open and a second close of one finding, and writes nothing where it refuses one. The block holds its `verdict:` line, with the commit for `fixed`, and its `answer:` line: what was done, why the finding does not hold, or where it went. Where the finding's `evidence:` line names a command that lists the places stating a fact, the fix pass runs it again after its fix, and `answer:` names each place it still prints and why that place stands. Where its fix went to a path the finding's `location:` does not name, the close block carries a `location:` line naming it, and its answer says so. The finding's own block is the proofer's and is never edited.
A repair a commit made, a correction to a record among them, closes
`fixed <commit>`, with the record's path on `location:`. A repair made
outside the tree, an issue or a pull request body edited, makes no commit
on the branch and closes `deferred <where it was repaired>`, such as
`deferred #<issue>`, with `answer:` saying what changed there; it owes the next
round nothing. `rejected` means only that the finding does not hold.
check: fix-pass-two-lines tests/skills/test_close_blocks.py

**Each round answers to the next by reference.** A reference names an
earlier record by its number and one of its findings by the finding's
heading number, or, for a round's fix pass that no finding named, the
record alone; the table's rows say which line takes which. A round answers
an earlier finding's close by one of three relations, each its own line:
`confirms:` where its close holds; `reopens:` on a new finding where the
close does not hold and no fix pass's commit made the defect;
`regression:` on a new finding where a fix pass's own commit introduced
it. A fourth line, `recurs:`, answers no close (below). A `reopens:` line
names a finding, since a fix pass no finding named closed nothing to
reopen. Beside its `confirms:` blocks, a round records under
`## Confirmations` only what a later reader acts on: each yes it gave a
stage-1 question, and the line a one-subject file
takes, and the `Cases that drive another program:` line, as
`skills/code-review/SKILL.md` *The record* lists them. A claim it
checked and found to hold, whether the frame's, the build's or a record's,
leaves no line.
Every finding of round N at `fixed <commit>` or `rejected` is named by a
`confirms:`, a `reopens:` or a `regression:` line of round N+1, and one
left unnamed is refused at its own heading in round N's record; a
`deferred <home>` finding owes nothing. Round 1 has no earlier record, so
it writes no `confirms:`, `reopens:`, `regression:` or `recurs:` line. A
round with nothing to confirm holds the `Cases that drive another program:`
line in `## Confirmations`.
check: tests/skills/test_chain_check.py

**Every round file stays, so a finding can be followed from the round that
found it to the commit that closed it.** The next round's proofer reads the
earlier records directly; nothing summarises them. They leave with their
work item's directory, which the settle after its release removes.
check: tests/skills/test_settle.py

**`target:` names a commit, not a content anchor, because a round records a
moment.** The record's one `target:` line names the reviewed commit, with
the base a round that read the branch read it against, or the fix range a
verifying round read. A squash or a rebase leaves the commit off the base's
history, and the check then reads the record the base holds in its place
(`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request*).
check: tests/skills/test_chain_check.py

**Each finding's close block has one writer, and the blocks written at one step reach the branch in a single commit.** A finding a fix pass answers is the pass's to close: it writes the close block last, after
its fix commits and the corrections its sweep made, because a `fixed`
verdict names a commit that is already there, and it commits neither. The
orchestrator takes the round record from the hand-back as it stands and
commits it, once for the whole pass, at the point that follows the pass, which the paragraph opening **The orchestrator commits its records at the points** of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* names: before a verifying round's spawn, since that round can read only what a commit holds, and otherwise in the commit before the preflight. It edits no line in that commit, and a close it doubts goes into that round's spawn prompt, or into the inspector's where no round follows the pass. A finding closed
with no fix pass, such as `deferred the frame` on the framer's route or a
`deferred <home>` the orchestrator files at the cap, has the orchestrator
as its writer, and the orchestrator writes the close block of every finding it closes at that step, and those blocks reach the branch together at the next point. A second hand on a close block gives a reader nothing: made before the orchestrator's commit it leaves no trace
in the history, and made after it the round pays one more record commit.
check: tests/text/test_the_rules_have_one_owner.py

**A finding's `kind:` line names which of a round's reads found it, and no
script decides on it.** Its value is one of `promise not shown`,
`handover mismatch`, `decision changed`, `frame gap`, `unforeseen defect` and
`acted-on record`, spelt as `lib/fields.py#FINDING_KINDS` spells them, and
`skills/code-review/SKILL.md` *The record* says how a finding takes one.
The proofer writes the line on each finding. The orchestrator sends each
open finding where its kind sends it before the fix pass, a `frame gap` to the frame, which the orchestrator rewrites in place
unless a framer's answer is owed, and an `acted-on record` to the keeper of that record
(`skills/code-review/orchestration.md`, the rule that opens **A round's
findings go where their `kind:` line sends them**), and counts each work
item's findings by kind in the run's table (`skills/verify/orchestration.md`
*Measure the run, and feed the flow log*), so a rise in handover mismatches
and frame gaps shows a frame that left too much to the build. The reader
refuses a value outside the six and a second `kind:` line, and reads a finding
block without the line, since a record written before the field holds none.
check: tests/lib/test_fields.py tests/skills/test_chain_check.py

**A finding's `recurs:` line says its unit was named before, and the fix
pass that closes it owes the unit's whole class.** Its value is
`round-<N>#<n>`, an earlier finding of the work item in the same function
or method. A review of one work item, in a repository that runs the chain,
found a defect in one function at four rounds running. Two of those
findings had no `regression:` line, because the build and not a fix had
written the code, so each fix pass repaired one place and the function
came back (#1724). The check reads the line's shape and whether an earlier
record holds the finding it names, and `lib/finding_chain.py` joins it,
with the `reopens:` lines, into the chain of findings whose third finding
`chain_check.py --worktree` names, which stops the fixes
(`skills/code-review/the-rounds.md` *Orchestrator: the rounds end with a
verifying round*, the paragraph opening **A chain of findings that reaches
its third finding stops the fixes**). That the two findings share a unit is judged
by the proofer alone. The line answers no close, so it stands beside the
`confirms:`, `reopens:` or `regression:` line that a closed finding of the
round before is owed, and never in its place. When a proofer writes the
line is `skills/code-review/SKILL.md` *Earlier rounds*'s, and what the fix
pass then owes is `skills/implement/fix-pass.md` *A fix covers the class,
not the coordinate*'s.
check: tests/skills/test_chain_check.py

**A `fixed` close whose fix owed a list carries the list in its
`answer:`.** A fix that replaced a mechanism names what the replaced code
handled, a fix of a race names the case that opens the race's window, a
fix whose mutation run left a mutant alive names how that mutant was
closed, and a fix of a finding with a `recurs:` line names each path into
and out of the unit, each with the case that holds it. The verifying round
reads the list as a claim before it confirms the close. In one fix pass of
a repository that runs the chain, a replaced reading dropped two cases the
old one caught, a case of a race's fix never opened the race, and a
surviving mutant was handed on as a follow-up, and the round after found
each as a new defect (#1721). No script reads the list.

**A nit is a row of `## Nits`, and it is no finding.**
`skills/code-review/SKILL.md` *The record* gives the class of differences
a nit names and the form of its row. It holds no `aicd` block, so no check
reads it and it takes no close block, and it holds no round open:
`skills/code-review/orchestration.md` gives its correction to the
orchestrator, in a commit the inspector reads in place of a round. In the
round records of a repository that runs the chain, read on 2026-12-10, 37%
of the findings stood in records alone, and five of the six `must`
findings stood in code (#1924). A field a check reads exactly in a record
is that check's to refuse, and no round reads a record for it.
check: tests/text/test_review_axes.py
