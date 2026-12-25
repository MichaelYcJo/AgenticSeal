# The routing declaration

Authority for what each routing answer owes at the pull request. Where a
session's routing is checked, at the pull request, is
`docs/checks/the-routing-check.md`. What the pull-request check reads of a
round record is `docs/checks/the-pull-request-check.md`. Update spec and code
together.

## The review arm

**The review arm is the routing check, and it runs at the pull request, never
at the commit.** What it refuses and what it reads are
`docs/checks/the-routing-check.md`. A change confined to `docs/` meets it
as any other change does, because `docs/` is the policy the code conforms
to and review finds defects there as it does in code. A documentation pass
that should reach nobody is routed that way before the first edit, by
declaring `straight to the PR`; it is never inferred from the paths it
touches.
check: tests/skills/test_chain_check.py

### The declaration, and where the check went

**The routing check reads `agentory/threads/<work-item-id>/routing.md` before it
reads anything else.**

| The declaration says | At the pull request |
|---|---|
| through the review chain | a committed `trail/rounds/round-N.md` with no finding left `open`, the last record's `target:` commit at HEAD or followed only by the work item's own records, and, where `agentory/config.json` holds `Test runner` at `local` or no such key, the broad run's `trail/gate.md`, and the inspector's `inspection.md` beside it |
| straight to the PR | where `agentory/config.json` holds `Test runner` at `local` or no such key, `trail/gate.md` beside the work item's records, naming the one broad run the orchestrator took at a SHA the tree can see; and the inspector's `inspection.md` reading `cleared` at HEAD. A draft pull request prints instead of failing, and the declaration is printed either way |
| nothing readable, or no file | each commit's `IADD-Routing` or `AICD-Routing` trailer is judged as `docs/checks/the-routing-check.md` *At the pull request* states; nothing else is checked, and a notice says so |

What the check reads of each round record under the first answer is
`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request*.
check: routing-read-first

**`straight to the PR` owes the inspector's `inspection.md`, and the broad run's
`trail/gate.md` where `Test runner` reads `local` or is absent, and turns off the
reviewer alone, and `Review` has two answers, not three.** Two answers, and not three: a
review's record is worth
something only because somebody other than the author wrote it, and the
contract names a review that certifies itself as what the routing check
exists to catch. What an author's own check leaves that CI can read is what
it ran, the broad gate at a SHA against a base, and that is the broad run's record
`straight to the PR` already owes, or, where a `Test runner` is declared, the check CI
runs on the pull request's head. A change no work item owns
writes no declaration: it takes question 1's last answer, `direct`, or
is routed there under its answer `agentic`, in
`skills/implement/routing-question.md` *Question 1, the mode*.
check: two-review-answers

**There is no standing waiver: a declaration moves the review arm's check to
the pull request, and a change no work item owns writes no declaration and
says so in each of its commits' trailers.** Both answers stay enforced, the
chain at the pull request against the round record and `straight to the PR` against the
inspection and the broad run's record or declared check, and no value means no
enforcement anywhere.
Which declaration applies is settled by the branch it names, looked up from
the pull request's branch. Every way that lookup can fail (a renamed branch,
two declarations naming one branch, a file that will not parse) resolves to
*no declaration*, and at a shared root therefore to **failing the pull
request** whose commits' trailers name the work item: a fail-open here would
be a check a corrupt file switches off.

What it costs:

- A commit on a declared branch is not stopped as it is typed; between the
  declaration and the pull request, nothing local blocks.
- A branch that declares the chain and never opens a pull request is checked
  by nothing, and the `Destination` axis is what makes that a declared state.
- A session that declares nothing is not caught, the limit
  `docs/checks/the-routing-check.md` states.
- In local mode nothing under the root is committed, so no pull-request
  check reads a declaration or a round record.

**A declaration the pull request retired is not one it made**, and neither is
one it only renamed. The rename is how a root move renames every declaration
at once, and the retirement is `agentic settle --apply` removing a released work
item's directory whole. A settle is what tells a retirement from a deletion,
because both leave the file absent at `HEAD`: a declaration whose directory
is gone is asked `chain_check.py#settled` at the merge base, the
predicate `docs/checks/the-fold.md` *The fold, and what tells it from a
deletion* states. Where it holds, the check prints `retired: a settle`;
where it does not, the refusal stands, except where the tree the check reads
has no top-level `agentory` entry (`docs/checks/the-pull-request-check.md` *What
the check reads at the pull request*).

Every record is read as git carries it at `HEAD`, never as the working tree
holds it, because CI never sees a working tree. `--worktree` reads the working
tree instead, for a local check before a commit, and CI keeps the default.
check: a-declaration-removed

**The declaration's rows are written without backticks, and the optional rows are
shipped as placeholders.** A backticked value reads as unanswered.
`templates/records/sdd-routing.md` ships `Review` and `Destination` answered and
`Automation`, `Merge`, `Implementation` and `Planning` as placeholders: a
wrong answer in the first two is caught at the pull request of a shared
root, because the check stops recognising the file and the commits'
trailers name a work item no declaration names, and a wrong answer in the
others is contradicted by nothing, so a file copied and never revisited
lands on not answered rather than on an answer nobody gave. An absent
`Automation` row means nobody was asked, which is why `no` is never written
where the question was not put. An absent `Merge` row means the same, and
`agentic pr-merge` then merges nothing, so each merge stays the person's.
Under `stop before the pull request` nothing runs at the end, the
orchestrator says so in its report to the person, worded as
`skills/implement/reports-and-lessons.md` *Orchestrator: what the person is told
during a run* states, and the broad run's record is owed when a pull request
opens.
check: tests/lib/test_routing.py tests/behaviour/test_waiver_decided_at_start.py

## Why the routing question has its shape

What `skills/implement/routing-question.md` has the orchestrator do stands
in that file. The reasons for those acts stand here, for whoever changes the
question.

**The routing question is asked once.** It is one decision about where the
work goes, and asking a part of it later is the mid-run question the batch
exists to remove. Opening a pull request is an outward-facing act, not a
detail that can wait for the end. Routing asked at the start, the reviewer
in the middle and the pull request at the end would be three waits where one
is due.

**Why question 1's call holds no box.** Three of its four answers settle
every row the boxes write: under `agentic` the orchestrator writes them,
`complete` writes them, and `direct` opens nothing, so under any of them the
boxes mean nothing and are not shown. The harness shows every question of a
call at once, so boxes put beside question 1 would be shown under the three
answers they mean nothing for.

**Why question 3 goes in that call.** Because it means something under three
of question 1's answers, where the boxes mean something under one, and a
call of its own would add a wait under `agentic` and `complete`.

**Why the boxes are a second question.** Three presets beside the four boxes
would pass the cap on a question's options that the paragraph opening **The
ceiling.** states, which is why the shape is two questions rather than one.

**The routing question is the orchestrator's.** `agents/framer.md`'s rule
*You ask nobody anything* is the other half of this, and its step 1 and its
`## Never` tell a framer that arrives to a missing `routing.md` to report it
rather than write one: a declaration written from a guess is a recorded
answer nobody gave.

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

**Why the mark is `agentic`.** A mark read off the ladder would mark
`complete` for nearly every item, because nearly every change alters
observable behaviour and sits above its last rung.

**The order of question 2's boxes.** The first box is a property of the run;
the three below name parties, in the order they run. A reader meeting four
boxes of apparently the same kind reads the first as a fourth party to
switch on, and the separation is the cheapest defence against it.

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
