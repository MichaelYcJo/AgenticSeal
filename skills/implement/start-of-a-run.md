# implement, the start of a run

The orchestrator opens this file before the orchestrator collects the
questions of the batch, and at a section of it, where a text cites one. It
holds the one batch of questions asked before the first edit, how the work
is routed with the rows of the routing declaration and the test of a small
change, and when a work item is required.

## Orchestrator: what needs a person is asked in one batch, before the first edit

**Two parties read the row of a kept correction.** The orchestrator of every
later run reads each row still under the records root before it puts its
batch: it searches `frame/plan.md` under the root's `threads/` for the row the
paragraph opening **The correction is kept with one row and no question.** of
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
its issue is folded into that issue's body, as
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*
states for a decision made before the frame is committed. What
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
document's path and section, or the row's coordinate, which the paragraph
opening **Two parties read the row of a kept correction.** gives. A spawn
prompt carries such a rule only as that `routing.md` states it. A rule a
person gave for an earlier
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
over. Before the first reply of the run, the orchestrator opens
`skills/implement/reports-and-lessons.md`.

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
commits its records at the points** of
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*
gives that commit, and the commit goes as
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
