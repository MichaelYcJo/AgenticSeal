# implement, the route under `agentic`

The orchestrator opens this file where the person's answer to question 1
of `skills/implement/routing-question.md` is `agentic`, before it writes
`routing.md`, and a party opens it where a text it works from sends it to a
paragraph of the file. `skills/implement/orchestration.md` *Orchestrator:
how the work is routed* holds the rest of the routing, the rows of the
declaration among it.

## Under agentic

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

**Each row is chosen for what the item needs**, in the vocabulary of
`skills/implement/orchestration.md` *What the answer writes*:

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
  `crafter` on its own.
- **Review**: `straight to the PR` where the issue fixes the change, as the
  **Planning** bullet says, and the first and the second judged clause of
  `skills/implement/orchestration.md` *A small change* hold of the diff the
  orchestrator expects; the counted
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
  which `skills/implement/orchestration.md` *Orchestrator: how the work is
  routed* sends `straight to the PR`, and work whose done is a person's
  eye, which the paragraph opening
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
| a work item whose pull request opens without the broad run, or the check `Test runner` names, or without a cleared inspection | `skills/core/SKILL.md` *Judgment is not licence to skip a party*; only `direct`, which opens no work item, goes without both |
| `crafter` building with no frame | the crafter builds a phase of `frame/plan.md` and fills its Status cell (`agents/crafter.md` *Order of work*), so an issue that fixes the change stands as no frame: the orchestrator draws the frame of `frame/design.md` and `frame/plan.md` itself before the spawn and writes `Planning` `the session`, unless the **Planning** bullet calls for a framer. The plan it draws holds a `## Phases` table with at least one phase row, as `agents/crafter.md` *Order of work* step 4 reads a frame, and the records arm of the preflight refuses a crafter's work item that holds no such frame (`skills/verify/scripts/gate_records.py`) |
| `framer` recorded where `frame/design.md`'s mark names anyone else | `chain_check.py` refuses it |

**No route drops the inspection, the broad run or the records the checks
read.** `skills/core/SKILL.md` *Judgment is not licence to skip a party*
holds them. An item answered `stop before the pull request` owes the broad
run, or the check `Test runner` names, and the inspector's cleared
inspection when its pull request opens.
Whether a route may drop one of them is the plugin's decision, taken on
its issue #1922 against the benchmark of 2026-12-10, and no orchestrator
decides it for an item.

**Where the choice is written.** For a work item the rows go into
`routing.md`, whose line reads
`Answered <date> by the orchestrator, before the first edit.`, and *Why
this way* names the person who answered question 1 and that answer, and
the answer to question 3 where it was put, then gives each row's grounds
with this section as the document judged against. For `direct`, the
body of the commit that carries the change holds one sentence of grounds,
above the trailer.

**A route is raised when the work outgrows it, and never lowered.** A
`direct` change that grows past its grounds becomes a work item, with its
`routing.md`, before its next commit; the commits already made keep their
trailer, and the pull request's check prints them rather than refusing
them (`docs/checks/the-routing-check.md` *At the pull request*). A work
item routed `straight to the PR` takes the review chain where its diff
reaches what its grounds did not name. An inspector that sees the diff
outgrow the route names it as a note, and the orchestrator that reads the
note raises the route before the pull request opens: the review chain
runs, and the inspector runs again after it.
`Implementation` `the session` takes `crafter` where the frame, once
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
stands: at the reading of `skills/implement/frame-reading.md` *The frame is
read against the issue at the spawn* where a framer drew the frame, and
before its own first edit of the build where it drew the frame itself.
Where a decision rewrites `## Removes` in place, the reading is taken again
before the next round, and a run that reaches a round with no reading takes
it before that round or before it ends the rounds. A row that removes,
moves or narrows an existing test raises the route to the review chain
with the default of three; a row that removes something else, such as a
rule sentence or a copy, keeps it. The no-change block, and a table that
holds only a row naming no removal, such as one whose first cell reads
`nothing`, raise nothing and write no row. A frame with no
`## Removes` section is a gap of the frame, as `skills/implement/SKILL.md`
*The frame is judged before it is built to* defines one, filled before the
build, and the reading is taken once the section stands. A reading of a
section that names a removal leaves one row of `frame/plan.md` *Judgments of
the run*, the raise's row and no second one: its `Judgment` cell asks whether
the route is raised against `## Removes` and answers raised to the default of
three, or kept; its `Grounds` cell names each `## Removes` row the answer
stands on by its first cell, and where the route is kept says why those rows
remove, move or narrow no existing test; its `Judged against` cell names the
paragraph of `skills/implement/agentic-route.md` *Under agentic* opening
**A route is raised when the work outgrows it**.

**After the batch, no question for the person holds an `agentic` run.** A
question that arises is answered by its row's default in
`frame/questions.md`, and where no row stands, by the orchestrator's own
judgment from the code and the policy, or by the choice easiest to undo,
as the paragraph of `docs/running/the-run.md` *The run* opening **After
the batch asked before the first edit** states. The orchestrator writes
each such answer as the one row of `frame/questions.md` that paragraph has
it write and `agentic pr-body` quotes, with its default and its grounds,
and no row of `frame/plan.md` *Judgments of the run* states it again. Its report
to the person names each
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
