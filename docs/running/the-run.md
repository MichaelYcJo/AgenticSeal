# The run and its handoffs

The orchestrator's rules for the review chain's run and for what it hands
each agent; an agent opens the section its definition cites.

## The run

**The rounds end with a verifying round.** It is spawned after the last fixes are committed. Where the run itself ends is stated in `skills/verify/orchestration.md` *Measure the run, and feed the flow log*, in the paragraph opening **The run ends when the work item's last segment has handed back**. Here and in every other text of the plugin, a sentence that calls a verifying round, a fix pass or an inspection after the work item's first spawned, and neither calls it fresh nor sets it against a resume, means the start that `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gives it, a resume or a fresh spawn. A fix pass is followed by none where its reader is the inspector, by the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party*. It answers every finding the round before closed, on the lines `skills/code-review/SKILL.md` *Earlier rounds* defines.
check: rounds-end-with-verifying-round

**A request's run starts in a fresh or a cleared session, and the clear comes
before the request and its batch.** The orchestrator pays for its context as
`skills/core/SKILL.md` *A document is cut by who opens it and at which step,
so a party opens only what its step needs* states for a spawn, so what a
session held before the request is paid through the whole run (#2118). The
plugin's `PreToolUse` hook on `Agent`, `hooks/spawn-marks-orchestrator.py`,
reports the session's context once, at the session's first spawn of one of
the plugin's agents. The orchestrator goes on, asks the person nothing about
the figure, and says it once in what it next tells the person. A clear after
the batch is not this rule's clear. It moves the run to another session, so
it is a hand-over, taken as `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* states in the paragraph opening
**Where a work item stands**.
check: tests/text/test_a_request_starts_in_a_fresh_session.py

**A round after a work item's first is owed and never weighed: a
`must`'s fix pass owes one, as a merge of the base and a design change
do, and a `should` buys none.** A fix pass is followed by its verifying
round unless the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives
the pass to the inspector. A `should` is fixed in the run only where
its fix is small, read by the inspector or, beside an open `must`, by the
verifying round that `must`'s fix pass owes, and otherwise goes to an
issue, as `skills/code-review/the-rounds.md` *Orchestrator: the rounds end
with a verifying round* states in the paragraph that opens **A `should`
is deferred unless its fix is small**. While a `should` bought a round,
21 of this repository's 32 rounds after a work item's first, and 93 of
Owlery's 184, stood only to read a `should`'s fix (#2064). A design
change is a reframe, or a new phase the owner approved in
`frame/plan.md`, and the first finding round that reviews it starts
again the count of a chain of findings that section reads. The routes
of a regression, and the signals that a run is not converging, are that
section's too. Each route the orchestrator takes is a row of
`frame/plan.md` *Judgments of the run* naming this section; the proofer
writes no line for it. These decisions are the orchestrator's, and the
orchestrator asks no person to make them.
check: tests/behaviour/test_chain_hooks_hardening.py

**A regression is routed by comparing the fix with the frame.** A
regression is a defect a fix pass's own commit introduced. The grounds of
its finding carry the comparison, as `skills/code-review/SKILL.md` *Earlier
rounds* states, and the orchestrator routes the round on it. A work item
the route sends back to its framer gets
`Reframed <date> by <who>, after round <N>.` under the mark at the foot of
`frame/design.md`, written by that framer, and the run goes on with the
redesign's build and its rounds.
check: tests/text/test_the_rules_have_one_owner.py

**A leftover finding goes where somebody will act on it, and the
orchestrator writes why there.** The homes, with when each fits, are the
rows below; the cheapest home that fits is the one to take, and a new
issue is taken only where no open issue owns the ground. A `must` takes rung
1. A `should` takes rung 1 only where its fix is small, and rung 2 or rung
3 otherwise, as
`skills/code-review/the-rounds.md` *Orchestrator: the rounds end with
a verifying round* states once, in the paragraph that opens **A
`should` is deferred unless its fix is small**, and past a chain's
third finding in the paragraph that opens **A chain of findings that
reaches its third finding**. The finding's close block names the
home on its `verdict:` line and the party on its `answer:` line, and no
other record of the work item restates either:

| Rung | When it fits | Where the finding goes |
|---|---|---|
| 1 | the branch owns the unit, or the crafter answers the finding with grounds | the diff, or the round record with the grounds |
| 2 | an open issue already owns the ground | a comment on that issue; the verdict reads `deferred #N` |
| 3 | no open issue owns the ground | a new issue labelled `from-review`, or an `agentory/follow-up.md` row where there is no tracker; the verdict reads `deferred #N` |

**After a work item's first inspection, no inspection starts while a reason
of the newest verdict stands that only the owner can answer, or a question
stands open whose default leaves the issue or has the work item wait for the
answer.** The orchestrator first repairs
what it can and puts such reasons to the owner together, and a run that may
ask nobody ends the work item there. The kept run of #2188 started an
inspection that could not clear, and that inspection cost USD 2.82 with its
gate. How the reasons are sorted, written and answered is
`skills/code-review/after-the-inspection.md` *Orchestrator: once the
inspector hands back*.
check: tests/behaviour/test_the_inspector_inspects.py

**After the batch asked before the first edit, no decision about the
branch's content stops a run, unless the person chose at the outset, under
`manual`, a run that may stop to ask.** Leaving box 1 of
`skills/implement/routing-question.md` *Question 2, the boxes* unchecked is
that choice, and it writes `Automation` `no` into the work item's
`routing.md`. A question put at minute thirty waits for somebody who
may not be there. Where a question arises on a run whose `Automation` row
does not read `no`, the orchestrator looks for its answer in the tree and
in the work item's `frame/questions.md` first. Where neither answers it,
the orchestrator proceeds on the default the question states, and where
the decision is costly to undo, on the choice easiest to undo. It writes that default as one row of `frame/questions.md` whose `Who can answer` cell reads `a person`, and `agentic pr-body` quotes that row in the pull request body, above the changelog, where the owner can overturn it.
A default that leaves the issue's decisions or its *Done when* is no
default the run goes on: the inspector withholds on a change that departs
from the issue (`agents/inspector.md` step 4), so no verdict clears it.
Such a question is one only a person answers, and it stops its one work
item as `skills/implement/agentic-route.md` *Under agentic* states, but it
holds no first inspection of work that is built (#1691, #2017, #2191). A
case the orchestrator defers before the build, within the
limits of `skills/implement/frame-reading.md` *Each case left out is decided
before the build*, is no such default: where it departs from an item of the
issue, that item excepts it. An act the next paragraph withholds from the
run is left for
the person the same way, and is not asked. A question or a remark the owner
raises during the run is taken up when it arrives: the orchestrator writes
it into the frame in place, as
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a
decision made after the frame is committed* states, or it goes into the
code, and it is never deferred to the pull request body. A remark that
corrects an act a later run takes again is also kept for the runs after
this one, in the record `skills/implement/reports-and-lessons.md` *Orchestrator:
where a decision or a lesson is written* names, which the orchestrator of
each later run reads before its batch until the settle writes it into the
section it corrects, and the person is asked no question to keep it. The
plugin's `PreToolUse` hook on `AskUserQuestion`
refuses a call on either of the readings below, unless each question of the
call holds, in its text, the marker `hooks/ask-under-automation.py#MARKER`
holds, followed on the same line by why the question goes to a person, such
as the person having asked for it during the run. The worktree's reading
refuses a call made where a work item's branch is checked out, that work
item's `Automation` row does not read `no` and its `inspection.md` is not
cleared at HEAD, which would say its run has ended. The session's reading
holds the session that orchestrates a run under the routing answer `agentic`
from a worktree of its own. It refuses a call of a session that has spawned
one of the plugin's agents, which a run does only after its batch, while
another worktree of the clone has checked out the branch of a work item
whose `routing.md` the orchestrator answered, whose `Automation` row does
not read `no` and whose `inspection.md` is not cleared at that worktree's
HEAD. A session that has spawned no such agent is refused nothing for
another worktree's run, so a session that opens a new request puts its
batch. A call made where the checked-out work item's row reads `no` and its
run has not ended is refused on neither reading, since the person chose
there a run that may stop to ask. `docs/running/what-a-script-gates.md` *The
checks* states what each hook reads.
check: tests/hooks/test_ask_under_automation.py tests/hooks/test_spawn_marks_orchestrator.py tests/behaviour/test_the_inspector_inspects.py

**An act that leaves the machine waits for the person, except the acts
the plugin's documents order of the run itself: pushing the work item's
own branch and opening its pull request, which are the run's destination,
and every write to the repository's own pull requests, issues and CI that
those documents order of a run.** The writes named here are examples of
that rule, and a write a document orders later is the run's own by the
same rule. Among them are the update of the work item's own pull request
body with what `agentic pr-body` composes
(`skills/code-review/open-pull-request.md` *Orchestrator: the open pull
request*); a decision folded into an issue's body and a comment on an issue
that owns a prevention home (`skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket*); a comment on an issue that owns a
deferred finding and an issue a leftover finding opens, as the table above
gives them; the run's measurement comment on the work item's own pull request
(`skills/verify/orchestration.md` *Measure the run, and feed the flow
log*); and a workflow run on the work
item's branch (`skills/code-review/dispatch-and-opening.md` *Orchestrator: the
pull request opens once the work item is cleared*). What the run writes to
its own repository's pull requests and issues can be edited or closed, and
a workflow run on the branch writes nothing the branch does not own. A
deployment, a publication, any other write to an outside service, any
other message sent and a push to any branch other than the work item's own,
except the merge the next paragraph allows, are acts that wait. The
orchestrator prepares such an act and leaves it for the person as one row
of the work item's `frame/questions.md`: its `Who can answer` cell reads
`a person`, its `Summary` cell names the act in one phrase and its
`Question` cell names it whole, and its `Default until answered` cell says what the run prepared and that
the run did not take the act. The run then goes on to its destination, and the pull request body quotes the row as it quotes a default. On a run whose `Automation`
row reads `no`, the orchestrator may put the act to the person and take it
on their answer. Making and editing on the machine go on without asking: a
scratch file, a file outside the repository and a local `.env` are among
what the run makes and edits. An act that destroys what the run did not
make, such as deleting or overwriting an existing file outside the
repository, `git reset --hard`, `git stash drop` or a migration of a local
database, is taken reversibly, such as by moving a file aside, or is left
for the person as an act that leaves the machine is. A secret's value is
never committed, written into a record, `pr.md` or a commit message, or
sent.

**A person may delegate at the outset the merge into the release branch,
and the run then merges a pull request into it only through
`agentic pr-merge`: a work item's only where its `routing.md` reads
`Merge` `the orchestrator` and no row of `frame/questions.md` waits on
the person's look at the result (`skills/implement/agentic-route.md`
*Under agentic*). It merges the one that moves the release's version
alone only where each work item the release brought reads so.** The person delegates it by their answer to
question 3 of `skills/implement/routing-question.md`, for the one request
that batch belongs to. A merge writes the release branch and not a pull
request's record, so the rule above on writes to the repository's own
pull requests, issues and CI does not cover it, and this paragraph is what
allows it. The command reads the `Merge` row as git carries it at the
pull request's head, and merges only where every check on that head
passed or was skipped, where the work item's `inspection.md` reads
`cleared` at that head, and where the base's tip is in that head; it
squashes, pinned to the head it read, and deletes no branch. The pull
request that moves the version carries no work item, so no inspection
and no `routing.md` of its own are read. In their place the command
reads that the pull request changes one file, outside the records
root, and that each `routing.md` that git carries at its head and not
at the merge base of its head and the default branch reads `Merge`
`the orchestrator`, with one such `routing.md` at least. Those are the
work items the release brought, and the person's answer for them is
the grant. The merge
into the default branch is a release and stays the person's: the command
reads the repository's default branch and refuses a pull request whose
base it is, and reads the pull request's base again after the checks and
refuses one that moved, since nothing pins the base `gh pr merge` merges
into. One call stays between that read and the merge, and nothing closes
it. Nothing refuses a merge typed outside the command, such as a bare
`gh pr merge`, and this paragraph is what holds it. Where the command
refuses, the orchestrator merges nothing by other means, writes no record
for the refusal, since a record after the inspector's verdict would owe the
inspector again, and names the refusal in its report, worded as
`skills/implement/reports-and-lessons.md` *Orchestrator: what the person is told
during a run* states; the merge is then the person's, as it is without the
delegation.
check: tests/skills/test_pr_merge.py

**The orchestrator's judgments of a run are rows of `frame/plan.md` *Judgments of the run*, each with its grounds and the document it stands on.** The decision this section leaves to the orchestrator, a regression's
route, is a judgment and not a sequence, and `skills/core/SKILL.md` *A
judgment stands on a source document, and is written down with both*
asks that it be written where the next session reads it. A decision that changes the frame after its commit is written into the frame itself, and a leftover's home into its finding's close block, so neither takes a row here: a fact written into two records is a pair a later reader finds disagreeing, as 47 of the 88 grounds the inspector withheld on between `v0.60.0` and 2026-12-19 did (#2064). The settle's dry run prints the judgment rows of the released work items and, beside them, for each document judged against, the count in each release of the rows earlier settles removed, which the history still holds, as far back as `skills/settle/SKILL.md` *What the dry run shows* states; `agentic settle --earlier-rows` prints those rows on request. The settling session rewrites the section where one kind of judgment keeps costing rounds, in one release or across several, and deciding that two rows are one kind is its own judgment. A row that keeps a correction the person gave is written as `skills/settle/SKILL.md` *The settling session's procedure* step 5 states. The framer's judgments stand in its *Alternatives considered* and the proofer's in its findings, and neither is copied here.

**The orchestrator's rows of *Judgments of the run* are text, and no script reads them.** What a row states of a change is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*'s, in the paragraph opening **A row the orchestrator writes names a judgment**. A check of the records arm, a subcommand that reads the rows, a hook and an agent field were weighed for these rows and set aside (#1639): the false rows that release 0.39.2's rounds and its inspector named restated what a fold commit changed or judged what a sentence meant, a script reads neither exactly, and a row that holds no inventory of a change has none to get wrong.

## The handoff

**The orchestrator hands an agent coordinates, never prose.** A fact carries
the coordinate that makes it falsifiable — the line, the grep that returned
nothing, the test whose assertion constrains the wording — or is labelled
`executed`, `read` or `unverified`. An aggregate is not a coordinate
(`skills/agent-contract/SKILL.md` rule 5). A claim that flips on
where it is measured says where; a command with two forms names the one it
means and what the other is for; a runner the repository ships is named, not typed into every prompt, and the form handed over is the narrow one.
check: tests/text/test_the_handoff_before_round_one.py

**While an agent runs in the background, the orchestrator reads the age of its transcript at least every 30 minutes, and `frame/plan.md`'s Status column says which phase it has reached.** A foreground call leaves the orchestrator no turn to read it in, and Claude Code's own stall timeout for subagents ends an agent that stalls. The implementer fills the Status column with the commit that closed each phase, so the orchestrator opens it rather than asking. A phase can run for an hour, so the stall signal is the time since the agent's transcript last changed, read through the link that the harness's task output is, with `stat -L`, because the link's own time is the moment it was made. Where the transcript has not moved for 30 minutes, the orchestrator reads the agent's slowest calls with `agentic cost` on that transcript and the processes the agent started, and then decides whether to stop it. A completion notice is never waited on alone: an agent can end without one. An unattended run keeps its machine awake for its whole length, and a spawn prompt asks for a probe that may run past a minute as a background command, never as a foreground `&` followed by `wait`. After the run, `skills/verify/scripts/session_cost.py` reads the transcript.
check: tests/text/test_the_handoff_before_round_one.py

**Where nobody attends the session, the orchestrator spawns each of the plugin's agents, the framer, the crafter, the proofer and the inspector, in a foreground call, an `Agent` call with `run_in_background` set to `false`.** That call returns at the agent's hand-back, so the orchestrator makes no model call while the agent works, where each poll of a background agent pays for the orchestrator's whole context again (#2148). `echo "$CLAUDE_CODE_SESSION_ATTENDED"` prints `0` where nobody attends the session. The exception is a spawn during which the run has a step of its own to take, such as another work item's: that agent runs in the background. The gate's run is no such step, and nor is a wait on a dispatched run of the repository's CI. An agent that `SendMessage` resumed runs in the background too, since a resume has no foreground form.
check: tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py

**Where nobody attends the session, the orchestrator ends no turn while one of the plugin's agents it spawned runs, and waits for the agent's hand-back inside its turn.** Claude Code's print mode, `claude -p`, waits ten minutes after a turn ends for the background agents still running, then stops them and exits, as measured on Claude Code 2.1.340 on 2026-12-10, so an orchestrator that ends its turn after a spawn loses the agent and the run with it (#1927). Where the agent runs in the background, the orchestrator tries to end its turn and waits with the one foreground call the `Stop` hook's refusal gives, which ends at the hand-back or after 540 seconds; where the hook cannot read the agent's transcript, the refusal asks for a wait of a minute at most. It reads the age of the agent's transcript as the paragraph above says, and stops an agent whose transcript has not moved for 30 minutes; once no agent of the plugin runs, the turn may end. The plugin's `Stop` hook, `hooks/wait-for-spawned-agents.py`, refuses the end of a turn where Claude Code reports through `CLAUDE_CODE_SESSION_ATTENDED` that nobody attends the session and the harness lists one of the plugin's agents as running, in a repository that holds a records root. An attended session is refused nothing, since the person there reads the hand-back when it arrives. `docs/running/what-a-script-gates.md` *The checks* states what the hook reads.
check: tests/hooks/test_wait_for_spawned_agents.py
