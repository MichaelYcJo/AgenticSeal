# implement, the orchestrator's half

This file is the orchestrator's: the session that starts a work item, asks
the person what only the person can answer, and spawns the agents. It holds
the order of the parties, the one batch of questions asked before the first
edit, the rows of the routing declaration, the test of a small change, the
ladder that says whether a work item has a frame, what the person is told
during a run, and where a decision or a lesson is written. The parts cut
from it stand in files of their own, each opened at the step this file
names it at: the reading of the frame at the spawn in
`skills/implement/frame-reading.md`, the route chosen under `agentic` in
`skills/implement/agentic-route.md`, a decision made after the frame is
committed in `skills/implement/decisions-after-the-frame.md`, the runs on
the real path and the drain of the rows in
`skills/implement/before-the-preflight.md`, and a correction the person
gives during a run in `skills/implement/kept-corrections.md`. Where no
`agentory/` whose `README.md` opens with the marker stands at any of the
places the opening paragraph of `skills/core/SKILL.md` names, which
`agentic mode` answers by exiting 1, the orchestrator reads
`skills/implement/bootstrap.md` first.

`skills/implement/SKILL.md` is the other half, and the orchestrator reads
both. The crafter opens the parts of that one its definition names, at
the steps that name them, and never this one, because asking a person and
writing `routing.md` are acts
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
   commits and its pushes follow `skills/implement/SKILL.md` *A work item's
   branch is never rewritten, and a correction is a new commit*. The text
   the orchestrator's commits write, its record edits, its rewrites
   of what a crafter names, `pr.md`, the rows of *Judgments of the run* and a merge's
   resolution among them, follows contract rule 19, and what a record holds
   and how it labels a claim follows contract rule 6. By contract rule 4
   and contract rule 5, a fact that text states of a commit, a pull request or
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
2. The framer writes `frame/design.md`, `frame/grounding.md`, `plan.md` and
   `questions.md`. The orchestrator
   reads the frame against the issue, settles what it finds with the framer
   and spawns the crafter, or builds itself where `routing.md` answers
   `Implementation` with `the session`. It opens
   `skills/implement/frame-reading.md` *The frame is read against the issue
   at the spawn* for that reading once the framer hands the frame back, and
   again for a finding or a `withheld` reason whose cause is a frame that
   departs from the issue. The proofer's rounds follow the build's last
   phase. At that phase's close, and after each fix pass, the orchestrator
   takes what `skills/code-review/orchestration.md` *Orchestrator: the pull
   request opens once the work item is cleared* gives on dispatching the
   repository's CI. Before a round, the orchestrator opens
   `skills/implement/before-the-preflight.md` for a leftover a hand-back
   names, or a finding it defers, whose row is bound for a place outside
   the work item's directory. Once the last round leaves no finding open,
   or once the build's last phase has closed where `routing.md` answers
   `Review` with `straight to the PR` and no round runs, the orchestrator
   waits on a dispatched run of the repository's CI as that section of
   `skills/code-review/orchestration.md` gives, then
   takes its runs on the real path, as
   `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
   real path* states.
   The orchestrator then drains the rows
   (`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows
   before the broad run, and keep the records*), and writes the prefix
   row of `frame/plan.md` *Judgments of the run*, for every work item,
   whichever route it takes and whichever rung of *Orchestrator: when a work
   item is required* it stands on. Where `frame/design.md` `## User flow`
   owes the drawing `user-flow.md`, on every route, `straight to the PR`
   among them, the orchestrator obtains it next, before the run below:
   who draws it and how it is committed are the paragraph opening
   **Where `frame/design.md` `## User flow` says the work changes a flow**
   of `skills/code-review/orchestration.md` *Orchestrator: the rounds end
   with a verifying round*. It then reads `changelog.md` whole, each
   sentence as `skills/implement/sentences-against-the-code.md` *The
   sentences the change wrote* states, and rewrites in place each sentence
   HEAD contradicts. That rewrite is a change of its own to a record, so
   `skills/implement/decisions-after-the-frame.md` *A commit that changes a
   statement reaches every statement of the fact* binds it. It then runs
   `agentic pr-body <item> --records`, which composes the part of the pull
   request body below its heading from the working tree's records and writes
   no file, and repairs each record it refuses. It commits every record
   written since the last point in one commit, as the paragraph opening
   **The orchestrator commits
   its records at the points** below states, and runs
   `agentic gate --preflight` at that commit, so a record the body would
   refuse is repaired before the inspector reads it, and a record the
   preflight refuses is repaired in a commit of its own. Then the
   orchestrator starts `agentic gate --record`
   and spawns the inspector at the same commit, with no body file in its
   spawn (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from
   the preflight to the open pull request*), where `agentory/config.json`
   names a check in `Test runner` it starts no gate and spawns the inspector
   with no PID. Once `inspection.md` reading
   `cleared` is committed, the
   orchestrator opens `skills/code-review/pr-first-part.md` *Orchestrator:
   the pull request body's first part* and writes the work item's `pr.md`,
   the pull request body's first part, as that section gives it, with its
   `pr.<lang>.md` where the two language keys differ, commits
   them, runs `agentic pr-body` to write the pull request body from them and
   the records, and the pull request opens
   (`skills/code-review/orchestration.md` *Orchestrator: the pull request
   opens once the work item is cleared* owns when). The two files are a
   report of the result: no round and no inspection reads them. Once the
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
   finishes an issue split into work items does
   (`skills/implement/agentic-route.md` *Under agentic*).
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
  commit holds. The row of `skills/implement/frame-reading.md` *The frame is
  read against the issue at the spawn* rides there too where the reading
  proposed nothing. Where it proposed something, the frame's commit comes
  first and the fold with the row rides in one commit before the build.
- A spawn of a crafter or a proofer, and a resume of one. The rewrites
  and the repairs written since the last point are
  committed first, in one commit, since the party reads the commits. A
  framer's spawn is no point: a fold's framer reads the decision in its
  spawn prompt.
- A record that names a commit follows that commit. A correction that a
  close block names `fixed` is committed before that close is appended. The
  record of a round whose fix pass follows waits uncommitted while the pass
  appends its closes, and reaches the branch once with them: in the commit
  before a verifying round's spawn, or, where no round follows the pass, in
  the commit before the preflight. The read of whether a round follows the
  pass takes the working tree (`skills/code-review/orchestration.md`
  *Orchestrator: the rounds end with a verifying round*).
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

**A decision made after the frame's commit is weighed in a file of its
own.** The orchestrator opens `skills/implement/decisions-after-the-frame.md`
*Orchestrator: a decision made after the frame is committed* once a decision
is made after the frame's commit, and again before any commit of its own
that changes a statement the work item's records hold. That file says how
the decision is written into the frame in place, which decision goes to a framer,
which statement a build's rewrite answers, the search before such a
commit, the fold, and a decision the framer rejects.

**A row the orchestrator writes names a judgment and gives no inventory of
a change.** A row of *Judgments of the run* or any other row
the orchestrator writes, names any commit only
as a coordinate, names each commit, pull request and workflow's run only
after the orchestrator read that one by command, as
`skills/implement/SKILL.md` *A record names a commit, a pull request or a
workflow's run only after a command read it* states, and gives no
inventory of a change, whether a commit holds the change or the
change is still to come, as a fold's is when it is sent: no number
of lines, sentences or items, no list of what the change rewrote or will
rewrite, and no word for the kind of change a fold made or will make.
What a spawn prompt sends, the findings and the files or sections a fold or a fix
pass is given, is its decision and the decision's coordinates, and not
that inventory. `git show <commit>` is that account once the commit exists.
A row whose judgment is about a change, such as a regression's route
(`skills/code-review/orchestration.md` *A regression is routed by comparing
the fix with the frame*) or why the title takes its prefix, states as its
grounds what the change means against the document it judges against, and
no inventory of it.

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
made after the frame is committed is written into the frame in place* of
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* states, and
the orchestrator
records the home in a comment on the issue of the work item in progress.

**The spawn prompt is text an agent reads.** The orchestrator writes it to
the rules of `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한
가지로만 읽히게 쓴다*: each fact it hands over carries its coordinate or its
label (`docs/running/the-run.md` *The handoff*), and each instruction names
who acts, on which file, and what counts as done.

**Each spawn runs on the model the agent set states for its agent**, in
`docs/running/the-agent-set.md` *One contract every agent receives, and one
definition each*, the paragraph opening **Each agent's model is stated here**.

**Where nobody attends the session, spawn each of the plugin's agents in a
foreground call, `run_in_background` set to `false`.**
`echo "$CLAUDE_CODE_SESSION_ATTENDED"` prints `0` there. The call returns at
the agent's hand-back. `docs/running/the-run.md` *The handoff* states the
exception and how an agent that runs in the background is waited for.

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
Where the run would give an agent
a model that `docs/running/the-agent-set.md` *One contract every agent
receives, and one definition each* gives only on the person's yes, in the
paragraph opening **Each agent's model is stated here**, that yes is one of
the approvals the batch asks for.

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
the batch is worded, and what the batch does about the two keys. Where the
person's answer to question 1 is `agentic`, the orchestrator opens
`skills/implement/agentic-route.md` before it writes `routing.md`: its
*Under agentic* holds what the orchestrator weighs for each row it chooses.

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
writes `yes` (`skills/implement/agentic-route.md` *Under agentic*), and
`no` is written only where the person
left box 1 of the routing question unchecked under `manual`. The grounds of
both are `docs/running/the-routing-declaration.md` *The declaration, and
where the check went*. The `Merge` row is written from the person's answer
to question 3 of `skills/implement/routing-question.md`, as `the person`
where the batch reaches no person. `agentic pr-merge` reads it, and the
pull request's check decides nothing on it.

**`Implementation` is answered by replaceability.** `crafter` answers by the
**Implementation** bullet of `skills/implement/agentic-route.md` *Under
agentic*. `routing.md` ends with
`## Why this way`: one or two sentences where the person chose the rows,
and where the orchestrator chose them under `agentic`, the grounds that
section asks for.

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
question. The pull request's check decides nothing on the row.

**The declaration has one more row, and nobody is asked about it.**

| Axis | Answers |
|---|---|
| Planning | `framer` or `the session`, OPTIONAL; absent reads as unanswered |

It is a record, not a box. The question grows only where a decision is a
person's, and this one is not. The row names who draws the frame, and the
orchestrator writes it with the other rows, before the first edit: under
`agentic` as the **Planning** bullet of `skills/implement/agentic-route.md`
*Under agentic* gives it, and under
`complete` and `manual` as `framer` where the first rung of *Orchestrator:
when a work item is required* calls for a frame. Under `complete` and
`manual`, where no rung calls for a frame and `Implementation` reads
`crafter`, the row is written as that bullet gives it, by the row
*`crafter` building with no frame* of that section. No row is written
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
ticket* gives that commit, and the commit goes as
`skills/implement/SKILL.md` *A commit names its repository in the command
that makes it* states.

**What each combination of `Review` and `Destination` checks, and where**,
is `docs/running/the-routing-declaration.md` *The declaration, and where the
check went*. Under `stop before the pull request` nothing runs at the end,
and the orchestrator says so in the handback.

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
entry, and `docs/layout/the-record-layout.md` *A change writes fragments,
never a shared file* names that party. Where the last rows of *Phases* are
deferred once the phase before them has closed, and the branch already holds
the entry without the move, the commit that carries it is the one
`skills/implement/sentences-against-the-code.md` *implement, the sentences read
against the code* names. The orchestrator chooses which work item carries the
move.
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
`straight to the PR` turns off the reviewer, and the broad run, or the check
`Test runner` names, is owed just the same
(`docs/running/the-routing-declaration.md` *There is no standing waiver*).

**A work item that commits in more than one repository** asks the routing
question once and writes every answer into each gated repository it commits
in, by the procedure `skills/implement/multi-repository.md` holds.

**A work item that goes on after one of its pull requests merged** follows
`skills/implement/merged-in-parts.md` before the first commit of the later
branch.

### A small change

**A change is small where three clauses hold, and this subsection is the
one statement of them.** Each other text that needs the test states no
clause of it, and cites this subsection or a text whose citation leads
here, as the row *No fix that no round reads* of `skills/core/SKILL.md`
reaches it through `skills/code-review/scripts/chain_check.py#records`
and `lib/small_change.py`. It stands outside
`skills/implement/agentic-route.md` *Under agentic* because the commits
after the last round record are held to it under every routing answer.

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

The **Review** bullet of `skills/implement/agentic-route.md` *Under
agentic* reads the two judged clauses
for a route, and never the counted clause. For the commits after the last
round record, `lib/small_change.py`
reads the counted clause, and the orchestrator and the inspector judge the
other two.

## Orchestrator: when a work item is required

**When a work item is required**, and which files of the SDD set it writes,
is decided by the rung of the table below that the work stands on. Drawing
no line is how the set quietly stops being written. Under `complete` and
`manual` the rung decides this for every change. Under `agentic` it
decides it for each change the paragraph of
`skills/implement/agentic-route.md` *Under agentic* that opens with
`direct` does not send `direct`, and the Planning bullet there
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
its rung, by the row *`crafter` building with no frame* of
`skills/implement/agentic-route.md` *Under agentic*.
The second rung's plan that holds its title and *Judgments of the run*
alone has no phase for a crafter to build.

The ladder counts neither files nor lines, because a count of either is
known only once the edit is made, and the approval of `plan.md` that a
count would guard comes before the first edit.

The way out of a default is to NAME the value a person waits on or is
limited by, which a reader can open and check. *I judged it observable* is
not something anyone can check, and it is not a way out.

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
the paragraph of `skills/implement/agentic-route.md` *Under agentic*
opening **After the batch, no question for the person holds an `agentic`
run.** lists, cited here and not listed again.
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
block or a run on the real path; and an agent's name.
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
| a lesson about how an act is done | the file the act is read from, through the work item in progress where that work item changes the file: a skill or an agent definition edited in place, or a policy document, edited in place in the work item's pull request and stated in its `## Rule changes` (`skills/implement/SKILL.md` *Document layout*) |
| a lesson or a decision whose home no work item in progress changes | an issue that names the home, in the tracker of the repository that holds the home. Where the home is a file the plugin ships and the run is in another repository, the orchestrator names the lesson and the file in its report to the person, who can take it to the tracker the plugin's `.claude-plugin/plugin.json` names under `repository`; it edits no installed copy, which stays on one machine and is replaced at the next update |
| a correction the person gives of an act a later run takes again | one row of `frame/plan.md` *Judgments of the run*, in the form `skills/implement/kept-corrections.md` *Orchestrator: a correction the person gives is kept* gives, a file the orchestrator opens as soon as the person gives a correction during a run |
| a reading of what a run cost | the place `skills/verify/orchestration.md` *Measure the run, and feed the flow log* names for that reading |

**Two parties read the row.** The orchestrator of every later run reads each
row still under the records root before it puts its batch: it searches
`frame/plan.md` under the root's `threads/` for the row the paragraph opening
**The correction is kept with one row and no question.** of
`skills/implement/kept-corrections.md` *Orchestrator: a correction the
person gives is kept* gives: its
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
