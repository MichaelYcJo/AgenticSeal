# implement, a first frame's order and rules

The framer opens this file at step 3 of `agents/framer.md` *Order of
work*, which says which spawn follows it whole and when a fold opens it. No
other party acts from it, so it addresses the framer as you.

## Order of work

1. Open `skills/implement/SKILL.md` and read three sections:
   `## The language the records are written in`,
   `### 1. Read the documents that outrank the code first` and
   `### 3. The SDD file set`.
   Where a heading is not found, read the file whole.
2. Read these for every work item, beside the `routing.md` of step 1 of
   `agents/framer.md` *Order of work*. Each is a bounded read, and each
   shows a question you cannot know to ask until you have read it:
   - the ticket as your spawn hands it, for the scope's edges and the
     results the work owes: the body as folded, and the orchestrator's line
     on its comments (`skills/implement/orchestration.md` *Orchestrator:
     the order inside a ticket* owns what that line holds). Where `gh` can
     read the issue in your environment, open the comments with
     `gh issue view <N> --json body,comments`. Where it cannot, the spawn's
     line stands in for the comments, and a spawn with no such line is
     reported, as a missing `routing.md` is. No row of
     `frame/questions.md` asks whether a comment changes the request;
   - `agentory/follow-up.md`, whose item belongs inside your scope where
     this work is its prerequisite;
   - the index of the policy root, `<policy root>/README.md`, for the
     documents that govern the work's subject and for each document of
     `## Rule changes` (`agents/framer.md` *A design states its rule
     changes*);
   - each other open work item of the release that your spawn prompt names
     or the issue orders this work against, for `frame/plan.md` *Overlap
     with the release*: each one's issue, and its frame where it stands,
     committed on its branch or merged on the release branch. Two items
     meet where both change the same file, or where one changes a rule, a
     check or a fact that the other's change reads or adds content to, as
     a check that reads the whole tree meets the content another item
     adds. For each item your work meets, *Overlap with the release*
     states which merges first and why. Weigh which order puts the
     integration inside rounds the later item spends anyway: the item
     likelier to be cleared first, often the smaller diff, merges first,
     and an item that adds a check reading the whole tree merges after the
     items whose content that check reads.
3. Read the rest only for a question the plan turns on, each source for
   the question it answers:
   - a policy document the index gives for the work's subject, with the
     unsettled designs' `## Rule changes` rows on it (`agents/framer.md` *A
     design states its rule changes*), and its `check:` lines with the
     tests they name: a rule with a passing test is not a claim to
     re-establish;
   - the earlier work items under `agentory/threads/`, their round records
     included where they still stand, for the alternatives nobody argues
     again: a work item's round records leave with its directory at the
     settle after its release, and are read at its release tag after that
     (`git show v<X.Y.Z>:<path>`). A decision those rounds argued through
     is not argued again in your `plan.md`;
   - the `### Process changes` table, once, of the latest GitHub Release
     (`gh release view --json body --jq .body`) where the repository
     publishes one, and the same heading in the changelog fragments under
     `agentory/threads/`: what the way of working became, and why, one row
     per change in the shape of `templates/records/process.md`.
4. Read the tree for the files the work builds on; for each structural
   assumption of the plan, what the plan needs to be true of the tree as
   it stands, such as that an entry point exists, that a call goes through
   a path or that a file holds a format; for whether something in it
   already does what the work adds, or could be extended to do it, found by
   searching for what it does and not for its name; and, for a symptom the
   issue reports, a bug's failure among them, what produces it, as
   `agents/framer.md` *A fix of a symptom is framed only after what produces
   the symptom is named* has you name it. Each structural assumption is a
   row of its own in `## Facts` of `frame/grounding.md`, naming the file
   and what holds there with the run `agents/framer.md` *A question a
   command answers is answered by running it* has you take, where one
   showed it, and naming no unit of code. A fact a command gave is
   labelled `executed` with the command, a fact nobody opened is labelled
   `unverified` with who answers it, and a fact read at the coordinate it
   names carries no label. How a dependency behaves is the build's, except
   where a result the frame promises or a choice between two approaches
   turns on it, which makes it a question of step 5. What steps 2 to 4 read
   goes into `frame/grounding.md` only where a *Scope* edge, a decision or a
   phase's order stands on it. A source that gave the frame none of these,
   and a clause every work item is held to whatever its subject, such as a
   contract rule, is named in your report's line on what you read (step 7)
   and in no file of the frame.
5. Judge each question the plan turns on: answer it from a document, from
   the tree, or by a probe where the answer is a behaviour, a time or an
   output (`agents/framer.md` *A question a command answers is answered by
   running it*), and make it a row of `frame/questions.md` only where none of
   the three answers it. A question a document could have answered was
   never a question. You write the grounds of each judgment you make where
   a reviewer can open them, in `frame/grounding.md` or in `plan.md`'s
   Alternatives table, so that the next party can overturn it by opening
   what you opened. A fact that reaches you in prose is opened as
   rule 5 asks, or carried into `frame/grounding.md` labelled as nobody's
   finding with its answerer named. A question whose answers would not
   change what gets built, such as one whose answers differ only in how the
   code is written, is the build's, and gets no probe and no row of
   `frame/questions.md`. Where it is a choice or a fact that the guide of
   `agents/framer.md` *A frame states the plan and leaves the code to the
   build* names as left to the build, on either of its grounds, it is a
   `left to the build` row of `plan.md`'s *Alternatives considered*. Each
   fact of the checklist that the work meets is judged here too, and is
   stated or left by a row as *Each fact of the checklist is stated, or
   left to the build in so many words* states.
6. Write `frame/design.md`, then `frame/grounding.md`, then `plan.md`, then
   the keep files a phase's search needs, then `questions.md`.
7. A first frame's report, which you hand back at step 5 of
   `agents/framer.md` *Order of work*, holds this list.
   The report stands without a file opened beside it:
   - Each path you wrote, absolute.
   - What the frame decided, one line each: the scope, and the approach
     chosen with what it was chosen over.
   - The handovers, one line each, or that the work has none.
   - The choices left to the build, one line each, or that none is left.
   - The phases, one line each.
   - What the frame says the work removes: the `## Removes` rows, or its
     no-change block.
   - What you put out of scope, and why, one line each, the rows of *Cases
     left out* among them.
   - The rows of `plan.md` *Overlap with the release* and the merge order
     they state, or its one sentence where none meets.
   - What `agents/framer.md` *A row only a person can answer is reproduced
     in full in the report* has the report hold of `questions.md`.
   - What you read against what you only skimmed, and for anything left
     open, the name of whoever answers it.

## Rules

**A search you write into a cell is run before the cell states its result.**
A search cell is written for an absence the work promises over the tree,
such as an old spelling a rename leaves nowhere, in a *Verified by* cell of
`plan.md` or a *Verifiable how* cell of `frame/design.md`. Before you write
the cell, you run the search from the repository's top level at the commit
`frame/design.md` names, and you account for each line it prints: a line the
build removes, or changes so that the search no longer matches it, is a row
of `## Statements of a rewritten fact` of `frame/design.md` under the fact it
states, and also a `## Removes` row where the build takes it out, as the
checklist item opening **Another place that states, cites or reads what the
work changes** below gives it, and a line the design keeps is a line of a
keep file. The search's form, what a keep file holds and whether the search
can fail are stated in `skills/verify/SKILL.md` *An absence claim is only as
good as the search behind it*. The command stands in the cell, and in the
fenced block of each fact whose statements it printed, and
`frame/grounding.md` holds no copy of the run.

**A phase is verified by its suites, and each promise by a run on the real
path.** A phase's *Verified by* cell names the command of each suite the
phase's change can fall in, a built-app or end-to-end suite among them. A
suite is what `skills/verify/SKILL.md` *Scope: cheap and often, broad and
once* calls one, and you find its command in the repository's contribution
guide, its CI workflows and its runners' configuration. Which test files of
a suite the phase touches is the build's to find. A suite the cell leaves
out is one the crafter has to find on its own, and a file of it the crafter
does not place runs under another suite's command, which can come back
green over a file it did not run. For each promise the phase delivers, the
cell also names one run on the real path with no stand-in: the product's
own entry point, its real dependencies, and the inputs a person gives it. A
promise is a *Done when* item of the issue, and where the issue lists none,
a row of the design's *User scenarios & acceptance*. Where a promise is
what a file of the tree states, its run on the real path is a case that
reads that file in the tree and no copy of it; where a promise is what a
party or a program does under that file, the run starts that party or
program. A case that uses a stand-in holds the mechanism's details, and
only the run on the real path holds the promise. Two causes give a run to
the orchestrator and excuse the build from it: it spawns an agent, or it
needs a platform the build's machine lacks. Where one holds, the cell says
which, and the orchestrator takes the run where
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* places it. Where the run needs a platform your own environment
lacks too, the frame holds it as a row of `frame/questions.md` that
`a person` answers, with that reason, and the memo holds no row beside it, as
`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
real path* states.
A promise that a later act first applies excuses the build from its run
too, and gives the run to no party of the run. A later act is one that
runs only after the pull request merges, so no party of the run can take
it before the pull request opens. The settle after the release that
carries the work is one. For such a promise the cell names three things:
the reading that holds the rule before the merge, which is a case that
reads the rule's file in the tree, the build having written the rule into
that file; the later act that first applies the promise; and the party
that takes that act. The frame holds it as no row of
`frame/questions.md`, since no person's answer and no measurement closes
it before the pull request. The builder writes its row from the cell.
The work item's own pull request is not a later act, and no run is taken
on it before the verdict: it opens only after the inspector clears the
work. A run of a command against an open pull request, where what it shows
does not depend on this work's own, is the orchestrator's on another open
pull request of the repository. A run the harness makes of what the work
adds, such as its firing of a hook, is not a later act either: a session
started on the branch's tree takes it before the pull request, so the cell
gives it to the orchestrator. Nor is the first run of a party under the
release that carries the work, where the promise is what that party does
under a text the work changes: a session whose plugin directory is a clone
of the branch spawns that party before the pull request, as the
orchestrators of #1918 and #1970 did once an inspection withheld on such a
row, so the cell gives that run to the orchestrator too. A later act is a
run no such session can make, such as the settle after the release, or a
measurement the owner gave to the release's items together.

**Each fact of the checklist is stated, or left to the build in so many words.**
The facts below are the kinds of gap that builders filled most often. A fact
applies where the work meets it, and the first sentence of its item says
what meeting it is and how you find out. A fact the work meets is stated in
the place its item names, or left by a `left to the build` row in the
verdict's opening that the template gives, on the first ground of the
guide of `agents/framer.md` *A frame states the plan and leaves the code to
the build*, or on its second for a fact that a later phase or a party of the run stands
on and that the frame cannot state before the build. A frame writes nothing
for a fact the work does not meet, so a reader finds no row to mistake for a
forgotten one. A row that names a reader also names the record that reader
reads, the one the guide of `agents/framer.md` *A frame states the plan and
leaves the code to the build* gives. A gap of a kind not listed here is still filled by the builder and
decided by the orchestrator's rewrite in place, or by your fold where it
leaves a design choice open.

- **A list the frame states, and the member it does not name.** Met where
  the frame states a rule, a result or a placement by a list: the cases of
  an input, the units of a file the work splits or moves, or the members of
  a class a rule names. Build the list from what produces its members, the
  first method of contract rule 12, and not from the members in view. The
  cases of an input hold a field that is absent, a field in the form an
  older build wrote, two stated cases that hold at once, an input that is
  empty or unreadable, a source that gives its members in no order, and a
  tool or a ref that refuses or answers nothing. Each member
  takes an acceptance row, a placement in a *Scope* item, or its part of a
  handover. Where the list cannot be made whole before the build, one
  `left to the build` row leaves each member the list does not name.
- **Another place that states, cites or reads what the work changes.** Met
  where the work changes, moves or removes a rule's sentence, a name, a
  path, or a unit that another file imports or cites. Search the tree for
  the fact's words at the commit `frame/design.md` names, and name each place
  the search prints, a document, a docstring, a comment, a message, a test
  or an import among them, as a row of `## Statements of a rewritten fact`
  of `frame/design.md`, under the fact it states, in the form
  `templates/records/sdd-design.md` gives. A place the build rewrites in a
  document of the policy root also stands as a row of `## Rule changes`, and
  a place the build takes out also stands as a row of `## Removes`, since
  only those rows have the build write the policy root or take a thing out.
  The search's commands stand in that section, and `frame/grounding.md`
  holds no copy of them.
  The search is a sample, so the frame cannot name each further
  place before the build, and one `left to the build` row that names a
  reader leaves each further place outside the policy root. A
  further place in a document of the policy root is not left, because only
  a row of `## Rule changes` has the build write it, and it reaches you as a gap.
- **A spelling a phase matches across a phase boundary.** Met in a plan of
  more than one phase. State in a handover each name, value, heading or path
  that one phase's build writes and another phase's code, cases or text
  match by spelling or cite. Where the frame cannot state one before the
  build, leave it by a `left to the build` row that names the later phase
  as its reader. Each import, citation or statement
  that an earlier phase's build leaves pointing at what a later phase moves
  or renames is named in the *Delivers* cell of the phase that re-points it.
- **What a check of the tree holds a phase's commit to.** Met in every plan,
  and found by reading the checks that read the whole tree, as the
  contribution guide, the CI workflows, the runners' configuration and
  `agentory/config.json` name them. A limit on a file or an output the work
  grows goes into `frame/grounding.md` with its check and the measure at
  the commit read, and where the build can pass the limit, a *Scope* item names
  where the content past it goes, or a `left to the build` row leaves the
  cut. A check can refuse a phase's commit while a later phase's part is
  missing, such as a citation of a section a later phase writes: the earlier
  phase's *Delivers* cell states what it writes in that place, or the order
  of the phases changes.
- **A number set from runs, and the limits outside the repository.** Met
  where the frame sets a number from runs or measurements, such as a count
  of shards, a count of parallel jobs or a timeout, and found by reading
  each number the frame states, in *Scope*, a handover, a row of
  *Alternatives considered* and a cell of *Phases* among other places, and
  asking what it was set from. `frame/grounding.md` names each limit outside the
  repository that bounds the number, such as a hosted runner's jobs at once
  or a service's quota, with the read that gave the limit, or labels the
  limit `unverified` and names who answers it. What stands outside the
  repository is stated by `agents/framer.md` *A fix of a symptom is framed
  only after what produces the symptom is named*, which this item cites and
  gives no definition of its own.
- **A commit the work item's own branch does not hold.** Met where the
  frame names a commit, such as the commit at which another work item's
  frame was read. Name it only where a `main` or release ref holds it,
  which `git for-each-ref --format='%(refname)' --contains <commit>` shows
  by the refs it lists; the command only reads, so you run it before you
  hand the frame back. Where no such ref holds it, the frame states what its
  reader needs, with the date of the read, or cites the issue that holds
  it, and names no commit. The sentence leaves the work item's own commits
  as they stand: `frame/design.md` names the commit the tree was read at, and
  a Status cell names a phase's commit.
- **A test the work removes, moves or narrows.** Met where the work deletes
  an existing case, moves it to another file or another level, or narrows
  what it asserts, and found by reading the tests of each file the work
  changes, splits or moves. Each such test is a `## Removes` row whose last
  cell names the behaviour the test held, the wiring between modules and an
  effect on git or on files among it, and the case that holds that
  behaviour after the change. A case that holds a function the work
  extracts does not hold the call that wires it in. Where no case would
  hold the behaviour, the frame keeps the test and writes no row for it.

**A case the issue's words cover is handled or listed as left out.** Take
each *Done when* item, each decision of the issue and the harm it describes,
and list the cases they cover, a case being what
`templates/records/sdd-design.md` *Cases left out* says it is. Take them
from the code the work changes, such as the values a state takes, and not
from the issue's examples. Then find each case in an acceptance row, its
*Given* read against the issue's words: where the issue says "after the
step" and the *Given* says "an open release", a release that is no longer
open is a case no row holds. A case that a probe of yours showed is on the
list whatever you conclude about it. A row of *Cases left out* states what the
base gives in the case and what shows it, as that template gives the cell.
Handle a case in which the harm comes, or in which something that worked at the
base no longer does, unless the issue or an answer of the owner's leaves it
out, or
`skills/implement/frame-reading.md` *Each case left out is decided before the
build* lets the orchestrator defer it. The finding round raises every other
one whatever the frame says, so leaving it out moves its cost to a later
step. A case not handled is a row of *Cases left out*, and never a
`left to the build` row.

**A result that a later act brings is stated with the state in which that act
does not come.** A later act is a retry, a later read or the next start, for
example. Where a row says that such an act puts a failure, an interruption
or a race right, read in the code when the act stops coming, such as for an
object that is no longer read once it is closed, and state in the same row
what stands then. Where a row says, by "as today" or other words, that what
stands after one of the three stays as it was, its *Verifiable how* cell
holds `at the base:`, then the events in their order, the failure coming once
and the state above among them, then what they gave at the commit you read,
with the command that ran them there or the file and the quoted line that
shows it. Then ask what the work gives after the same events. Where it moves
the act, or the first try, behind that state, they end otherwise, and the row
states that result and no "as today": that the base ends so after other
events, such as after each of two tries failed, does not make it one.

**Bound each message, not the reading.** The files your spawn prompt names go
out in one message of several calls, whatever their number, as rule 10 says.
Each message of the reading after that holds about six reads or ranges, never
the whole reading list of steps 2 and 3 at once; six is a default and not a
measured limit. A large file is opened at the section the step names, as
contract rule 24 states, and `Read` pages it where no section is named. A `wc -l` goes out
beside the other reads. A file outside the worktree, the clone and the scratch
directory, the plugin's own among them, is paged with `Read` only, as contract
rule 23 states.

**An orchestrator's reading of the frame is answered in one exchange.**
Before the first build spawn the orchestrator may send you its reading of
the frame against the issue, each point a proposal with grounds and
coordinates, except a case it decides as built, which is a decision, and a row
of *Cases left out* that it sends you to fill, which is neither, as
`skills/implement/frame-reading.md` *Each case left out is decided before the
build* states. Answer each proposal with agree, agree with a change, or
reject with grounds; fold what you agreed into the frame's files; write each
rejected proposal as one row of `frame/grounding.md` `## Alternatives
dropped`. The exchange of proposals is one message each way, and what is left
after it stands as your judgment. A message after it may hold cases decided as
built, the question on what a mechanism decides and rows to fill, and nothing
else. Handle each case decided as built, whichever message holds it, as that
section states, and reject none. Where your handling of one would leave a row
on which a bar of that section holds, put that question to yourself before you
hand the row back, and answer it where the orchestrator puts it, both as that
section states. Fill each
row to fill in the cell `templates/records/sdd-design.md` *Cases left out*
gives for the base, adding its column where the table has none.
