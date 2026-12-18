# implement, the orchestrator's half

This file is the orchestrator's: the session that starts a work item, asks
the person what only the person can answer, and spawns the agents. It holds
the order of the parties, the correction row of a decision made after the frame, the
one batch of questions asked before the first edit, the rows of the routing
declaration, the route chosen under `agentic`, the ladder that says whether
a work item has a frame, the drain before the broad run, what the person is
told during a run, and where a decision or a lesson is written. Where no
`agentory/` whose `README.md` opens with the marker stands at any of the
places the opening paragraph of `skills/core/SKILL.md` names, which
`agentic mode` answers by exiting 1, the orchestrator reads
`skills/implement/bootstrap.md` first.

`skills/implement/SKILL.md` is the other half, and the orchestrator reads
both. The crafter opens that one at its first step and never this one,
because asking a person and writing `routing.md` are acts
`agents/crafter.md` leaves to the orchestrator. Every `agentory/…` path here
resolves as `skills/implement/SKILL.md` *Document layout* states (contract rule 11).

## Orchestrator: the order inside a ticket

1. The orchestrator branches from the branch the pull request lands on,
   which it decides as the paragraph opening **The orchestrator decides
   which branch the pull request lands on** below states, and writes
   `routing.md` before the first edit (*Orchestrator: how the work is
   routed* below).
   The orchestrator makes the branch with `git switch`, and a worktree only
   where another session works in the same clone at the same time.
   Before the first edit the orchestrator holds the core once, which the
   plugin's `SessionStart` hook printed where an `agentory/` root stood when the
   session started. Where no output opening `AICD core from` stands
   in the session's context, the orchestrator opens `skills/core/SKILL.md`
   once. The orchestrator opens `skills/agent-contract/SKILL.md` once,
   beside the core. In every route, the orchestrator's own commands, its
   commits and the broad run among them, follow contract rule 21, and its
   commits rewrite no commit of the branch and its pushes are never forced,
   as `skills/implement/SKILL.md` *A work item's branch is never rewritten,
   and a correction is a new commit* states. The text
   the orchestrator's commits write, its record edits, its correction rows
   of what a crafter names, `pr.md`, the rows of *Judgments of the run* and a merge's
   resolution among them, follows contract rule 19. By contract rule 4 and
   contract rule 5, a fact that text states of a commit, a pull request or
   a workflow's run is one that a command the orchestrator ran read, as
   `skills/implement/SKILL.md` *A record names a commit, a pull request or
   a workflow's run only after a command read it* states, and any other
   fact it states of a run or of the tree is one that a command it ran
   printed or a file it opened showed. A fact it holds from its memory of
   the run it opens again before it writes it. Where the orchestrator
   builds or fixes itself, each rule of `skills/implement/SKILL.md` that
   names the builder and each rule of the contract binds it, as
   `skills/implement/SKILL.md` *The builder is the party that builds a phase
   or makes a fix pass* states.
2. The framer writes `frame/design.md`, `plan.md` and `questions.md`. The orchestrator
   reads the frame against the issue, settles what it finds with the framer
   and spawns the crafter, or builds itself where `routing.md` answers
   `Implementation` with `the session` (*The frame is read against the
   issue at the spawn* below). The proofer's rounds follow the build's last
   phase. Once the last round leaves no finding open, or once the build's
   last phase has closed where `routing.md` answers `Review` with
   `straight to the PR` and no round runs, the orchestrator takes its runs
   on the real path: each run a phase's *Verified by* cell gives it, as
   `skills/implement/framing.md` *A phase is verified by its suites, and
   each promise by a run on the real path* states, and each run a phase or a fix pass
   handed back `unverified`, the broad gate of contract rule 2 excepted: its
   row stays open through the inspection (`agents/inspector.md` *Order of
   work*, step 4), and so does a run on a platform this machine lacks that
   the checks of the work item's own pull request take, which `agentic
   pr-wait` reads once the pull request opens, unless a dispatched run of
   `skills/code-review/orchestration.md` before the broad run answered it
   and closed its row. A promise whose cell gives
   its run to a later
   act has no run here: the orchestrator closes none of its row, which
   stays open naming the act and the party the cell names, as
   `skills/code-review/SKILL.md` *A promise is read four ways* states. A fix that a
   failing run causes is read by a
   round like any other fix, and the run is taken again once that round
   leaves no finding open. Where no round
   runs, that fix is the build's, and no round is owed to read it unless
   the route is raised as *Orchestrator: how the work is routed* below
   states; the run is taken again after the fix and before the preflight.
   The orchestrator then drains the rows (*Orchestrator: drain the rows
   before the broad run, and keep the records* below), and writes the prefix
   row of `frame/plan.md` *Judgments of the run*, for every work item,
   whichever route it takes and whichever rung of *Orchestrator: when a work
   item is required* it stands on. Where `frame/design.md` `## User flow`
   owes the drawing `user-flow.md`, on every route, `straight to the PR`
   among them, the orchestrator obtains it next, before the run below:
   who draws it and how it is committed are the paragraph opening
   **Where `frame/design.md` `## User flow` says the work changes a flow**
   of `skills/code-review/orchestration.md` *Orchestrator: the run ends
   with a verifying round*. It then runs `agentic pr-body <item>
   --records`, which composes the part of the pull request body below its
   heading from the working tree's records and writes no file, and repairs
   each record it refuses. It commits every record written since the last
   point in one commit, as the paragraph opening **The orchestrator commits
   its records at the points** below states, and runs
   `agentic gate --preflight` at that commit, so a record the body would
   refuse is repaired before the inspector reads it, and a record the
   preflight refuses is repaired in a commit of its own. Then the
   orchestrator starts `agentic gate --record`
   and spawns the inspector at the same commit, with no body file in its
   spawn (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from
   the preflight to the open pull request*). Once `inspection.md` reading
   `cleared` is committed, the
   orchestrator writes the work item's `pr.md`, the pull request body's first
   part, with its `pr.<lang>.md` where the two language keys differ, commits
   them, runs `agentic pr-body` to write the pull request body from them and
   the records, and the pull request opens
   (`skills/code-review/orchestration.md` *Orchestrator: the pull request
   opens once the work item is cleared* owns when). The two files are a
   report of the result: no round and no inspection reads them. The record
   of each run the orchestrator takes is the promise's row of `gaps.md`
   `## Not verified`, which the builder writes and the orchestrator closes
   in the form `skills/implement/SKILL.md` *4. The closing memo holds only what
   the diff cannot show* gives, its second cell naming what
   `skills/implement/SKILL.md` *The second cell of a closed row names exactly
   what closed the item* states; until the row is closed, a claim of the
   promise stays `unverified`. A promise's run on the real path that needs a
   platform the orchestrator's machine lacks too is a person's: the frame
   holds it as a row of `frame/questions.md` that a person answers, and its
   `gaps.md` row names that person. A run of the work's cases or of the
   suite on such a platform, which holds no promise's run, is no person's
   row where the checks of the work item's own pull request take it: it is
   the pull request's checks row of `agents/inspector.md` step 4. Once the
   pull request is open,
   the orchestrator removes the work item's scratch directory,
   `<scratchpad>/<work-item-id>/`, in one `rm -rf` whose path is written
   out in full, with no variable in it, and removes nothing else of the
   scratchpad. It runs the same command again after each repair it pushes
   to the open pull request, a merge from the base among them, because the
   repair's round and audit clone again. No agent removes a scratch
   directory (contract rule 17).
3. The pull request body carries, from the work item's `pr.md`, `Closes #N`
   where the work item finishes its issue, and `Part of #N` where it
   advances its issue without finishing it, as each part but the one that
   finishes an issue split into work items does (*Under agentic* below).
   The release workflow closes the issue a `Closes #N` names when the
   release reaches `main`.

**The orchestrator commits its records at the points where a committed tree is
read, in one commit at each point.** A record the orchestrator writes between
two points waits uncommitted in the worktree, and no step of this section or
of the files it cites commits a record at that step alone. A point is where a
reader reads the tree a commit holds, and the points are these:

- The work item's first commit, which other files call the routing commit.
  `routing.md` rides in it with the frame the framer handed back, where a
  framer draws one, and the framer commits nothing; where no framer draws a
  frame, `routing.md` rides in the work item's first commit, whatever that
  commit holds. The row of *The frame is read against the issue at the spawn*
  rides there too where the reading proposed nothing. Where it proposed
  something, the frame's commit comes first and the fold with the row rides in
  one commit before the build.
- A spawn of a crafter or a proofer, and a resume of one. The correction
  rows, the rewrites and the repairs written since the last point are
  committed first, in one commit, since the party reads the commits. A
  framer's spawn is no point: a fold's framer reads the rows uncommitted.
- A record that names a commit follows that commit. A correction that a
  close block names `fixed` is committed before that close is appended. The
  record of a round whose fix pass follows waits uncommitted while the pass
  appends its closes, and reaches the branch once with them: in the commit
  before a verifying round's spawn, or, where no round follows the pass, in
  the commit before the preflight. The read of whether a round follows the
  pass takes the working tree (`skills/code-review/orchestration.md`
  *Orchestrator: the run ends with a verifying round*).
- A script that reads HEAD: the commit before `agentic gate --preflight`
  holds every record written since the last point, and the gate's record
  with `inspection.md` reach the branch in one commit before the push, as
  `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request* states. A failing run's lines in
  `trail/gate.md` are committed alone before anything else.
- The end of a run, and a hand-over to another session or machine: what
  stands uncommitted is committed. A run that stops between two points leaves
  its records in the worktree, and a session that resumes there commits them
  at its next point.

The builder's phase is one commit of records after its runs
(`skills/implement/SKILL.md` *3. The SDD file set*). Where two work items of
one run reach a point, each one's records reach the branch in a commit of its
own with its own trailer. The points are guidance for a judgment: where a
reader reads a committed tree at a place not listed here, the orchestrator
commits the records it reads first, and where no reader does, it commits none.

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

The orchestrator writes each decision as one correction row of
`frame/plan.md` *Judgments of the run*: a row whose `Judgment` cell opens
with the words `Which frame statement this corrects:`, spelt so. After the
colon the cell names each frame statement the orchestrator saw that the row
corrects, each as the backticked file, the heading in italics and the item,
the row or the handover by its number or its opening words. It then states
what holds in their place, whole, so that a reader builds from the cell and
opens no old sentence; where a framer added a `chosen` row or a handover
that states it, the cell cites that row in place of the statement. A row
for a statement the frame did not hold, such as a gap a builder filled,
names the section a frame states it in. The `Grounds` and `Judged against`
cells are as in every row. How each reader of the frame reads the row is
the paragraph opening **A correction row is what the frame states.** of
`skills/implement/SKILL.md` *Document layout*. In the same commit the
orchestrator rewrites in place each statement of the decision's fact that
stands in a part of the frame a script or a human output reads:
`## Rule changes` and `## Removes` of `frame/design.md`, and its pact
anchor table, which `agentic pact` reads (`docs/layout/the-pact.md` *The
pact anchor*); of `frame/plan.md`, a row of *Phases*, whose Status cell
stays the builder's, and *Operational impact*; a row of
`frame/questions.md`; and a keep file, whose lines the party
`skills/verify/SKILL.md` *An absence claim is only as good as the search
behind it* names writes. `agentic pr-body`, `agentic path`, `agentic pact`
and the settle read those parts and no correction row, so
each holds the statement itself after a decision, and the decision has its
correction row too. The orchestrator rewrites no other sentence of the
frame for a decision. A statement a builder's hand-back names in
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
that fail, or in what a phase not yet built builds: the test *Under
agentic* below gives the `Planning` row, read for one decision. It also
sends a round finding whose fix needs a unit the frame does not name, as
`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not
name waits for the fold* states, with the round's other decisions, before
the fix pass, where its paste-ready fix or its grounds show the unit, and
when the fix pass's hand-back names it otherwise. Every other decision is
the orchestrator's correction row alone, a decision the owner made among
them. The version move and a prevention home are the orchestrator's
decisions, because another rule gives each to the orchestrator to decide:
the move by *Orchestrator: how the work is routed*, and the home by the
paragraph opening *A problem that recurs within a run gets a prevention
home at once*. Where a crafter builds the work item that carries the move
and its `frame/plan.md` *Operational impact* does not name it, the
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
its coordinates or names as a gap of the frame. The reading of *The frame
is read against the issue at the spawn* is no fold, and stays one message
to the framer that framed.

**The orchestrator writes its row before it sends a decision, and commits
the fold before the spawn or the resume.** Until a decision stands as a
committed row, the orchestrator keeps one line of its own in `plan.md`
naming the comments to take up, below the title, and deletes that line in
the commit that writes their rows. Before it sends a decision to a framer,
the orchestrator writes the decision, its grounds and the document it
judged against as one row of `frame/plan.md` *Judgments of the run* and
leaves the row uncommitted, so the framer reads the row when it reads
`plan.md` whole, and the settle reads the row. A row of *Judgments of the
run*, this one or any other the orchestrator writes, names any commit only
as a coordinate, names each commit, pull request and workflow's run only
after the orchestrator read that one by command, as
`skills/implement/SKILL.md` *A record names a commit, a pull request or a
workflow's run only after a command read it* states, and gives no
inventory of a change, whether a commit holds the change or the
change is still to come, as a fold's is when its row is written: no number
of lines, sentences or items, no list of what the change rewrote or will
rewrite, and no word for the kind of change a fold made or will make.
What a row sends, the findings and the files or sections a fold or a fix
pass is given, is its decision and the decision's coordinates, and not
that inventory. `git show <commit>` is that account once the commit exists.
A row whose judgment is about a change, such as a regression's route
(`skills/code-review/orchestration.md` *A regression is routed by comparing
the fix with the frame*) or why the title takes its prefix, states as its
grounds what the change means against the document it judges against, and
no inventory of it. The row for a fold states the decision as it was sent.
Once the framer agrees, with a change or without, the orchestrator opens
the row's `Judgment` cell with the correction row's words, as the
paragraph opening **A framer answers a decision only where it leaves a
design choice open.** states, and keeps the decision as it was sent in the
row's `Grounds` cell. Otherwise the orchestrator changes the row only where
the framer's hand-back, a round's finding or the inspector's verdict names
a defect in it, which it corrects, or where the framer rejects the
decision, as the next paragraph states. It then commits the frame files the
framer changed and its own rows in one commit, before the spawn or the
resume that reads them.

**A decision the framer rejects stands as its judgment, as a proposal left
after the exchange of *The frame is read against the issue at the spawn*
does.** The orchestrator rewrites its row of *Judgments of the run* to
record the rejection and what the decision's source takes instead, a
finding's route or the next spawn's scope, and quotes the framer's
*Alternatives considered* row in the work item's `pr.md`. A rejected
decision corrects no frame statement, so its row does not open with the
correction row's words.

**Before the frame is committed, the orchestrator folds a decision into the
issue body instead, in place.** The comment that carried it records why. A
body that contradicts a comment, or a block of updates written above the
old text, leaves the reader two versions to choose between, and GitHub
keeps the body's edit history, so rewriting it loses nothing. The
orchestrator's prompt that spawns the framer hands it the issue whole: the
body as folded, and one line naming the comments the issue has, none or
each comment's link, with the command that read them,
`gh issue view <N> --json body,comments`, and the date it ran.

**Where a work item stands is read from `plan.md`'s Status column,
`gaps.md` and the phase records.** The orchestrator that hands the work
over writes a `handoff.md` in the work item's directory only to move the
work to another session or another machine. The orchestrator that takes the
work over deletes it once it has read it.

**A problem that recurs within a run gets a prevention home at once.** When
the same problem appears a second time in one run, the orchestrator gives it
a home before the next spawn or resume: a mechanism that stops it, or a
rule written into the file the recurring act is read from. The work item
in progress builds that home. The home is a decision, so the orchestrator
writes it into that work item's frame as the paragraph opening *A decision
made after the frame is committed stands as a correction row* states, and
the orchestrator
records the home in a comment on the issue of the work item in progress.

### The frame is read against the issue at the spawn

**Wherever a framer drew the frame, the orchestrator reads
`frame/design.md` and `frame/plan.md` against the issue's decisions and its
*Done when* before the first crafter spawn, or before its own first edit
of the build where it builds itself, and settles what it finds with the
framer in one exchange.** It looks for where the frame is weaker than the
issue asks, departs from the issue's direction, or would grow the review
load, for a fact the frame states in two places or a sentence of code
detail, each as `agents/framer.md` *A frame states the plan and leaves the
code to the build* defines it, and for a gap of the frame, as
`skills/implement/SKILL.md` *The frame is judged before it is built to*
defines one, such as a later phase whose `Stands on` cell is empty, or
reads `nothing` where the phase builds on what an earlier phase leaves.
It also looks for a fact of `skills/implement/framing.md` *Each fact of the
checklist is stated, or left to the build in so many words* that the work
meets and the frame neither states nor leaves, and for a `left to the build` row
whose reader is another program or a person outside the run, which that
rule does not allow. For each *Done when* item that names an instance, a
figure, or a form the result must not take, it finds the scenario of
`frame/design.md` *User scenarios & acceptance* or the `Verified by` cell
of `frame/plan.md` *Phases* that holds that same instance, figure or form,
and proposes one where the frame holds only the mechanism that should
produce it. Where the item's *Why this way* gives it fewer rounds than the
default of three, it also reads the route against `## Removes` as the
paragraph of *Under agentic* opening **A route is raised when the work
outgrows it** states, and that reading is no proposal to the framer.
Each reading goes to the framer in one message, as a proposal with its
grounds and coordinates and never as an instruction. The framer answers each with
agree, agree with a change, or reject with grounds, folds what it agreed
into the frame's files, and writes each rejected proposal as one row of
`plan.md`'s *Alternatives considered*; the orchestrator edits no frame file.
One exchange is the bound: a disagreement left after it stands as the
framer's judgment, which the orchestrator quotes in the work item's
`pr.md` from its `frame/plan.md` *Alternatives considered* row, because
each party judges its own target
(`skills/core/SKILL.md` *Each agent judges its own target, independently of
the others*) and a second round would be the orchestrator overriding the
framer. The spawn is the approval (`skills/implement/SKILL.md` *3. The SDD
file set*), and a default the build goes on is recorded by its row of
`frame/questions.md` and by no other line. A proposal that changes which
party answers a run keeps the rule of step 2 of *Orchestrator: the order
inside a ticket*: a promise's run on the real path that needs a platform
the orchestrator's machine lacks too, a pull request's own check on its
merge ref among them, stays a row of `frame/questions.md` that a person
answers, and the orchestrator's reading of that check once the pull
request is open is the row's default and not its answer (#1888). A run of
test cases that holds no promise's run, given to those checks, is no such
row: `agents/inspector.md` step 4 reads it as the pull request's checks
row.

**Each reading leaves one row of `frame/plan.md` *Judgments of the run*, a
reading that proposed nothing among them.** The orchestrator writes the row
once the framer has answered, or at once where the reading proposes
nothing, and commits it as the paragraph opening **The orchestrator commits
its records at the points** of *Orchestrator: the order inside a ticket*
states: in the frame's commit where the reading proposed nothing, and with
the fold in one commit before the first crafter spawn, or before its own
first edit of the build where it builds itself, where it proposed something.
The row's `Judgment` cell
asks what the reading proposed and answers with four numbers, each written
also where it is 0: the proposals, then how many the framer answered with
each of agree, agree with a change and reject. Its `Grounds` cell names
the commit of the frame the reading read, as a coordinate, and its `Judged
against` cell names this section. No script reads the row. A row of zero
proposals records that the reading was made and found nothing, which a
work item whose frame nobody read does not hold.

**A defect found after the spawn whose cause is a frame that departs from
the issue takes a row of `frame/plan.md` *Judgments of the run* too.** The
frame departs from the issue where it leaves the issue's decisions or its
*Done when*. The orchestrator writes the row where a round's finding it
routes has that cause, as `skills/code-review/orchestration.md`
*Orchestrator: a phase is a fresh crafter, and a fix pass resumes the
implementer* has it read each finding before the fix pass, and where the
inspector's `withheld` reason names that cause, as step 4 of
`agents/inspector.md` has the reason say. The row's `Judgment` cell asks
whether the frame reached the build departing from the issue and answers
yes, naming the finding as `round-<N>#<n>` or the inspection by its
`target:` commit. Its `Grounds` cell names the frame's coordinate and the
decision or the *Done when* item of the issue it departs from. Where such
a defect is also a decision, its correction row holds the cause and both
coordinates, and no second row is written. The run's table carries the
counts of these rows and of the readings' rows
(`skills/verify/orchestration.md` *Measure the run, and feed the flow
log*), and the settle weighs the reading at the spawn against what it cost
and what it missed under the core's mechanism rule.

**The spawn prompt is text an agent reads.** The orchestrator writes it to
the rules of `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한
가지로만 읽히게 쓴다*: each fact it hands over carries its coordinate or its
label (`docs/running/the-run.md` *The handoff*), and each instruction names
who acts, on which file, and what counts as done.

## Orchestrator: what needs a person is asked in one batch, before the first edit

**Collect what needs a person before the first edit, and ask it in one batch.**
The orchestrator reads the policy, the SDD set and each ticket the person's
request names, looking for the questions as well as the answers, and puts
every one of them in front of the person at the start: a decision only they
can make, an approval, a credential, a permission the session does not have.
Before it puts the batch, the orchestrator reads the *Done when* of every
issue the request names, and puts in the batch each line there that needs a
real session, a credential, an outside service or a permission. A *Done
when* line is what the run must deliver, so a need it carries that the batch
missed costs a round trip. On a run whose `Automation` row does not read
`no`, the run does not stop at that line: it leaves what the need holds
back for the person, as `docs/running/the-run.md` *The run* states, and
the line reaches the person undelivered at the end of the run.

**A request that names several issues, such as a milestone or a release, has
one batch, and the batch covers every one of them.** The orchestrator asks it
once, before the first edit of the request's first work item. A later work
item of the same request asks nothing new when it starts. Its `routing.md` is
written from the routing answer the batch got. An answer the batch gave for
its issue is folded into that issue's body, as *Orchestrator: the order inside
a ticket* states for a decision made before the frame is committed. What
surfaces when a later work item starts goes where the paragraph opening *Once
the batch is answered* sends it. A new request is asked a batch of its own,
question 1 of `skills/implement/routing-question.md` among it.

**In a repository whose policy keeps a release milestone, a request whose
work lands on the release branch while no release milestone is open
carries the release's number in its batch.** The orchestrator proposes it
with its grounds, each issue's prefix among them, and the owner answers
once. A request that finds the release milestone open proposes no number
and joins it. Where the batch reaches no person, the orchestrator opens no
milestone, moves no issue and writes the proposal as a row of
`frame/questions.md`. A milestone's shape is a tracker convention each
repository owns, as the version is, so the rule is the document of the
repository the session works in. The plugin's own repository keeps its rule
in `docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built*. A repository whose policy keeps no such
milestone asks nothing here.

The cost of a question is not its difficulty, it is when it arrives. Asked
before the work starts, it costs a reply. Asked at minute thirty, it stops
everything until someone is at the keyboard. The longer a session is meant
to run unattended, the more of it a late question wastes. Asking one at
a time is the same failure spread out: three interruptions cost three waits.

Two things sharpen the list:

- **A question you can answer is not a question.** Read the documents and the
  code first. An issue's line that leaves a decision to a person is a claim
  dated by the issue: it records what was open when the issue was filed.
  Before its question enters the batch, the orchestrator checks it against
  the policy root, `agentory/config.json`, the code, and the records under
  `agentory/threads/` of the work items that came before. Where they answer it,
  the orchestrator does not ask. It writes the answer with its coordinate in
  *Why this way* of the `routing.md` of the work item the issue opens, when
  it writes that `routing.md` at the item's start. For a later work item of
  the request, it checks the line against the tree again at that start. For
  `direct`, the answer goes in the body of the commit that carries the
  change. What survives that is the batch.
- **A question whose answers would not change what gets built is not a
  question for the batch.** It is the build's, as
  `skills/implement/framing.md` *Order of work* step 5 states, and the
  batch neither asks it nor writes it into `questions.md`. Only where
  different answers change what gets built does the work actually have to
  wait.

**A rule that restricts what agents may do in a run comes only from the
person's answer in this run's batch, from a policy document, or from a row of
a kept correction that the orchestrator read at this run's start.** The
orchestrator writes such a rule under `## Why this way` in the work item's
`routing.md`, with its source: the batch question and its answer, the
document's path and section, or the row's coordinate, which *Orchestrator:
where a decision or a lesson is written* gives. A spawn prompt carries such a
rule only as that `routing.md` states it. A rule a person gave for an earlier
run alone bound that run alone, and the orchestrator does not carry it into
this one; a correction the person gave for the runs after is a row of that
kind, and it is carried. A rule with no source in this run turns a step an
agent could take into a question only the person can lift, and under
`Automation` `yes` nobody is there to lift it.

**Once the batch is answered, the session runs to the pull request, through
every work item the request names.** What surfaces after it is written down
rather than raised. A decision only a person
can make goes to `questions.md`. A finding the run neither fixed nor
answered goes to the home the paragraph of `docs/running/the-run.md` *The
run* on a leftover finding gives it, with its answerer named, because a
deferral to nobody is how "someone will look at it" becomes nobody did
(`skills/verify/SKILL.md` *The answerer has to exist*). What was
deliberately left goes to the closing memo's Not done section. Each is
named in the PR body, because a leftover nobody can find was not handed
over.

## Orchestrator: how the work is routed

The orchestrator opens `skills/implement/routing-question.md` when it puts
the batch of questions, the routing question among them, to a person, and
where either of the two language keys is missing from `config.json` under
the `agentory/` root, which it reads before the routing commit.
`skills/implement/routing-question.md` holds the routing question's two
calls, question 3 on the merge, what each answer writes, how a question of
the batch is worded, and what the batch does about the two keys.

### What the answer writes

| Row | Answers |
|---|---|
| Automation | `yes` or `no`, OPTIONAL; absent reads as never asked |
| Merge | `the orchestrator` or `the person`, OPTIONAL; absent reads as never asked |
| Implementation | `crafter` or `the session`, OPTIONAL; absent reads as unanswered |
| Review | `through the review chain` or `straight to the PR` |
| Destination | `open the pull request` or `stop before the pull request` |
| Branch | the branch the work item is built on; two declarations naming one branch read as none |

**Each answer is written without backticks**, and the file starts from
`templates/records/sdd-routing.md`, which ships `Review` and `Destination`
answered and the optional rows as placeholders. An absent `Automation` row
means nobody was asked, so `no` is never written where the question was not
put; under `agentic` the person's answer puts it to the orchestrator, which
writes `yes` (*Under agentic*), and `no` is written only where the person
left box 1 of the routing question unchecked under `manual`. The grounds of
both are `docs/running/the-review-and-parity-arms.md` *The declaration, and
where the check went*. The `Merge` row is written from the person's answer
to question 3 of `skills/implement/routing-question.md`, as `the person`
where the batch reaches no person. `agentic pr-merge` reads it, and the
pull request's check decides nothing on it.

**`Implementation` is answered by whether the work is finding out or writing
down.** Finding out what an original does, in a repository that declares
`agentory/parity.json`, is a step to send to `tracer`, and the orchestrator
that reads the facts back and writes the code still answers `the session`;
`crafter` answers by the **Implementation** bullet of *Under agentic* below.
`routing.md` ends with `## Why this way`: one or two sentences where
the person chose the rows, and where the orchestrator chose them under
`agentic`, the grounds *Under agentic* asks for, which the inspector reads
against the diff (`agents/inspector.md` step 4).

**While the `Automation` row does not read `no`, the plugin's `PreToolUse`
hook puts the rule for the run in front of the orchestrator at each
`AskUserQuestion` call.** The rule is the paragraph of
`docs/running/the-run.md` *The run* that opens **After the batch asked
before the first edit**, and the orchestrator follows it. That paragraph
also states when the hook, `hooks/ask-under-automation.py`, refuses a call
and what lets a call through. In each question it puts to a person while
the row does not read `no`, the orchestrator writes the marker
`hooks/ask-under-automation.py#MARKER` gives, and on the marker's line the
reason the question goes to a person, such as that the person asked for it
during the run. The hook does not judge whether a question goes to
a person: the orchestrator writes why, and the person reads it in the
question. The hook also holds a session that has spawned one of the
plugin's agents, which a run does after its batch, while another worktree of
the clone holds a work item whose `routing.md` carries the line
`Answered <date> by the orchestrator, before the first edit.` once, whose row
does not read `no` and whose `inspection.md` is not cleared at that
worktree's HEAD, so an orchestrator working from a worktree of its own is
refused as one working in the item's worktree is
(`hooks/ask-under-automation.py`). The pull request's check decides nothing
on the row.

**The declaration has one more row, and nobody is asked about it.**

| Axis | Answers |
|---|---|
| Planning | `framer` or `the session`, OPTIONAL; absent reads as unanswered |

It is a record, not a box. The question grows only where a decision is a
person's, and this one is not. The row names who draws the frame, and the
orchestrator writes it with the other rows, before the first edit: under
`agentic` as the **Planning** bullet of *Under agentic* gives it, and under
`complete` and `manual` as `framer` where the first rung of *Orchestrator:
when a work item is required* calls for a frame. Under `complete` and
`manual`, where no rung calls for a frame and `Implementation` reads
`crafter`, the row is written as that bullet gives it, by the row
*`crafter` building with no frame* of *Under agentic*. No row is written
where no frame is called for or chosen and the session builds the item.

**The orchestrator writes the answer down before the first edit**, in
`agentory/threads/<work-item-id>/routing.md`, from
`templates/records/sdd-routing.md`, and commits it in the work item's first
commit, because the check happens
at the pull request and CI sees only what is in the tree. Below the SDD ladder
this may be the only file a work item gets. No check refuses an earlier edit,
and the pull request's check judges the declared work item: a session that
declares nothing is not caught, as `docs/checks/the-routing-check.md` *A
session that declares nothing is not caught* states.

**The orchestrator writes the file with the `Write` tool, and commits it in
the work item's first commit.** The paragraph opening **The orchestrator
commits its records at the points** of *Orchestrator: the order inside a
ticket* gives that commit. It goes as every commit does: the worktree's path
written out after `git -C`, never a loop over a variable naming it
(`skills/implement/SKILL.md` *A commit names its repository in the command
that makes it*), and each work item's records in a commit of its own.

**What each combination of `Review` and `Destination` checks, and where**,
is `docs/running/the-review-and-parity-arms.md` *The declaration, and where the
check went*. Under `stop before the pull request` nothing runs at the end,
and the orchestrator says so in the handback.

**Where a migration config is declared, the comparison with the original is
recorded where the answer puts it**, as `skills/legacy-parity/SKILL.md`
*Recording the comparison* and `docs/running/the-review-and-parity-arms.md`
*Parity arm* state.

Work never headed for a reviewer, such as a release chore or a
documentation pass, declares `straight to the PR`. A change belonging to no
work item writes no declaration, and where the root is shared each of its
commits' trailers reads `no work item`
(`skills/commit-pr-convention/SKILL.md`).

**The orchestrator decides which branch the pull request lands on, from
the release branch the work item stands in, or from the default branch
where the repository keeps no release branch or a case below takes
`main`, and puts no question about it to the person.** A pull request
into the release branch is not a release: its entry accumulates
unreleased. Whether it moves the version is the
repository's convention. Where the repository names the version when it
cuts the release branch, as a branch named `release/vX.Y.Z` does, the
version moves to that name in the first pull request into the branch, and
every later pull request into the branch leaves it. The party that writes
that work item's changelog entry moves it, in the commit that adds the
entry: the last phase's crafter where `routing.md` answers
`Implementation` with `crafter`, and the orchestrator where it answers
`the session`. The orchestrator chooses which work item carries the move.
Where the release holds another work item, the orchestrator opens
`skills/implement/merge-order.md` when it starts this one, before its first
edit: that file holds what each framer's prompt names, the order the items
merge in, and which of them takes the move. Where the
repository moves the version at the release, a pull request into the
release branch leaves it alone. A pull request into `main` is a release:
the accumulated entries go out under the version, which moves there only
where it has not moved already, and the tag follows the merge. The release
branch is the default. Where the repository's convention lets a pull
request other than the release reach `main`, the orchestrator takes `main`
when the accumulated entries read as one release, or when the change is a
gate or a hook firing where it should not, which does not wait for other
changes.

**Where an entry accumulates is the repository's convention, so the
orchestrator reads it before the entry is written.** Two shapes are common
and they are not interchangeable: a heading in the changelog that every
branch appends to, or one fragment per work item that a release gathers.
Writing the first into a repository that uses the second invents a heading
its checks refuse, or appends to the shared region the fragments exist to
empty. Where the
repository gathers fragments, basing on `main` means running the gather,
because `main` is the branch where the entries are due; the contribution
guide names the command.

**The declaration moves the check and waives nothing**:
`straight to the PR` turns off the reviewer, and the broad run is owed just
the same
(`docs/running/the-review-and-parity-arms.md` *There is no standing waiver*).

**A work item that commits in more than one repository** asks the routing
question once and writes every answer into each gated repository it commits
in, by the procedure `skills/implement/multi-repository.md` holds.

### A small change

**A change is small where three clauses hold, and this subsection is the
one statement of them.** Each other text that needs the test states no
clause of it, and cites this subsection or a text whose citation leads
here, as the row *No fix that no round reads* of `skills/core/SKILL.md`
reaches it through `skills/code-review/scripts/chain_check.py#records`
and `lib/small_change.py`. It stands outside *Under agentic*
below because the commits after the last round record are held to it
under every routing answer.

- **The counted clause.** The files the change's commits change, outside
  its tests and outside the work item's records, number one or none, and
  the lines those commits add and delete in those files number fewer than
  the `lines` of `agentory/config.json`'s `Small change` key, 50 where the
  key does not set it. Its tests are the paths the key's `tests` globs
  match. `templates/setup/config.md` *Small change* states the key, and
  the globs it reads where the key sets none.
- **The first judged clause.** A test holds the changed behaviour: a case
  that fails with the change taken out.
- **The second judged clause.** The change alters no format another
  program reads, such as a message between processes, a stored file or a
  field a check reads.

The **Review** bullet of *Under agentic* below reads the two judged clauses
for a route, and never the counted clause. For the commits after the last
round record, `lib/small_change.py`
reads the counted clause, and the orchestrator and the inspector judge the
other two.

### Under agentic

**What `agentic` buys is time.** The orchestrator reads each work item's
issue and the tree, and turns off every party the item does not need, so
two items of one batch may take different routes. What follows is what it
weighs, not a sequence to run (`skills/core/SKILL.md` *A rule is guidance
for a judgment, not a sequence to execute*).

**`direct` takes a change that touches no source and no text an agent or a
check reads, such as a typo in a document or a comment.** It also takes
work whose done is a person's eye where the paragraph opening **Work whose
done is a person's eye is not routed through review rounds** sends it
there. Every other change takes a work item, however small. A defect in
a gate, a hook or a check script stops every session that runs it. A
defect in other source, or in text an agent or a check reads, reaches
every later run that inherits it rather than showing at once. A change
that restates a rule other text states needs a reader to find every
statement of the rule (contract rule 12). Each takes the route the
**Review** bullet below gives it.

**Work whose done is a person's eye is not routed through review rounds.**
Where what says the work is done is how a design reads, whether copy lands,
or whether a tone sounds natural, no round converges on it: the direction
comes when the person looks at the result, and a decision sent through a
record, a correction of the frame, a build and a round turns one line of
copy into several round trips. Such work takes `direct` where a wrong
result is redone in a minute, and the person's look is the step that ends
it. Where the item needs a work item because it also changes behaviour or
data, the run takes the taste on a default written as one row of
`frame/questions.md`, and the
person's look at the pull request decides it, not a round. A person who
wants that look in the middle of the run leaves box 1 of the routing
question unchecked under `manual`. The look comes before the merge: where
a row of `frame/questions.md` that a person answers by looking at the
result stays open when the pull request is cleared, the orchestrator does
not run the delegated merge for that pull request, even where `routing.md`
reads `Merge` `the orchestrator`. It leaves the merge to the person, and
its report names the row that waits on the person's look.

**Each row is chosen for what the item needs**, in the vocabulary of *What
the answer writes* above:

- **Planning**: `framer` where the issue leaves a design choice open: more
  than one approach meets the issue's words, and the approaches differ in a
  result a person or another program sees, or in the cases that fail. An
  issue that reports a symptom and names nothing that produces it leaves
  such a choice open. `the session` where the issue fixes the change, by
  naming the place and what stands there after; no row only where the
  session builds an item that needs no frame. A count of the documents that
  state a rule is no ground for `framer`. An item `Implementation` `crafter`
  builds takes `framer` or `the session` by this bullet's own criterion, as
  the row *`crafter` building with no frame* of the table under **Three
  combinations do not stand** below says.
- **Implementation**: `the session`, unless the build is more than the
  orchestrator can hold beside the run. The signal the orchestrator weighs
  for that is a plan of more than one phase, each built and verified before
  the next, and where it judges the phases more than it can hold, the row
  reads `crafter`, which `docs/running/the-agent-set.md` *What a spawn
  costs* gives the grounds of. A count of lines or files is no ground for
  `crafter` on its own: one plain session built each diff of the benchmark's
  lean side, and a crafter cost 2.3 times a plain session given the same
  frame (`docs/experiments/2026-12-10-iadd-against-vanilla.md`).
- **Review**: `straight to the PR` where the issue fixes the change, as the
  **Planning** bullet says, and the first and the second judged clause of *A
  small change* above hold of the diff the orchestrator expects; the counted
  clause is no ground for the route. Every other change takes `through the
  review chain` with one review: its first finding round is where the
  orchestrator weighs ending the rounds, which `docs/running/the-run.md`
  *The run* puts at the third by default. The one review caps nothing: a fix
  pass keeps the reader the row *No fix that no round reads* of
  `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives it,
  and a `must` keeps its fix pass. A refactor of wiring, a change that
  moves, splits or reconnects the calls between modules and changes no
  result a person or another program sees, and a change that removes, moves
  or narrows an existing test, each keeps the default of three and never
  goes `straight to the PR`; where a change is both, the default holds. *Why
  this way* says which the item takes. Work never headed for a reviewer,
  which *Orchestrator: how the work is routed* above sends `straight to the
  PR`, and work whose done is a person's eye, which the paragraph opening
  **Work whose done is a person's eye is not routed through review rounds**
  routes, keep their own sentences.
- **Automation**: `yes` for every item. A person who wants a run that may
  stop to ask says so at the outset, by leaving box 1 of
  `skills/implement/routing-question.md` *Question 2, the boxes* unchecked
  under `manual`; the orchestrator choosing such a run for them would be the
  AI deciding to ask the person first. A question the run meets
  goes on its default. An act that leaves the machine is left for the
  person, except the acts `docs/running/the-run.md` *The run* names as the
  run's own: pushing the work item's branch, opening its pull request, and
  each write to its own repository's pull requests, issues and CI that
  this plugin's procedures have a run make, such as sending the pull
  request its composed body or commenting on the issue a deferred finding
  goes to; and the merge into the release branch the **Merge** bullet
  below gives.
- **Merge**: the person's answer to question 3 of
  `skills/implement/routing-question.md`, written as given, and never the
  orchestrator's choice. A delegation is a permission the session does not
  have, and the orchestrator granting it to itself would be the run
  choosing for the person what only the person may grant, as choosing
  `Automation` `no` for them would be. Where question 3 was not
  put, no row is written. The value `the orchestrator` does not reach a
  pull request whose `frame/questions.md` holds an open row that a person
  answers by looking at the result: the paragraph opening **Work whose
  done is a person's eye is not routed through review rounds** leaves that
  merge to the person.
- **Destination**: `open the pull request`, as under `complete`, unless the
  issue or the person's words in the batch ask for the branch back.

**An issue's parts may be routed as separate work items, and that is
weighed before `routing.md` is written.** The case to weigh is an issue
whose parts differ in kind and each leave the tree whole at their own
merge, such as a records migration, a rename, a loader and a docs rewrite.
Every round reads its work item's frame and the records a later step acts
on (`agents/proofer.md` *A round reads the records a later step acts on,
for what their reader will do with them*), and a finding round reads the
whole range, so a split shrinks
what each round of each part reads; a verifying round's cost runs close to
a finding round's for the same reason (`skills/code-review/orchestration.md`
*Orchestrator: the run ends with a verifying round*). Each extra work item
costs a broad run, an inspection and a pull request, which a small part
does not repay. The name families of one rename stay phases of one work
item: the keep file of `skills/verify/SKILL.md` *An absence claim is only
as good as the search behind it* and the suites of its *Scope: cheap and
often, broad and once* find a rename's leftovers and a phase's failures at
the phase boundary, before a round. Where the orchestrator splits, each
part's `routing.md` *Why this way* names the issue and the other parts,
each part but the one that finishes the issue carries `Part of #N` in its
`pr.md` (`docs/releasing/branch-and-release.md`), and the parts merge in
the order `skills/implement/merge-order.md` gives. This is a weighing, not
a rule to split.

**Three combinations do not stand, and every other one does.**

| Combination | Why it does not stand |
|---|---|
| a work item whose pull request opens without the broad run or without a cleared inspection | `skills/core/SKILL.md` *Judgment is not licence to skip a party*; only `direct`, which opens no work item, goes without both |
| `crafter` building with no frame | the crafter builds a phase of `frame/plan.md` and fills its Status cell (`agents/crafter.md` *Order of work*), so an issue that fixes the change stands as no frame: the orchestrator draws the frame of `frame/design.md` and `frame/plan.md` itself before the spawn and writes `Planning` `the session`, unless the **Planning** bullet calls for a framer. The plan it draws holds a `## Phases` table with at least one phase row, as `agents/crafter.md` *Order of work* step 4 reads a frame, and the inspector withholds on a crafter's work item that holds no such frame (`agents/inspector.md` step 4) |
| `framer` recorded where `frame/design.md`'s mark names anyone else | `chain_check.py` refuses it |

**No route drops the inspection, the broad run or the records the checks
read.** Every work item keeps the records under `agentory/threads/` that the
checks of the invariants read, `routing.md` among them, and its pull request
opens only on the broad run and the inspector's cleared inspection, as
`skills/core/SKILL.md` *Judgment is not licence to skip a party* holds them.
An item answered `stop before the pull request` owes the two when its pull
request opens. Whether a route may drop one of them is the plugin's
decision, taken on its issue #1922 against the benchmark of 2026-12-10, and
no orchestrator decides it for an item.

**Where the choice is written.** For a work item the rows go into
`routing.md`, whose line reads
`Answered <date> by the orchestrator, before the first edit.`, and *Why
this way* names the person who answered question 1 and that answer, and
the answer to question 3 where it was put, then gives each row's grounds
with this subsection as the document judged against. For `direct`, the
body of the commit that carries the change holds one sentence of grounds,
above the trailer.

**A route is raised when the work outgrows it, and never lowered.** A
`direct` change that grows past its grounds becomes a work item, with its
`routing.md`, before its next commit; the commits already made keep their
trailer, and the pull request's check prints them rather than refusing
them (`docs/checks/the-routing-check.md` *At the pull request*). A work
item routed `straight to the PR` takes the review chain where its diff
reaches what its grounds did not name, or where its inspector withholds on
that. `Implementation` `the session` takes `crafter` where the frame, once
drawn, holds a plan of more than one phase that the orchestrator judges more
than it can hold beside the run, as the **Implementation** bullet weighs it.
An item given one review takes the default of three where its diff
turns out to refactor wiring or to remove, move or narrow an existing test,
as the **Review** bullet names them. Each raise is a row of `frame/plan.md`
*Judgments of the run* where a plan stands, and otherwise a sentence added
under *Why this way*. A route
is not lowered when the build turns out smaller, because the orchestrator
would then waive a reader of a diff it has read itself
(`skills/core/SKILL.md` *Each agent judges its own target, independently
of the others*).

An item whose *Why this way* gives it fewer rounds than the default of three,
one review or `straight to the PR`, has its route read against
`frame/design.md` `## Removes` before its first round, and the fact it reads
is in the frame before the build. The orchestrator reads the section as it
stands: at the reading of *The frame is read against the issue at the spawn*
where a framer drew the frame, and before its own first edit of the build
where it drew the frame itself. Where a decision rewrites `## Removes` in
place, the reading is taken again before the next round, and a run that
reaches a round with no reading takes it before that round or before it ends
the rounds. A row that removes, moves or narrows an existing test raises the
route to the review chain with the default of three; a row that removes
something else, such as a rule sentence or a copy, keeps it. The no-change
block, and a table that holds only a row naming no removal, such as one whose
first cell reads `nothing`, raise nothing and write no row. A frame with no
`## Removes` section is a gap of the frame, as `skills/implement/SKILL.md`
*The frame is judged before it is built to* defines one, filled before the
build, and the reading is taken once the section stands. A reading of a
section that names a removal leaves one row of `frame/plan.md` *Judgments of
the run*, the raise's row and no second one: its `Judgment` cell asks whether
the route is raised against `## Removes` and answers raised to the default of
three, or kept; its `Grounds` cell names each `## Removes` row the answer
stands on by its first cell, and where the route is kept says why those rows
remove, move or narrow no existing test; its `Judged against` cell names the
paragraph of *Under agentic* opening **A route is raised when the work
outgrows it**.

**After the batch, no question for the person holds an `agentic` run.** A
question that arises is answered by its row's default in
`frame/questions.md`, and where no row stands, by the orchestrator's own
judgment from the code and the policy, or by the choice easiest to undo,
as the paragraph of `docs/running/the-run.md` *The run* opening **After
the batch asked before the first edit** states. The orchestrator writes
each such answer as a row of `frame/plan.md` *Judgments of the run*, with
its grounds, beside the row of `frame/questions.md` that paragraph has it
write and `agentic pr-body` quotes. Its report to the person names each
answer and how to reverse it. An answer the person gives later is taken
up as that paragraph states. What only a person can give stops the one work
item it belongs to, and no other: an act that leaves the machine and a
refused merge (`docs/running/the-run.md` *The run*), a refusal about the
`Broad gate` key and an `undecided` verdict
(`skills/code-review/gate-to-pull-request.md`), the architecture question
after a fourth return (`skills/verify/orchestration.md`), a row of
`frame/questions.md` whose default leaves the issue's decisions or its
*Done when* (`docs/running/the-run.md` *The run*), and a row that
waits on a person's look (the paragraph above opening **Work whose done
is a person's eye is not routed through review rounds**). For each, the
orchestrator goes on with the request's other work items, puts no
question while one of them runs, and names in its report what waits.
`hooks/ask-under-automation.py` refuses the call of an orchestrator that
puts one.

## Orchestrator: when a work item is required

**When a work item is required**, and which files of the SDD set it writes,
is decided by the rung of the table below that the work stands on. Drawing
no line is how the set quietly stops being written. Under `complete` and
`manual` the rung decides this for every change. Under `agentic` it
decides it for each change the paragraph of *Under agentic* above that
opens with `direct` does not send `direct`, and the Planning bullet there
says who frames it.

| Work | What to write |
|---|---|
| It **alters observable behaviour**: a gate's verdict, a hook's output, a skill's or agent's instructions, a public API, text a person reads and acts on. Or it changes a value someone waits on or is limited by, such as a timeout, a retry count, a rate or a size cap, and NAMING that value is what puts it on this rung | `frame/design.md` and `plan.md` **before** implementing, with `plan.md` approved as `skills/implement/SKILL.md` *3. The SDD file set* states, then the closing memo |
| It alters none of that and is more than one line: a refactor, a performance pass, a formatting sweep, a test that pins what already holds. These four are DEFAULTS, not a closed list: a performance pass that moves a timeout a person waits on belongs on the rung above, and the value's name is what moves it | the closing memo, whose one-line scope confirmation stands in place of the plan's phases and alternatives, and `plan.md` holding its title and *Judgments of the run* alone |
| A typo, a config value, a one-line fix | nothing |

**Behaviour, not file count, and the difference runs both ways.**

- **One file, and it qualifies.** A change to an agent's persona is two files
  of wording, and wording is what a session reads and acts on, so it needs a
  plan at file one.
- **Many files, and it does not.** A change to how the tests build their
  fixtures can touch many files and alter nothing anyone can observe: no
  verdict, no output and no instruction changes. The suite runs faster and
  says the same things.

**A crafter's item is framed whatever its rung**: an item a crafter builds
writes `frame/design.md` and `frame/plan.md` before implementing, whatever
its rung, by the row *`crafter` building with no frame* of *Under agentic*.
The second rung's plan that holds its title and *Judgments of the run*
alone has no phase for a crafter to build.

The ladder counts neither files nor lines, because a count of either is
known only once the edit is made, and the approval of `plan.md` that a
count would guard comes before the first edit.

The way out of a default is to NAME the value a person waits on or is
limited by, which a reader can open and check. *I judged it observable* is
not something anyone can check, and it is not a way out.

## Orchestrator: drain the rows before the broad run, and keep the records

**A row whose destination stands outside `agentory/threads/<work-item-id>/` is
committed before the round that reads it.** Such a row is a
`agentory/follow-up.md` row or a policy document written directly, and its
commit is one that `docs/checks/the-pull-request-check.md` *What the check
reads at the pull request* gives to a round, unless the row *No fix that no
round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a
party* gives it to the inspector. The orchestrator commits a
leftover a crafter's hand-back names before it spawns the round after that
phase or fix pass, and a finding it defers in a round record before the
verifying round, where another finding of that round takes a fix pass.
Where no round runs, no round reads such a row, and it moves out as every
other row does, at the moment the next paragraph gives.

**Every other row moves out at the moment step 2 of *Orchestrator: the order
inside a ticket* above gives for the runs on the real path, and before the
orchestrator runs `agentic gate --preflight`**, whichever party
`routing.md`'s `Implementation` row names: a row whose destination
stands inside the work item's directory, and a row that makes no commit,
such as an issue or a comment on one. The orchestrator opens the pull
request, and every commit after the broad run that changes a path outside
the work item's records leaves `trail/gate.md` stale for the inspector
(`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*).

**A row that first arises once no round is to follow is weighed.** Its
commit outside the work item's directory costs the verifying round
`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request* names, unless the core's row *No fix that no round reads* gives it
to the inspector, and a home that needs no such commit costs none. The homes
are those `docs/running/the-run.md` *The run* gives. Where no round runs,
the fix is the build's and no round is owed to read it unless the route is
raised, as step 2 of *Orchestrator: the order inside a ticket* above states.

A row is out when it stands at its destination below:

| Remaining item | Destination |
|---|---|
| Doable within this pull request | done now, by the party that builds the work item, and reviewed by a verifying round before the broad run where rounds run, unless the inspector reads its fix, by the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party*. Once a row of `frame/plan.md` *Judgments of the run* judges the run excessive, only a `must`, or an item whose fix the inspector reads by that row of the core, is done now, and every other item takes a home that costs no round, as `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* states |
| Waiting on prerequisite work | `agentory/follow-up.md` |
| Needs a decision | the policy document's open-questions section: written there directly where the work item's subject is the policy root, and otherwise an `add` in `frame/design.md`'s `## Rule changes` (`skills/implement/SKILL.md` *Document layout*) |

Each finding that moves out reads `deferred <home>` in its round record. The
records themselves stay through the merge, and leave with their work item's
directory at the settle after its release.

## Orchestrator: what the person is told during a run

**Every reply of a run ends with one status line for each issue of the
request.** The rule starts with the person's answer to the batch and holds
for an issue until it has ended: its pull request has merged, the issue has
been handed over to the person, or the run has stopped. It holds under
`agentic` and under `manual` alike. A reply that carries news of one issue
still ends with the lines of all of them, since the person pieces the run
together from the last reply and not from the records.

**A status line holds four things, in this order:** the issue's number and a
few words of what it asks; the step that ended last; the step in progress,
or that none is; and what waits on the person, or that nothing does. The
orchestrator reads where each work item stands as the paragraph of
*Orchestrator: the order inside a ticket* opening **Where a work item stands
is read from `plan.md`'s Status column, `gaps.md` and the phase records.**
states, beside the spawns it has running and what it was refused, since a
refused merge leaves no record. A session that takes a run over, after a
usage limit or on another machine, reads its lines from where each work item
stands and not from a memory of the run. What waits on the person is what
the paragraph of *Under agentic* opening **After the batch, no question for
the person holds an `agentic` run.** lists, cited here and not listed again.
Each row of `frame/questions.md` the run went on by default is said as a
choice the person can still overturn.

**The words for the steps** are these, and a report gives a step no other
name. These words stand until the person gives others.

| Step | The words |
|---|---|
| the routing batch | deciding how the issue is run |
| the frame | planning |
| a fold or a reframe of the frame | revising the plan |
| phase N of M | building, part N of M |
| round N | review N |
| the fix after round N | fixing what review N found |
| the orchestrator's runs on the real path | trying the change as it will be used |
| the fix a failing run on the real path causes | fixing what that try found |
| the drain of the rows, the preflight and the body's dry run before the inspection | getting ready for the final check |
| the broad run | the full test run |
| the repair after the broad run failed | fixing what the full test run found |
| the inspection | the final check |
| the repair after the inspection held the work back or could not decide | fixing what the final check found |
| `pr.md`, the body and the pull request's opening | opening the pull request |
| the wait on the pull request's checks | the pull request's checks |
| the repair after a check of the pull request failed | fixing what the pull request's checks found |
| a merge of the base into the branch | bringing in the release branch's newer changes |
| the merge | merging into the release branch |

**The words a report leaves out** are the repository's own, which
`skills/writing-style/outside-the-review.md` *사용자와의 대화에만 해당하는 것*
rules out of every answer to the user and which this paragraph applies to a
run. They are a record's file name or path; a record's field, cell or
section name, such as `Verdict`, `target:`, `Status` or *Judgments of the
run*; a record's row, item or finding number, such as `Q1`, `H2` or a
round's finding; a verdict, severity or close word, such as `cleared`,
`withheld`, `undecided`, `must`, `should`, `fixed` or `deferred`; a check,
its arm or its script, such as `chain_check.py` or the records arm; the
plugin's names for its records' kinds and acts, such as a fold, a close
block, a correction row or a run on the real path; and an agent's name.
What stays in a report is a command the person types, a pull request's or
an issue's number or link, and a quote of the paragraph below on a quoted
line.

**A step that failed is said once for the step, in one or two sentences,
and never once for each finding.** The steps are a review that found
something to fix, a full test run that failed, a final check that held the
work back or could not decide, a pull request check that failed, and a merge
that was refused. The first sentence says what failed, in terms of what the
change does or gets wrong, as the record's reason states it. The second says
what comes next and who takes it, the person among them where it waits on
the person.

**A quoted line follows one plain sentence.** Where another text has the
report quote a command's line as printed, or name files, the sentence before
the quote says what the line means, and the quote stands outside the status
lines, which hold none.

**The example** is one report after a final check that held the work back,
with the status line it ends on. It holds none of the words the paragraph
on the words left out lists.

```
The final check held the work back on #1869. The new text says nothing of a
merge that was refused, so a reply after one would tell you that nothing is
waiting when the merge is. The text gets that case added, and the final check
runs again after it.

#1869, reports to the person use plain words: last ended, the final check,
which held the work back; in progress, fixing what the final check found;
waiting on you, nothing.
```

A report in a language other than English says in that language what the
words of the table say.

## Orchestrator: where a decision or a lesson is written

**The orchestrator writes each decision, each lesson and each correction of a
run into the repository, never into a session's local memory.** The harness
keeps that memory on one machine, outside the repository, so a rule kept there
is unknown to a run on any other machine and to anyone who reads the
repository.

| What the orchestrator has | Where the orchestrator writes it |
|---|---|
| a decision about the work item in progress or a file it changes, with its grounds | the work item's records, as `skills/core/SKILL.md` *A judgment stands on a source document, and is written down with both* states |
| a lesson about how an act is done | the file the act is read from, through the work item in progress where that work item changes the file: a skill or an agent definition edited in place, or a policy document, edited in place where the work item's subject is the policy root and through its `## Rule changes` otherwise (`skills/implement/SKILL.md` *Document layout*) |
| a lesson or a decision whose home no work item in progress changes | an issue that names the home, in the tracker of the repository that holds the home. Where the home is a file the plugin ships and the run is in another repository, the orchestrator names the lesson and the file in its report to the person, who can take it to the tracker the plugin's `.claude-plugin/plugin.json` names under `repository`; it edits no installed copy, which stays on one machine and is replaced at the next update |
| a correction the person gives of an act a later run takes again, as the paragraph opening **A correction the person gives** below states | one row of `frame/plan.md` *Judgments of the run*, in the form that paragraph gives |
| a reading of what a run cost | the place `skills/verify/orchestration.md` *Measure the run, and feed the flow log* names for that reading |

**A correction the person gives during a run of an act that a later run takes
again, and that holds whoever runs it, is kept.** The act is one the
orchestrator or an agent takes, such as the checkout a wait on a pull
request's checks runs from. Three corrections are not kept by this paragraph.
A correction of what the work item in progress builds or states, where no later
run takes the corrected act again, is a decision of *Orchestrator: the order
inside a ticket*, and no row keeps it. A correction of how a record that every
work item holds is written, such as a line `pr.md` owes for each `a person` row
of `frame/questions.md`, corrects an act a later run takes again: the work item
records it as that decision, and a row keeps it as well. A correction the
person's words keep to this run is acted on in this run and written nowhere.
A correction that holds for this person and not for another who runs the plugin,
such as how often the orchestrator reports, is the person's way of being worked
with, and local memory may hold it. Where the person's words say which of these
a correction is, they decide it, and a correction the person says holds beyond
this run is kept whatever the orchestrator would have judged. Otherwise the
orchestrator judges it. How the person words a correction does not move it into
local memory: a correction of an act a later run takes again is no "how the
person wants to be worked with", whether the person puts it as a wish or as an
order.

**The correction is kept with one row and no question.** The orchestrator
acts on the correction in this run, writes one row of `frame/plan.md`
*Judgments of the run* of one work item of the run, and asks the person
nothing, in a run of any `Automation` answer. The row's `Judgment` cell
opens with `Which correction the person gave holds for the next run:`, spelt
so, and states after it, whole, what a later run does in place of what this
run did, naming the act, because the settle's dry run prints this cell as the
row's own line and its `Grounds` cell on a line below it.
Its `Grounds` cell gives the person's words, quoted where they are short,
and says whether those words said the correction holds beyond this run or the
orchestrator judged so. Its `Judged against` cell names the section the
corrected act is read from, as its backticked path and its heading in
italics, which is the group the dry run prints the row under. The row stands
in a work item whose inspection is not cleared at HEAD, because a commit that
adds a row to a plan after the verdict is no commit a ready pull request
allows (`skills/core/SKILL.md` *Judgment is not licence to skip a party*).
With several work items in progress the row stands in the one whose step the
person corrected, or, where the correction names no item's step, in one item
in progress, never a copy in two. The orchestrator commits the row at the next
point, which the paragraph opening **The orchestrator commits its records at
the points** of *Orchestrator: the order inside a ticket* names, and before
it spawns the inspector.
Its reply to the person says in plain words that the correction is kept for
the runs after this one and where, and that the person can say it was meant
for this run alone.

**The person's answer to that reply is taken up when it comes.** Where the
person says the correction was for this run alone, the orchestrator removes
the row if the work item's inspection is not cleared at HEAD, and the removal
reaches the branch at the next point, which the paragraph opening **The
orchestrator commits its records at the points** of *Orchestrator: the order
inside a ticket* names. Where it is cleared, the orchestrator changes no
record, and its report to
the person names the row, for the owner to strike at the settle's pull
request.

**Where no row can be written, the correction takes the table's third
row.** Where every work item of the run is cleared and none is left to start,
the correction is an issue in the tracker of the repository that holds the
file the act is read from, and no row is written. Where the run is in a
repository other than the plugin's and the act is read from a file the plugin
ships, the orchestrator names the correction and the file in its report to
the person, as the third row states, and writes no row, because no settle of
that repository writes the plugin's file. Where the work item in progress
already changes the file the act is read from, the table's second row still
has that work item edit the file in place, and the row is written as well. A
slip that comes back in the same run takes the home the paragraph opening
**A problem that recurs within a run gets a prevention home at once** gives
it, and the row stays.

**Two parties read the row.** The orchestrator of every later run reads each
row still under the records root before it puts its batch: it searches
`frame/plan.md` under the root's `threads/` for the row the paragraph opening
**The correction is kept with one row and no question.** gives: its
`Judgment` cell opens with
`Which correction the person gave holds for the next run:`. It searches with
`grep -n -F` over the files of the resolved root, and not over git's tracked
files, which hold no row of a root kept in local mode. Where the root is
committed and the release branch holds commits the checkout does not, it also
runs `git grep -n -F` for the same opening over that branch's tree, `<the
release branch> -- '<the root>/threads/*/frame/plan.md'`, since a row merged
into the release branch reaches the default branch only with the release. It
acts on each row it
finds as the section its `Judged against` cell names would state once
corrected. Where that section as it stands already states the correction or
has changed past it, the section holds. A run that finds no row, or no
`threads/` directory, reads that as no kept correction, and so does a run
that reads a plan written before this paragraph. A row that corrects an act
an agent takes is written as a rule under `## Why this way` of the
`routing.md` of each work item it applies to, with the row's coordinate as its
source, as *Orchestrator: what needs a person is asked in one batch, before
the first edit* states, so that a spawn prompt carries it. A session that
resumes a run reads the rows committed before it stopped. The settling
session reads the row through the dry run of `agentic settle` and writes it
into the section its `Judged against` cell names, as
`skills/settle/SKILL.md` *The settling session's procedure* states, after
which the settle removes the row with its work item's directory.

**A lesson seen once is given a home or judged not worth one.** The
orchestrator weighs it under `skills/core/SKILL.md` *The rule a mechanism is
kept against*. A lesson judged not worth a home leaves its grounds in the
work item's records, and nothing else keeps it. A lesson seen a second time
in one run takes the home the paragraph opening **A problem that recurs
within a run gets a prevention home at once** gives it.

Local memory holds what belongs to one machine, such as how that machine
stays awake or where its harness keeps the installed plugin, and what holds
for this person alone. A rule in it that another session has to follow is a
lesson, or a correction, with no home yet.
