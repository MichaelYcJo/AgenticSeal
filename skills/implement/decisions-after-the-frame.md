# implement, a decision made after the frame is committed

The orchestrator opens this file once a decision is made after the frame's
commit, and before it commits a change of its own to a statement the work
item's records hold. `skills/implement/orchestration.md` *Orchestrator: the
order inside a ticket* names it, and that file holds the rest of the order,
the rule on what every row of *Judgments of the run* states among it.

## Orchestrator: a decision made after the frame is committed

**A decision made after the frame is committed stands as a correction row,
and a part of the frame a script reads is rewritten in place.** A crafter
reads the frame and not the issue's comments, so the decision has to stand
where the frame is read. A decision is anything that changes what the frame
says the work is or why: a round finding whose route changes the frame, a
round finding whose fix needs a unit the frame does not name
(`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold*), a round finding located in a frame file, a frame
statement a builder's hand-back names as one HEAD contradicts, a gap of the
frame a builder filled, a handover or a `chosen` row the build could not
keep as stated (each as `skills/implement/SKILL.md` *The frame is judged
before it is built to* has the builder name it), an owner's remark, an
issue comment, a prevention home, a scope a spawn gives beyond a plan row,
or the version move. These are examples of the rule, not a closed list. A
choice a builder took under a `left to the build` row of the frame, and an
answer a builder gave a question that a row of `frame/questions.md` gives
to `the work`, is no decision: the orchestrator sends nothing to the framer
for it, writes no correction row for it, and no sentence of the frame is
rewritten for it. The builder's record of what it took is the phase record,
as `skills/implement/SKILL.md` *The frame is judged before it is built to*
states, and a row whose ground the build found false is a gap, which is a
decision.

The orchestrator first rewrites in place, with `Edit`, each statement of
the decision's fact that stands in a part of the frame a script or a human
output reads: `## Rule changes` and `## Removes` of `frame/design.md`, and
its pact anchor table, which `agentic pact` reads (`docs/layout/the-pact.md`
*The pact anchor*); of `frame/plan.md`, a row of *Phases*, whose Status cell
stays the builder's, *Operational impact*, and the prefix row of
*Judgments of the run*, whose `Judgment` cell opens with `Which prefix the
pull request's title takes:` and which `agentic pr-body` quotes; a row of
`frame/questions.md`; and a keep file, whose lines the
party `skills/verify/SKILL.md` *An absence claim is only as good as the
search behind it* names writes. `agentic pr-body`, `agentic path`,
`agentic pact` and the settle read those parts and no correction row, so
each holds the statement itself after a decision, and the decision has its
correction row too. The orchestrator then writes the decision as a
correction file outside the working tree, in its scratch directory, and
places the decision's row of `frame/plan.md` *Judgments of the run* with
`agentic correct <item> <correction file> [--since <commit>]`, `<item>`
being the work item's directory; it writes no correction row into the
table by hand. A correction row is a row whose `Judgment` cell opens with
the words `Which frame statement this corrects:`, spelt so, and the command
composes it from the file. The file holds one item for each decision, in
the item grammar of `skills/settle/rule-changes.md` *Rule changes*: the
line `- correct`, then the fields `date`, `corrects`, `holds`, `grounds`
and `against`, each once and none empty, one field to a line indented two
spaces, a value continuing on the lines below it indented four. `corrects`
names each frame statement the orchestrator saw that the row corrects, one
to a line: the file's path from the work item's directory in backticks;
for `frame/design.md` and `frame/plan.md`, one space and the whole text of
a level-2 heading the file holds, in italics; then the item, the row or the
handover by its number or its opening words. `holds` states what holds in
their place, whole, so that a reader builds from the cell and opens no old
sentence; where a framer added a `chosen` row or a handover that states it,
`holds` cites that row in place of the statement. A row for a statement
the frame did not hold, such as a gap a builder filled, names the section a
frame states it in. `grounds` and `against` are the row's `Grounds` and
`Judged against` cells, as in every row. The command refuses the row and
writes nothing while a part among `## Rule changes`, `## Removes`,
`## Phases`, `## Operational impact` and `frame/questions.md` that a
`corrects` line names stands as HEAD holds it, and the repair is one of
three: the part is rewritten, where it states the fact; the line is taken
out of `corrects`, where the part does not state the fact; or, where an
earlier commit of the orchestrator's already holds the rewrite, `--since`
names the commit before that one. How each reader of the frame reads the
row is the paragraph opening **A correction row is what the frame
states.** of `skills/implement/SKILL.md` *Document layout*. The
orchestrator rewrites no other sentence of the frame for a decision. A
statement a builder's hand-back names in
`routing.md` is the orchestrator's to repair. It commits the rows, the
rewrites and the repairs before the spawn or the resume that reads them,
and the prompt of that spawn or resume names, as coordinates, the
correction rows committed since the frame's commit. A decision that
changes what a later phase builds rewrites that phase's row of *Phases*
where its cells change, so the phase's spawn reads the rewritten row and
its prompt names the correction row.

**A framer answers a decision only where it leaves a design choice open.**
The orchestrator sends a decision to a fresh framer where more than one
answer meets the words of the finding, the hand-back or the owner, and the
answers differ in a result a person or another program sees, in the cases
that fail, or in what a phase not yet built builds: the test
`skills/implement/agentic-route.md` *Under agentic* gives the `Planning`
row, read for one decision. It also
sends a round finding whose fix needs a unit the frame does not name, as
`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold* states, with the round's other decisions, before
the fix pass, where its paste-ready fix or its grounds show the unit, and
when the fix pass's hand-back names it otherwise. Every other decision is
the orchestrator's correction row alone, a decision the owner made among
them. The version move and a prevention home are the orchestrator's
decisions, because another rule gives each to the orchestrator to decide:
the move by `skills/implement/orchestration.md` *Orchestrator: how the work
is routed*, and the home by the paragraph opening *A problem that recurs
within a run gets a prevention home at once* of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*. Where a crafter builds the work
item that carries the move and its `frame/plan.md` *Operational impact*
does not name it, the
orchestrator rewrites that section with the move, beside its correction
row, before it spawns the last phase, because the crafter reads its version
write there. `skills/implement/fold-and-reframe.md` states what a framer
sent a decision writes, and `skills/core/SKILL.md` *Each agent judges its
own target, independently of the others* the reason the open choice is the
framer's: the framer judges what the work should be. Once the framer has
answered, the orchestrator's correction row names the frame statements the
framer's hand-back names as corrected by its answer, and cites the
`chosen` row or the handover the framer added in place of stating it
again. A statement the framer's hand-back names in `routing.md` or `pr.md`
is the orchestrator's to repair. A statement found in a file the crafter
writes, `gaps.md` or `changelog.md`, goes to a fix pass before the
orchestrator spawns the next round or phase. That fix pass is the
implementer's, and `skills/code-review/orchestration.md` *Orchestrator: a
phase is a fresh crafter, and a fix pass resumes the implementer* defines
the implementer.

**A name is not folded.** A correction after a build or a fix answers what
a later reader stands on, and no name of the code. It answers a frame
statement HEAD contradicts only where the build changed a promise, a row
of *User scenarios & acceptance*; the scope, an item of *Scope*, a row of
`## Removes`, an operation of `## Rule changes`, or a cell of *Phases* or
*Operational impact*; or a handover or a `chosen` row; or where the build
left a gap. A
statement the build contradicts only in the name of a unit of code, an
argument of one, a coordinate or a count of what the build produced, such
as the lines a file came out at or the cases a test file holds, is not
folded, inside one of those
sentences too: it takes no correction row and no rewrite. The exception is
a coordinate a later step reads by its value: the `file:`, `section:` and
`from:` of a `## Rule changes` operation, the coordinate of a `## Removes`
row, and a command of a *Verified by* cell. A frame leaves such names to the build
(`agents/framer.md` *A frame states the plan and leaves the code to the
build*), so no later reader acts on the frame's wording of one: the code
and the builder's record of the difference hold it. The builder writes
that record as `skills/implement/SKILL.md` *A statement HEAD contradicts is
fixed where the builder writes it, and named where it does not* states, and
the crafter's hand-back names the difference as
no statement to fold. Who corrects each other statement, and how, are the
two paragraphs above.

**A commit that changes a statement reaches every statement of the fact.**
The statements a crafter's hand-back names are its reading of a file it
does not write, so the orchestrator reads each file that holds one whole
against HEAD, not only the named line, and writes a correction row for each
statement HEAD contradicts that the paragraph above gives a correction, or
sends it to a framer where it leaves a design choice open. In a section the
frame dates to the commit it read, a statement of the tree takes no
correction row, and a sentence that says what the work does or concludes
takes one like any other sentence; a section that states the tree with no
date gets the date and keeps its text (`skills/implement/SKILL.md`
*Document layout*). Before the orchestrator commits a
change of its own to a statement the work item's records hold, it searches
the work item's directory for every other statement of the fact the
commit changes, by each name and word the fact carries, with
`grep -rn -i -e <word> agentory/threads/<work-item-id>/` and one
`-e <word>` for each of them. The search binds each such commit, whatever
names the statement. A rewrite of a part of the frame a script reads for a
decision, and a repair that a framer's hand-back, a round's finding or the
inspector's verdict names, are examples of such a commit, not a closed
list. A commit that only adds a row or a record changes no statement and
takes no search. A commit that adds correction rows alone is such a
commit. Contract rule 19 asks for each correction
in the commit that makes the change, so the search comes before that
commit. The orchestrator corrects in that commit each place the search
prints that states the fact and that it may change itself: a place in a
record it keeps, and a place the text that gives it the commit lets it
change. That text is the paragraph opening **A decision made after the
frame is committed stands as a correction row** for the rewrite of a part
a script reads, and for a repair or another commit of its own the file
that gives it that commit. Each other such place goes to the
party that keeps its record, and the bullet opening "An `acted-on record`
finding" of `skills/code-review/orchestration.md` *A round's findings go
where their `kind:` line sends them, before the fix pass* names who keeps
each record. The commit's body is the account of the search. It holds
the command as the orchestrator ran it, with its words, even where the
search printed no place the commit leaves. It names each place the
command printed outside `trail/` and `inspection.md` that the commit
leaves unchanged, each with its reason: the place states another fact,
or goes to the party that keeps its record, which the body names. It
names no place the commit changed, which `git show <commit>` shows, a
statement of a phase record that a repair corrects among them. It names
no place under `trail/` or in `inspection.md` that the commit leaves,
since such a place records what a party read or did. A search on words is
a sample, so after the commit the orchestrator reads that commit and each
file of the work item's directory that states the present whole against
HEAD, the second method of contract rule 12; the rows and the rewrites a
framer's answer writes are read by the framer that writes them.

**A fold is a fresh framer's, whether or not the session that framed still
exists.** A fold is the answer of a framer that the paragraph opening **A
framer answers a decision only where it leaves a design choice open.**
sends a decision. The orchestrator spawns a fresh framer for each fold and
resumes none. The spawn prompt hands the framer the decisions and the commit at
which the frame was last written, and names
`skills/implement/fold-and-reframe.md` for the framer to open before it
answers. A resumed framer carries the context its framing left into every
call of the fold, and after a build phase that context is written to the
cache again at the fold's first call, at the price of a cache write.
A fresh framer starts from its definition and reads the frame, which every
fold reads whole by that file, so a resume keeps nothing a fold reads that
the spawn lacks. What the spawn gives up is the framing's reading of the
tree outside the frame. What of that reading a fold needs stands in
`frame/design.md` *Grounding* or `frame/plan.md` *Alternatives considered*,
and a fact a fold needs that stands in neither, the fold reads again from
its coordinates or names as a gap of the frame. The reading of
`skills/implement/frame-reading.md` *The frame is read against the issue at
the spawn* is no fold, and stays one message
to the framer that framed.

**The orchestrator writes its row before it sends a decision, and commits
the fold before the spawn or the resume.** Until a decision stands as a
committed row, the orchestrator keeps one line of its own in `plan.md`
naming the comments to take up, below the title, and deletes that line in
the commit that writes their rows. Before it sends a decision to a framer,
the orchestrator writes the decision, its grounds and the document it
judged against as one row of `frame/plan.md` *Judgments of the run* and
leaves the row uncommitted, so the framer reads the row when it reads
`plan.md` whole, and the settle reads the row. The row for a fold states
the decision as it was sent. Once the framer agrees, with a change or
without, the orchestrator takes out the row it left uncommitted and places
the correction row through `agentic correct`, as the paragraph opening **A
framer answers a decision only where it leaves a design choice open.**
states, with the decision as it was sent in the correction file's
`grounds`, so the row of a fold passes the command's comparison as every
other correction row does. Otherwise the orchestrator changes the row only where
the framer's hand-back, a round's finding or the inspector's verdict names
a defect in it, which it corrects, or where the framer rejects the
decision, as the next paragraph states. It then commits the frame files the
framer changed and its own rows in one commit, before the spawn or the
resume that reads them.

**A decision the framer rejects stands as its judgment, as a proposal left
after the exchange of `skills/implement/frame-reading.md` *The frame is
read against the issue at the spawn* does.** The orchestrator rewrites its
row of *Judgments of the run* to record the rejection and what the
decision's source takes instead, a finding's route or the next spawn's
scope, and quotes the framer's *Alternatives considered* row in the work
item's `pr.md`. A rejected decision corrects no frame statement, so its row
does not open with the correction row's words.
