# implement, the orchestrator's half

A session whose context does not hold the text headed *The core* prints
`skills/core/SKILL.md` in its next message, with no other command in it, and
reads it before it opens a file this one names.

This file is the orchestrator's: the session that starts a work item, asks
the person what only the person can answer, and spawns the agents. It holds
the order of the parties. The parts cut from it stand in files of their own,
each opened at the step this file names it at: the one batch of questions
asked before the first edit, the rows of the routing declaration, the test of
a small change and the ladder that says whether a work item has a frame in
`skills/implement/start-of-a-run.md`, opened before the orchestrator collects
the questions of the batch and at a section of it, where a text cites one;
what the person is told during a run, and where a decision or a lesson is
written, in `skills/implement/reports-and-lessons.md`, opened once the batch
is answered and before a decision or a lesson is written; the reading of the
frame at the spawn in `skills/implement/frame-reading.md`, the route chosen
under `agentic` in `skills/implement/agentic-route.md`, a decision made after
the frame is committed in `skills/implement/decisions-after-the-frame.md`, the
runs on the real path and the drain of the rows in
`skills/implement/before-the-preflight.md`, and a correction the person gives
during a run in `skills/implement/kept-corrections.md`. The measurement of
the run stands in `skills/verify/orchestration.md`, opened once the pull
request is open and the work item's last segment has handed back, and at a
section of it, where a text cites one. Where no
`agentory/` whose `README.md` opens with the marker stands at any of the
places the opening paragraph of `skills/core/SKILL.md` names, which
`agentic mode` answers by exiting 1, the orchestrator reads
`skills/implement/bootstrap.md` first.

`skills/implement/SKILL.md` is the other half, and the orchestrator opens
the parts of it that the table in its opening names, each at the step the
table gives. The crafter opens the parts of that one its definition names, at
the steps that name them, and never this one, because asking a person and
writing `routing.md` are acts
`agents/crafter.md` leaves to the orchestrator. Every `agentory/…` path here
resolves as `skills/implement/SKILL.md` *Document layout* states (contract rule 11).

## Orchestrator: the order inside a ticket

1. Before the orchestrator opens another file for this step, it holds the
   core once, which the plugin's `SessionStart` hook printed where an
   `agentory/` root stood when the session started. Where no output opening
   `AICD core from` stands in the session's context, the orchestrator prints
   `skills/core/SKILL.md` once, in a message that holds that one command and
   nothing else, and reads the output before it opens another file, because
   the core says how each other file is opened.
   Before the orchestrator collects the questions of the batch, it opens
   `skills/implement/start-of-a-run.md`, and it opens a section of that
   file later where a text cites one.
   The orchestrator opens `skills/implement/reports-and-lessons.md` once the
   batch is answered, before the first reply of the run, and again where it is
   to write a decision or a lesson.
   The orchestrator branches from the branch the pull request lands on,
   which it decides as the paragraph opening **The orchestrator decides
   which branch the pull request lands on** of
   `skills/implement/start-of-a-run.md` states, and writes `routing.md`
   before the first edit (`skills/implement/start-of-a-run.md`
   *Orchestrator: how the work is routed*).
   The orchestrator makes the branch with `git switch`, and a worktree only
   where another session works in the same clone at the same time.
   The orchestrator opens `skills/agent-contract/SKILL.md` once, after it has
   read the core. In every route, the orchestrator's own commands, its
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
   `Implementation` with `the session`. Before the first phase is spawned or
   built, the orchestrator opens `skills/code-review/orchestration.md`. It opens
   `skills/implement/frame-reading.md` *The frame is read against the issue
   at the spawn* for that reading once the framer hands the frame back, and
   again for a finding or a `withheld` reason whose cause is a frame that
   departs from the issue. Before the first build spawn or its own first edit
   of the build, it opens that file's *Each case left out is decided before
   the build* where `frame/design.md` *Cases left out* holds a row, also where
   the session drew the frame. The proofer's rounds follow the build's last
   phase. Before round 1 is spawned, the orchestrator opens
   `skills/code-review/the-rounds.md`. When the build's last phase closes, it
   opens `skills/code-review/dispatch-and-opening.md`. At that phase's close,
   and after each fix pass, the orchestrator takes what
   `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull
   request opens once the work item is cleared* gives on dispatching the
   repository's CI. Before a round, the orchestrator opens
   `skills/implement/before-the-preflight.md` for a leftover a hand-back
   names, or a finding it defers, whose row is bound for a place outside
   the work item's directory. Once no round is to follow, it opens
   `skills/code-review/preflight.md` before the runs on the real path. Once
   the last round leaves no finding open, or once the build's last phase has
   closed where `routing.md` answers `Review` with `straight to the PR` and no
   round runs, the orchestrator reads the dispatched run's state, without
   waiting on it, here and again before the commit that precedes the
   preflight, as that section of `skills/code-review/dispatch-and-opening.md`
   gives, then takes its runs on the real path, as
   `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
   real path* states.
   The orchestrator then drains the rows
   (`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows
   before the broad run, and keep the records*), and writes the prefix
   row of `frame/plan.md` *Judgments of the run*, for every work item,
   whichever route it takes and whichever rung of
   `skills/implement/start-of-a-run.md` *Orchestrator: when a work item is
   required* it stands on. Where `frame/design.md` `## User flow`
   owes the drawing `user-flow.md`, on every route, `straight to the PR`
   among them, the orchestrator obtains it next, before the run below:
   who draws it and how it is committed are the paragraph opening
   **Where `frame/design.md` `## User flow` says the work changes a flow**
   of `skills/code-review/the-rounds.md` *Orchestrator: the rounds end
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
   spawn (`skills/code-review/preflight.md` *Orchestrator: from the preflight
   to the inspector's spawn*), where `agentory/config.json`
   names a check in `Test runner` it starts no gate and spawns the inspector
   with no PID. Once the inspector has handed back, the orchestrator opens
   `skills/code-review/after-the-inspection.md`. Once `inspection.md` reading
   `cleared` is committed, the orchestrator opens
   `skills/code-review/open-pull-request.md`, and then
   `skills/code-review/pr-first-part.md` *Orchestrator:
   the pull request body's first part* and writes the work item's `pr.md`,
   the pull request body's first part, as that section gives it, with its
   `pr.<lang>.md` where the two language keys differ, commits
   them, runs `agentic pr-body` to write the pull request body from them and
   the records, and the pull request opens
   (`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request
   opens once the work item is cleared* owns when, the dispatched run's pass
   among its conditions). The two files are a
   report of the result: no round and no inspection reads them. Once the pull
   request is open and the work item's last segment has handed back, the
   orchestrator opens `skills/verify/orchestration.md` *Measure the run, and
   feed the flow log*, measures the run and posts the reading as that section
   states. Once the pull request is open,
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
  pass takes the working tree (`skills/code-review/the-rounds.md`
  *Orchestrator: the rounds end with a verifying round*).
- A script that reads HEAD: the commit before `agentic gate --preflight`
  holds every record written since the last point, and the gate's record
  with `inspection.md` reach the branch in one commit before the push, as
  `skills/code-review/broad-run.md` *Orchestrator: the broad run beside the
  inspector's spawn* states. A failing run's lines in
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
(`skills/code-review/the-rounds.md` *A regression is routed by comparing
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
