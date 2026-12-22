# Measuring a run

A run is a sequence of segments, each one an agent spawned for a piece of
work. This document says what gets measured, what the measurement is read
against, and where a reading goes so somebody can use it.

## The unit is a segment, and a segment has its own transcript

**A spawned segment is measured from its own transcript, not from the
parent's columns.** The parent sees a spawn go out and a result come back;
what happened in between is a session of its own, with its own turns, its own
gaps and its own wall clock. A segment named by matching its transcript's
opening stamp against a spawn's result stamp is a **join**, and a join is
asserted rather than assumed: a match within a tolerance is a claim about
which transcript belongs to which spawn, and an unasserted one silently
attributes one agent's cost to another.
check: tests/skills/test_session_cost.py

**An orchestrator measured by its whole session is measured by its
children.** A session that spawns agents contains their durations, so the
orchestrator's own row reads as the sum of everything it delegated. The
transcript is sliced into spawn cycles and each reported as its own segment,
carrying the same numbers a spawned row carries, so an orchestrator row can
sit beside them, and **the delegated interval is excluded from the
orchestrator's model time and reported as its own number**, because time
spent waiting for another agent is not time spent thinking.
check: tests/skills/test_session_cost.py

**A work item's reading holds its orchestrator.** A session pays for its
whole context as `skills/core/SKILL.md` *A document is cut by who opens it
and at which step, so a party opens only what its step needs* states for a
spawn, so a reading of the agents alone leaves out a party of the run. For
each session that spawned a segment of the work item, the reading takes
that session's calls from the first spawn whose input names the work item
to the last call whose input names it, both included, with the context the
session carried at that first spawn. Where a spawn inside that window names
another work item, the reading names that item. No script divides the
window: what share of it is this work item's is the judgment of the session
that writes what the reading says.
check: tests/skills/test_orchestrator_window.py tests/skills/test_session_cost.py

**A run's report is one comparison table.** Tokens are summed over the
transcript given **and** every subagent transcript beneath it, so the total
is the run's rather than the parent's. One table, one shape, for every run: a
report whose shape changes between runs cannot be compared with the run
before it, which is the only thing a cost number is for.
check: tests/skills/test_session_cost.py tests/text/test_a_segment_feeds_the_flow_log.py

**A segment's reading carries the largest context any one of its turns
read.** A turn's context is the input side of its one model call: the
tokens sent fresh, the tokens written to the cache and the tokens read from
it, each message counted once. A resumed agent carries the context of its
earlier turns into its new ones and pays for it as `skills/core/SKILL.md` *A
document is cut by who opens it and at which step, so a party opens only
what its step needs* states, so its largest turn shows how far that cost
grew. It is measured, and it gates nothing: no resume waits on it.
check: tests/skills/test_session_cost.py tests/text/test_a_later_round_resumes_its_agent.py

## What a measurement must survive, and what it must not invent

**A degenerate reading is reported, never divided by.** A paired call whose
request and result share a timestamp has a span of zero, and a transcript can
mix a zone-aware stamp with a naive one. The meter owes a report that
survives both, and it must not invent a percentage for a span of zero.
check: tests/skills/test_session_cost.py

**Two in-range values can make one that is not.** Every site converting a
number for display is enumerated from the module's own source, with
membership decided by running the code rather than by a list of names, and
each one is discharged, by a guard or by an operand that cannot be a derived
number. A list of names goes stale the moment somebody adds a site; an
enumeration from the source cannot.
check: tests/skills/test_session_cost.py

**A reading that was published is still wrong after it is published.**
Correcting a meter does not correct the readings it produced, and re-deriving
them is its own work. What the correcting work item owes is to say which
published numbers are affected, so nobody reasons from them in the meantime.

**A refusal names the cut its row ends at, not the event it went looking
for.** A head row's cut is the first spawn's *start*, so a head call can
outlive its own row's cut and end before any spawn's result, and a refusal
naming the result as the cause would point at a call the transcript does not
contain. A refusal that prints two sums rather than their difference leaves
the reader able to see which of the two is wrong.
check: tests/skills/test_session_cost.py

**A band flags a reading for judgment, and a judgment decides whether
it is worse.** A band is how far a reading may move from the reading it
is compared with and still read as the same. A reading past its band
has moved past the noise its measure carries, and the band says nothing
more: it cannot say whether what the change cost outweighs what the
change bought. A criterion a claim fixes before its run is not a band in this sense:
the pass rules of `evals/README.md` *The behaviour suite* decide whether
one rewritten preload broke the shape of an agent's output, and they
file nothing. A reading past
its band toward more cost is weighed, and the weighing is written
beside the reading: the change that moved it, what that change cost,
what it bought, and the record each stands in. The reading is `worse`
only where the cost outweighs what was bought. The party that writes
the reading writes the weighing: the orchestrator in a release pull
request's body, the settling session in its comment on the
`flow-baseline` issue, and the crafter in the phase record of a work
item that measures the process. An issue follows a reading judged
`worse` so, filed by the orchestrator or the settling session, and
none follows a reading whose only ground is its band. An issue a band
files costs its reader a reading and a close, and the count of `worse`
readings then says less than it seems to.

## Where a reading goes

**A measurement nobody posted is a measurement nobody has.** The session
that ran a work item measures its segments when the run ends and posts what
they say, with the run's table, as one comment on the work item's own pull
request, so no issue is kept open to receive it. The transcript stays on the
machine that ran the segment after the session ends. So before the release
pull request merges, the release posts what no session posted, one work item
at a time, on each work item's pull request. Where no segment transcript on
that machine names a work item, the comment says so. A work item with no
pull request gets no comment and is told so; the instruction is
unconditional prose and the posting is conditional on a place to post to.

Two readings are kept apart because they answer different questions: a work
item's pull request holds what that run cost, and the durable log holds
findings that outlive a version. A repository declares its durable log with
a label on one open issue, since the instruction ships to repositories that
have no such issue at all, and **a repository that never measured and one
that stopped are told apart**, so neither reads as the other's silence. The
durable log carries no milestone, because it is a record kept and not work
to finish (`docs/releasing/issues-and-milestones.md` *A milestone answers
when, and takes three shapes*).
check: tests/text/test_a_segment_feeds_the_flow_log.py

**A release's note carries the readings its pull requests hold.** The
publish workflow reads the comments of each pull request the tag's range
merged, and puts each reading among them that the repository's owner, a
member or a collaborator wrote into the note's last fold, under a link to
the comment; a reading by any other author is left out. Where no pull request
of the release holds one, the note says so. A release's readings are taken
while it is built, after the previous release shipped, so the note that
gathers them is that release's own. A repository whose notes this workflow
does not compose stops at the comment, which stays on its pull request.
check: tests/github/test_release_readings.py

**Posting a run's reading is one command, and the release runs it again for
every work item it ships.**
`agentic cost --work-item <dir> --post --says <path|->` posts on a pull
request of the branch the work item's `routing.md` names: the newest open
one, else the newest merged one, else the newest closed one. It refuses
without `--says`, because the numbers are the script's and what they say is
the session's judgment, and a command that wrote that sentence itself would
be posting one nobody wrote. Every state is answered. A branch with no pull
request, or a `gh` that cannot run, posts nothing and fails nothing; comments
that cannot be read, or a comment that does not land, post nothing and exit
non-zero. With `--label <label>` it posts instead to the one open issue that
label declares, which is how the durable log is reached: a label no issue
has carried posts nothing and fails nothing, and a history with nothing
open, or more than one open issue, is named, posts nothing and exits
non-zero. **It never opens an issue**, because opening one is not a
session's act: two sessions posting at once would both read zero and both
create one. A posted reading opens with the line
`<!-- agentic-cost-reading -->`, which the release note's gathering reads,
and names each segment transcript it was read from, by file name, on a
`# <file name>` line inside its fence. It reads those lines on the
destination's comments and posts the readings of the work item's segments
that no comment names, so the release's run after the run's own comment
posts nothing unless a segment ran after that comment. It finds a segment by
its spawn prompt naming the work item's directory or its branch. A segment
whose prompt names several work items is counted for each, and the reading
names it beside the other work items it names, because which run it belongs
to is a judgment about the prompt and not a match a script reads.
check: tests/skills/test_session_cost.py tests/skills/test_reading_pull.py

**A posted reading carries the orchestrator's block beside its segment
rows.** It carries the block wherever it carries a segment row and never
alone. The block names the session's transcript in its own lines and never
on a `# <file name>` line, the form a posted segment is named in, so no
later run takes a session for a posted segment. A later comment carries the
block over the whole window again, because the window may have grown since
the comment before it.
check: tests/skills/test_session_cost.py tests/skills/test_orchestrator_window.py

**A network write a person or a session starts is a place `README.md`
*What runs on your machine* names, and nothing runs it by itself.** The
plugin's hooks, which `README.md` *What runs on your machine* lists,
reach no network. `--post` writes only when a person or a
session runs it, only through `gh`, and only what it was handed. What
`CONTRIBUTING.md` *The plugin's hooks write nothing outside the
repository* forbids still binds it: nothing sent may carry repository
contents, paths or prompts, so the posted body names the transcript by its
file name and never by its path, and it carries no command text: its
slowest calls are listed by seconds and family alone, because a command
can hold a path, a heredoc's body or a prompt. The repository owner can
overturn this.
check: tests/skills/test_session_cost.py
