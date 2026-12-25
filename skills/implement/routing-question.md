# implement, the routing question

The orchestrator opens this file on either of two conditions, and not
otherwise. The first is that it is about to put the batch of questions to a
person, the routing question among them. The second is that `config.json`
under the `agentory/` root, read before the routing commit, lacks either of the
two language keys. `skills/implement/start-of-a-run.md` holds the rest of
starting a work item, and its *What the answer writes* holds the rows of
the declaration.

## Orchestrator: why the routing question is asked once, at the start

**The routing question is one of the questions
`skills/implement/start-of-a-run.md` *Orchestrator: what needs a person is
asked in one batch, before the first edit* has the
orchestrator ask in one batch before the first edit.** It is one decision
about where the work goes, and asking a part of it later is the mid-run
question the batch exists to remove. Opening a pull request is an
outward-facing act, not a detail that can wait for the end. Routing asked at
the start, the reviewer in the middle and the pull request at the end would
be three waits where one is due.

**Ask question 1 without the boxes, and question 3 beside it where it is
put; the boxes in a second call only under `manual`.** The orchestrator
puts both calls. Question 1's call holds no box, and three of its four
answers settle every row the boxes write: under `agentic` the orchestrator
writes them, `complete` writes them, and `direct` opens nothing, so under
any of them the boxes mean nothing and are not shown. The harness shows
every question of a call at once, so boxes put beside question 1 would be
shown under the three answers they mean nothing for. Question 3 goes in
question 1's call wherever *Question 3, the merge* puts it, because it
means something under three of question 1's answers, where the boxes mean
something under one, and a call of its own would add a wait under
`agentic` and `complete`. No answer of question 1 writes the `Merge` row.
Under `manual` the second call follows the first at once, before the first
edit. Three presets beside the four boxes would pass the cap on a
question's options that *Question 2, the boxes* states in its paragraph on
the ceiling, which is why the shape is two questions rather than one.

**The routing question is the orchestrator's, whether or not a framer runs.**
A subagent in this harness has no `AskUserQuestion` and no equivalent, so a
framer cannot ask. The one moment of human contact is here, before the first
edit, and the order does not change when a framer runs:

```
the orchestrator : ask question 1, with question 3 where it is put; the boxes only under manual
the orchestrator : write routing.md
the framer       : read, judge, write design, plan and questions
the orchestrator : read plan.md against the issue, settle it with the framer, commit routing.md with the frame, spawn the build
```

`agents/framer.md`'s rule *You ask nobody anything* is the other half of this,
and its step 1 and its `## Never` tell a framer that arrives to a missing
`routing.md` to report it rather than write one: a declaration written
from a guess is a recorded answer nobody gave.

## Question 1, the mode

A single-select question, put alone:

| Order | Label | Description |
|---|---|---|
| 1 | **agentic** | The orchestrator reads each work item's issue and the tree and chooses that item's route: which of the framer, `crafter` and `proofer` run. Where a change touches no source and no text an agent or a check reads, a typo in a document for one, it takes `direct` for it. It writes each choice down with its grounds, and you are not asked the route again. |
| 2 | **complete** | Every party runs: the framer frames it, `crafter` builds it, `proofer` reviews it, the orchestrator takes the broad run, the inspector audits it, and the pull request opens. **This is the last question the run puts to you: what it decided for you, and each act it left for you, stand at the top of the pull request.** |
| 3 | **manual** | You set each part: the four boxes below are the answer. |
| 4 | **direct** | This session writes the change itself: no agent, no work item, no frame, no review, no inspection and no `routing.md`. Where the root is shared, every commit ends with the trailer `AICD-Routing: no work item`, and the pull request's check only lists those commits. |

**A label names no destination, and its description says what it turns
off.** A label that names a destination is read as what runs:
`straight to the PR` reads as *call no agents at all*, where that answer
turns off `proofer` alone. So each label names a mode, each description
says what its answer does, and the exit's description names every party and
record that does not run or is not written.

**The exit is last.** It is the least-verified path and one click, so it
sits where a reader's eye lands last, and its description states the cost.
It stays visible in use where the root is shared: every commit it covers,
whether the person chose it or the orchestrator chose it under `agentic`,
says `no work item` in its trailer, and the pull request's check prints
each one.

**Question 1 is put every time, whatever the ladder reads, and `agentic` is
the answer marked.** The person chooses the route, even for a typo fix, and
choosing `agentic` leaves each item's route to the orchestrator, which reads
the item on the ladder of `skills/implement/start-of-a-run.md`
*Orchestrator: when a work item is required* among what it weighs
(`skills/implement/agentic-route.md` *Under agentic*). A mark read off the ladder
would mark `complete` for nearly every item, because nearly every change
alters observable behaviour and sits above its last rung. The mark is
` (Recommended)` after the label, and the options keep the order of the
table above, so the marked answer comes first and the exit stays last.

## Question 2, the boxes

A `multiSelect` question, asked only under `manual`.

**The order is the specification.** The first box is a property of the run;
the three below name parties, in the order they run. A reader meeting four
boxes of apparently the same kind reads the first as a fourth party to switch
on, and the separation is the cheapest defence against it. The
orchestrator puts the boxes in its `AskUserQuestion` call in the order of
the table below.

| Order | Box | Checked | Not checked |
|---|---|---|---|
| 1 | **run end to end without stopping to ask** | the run asks you nothing after this batch, and what it decided for you stands at the top of the pull request where one opens; `Automation` = `yes` | **this run may stop to ask**: you may be asked during the run; `Automation` = `no` |
| 2 | **implement with `crafter`** | spawn the subagent; `Implementation` = `crafter` | **this session writes the code**; `Implementation` = `the session` |
| 3 | **review with `proofer`** | the review rounds run; `Review` = `through the review chain` | **nothing reviews this code before the pull request**; `Review` = `straight to the PR` |
| 4 | **open the pull request** | push it and open one; `Destination` = `open the pull request` | **the branch is handed back, committed and unpushed**; `Destination` = `stop before the pull request` |

**What is checked is the answer, and each box is a row of the declaration**,
which is why each box's description carries its unchecked meaning too: that
is the half a label cannot say. Box 1's unchecked half is the one most easily
misread: `no` says this run may stop to ask, never that a person did the work
by hand.

**The ceiling.** `AskUserQuestion` allows at most four options per question.
Question 1 and question 2 each sit at exactly four. **Both are fully spent:
a fifth answer or a fifth box breaks this shape.** Whoever adds an answer
to question 1 needs another shape for the routing question, and whoever
adds a box to question 2 needs another question of boxes or a preset that
hides the axes. Question 3 holds two answers.

## Question 3, the merge

A single-select question, put once per request in the call that holds
question 1, and only where the request's pull requests go into a branch
other than the repository's default branch, such as the release branch
(`skills/implement/start-of-a-run.md` *Orchestrator: how the work is
routed*). Where they go into the default branch, it is not put.

| Order | Label | Description | Writes |
|---|---|---|---|
| 1 | **merge into the release branch** | Once a work item's pull request is cleared by the inspector, every check on its head passed, and no question waits on your look at the result, the session merges it into the release branch with `agentic pr-merge`, a squash pinned to that head. It also merges the pull request that moves the release's version alone and carries no work item, once every check on its head passed and every work item of the release answered this way; no inspector reads that pull request. The command refuses the default branch: the merge into it is a release, and it stays yours. | `Merge` = `the orchestrator` |
| 2 | **leave each merge to me** | The run ends at each open pull request, and you merge it. | `Merge` = `the person` |

**Neither answer is marked.** The answer grants a permission the session
does not have, and a mark would propose the grant. Both answers continue:
under the first a work item ends at its merge, or at its open pull request
where `agentic pr-merge` refuses or where a row of `frame/questions.md`
waits on the person's look at the result (`skills/implement/agentic-route.md`
*Under agentic*), and under the second at its open pull request.

**Only the person's answer writes the row.** Under `agentic` the
orchestrator writes the row the person answered and never chooses it: a
delegation is a permission only the person grants
(`skills/implement/agentic-route.md` *Under agentic*). Where the batch
reaches no person, the row reads `the person`, because a permission is not
granted on a default. What the delegation lets the run do, and what holds
the merge into the default branch, is `docs/running/the-run.md` *The run*.

## What each answer writes

Question 1's first three options and question 2's four boxes write the same
rows; what differs is who chose them and how many clicks it took.

**Question 3's answer writes the `Merge` row under every answer of
question 1**, into the `routing.md` of each work item the request opens.
Where question 3 is not put, no `Merge` row is written, and an absent row
reads as never asked, so each merge stays the person's. Under `direct` no
work item opens, and the answer writes nothing.

**`complete` writes all four party rows at their checked values**, plus
`Automation` = `yes`. Ticking all four boxes under `manual` writes the same
rows.

**Under `agentic` the orchestrator writes `Automation` = `yes` for every
item**, with the party rows it chose for the item. Where the person's
answer is `agentic`, the orchestrator opens
`skills/implement/agentic-route.md` before it writes `routing.md`, and its
*Under agentic* gives the grounds of each row. A run that may stop to ask
is the person's choice, made by leaving box 1 unchecked under `manual`
(`skills/implement/agentic-route.md` *Under agentic*).

## Orchestrator: a question in the batch names its answers

**A question in this batch names its answers, and every answer continues.**
"Should I release this?" and "should the proofer review it?" both have a `no`
that leads nowhere: under it, the orchestrator holds finished work with no
destination. So the orchestrator puts no yes-or-no question whose `no`
leaves finished work with no destination. It asks instead which of two
named paths the work takes, and says what each one does.

## Orchestrator: the two language keys

**The two language keys join the batch wherever either is missing.** Before
the routing commit, the orchestrator reads `Commit and pull request
language` and `Record language` in `config.json` under the `agentory/` root.
Where both stand, nothing is asked. Where either is absent in any of the
four ways `templates/setup/config.md` *An absent language key is a refusal
at the pull request body, and never at a commit* names, the batch asks for
both, as
`skills/implement/bootstrap.md` step 1 asks for them at first setup: the
recent titles from `gh pr list --state all --limit 10` stand beside the
question, and the language read from them is the option listed first. The
routing commit writes both keys into the file's object, each as
`"<key>": "<answer>"`. A later work item of the same request asks nothing:
where its base lacks either key, its routing commit writes the answers the
request's batch gave. Where the batch reaches no person, because the run is
unattended, the orchestrator writes both keys as the language it reads the
titles in, and as `English` where the list gives none. `routing.md` *Why
this way* then says in one sentence that the two keys were written as a
default taken until answered, naming the language and what it was read
from, and `pr.md` quotes that sentence. A repository whose `config.json`
predates the keys is caught here, at its next work item, before the
refusal the paragraph cited above gives reaches its pull request body.
