# The agent set

A work item is built by more than one party. This document is the standing
account of how the rules are split between them, what each one is allowed to
write, and what it costs to spawn one.

## One contract every agent receives, and one definition each

**The core every party shares and the rules true of every agent each live in one file
every agent receives before its first tool call, without a prompt asking for it:
`skills/core/SKILL.md`, then `skills/agent-contract/SKILL.md`, in that order in every
definition's `skills:` list.** A rule kept only in whoever last wrote a spawn prompt
goes missing without a trace, and a round that runs without it leaves nothing saying so.

**A rule that would need a per-role exception is not universal.** That is the
test the shared file applies to itself: what is true of every agent is
shared, what is one agent's own is in that agent's definition or in a file a
step of its definition opens, and an agent whose definition and those
files are silent about an act does not take it.

**Contract rule 1 writes out the wrong command form beside the right one,
because the failure is a habit.** The right form has to be as easy to copy
as the wrong one.
check: tests/text/test_the_agent_contract_holds_the_universal_rules.py

**Contract rule 23 keeps an agent's shell commands off a path a person must
approve, because a background agent's approval is asked where nobody looks.**
In `release: 0.60.0`, #1938's round 2 proofer read with `sed -n` a file the
harness had saved its own earlier output to, in the session's directory under
the user's application data, and made no progress for 85 minutes. The round
spawned again to read only through its clone and the worktree finished in 11
(#1982). What the rule bars and what it sends the agent to instead stand in
contract rule 23 alone.
check: tests/text/test_the_agent_contract_holds_the_universal_rules.py

**Contract rule 25 bounds what the calls of one message take, because an agent's
conversation cache lasts five minutes in Claude Code.** The lifetime was measured
on 2026-12-28 over 2,948 agents of December 2026, the latest under Claude Code
2.1.358: every cache write of an agent was a five-minute one, the cache was kept
between requests 270 to 299 seconds apart 71 times of 71, and lost between
requests 300 to 329 seconds apart 40 times of 68. An expired cache makes the next
request write the whole conversation again. In the agents of this plugin from
2026-12-23 to 2026-12-28, the agent's own waits lost it 149 times in 61 crafters
that did not run on Sonnet, 104 times in 81 inspectors, 14 times in 60 framers and
13 times in 84 proofers. Their cache reads and writes, at the list prices of Opus
5.6, came to USD 556 for those crafters and 245 for the inspectors, against 409
and 161 simulated with the rule followed every time, each request a bound adds
counted. Most losses came from several
waits in one message: of 267 messages whose several calls took longer than 300
seconds, 246 held two or more waiting loops, and no call that went out alone with
a `timeout` of 240 seconds or less, or with none, took longer than 300.

A foreground run has a lower bound than a wait. The message that carries a run
can take long to write, and the message that carries a wait is one short command.

No hook holds the rule, since a hook reads one call and not its message. No
one-hour cache in a definition holds it either: that cache makes every write cost
1.6 times as much, also for an agent that never waits, and it came out dearer
than the rule followed, for each kind of agent. It is the cheaper of the two only
where agents follow the rule in fewer than about 81 of 100 cases for the
inspector and 90 for that crafter. The lifetime is Claude Code's and not the
plugin's. The split of the cache writes in an agent's transcript shows which
lifetime that agent had, and a changed lifetime changes contract rule 25 and no
other rule.
check: tests/text/test_an_agents_wait_is_bounded.py

**The contract's rule numbers are stable.** A prompt saying *contract rule 3
is narrowed this round*, and a round record compared with another months
later, hold only while the number still means what it meant. So a rule
number is never reused and never re-ordered. A rule that retires leaves
`skills/agent-contract/SKILL.md`, and its number is listed here: the
retired numbers are 8, 16 and 20. A new rule takes the number after the
highest one used, retired or not.
check: tests/text/test_every_agent_reads_the_contract.py tests/text/test_the_agent_contract_holds_the_universal_rules.py

**The agents are the framer, the crafter, the proofer and the inspector, and each
name says its part of one order.** The framer designs the work, the crafter builds
it, the proofer finds its defects, and the inspector inspects the work and gives the
final verdict. The crafter is named for the
Software Craftsmanship movement, and the proofer for the proof impression a
seal maker strikes to find a defect before the seal is used. An agent's name
is its definition's file name under `agents/` and the word every spawn, mark
and record uses for it, so a rename is a `git mv` of the definition and of
every text that names it, in one release.
check: tests/censuses.py

**Each agent's model is stated here.** The framer runs on Opus at the least. It
runs on Fable only where the person said yes to that in the run's batch,
because Fable costs much more. The crafter runs on Sonnet. It runs on Opus only
where a phase leaves real judgment to the builder, which the orchestrator reads
off that phase's row of `frame/plan.md` when it spawns the crafter. The proofer
and the inspector run on Opus. A definition's `model:` field sets its agent's
model. The spawn's `model` argument sets the model where the definition holds
no such field, and takes precedence over the field where it holds one. The
inspector's definition, `agents/inspector.md`, holds `model: opus`.
check: tests/text/test_the_rules_have_one_owner.py

**The party that draws a contract is not the party that executes it.** A
specification written by whoever then builds against it stops being a contract
and becomes an account of what got built, which leaves the review's first
stage comparing the work with its own description of itself. So the frame,
what the work is, how it is phased and what stands open with who answers it,
is drawn by one agent, and the building is another's. The builder's first act
on a drawing is to say whether it holds, because a drawing can be wrong about
the tree it describes and the cheapest moment to find out is before anything
is spent. The readiness and decomposition questions belong to the frame,
because they are about work nobody has started. So does a question the plan
turns on whose answer is a behaviour, a time or an output a read-only command
gives: the framer runs that probe outside the tree before it writes anything
down, and only a question no probe can run in its environment reaches the
build as a row.
check: agents/framer.md evals/behaviour/framer/rule-framer-sharp-s/

**A subagent cannot ask anybody anything.** No question-asking tool reaches
an agent this plugin spawns, so a framer meeting a missing routing
declaration reports it rather than writing one, and the question is put by
the session that spawns the work, before the first edit.
check: tests/skills/test_chain_check.py

**The orchestrator reads the frame against the issue before the first build spawn, and
what it finds is settled with the framer in one exchange, the framer's judgment standing
after it.** The framer judges what the work should be and the orchestrator holds the
issue, so a frame weaker than the issue asks is found by the party that holds the issue
and decided by the party that drew the frame, and the orchestrator edits no frame file
but the *Decision* cells of the cases left out in that exchange, where a case it decides
as built, and a row of *Cases left out* that the framer has to fill, are no proposals:
the framer rejects none, and one that waited on the framer's answer goes in a message
after the exchange, under a bound of its own. Where handling a case decided as built
brings another that may not be deferred, the next message asks what the mechanism
decides and does not ask for it to be widened, and the messages before the build are
bounded. A decision made later in the run is written into the frame in place, and git
keeps the text it replaced. A framer answers it first only where its words admit more
than one design, or where a fix needs a unit that no frame sentence names, so a choice
of what the work is stays the framer's. One exchange bounds the proposals of the reading
before the first build spawn, so the orchestrator cannot override the framer by a second
round. That exchange does not bound the messages on cases decided as built: in #2193 the
orchestrator sent five of them before the build, since the cases built kept bringing
others that it could not defer, and it was the message asking what the mechanism has to
know that brought a mechanism which closed them. The count and the question are in
`skills/implement/frame-reading.md` *Each case left out is decided before the build*.
Each reading leaves one row of `frame/plan.md` *Judgments of the run*, a reading that
proposed nothing among them, and the run's table, posted on the work item's pull
request, carries the counts of those rows beside the count of the defects found later
whose cause is the frame departing from the issue, so the settle can weigh the reading
against what it cost and what it missed. It is guidance and no script reads it. The
procedure is `skills/implement/frame-reading.md` *The frame is read against the issue at
the spawn*, and the framer's half is `skills/implement/framing.md` *An orchestrator's
reading of the frame is answered in one exchange*.
check: tests/text/test_a_case_the_frame_leaves_out_is_run.py

**Contract rule 21 writes out the command forms Claude Code's parser
holds for a person beside the forms it reads, and nothing reads an
agent's command.** Whether a command line is readable is Claude Code's
judgment, and that judgment moves with its version. A script that
re-encoded it would refuse commands Claude Code reads, or pass commands
it holds for a person. So the rule names
its forms as examples and leaves the rest to the agent that writes the
command. A prompt the work did not need costs the most expensive step
`skills/core/SKILL.md` names, and a party under automation, the
orchestrator among them, cannot see that it caused one.
check: tests/text/test_the_agent_contract_holds_the_universal_rules.py

**Contract rule 22 names the ways an agent runs the code of another
commit, bars `git stash`, `git worktree add`, a branch or a tag made for
the run and a link to the worktree's dependencies, and nothing reads an
agent's command for them.** The rule holds what such a run never writes and
never uses, which binds an agent that opens no further file. The forms stand
in `skills/agent-contract/another-commits-code.md`, which an agent opens
before such a run. The stash
list, the refs and the worktree list are one for every worktree of a
clone. A `git stash push` that saves nothing exits 0, and the pop after
it applies and drops another worktree's entry: a crafter of a repository
that runs the chain wrote another work's file into its worktree that way
(MichaelYcJo/owlery#523). The way in a party's own worktree keeps the
dependencies installed there, which an added worktree lacks, and its
scratch index keeps the worktree's own index at HEAD, so a stop halfway
stages nothing for the next commit. The same index leaves the git the
run calls answering from HEAD, so a run whose code reads git, such as a
suite that lists the tracked files, takes the clone. Exporting the
scratch index to the run is no way out, since a test's own repository
would then stage into it. A clone reaches the dependencies by a copy of
each directory the worktree installed them in, and a run or an install
reaches the copy only through the copy's own interpreter, since a
virtual environment's scripts name the worktree's directory. The clone
installs its own where the files the dependencies are installed from
differ at the commit, where the worktree holds none, where the directory
names the worktree's own code, where the repository's runner goes
through a file that names the worktree's path, or where the copy, or a
run after it, fails for a reason that is not the code's. A clone that
installed its own paid a build on every round and inspection that took
one, and a run through a link to the worktree's directory would install
into it and resolve the worktree's files (#1883). The forms are pinned
because an agent copies them into a shell, and a form without the
scratch index leaves old code staged or a deleted file standing. A hook
that refused the barred commands would read a shell line for a command's
words, which is Claude Code's parser's judgment, as the paragraph on
contract rule 21 says, and it would refuse the same command in a session
doing other work.
check: tests/text/test_the_agent_contract_holds_the_universal_rules.py

**Contract rule 19 keeps a change from writing a count or a universal
that a later change makes false, and nothing reads a sentence for one.**
A count of files, rows or places, or a claim that every one, none or
only one of them holds something, restates a list without the list's
words, so the `git grep` the same rule asks of the next change does not
find it, and the sentence stands false until a round reads it. In
releases 0.0.2 to 0.0.4 of a repository that runs the chain, 14 of the 72
defects that a commit after round 1 introduced were such a sentence
(#1613). The rule binds every agent through the contract, and the
orchestrator opens it at step 1 of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*. Whether a sentence states what the tree holds or a rule that
must hold is the reader's judgment, so no script reads for one.
check: tests/text/test_the_rules_have_one_owner.py

**Contract rule 19 keeps a change from writing, as a present fact, a
state outside the work item's branch that a later act makes false, and
nothing reads a sentence for one.** The name or the tip of a branch, the
base a pull request merges into, a tag and the version a release carries
change at a cut, a rename, another pull request's merge or a tag, and
none of those acts is a commit on the work item's branch. So no change
searches for the sentence and no round is owed that would read it, and
it stands false until a later round or a later release meets it (#1633).
The text states what the work item decided and names each thing by its
role, names the file or the command that reads a value a reader needs,
and may state a value of a named commit or date. A form line that a
check reads by value keeps its value, and so does a value whose source
is a file the work item's own commit has written, such as the version
that the item carrying the move has written to the version file. The
placeholders of
`templates/records/sdd-routing.md` and `templates/records/sdd-plan.md`
cite the rule where the orchestrator and the framer write the release's
state. Whether a sentence states today's state or a named moment's is
the reader's judgment, so no script reads for one.
check: tests/text/test_the_rules_have_one_owner.py

**Contract rule 19 runs the search for what stood on an old fact on
each name and word the fact carries, and leaves to a whole read what
none of them finds.** The settle of the work items released after
0.40.1 found 11 stale copies among the 22 records-alone findings of the
four items with the most, and each rule those copies broke stood when
they were made (#1718). A fold and a fix that search only the words of
the sentence a finding named leave standing a copy that names the fact
by an identifier, a value or a row's number such as `G9`, and a
sentence that states it in none of its names or words. So the search
takes the fact's names and words, and the whole read takes each
sentence for the fact, where a conclusion in other words, a count of
the list and a sentence that points at the amended one are found. The
same rule lets a count stand only in the sentence that opens its list,
and holds the order in which the release's other items merge, whoever
chose it, and a phase's result that waits on such a state, as states
outside the branch. Whether a sentence states the fact is the reader's
judgment, so no script reads for one.

**The builder reads each sentence its change wrote against what the sentence
describes, and searches the tree for each fact the change removed or
changed, at the close of the plan's last phase and in each fix pass, so that
a round that follows reads each correction before the inspector meets the
sentence.** A row of *Phases* that the run defers to an issue is no later
row, and where the orchestrator defers the last rows after the phase before
them closed with neither read, the orchestrator makes both reads as the
builder. The orchestrator reads the changelog fragment against HEAD before the
inspector's spawn. In release 0.67.0 of this repository every `withheld`
verdict stood on a sentence of these kinds, most of them sentences the diff
did not touch, and each cost an inspector's run and a repair (#2090). The
two reads stand in `skills/implement/sentences-against-the-code.md`.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py

**The framer lists each fact the work rewrites, with the statements of it that
its search prints, in `frame/design.md`, so that a statement the build would
leave standing costs a read at the frame and not a round.** The search stands
beside the list. The phase that rewrites a fact rewrites its statements, and the
orchestrator's reading of the frame and the finding round read them. In
release 0.68.1 of this repository each of two work items drew the main finding
of its first round from a sentence elsewhere in the tree that still stated the
old fact (#2111). The builder's search at the close of the plan's last phase
still runs for every fact the change removed or changed, the listed ones
among them, since a build can change a fact no frame foresaw.
check: tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py

**A repair of a `withheld` reason changes the words the reason names and
adds no clause the reason did not name.** A clause a repair adds is a new
sentence that no reader has judged, and the next verdict can withhold on it.
Contract rule 19 still reaches each other statement of the same fact, so the
rule narrows what a repair adds and not what it corrects.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py

**The builder, the crafter or the session, reads the description of a racing
case before it writes or changes one that drives a window or a process that is
not the case's own.** The inspector was the first party to see such a case in
two runs of #1922, and each cost a repair and a second inspection (#2147). The
rule stands in `skills/implement/SKILL.md` *2. Implement test-first, and let
each rule name its test*, and the description in
`skills/code-review/when-a-case-acts.md`.
The builder states in its phase record what each act and read of such a case
waits for, and names each other test file it added or changed with what the
changed cases drive; a fix pass, which writes no phase record, puts the same
line in its account. The round answers the same in its record from its own reading,
because a rule that was shown and not acted on left nothing a later party
could read (#2181). The statement's form stands in
`skills/code-review/when-a-case-acts.md` *The statement of a case*.
check: tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_record_states_what_each_case_waits_for.py

## What each party writes, and when

**A review round is one file the proofer writes, the fix pass writes two lines
of each finding it answers, the orchestrator's broad run writes
`trail/gate.md`, and the inspector's verdict is `inspection.md` at the thread's
top.**
`docs/forms/the-round-record.md`, `docs/checks/the-pull-request-check.md`
and `docs/forms/the-inspection.md` hold what each of those files carries.
check: tests/skills/test_chain_check.py

**The last party audits the others, and is independent of them.** The
inspector's reference is the issue body and the tree, so a phase record
or a review verdict that says what the tree does not is caught by a
party that wrote none of them. An exception that the orchestrator's
deferral writes into an item of the issue is part of that reference
where it was written before the build, and an agent's word otherwise. It
reads no pull request body, which is a report written after its verdict,
and it re-judges neither the frame nor the code's quality, which stay
the framer's and the proofer's. `docs/forms/the-inspection.md` *The
inspection* holds the rule. The model it runs on is stated in *One
contract every agent receives, and one definition each*, in the
paragraph opening **Each agent's model is stated here**.
check: tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py

**A repair after a `withheld` verdict that touches test files alone is read
by the inspector's next run and by no round, unless the reason says that a
round reads it.** The count of a small change leaves test files out, so such
a repair adds nothing to it. A test file is a path the `tests` globs of the
`Small change` key match. `skills/code-review/after-the-inspection.md`
*Orchestrator: once the inspector hands back* states the
repair's readers.
check: tests/behaviour/test_the_inspector_inspects.py

**A build phase leaves a record, the way a review round does.** What a phase discovers
reaches the next phase only if somebody retypes it into the next spawn prompt. So a
phase writes what building it found that the next phase needs, beside the plan whose
Delivers cell holds what the phase was asked and whose Status cell carries the commit. A
scope a spawn gives beyond the plan's row reaches the plan in the phase's row of
*Phases*, rewritten in place before that spawn
(`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after
the frame is committed*), and is never a section of the record. What a work item removes
is named once, in the frame's `## Removes` (`templates/records/sdd-design.md`), which
the review reads against the diff. A work item removing nothing writes there the
no-change block of `skills/settle/rule-changes.md` *The no-change block*. A removal the
frame did not name, like every departure from the frame, is written in the phase record
that made it.
check: tests/behaviour/test_a_phase_hands_the_next_one_a_record.py

**Where the frame says the work changes a flow a user follows, the party that builds
draws that flow once the rounds end, and the inspector checks the drawing.** The
drawing is `user-flow.md`, written from the code at HEAD after the last round, so it
shows what the merged work gives a user and not what the frame intended. The
orchestrator obtains it before the inspector runs, and the inspector reads it against
the tree and the issue and names a step they contradict as a note, since the drawing
describes the change to the person and ships nowhere. So the party that drew is
not the party that reads it. A drawing at the frame is not asked for:
the frame's text states the intended flow, and the rounds read the code against it
(#1872).

**A document that describes a transition is deleted when the transition is
over, and its standing rules move first.** A file whose last instruction is
*delete this when the boxes are ticked* keeps being read as current after it
stops being, and every sentence in it borrows the authority of the sentences
still true. The rules that survive move into the documents that own their
subjects, with the cases that pin them, because a case deleted with its
document is coverage nobody decided to give up.
**What an agent leaves in the scratchpad is named for the work item it
serves, so two agents alive at once cannot pick the same name.** Every agent
of one session shares one scratchpad, and a name any parallel agent would
also pick is a file somebody else can overwrite. So the proofer's clone is
`<scratchpad>/<work-item-id>/round-<n>/clone` with every probe of the round
beside it, and the orchestrator's `agentic gate` log carries the work item id.
The rule stands in contract rule 17, which every agent receives, and each
definition names its own directory under it. No agent removes its directory
or a file in it. The name already keeps two agents' files apart, the one
removal on record took the whole scratchpad with every other agent's files
(#1445), and a removal written with a variable in its path is a command
Claude Code holds for a person (#1503). An agent that finds its directory
standing leaves it and takes the next free name. The removal is the
orchestrator's, in `skills/implement/orchestration.md` *Orchestrator: the
order inside a ticket*, because nothing clears a session's scratch when the
session ends.
check: tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py

**A judgment is written where its party writes, with its grounds and the document it
stands on, and the orchestrator's go to `frame/plan.md` *Judgments of the run*.** The
framer's stand in `frame/grounding.md` and `frame/plan.md` *Alternatives
considered*; the crafter's in the phase record's *What this phase found*, each decision
with its grounds and the document; the proofer's as a finding's grounds and `evidence:`
line; the inspector's in `inspection.md` *The change against the issue*. The
orchestrator has no record of its own, and a judgment it makes in the run, to go on
or stop or to route a regression, would reach the next session only through a spawn
prompt or memory, so it writes each as one row of the plan's table, which the
settle reads (`docs/running/the-run.md` *The run*). A correction of the
frame is written into the frame, and a leftover's home into its
finding's close block.

**A decision made after the frame is committed is written into the
frame in place, and git keeps the text it replaced.** The orchestrator,
or a framer where the decision leaves a design choice open, rewrites
each statement of the decision's fact in every frame file, and no row
of `frame/plan.md` *Judgments of the run* states it again. Between
`v0.60.0` and 2026-12-19, 21 of the 88 grounds the inspector withheld
on were a part of the frame that disagreed with a correction row beside
it (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`).
0.64.0 then refused a row while a part it named stood unrewritten
(#2049), and of the 12 Owlery work items the inspector had judged after
`v0.64.0` was published, read on 2026-12-21, 8 still took two verdicts
or more (#2064): a fact
written once has no second statement to disagree with. The framer
judges what the work should be, so a decision whose words admit more
than one design reaches it, and so does a unit a fix needs that no
frame sentence names. No rewrite answers a statement the build
contradicts only in a name, an argument or a coordinate of the code:
the phase record's line on the departure, or a close block's `answer:`
after a fix pass, holds it. Who rewrites, what sends a decision to a
framer and the order are `skills/implement/decisions-after-the-frame.md`
*Orchestrator: a decision made after the frame is committed*, how the
frame is read is `skills/implement/SKILL.md` *Document layout*,
and what a unit is, the fix pass's stop and its reason are
`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold*.
check: tests/text/test_the_rules_have_one_owner.py

**A round's findings on a work item's records are bounded to the
records some later step acts on, and the inspector reads, in place of a
round, a fix pass that touched the records alone or whose commits are small
by `skills/implement/start-of-a-run.md` *A small change*.** One release of
a repository that runs the chain left 214 findings in its round records, and
121 of them were located in the work items' own records, which that
release's settle then rewrote or removed (#1703). In releases 0.0.2 to 0.0.4
of that repository, 8 of the 17 findings a first round missed compared a
record with a fact or with another record (#1615), which is why the bound
keeps the records a reader still acts on. The paragraph of
`agents/proofer.md` *Rules* that opens **A round reads the records a later
step acts on** names those records, and the inspector's read
is `agents/inspector.md` step 4's. Whether a pass is the inspector's is the
row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is
not licence to skip a party*, which the orchestrator reads through the
chain check's `--worktree` run, as `skills/code-review/the-rounds.md`
*Orchestrator: the rounds end with a verifying round* states.
check: tests/behaviour/test_the_inspector_inspects.py

**A phase record states what its phase found at the commit that closed
it.** A fix that makes a sentence of a phase record false of HEAD
leaves the sentence, and the close block's `answer:` names it and what
HEAD holds, so no record of a moment is half rewritten to the present;
what a repair may still correct is `skills/implement/fix-pass.md` *The
close blocks, last*'s. A framer that answers a decision rewrites in place each
statement of
the frame its answer changes, and its hand-back names each by
coordinate (`skills/implement/fold-and-reframe.md`).

**A finding round reads the change against the issue and the code before it
opens the work item's frame, and every round aims its breakage at the seams
its diff touches.** In the measurement of 2026-12-10
(`docs/experiments/2026-12-10-iadd-against-vanilla.md`), a round that
held a build to its frame cleared a build that had removed the cases of
a module's wiring, because the frame had sorted those cases as cut, and
a reviewer given the issue and the code alone found the gap (#1924). The
order of the reading is `agents/proofer.md` *Order of work*'s, and what
each stage asks, which seams a round breaks and when a departure from
the frame is a finding are `skills/code-review/SKILL.md` *Two stages, in
order* and *Probes and regression tests*.
check: tests/text/test_review_axes.py

**A frame lists each case the issue's words cover that it leaves out with what
the base gives in it and what handling it would take, the orchestrator decides
each before the build, the closing memo names each deferred one with its home,
and the finding round runs each and raises, among those not deferred within the
limits, the ones in which the issue is not met, its harm comes or something that
worked is broken.** A row says what the base gives in the case and what shows
it, and no row that lacks this is deferred: in #2190 a row did not say it, and
the orchestrator deferred a case in which something that worked at the base
stopped. A case in which something that worked at the base stops, a refusal
among it, is not deferred however rare its state is, and the cell of a deferral
says that nothing of the kind stops: in #2200 both of a row's cells showed that
something that had worked stopped, and the orchestrator weighed how rare the
state was and deferred the case.
A deferral that departs from an item of the issue stands in that item before the
build begins, since the inspector takes a later one as an agent's word (#2189).
No item keeps such an exception for a case that is not deferred, since the
inspector opens no frame and would read it as part of the item. In
the comparison of #1922, as #2146 reports it, a review round passed a case that
the frame had narrowed or dropped, on the frame's word. In #2176 a finding round
raised a case the frame had left out for a reason, and building it after the
finished build took a second framer's run and a second round, since nobody had
weighed that cost. A decision made before the build stands where the round reads
it, and, where it departs from an item of the issue, in that item, where the
inspector reads it.
The list is made as `skills/implement/framing.md` *A case the issue's words
cover is handled or listed as left out* states, the orchestrator decides it and
the limits stand as `skills/implement/frame-reading.md` *Each case left out is
decided before the build* states, the memo names a deferred case as
`skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot
show* states, and the round reads it as `skills/code-review/SKILL.md` *A case
the frame leaves out is run, and the frame's word does not settle it* states.
check: tests/text/test_a_case_the_frame_leaves_out_is_run.py

**A frame that says a failure, an interruption or a race ends as today shows
what the same events gave at the base, and the finding round runs them at the
base and at the target.** In #2177 a frame named the state in which a retry
no longer comes and called the result unchanged, where the base did not give
that result, and the round took the word. A run at both commits shows what
reading the row did not. The framer's half is
`skills/implement/framing.md` *A result that a later act brings is stated with
the state in which that act does not come*, and the round's is
`skills/code-review/SKILL.md` *A promise that a later act keeps is judged in
the state where that act does not come, and an "as today" is run at the base
and at the target*.
check: tests/text/test_a_case_the_frame_leaves_out_is_run.py

## What a spawn costs

**A spawn's payload is measurable, and it is written into the context of every
spawn.** An agent's definition, every skill its own list injects and the
instruction files the harness adds are written into the context of every
segment that agent runs, whether or not the segment has an act to apply them
to. The meter resolves a definition's list to files and reports the
composition per file and as a total, in bytes and characters, with tokens
estimated from the bytes. What those bytes cost is stated in
`skills/core/SKILL.md` *A document is cut by who opens it and at which step,
so a party opens only what its step needs*.

**A section marked for one role reaches that role and no other.** An
orchestrator's procedure preloaded into every implementer spawn is procedure
for asking a person a question, delivered to a party that cannot ask anybody
anything, and paid for by every spawn it reaches, as `skills/core/SKILL.md`
*A document is cut by who opens it and at which step, so a party opens only
what its step needs* states.
check: tests/skills/test_payload_meter.py tests/behaviour/test_a_section_marked_for_one_role_reaches_only_that_role.py

**`Implementation` is answered on the axis of replaceability.** The build stays with
the orchestrator, because a delegate re-buys the context the orchestrator holds; the row
reads `crafter` where the build is more than the orchestrator can hold beside the run, a
judgment the **Implementation** bullet of `skills/implement/agentic-route.md` *Under
agentic* has it read off the phases of the plan and never off a count of lines or files
alone. A crafter cost 2.3 times a plain session given the same frame, for a diff of the
same size, as measured on 2026-12-10
(`docs/experiments/2026-12-10-iadd-against-vanilla.md`, #1929). The axis is
replaceability, because the orchestrator is the one participant a release cannot replace
mid-run. The row is deleted only for a work item that has no answer to give.

**What a spawn holds of the session's tools is what its definition's
`tools:` list names.** An agent whose definition names no list inherits
every tool of the session, so each MCP server a user connects adds its
tool names to every call of every agent, though no agent called one in
the runs #1918 read. Each definition names the built-in tools the
agents call and the shell and search tools a platform gives in their
place, `ToolSearch` so that the tools a call rarely needs
stay deferred, and one entry of its own, `mcp__agentic-<name>__*`,
`<name>` the definition's `name:`. A repository opens one MCP server to
one agent by naming the server `agentic-<name>` in its MCP
configuration, and no other agent holds that server's tools. No list
names `Agent`, which contract rule 6 withholds, or `Skill`, whose
listing every spawn would pay for while a definition opens each skill
by its path.
check: tests/text/test_every_agent_reads_the_contract.py

**Every agent prints a search over more than one file as paths before lines, opens a
file at the section its step names, and keeps whole the output its step judges line
by line (contract rule 24).** A command's output stays in the context, paid for as
`skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a
party opens only what its step needs* states. In the transcripts of 20 agents of one
milestone, command output was 67 % of the characters their tools returned, and the
line searches over more than one file printed 1,647,970 characters where the paths
alone would have printed 79,254 (2026-12-21, #2081). The measured roles, framer,
crafter, proofer and inspector, all search across files and open sections of files,
so the forms stand in the contract and not in four definitions. A search or a diff
whose every line a step judges stays whole, since a step that loses a line it acted
on is worse than the bytes saved. A narrow test run and the plugin's scripts get no
form: they were a few per cent of command output. Rule 23's item on a long output
stays beside rule 24, since its cause is a file the harness saves outside the three
directories. A section of a file is read with `agentic section`, a command of the
plugin, since no shell form knows a fenced block: a `## ` line quoted in one ends
the `sed -n` range there, so an agent sent to read a section of a user's document
that quotes one acts on part of it (#2095).
check: tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/skills/test_section_read.py

**A proofer or an inspector is resumed for its later round or inspection also
after its cache has expired.** Read on 2026-12-28 in the agents of December 2026,
as medians: a resumed proofer whose cache had expired cost USD 2.23 and took 4.7
minutes (107 later rounds, 12-22 to 12-28), and a fresh one 2.65 and 7.5 (215,
12-10 to 12-21). A resumed inspector whose cache had expired cost USD 2.32, 1.57
without what its own waits lost, and took 6.4 minutes (40, 12-22 to 12-28), and a
fresh one 1.25 and 4.4 (101, 12-10 to 12-21), or 1.84 (64, 12-01 to 12-09). The
periods differ in the plugin's version and in the work, so a difference of some
tenths shows nothing. A resume within the cache's life cost 0.48 to 0.78. A fresh
proofer holds neither the plugin files the earlier round read nor the record
sentences it judged. A fresh inspector does not hold the earlier audit, which
tells a resumed one where to look, though a resumed one takes again at HEAD each
read and run that `skills/code-review/later-inspection.md` gives.
check: tests/text/test_a_later_round_resumes_its_agent.py tests/text/test_an_agents_wait_is_bounded.py
