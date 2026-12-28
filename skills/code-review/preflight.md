# code-review, from the preflight to the inspector's spawn

The orchestrator opens this file once no round is to follow, before the runs
on the real path. `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared* states
when the pull request opens, and `skills/code-review/pr-first-part.md`
*Orchestrator: the pull request body's first part* what the body's first
part holds. This file holds the steps from the preflight to the inspector's
spawn. What follows the inspector's hand-back stands in
`skills/code-review/after-the-inspection.md`, what only a repository that
takes its own broad run needs stands in `skills/code-review/broad-run.md`,
and the steps that open the pull request, with the repairs an open one
takes, stand in `skills/code-review/open-pull-request.md`. What this file,
`skills/code-review/after-the-inspection.md`,
`skills/code-review/broad-run.md` and
`skills/code-review/open-pull-request.md` have the orchestrator tell the
person, a refused merge and a failed check among it, is worded as
`skills/implement/reports-and-lessons.md` *Orchestrator: what the person is
told during a run* states.

## Orchestrator: from the preflight to the inspector's spawn

**Where `agentory/config.json` holds `Test runner` at `local` or no such
key, `trail/gate.md` and `inspection.md` are read at the pull request**, so
five more steps come before it opens: the preflight, the check of the
records the body is composed from, the broad run and the inspector's spawn,
which start together, and the pull request body, written once the inspector
has cleared the work. The orchestrator takes them once the runs on the real
path that `skills/implement/orchestration.md` *Orchestrator: the order
inside a ticket* places before the preflight are taken, the work item's
`changelog.md` states what the work item ships, and every row
`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows
before the broad run, and keep the records* names has reached its
destination. Then it runs `agentic unverified <item>`, `<item>` being the
work item's directory, and reads the exit code directly; on 1 it repairs the
memo at the line the output names, a memo of the old form as
`skills/implement/SKILL.md` *4. The closing memo holds only what the diff
cannot show* states in the paragraph opening **A memo of the old form is
rewritten**, and the repair waits uncommitted for the one commit of the
paragraph opening **Run `agentic pr-body <item> --records` on the working
tree** below, since the command reads the files and not HEAD. Each row the
command prints as open whose answerer opens `before the preflight`, in the
kinds `skills/implement/SKILL.md` *4. The closing memo holds only what the
diff cannot show* gives, is a run the orchestrator takes and closes before
the preflight, as `skills/implement/before-the-preflight.md` *Orchestrator:
the runs on the real path* states for a run on the real path, and no row of
another opening is, the broad run's row, spelt `the broad run`, and the pull
request's checks row, spelt `` the pull request checks, `<path>` ``, among
them. The broad gate of contract rule 2 runs after the preflight, so the
broad run's row stays open through the inspection, whose step 5 reads the
gate's record that answers it where a gate ran. The pull request's checks
row, which gives a platform's cases to the checks of this work item's own
pull request, stays open through the inspection and the pull request, and
`agentic pr-wait` reads its answer once the pull request opens, unless a
dispatched run of `skills/code-review/dispatch-and-opening.md` that covers
HEAD had passed at the read before the preflight's commit, which then closes
the row the run answered. Every other row stays as it stands. The command
decides nothing. `docs/layout/the-record-layout.md` *A change writes
fragments, never a shared file* names the party that writes that fragment. The
preflight and the broad run are the orchestrator's, and no agent takes either.
**Run `agentic pr-body <item> --records` on the working tree and repair each
record it refuses, commit every record written since the last point in one
commit, run `agentic gate --preflight --base <base>` at that commit, and on
its exit 0 start `agentic gate --base <base> --record <item>` in the
background and spawn `inspector` at the same commit**, the audited commit,
with the base, the work item's directory, the issue and the path of
`trail/gate.md` in the branch's working tree, where the gate writes, and with
no pull request body. No spawn of the inspector waits on the dispatched run:
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request
opens once the work item is cleared* states when the run is read and what it
holds. Where `Test runner` reads `local` or is absent, the orchestrator opens
`skills/code-review/broad-run.md` before it starts the gate, for the gate's
log and PID, for what the spawn's prompt then names, and for what follows the
run's end. Where nobody attends the session, the inspector's spawn is a
foreground call and a resumed inspector is waited for with the call the `Stop`
hook gives, both as `docs/running/the-run.md` *The handoff* states, and no
call of the orchestrator waits on the gate or on the dispatched run while the
inspector works. Where `gh` cannot read the issue, in the cases
`agents/inspector.md` *Job* names, name `<scratchpad>/<work-item-id>/issue.md`
in every spawn of the inspector the run makes: this one, each one again that
this file, `skills/code-review/after-the-inspection.md`,
`skills/code-review/broad-run.md` or `skills/code-review/open-pull-request.md`
gives, and the one after a merge from the base that
`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base
into the branch* gives. Before each such spawn, write the issue body there, as
the session read it, where the scratchpad of the session that spawns does not
hold the file, as before the first spawn and in a later session that resumes
the run. Where `gh` reads the issue, write no file and name none.

**Where `agentory/config.json` names a check in `Test runner`, no broad run
is a step of the order above, and the inspector is spawned with no PID.**
The orchestrator takes the same steps with no `agentic gate --record` and no
`gate.pid`, `gate.exit` or `gate.log`: after the preflight's exit 0 it
spawns `inspector` at the audited commit, which reads no gate record
(`agents/inspector.md` step 5), and no `trail/gate.md` is committed, since
none is written. The `--base` of `agentic pr-body` is the ref
`skills/verify/scripts/gate_base.py#resolve_base` gives for the base, where
no report of a gate names it. The broad run's row of the closing memo, spelt
`the broad run`, stays open into the pull request, where `agentic pr-wait
<N>` reads the check's result, as the pull request's checks row stays open.
The paragraph opening **On the broad run's exit 1 spawn nothing more.** of
`skills/code-review/broad-run.md` reads where a gate runs, and a failure of
the declared check is the exit 1 row of the table of
`skills/code-review/open-pull-request.md` *Orchestrator: the open pull
request*.

**`agentic pr-body <item> --records` runs before the preflight's commit and
before the gate and the inspector start, so a record the body would refuse is
repaired inside that commit, before the inspector reads it.** It composes the
part of the body below the line `skills/code-review/scripts/pr_body.py#HEADING`
holds, the quotes' section among it, writes no file and composes no first
part, so none is owed yet, and it reads `pr.md` for this machine's paths and
for nothing else. It refuses the line of any file of the work item's directory
that names this machine's home directory or a worktree's path, so a record
that quotes a command as typed is repaired as any other refused record is. It
reads `trail/gate.md` as it stands before the gate writes, and the body written
after the verdict reads the run block the gate added. On exit 1 its `refused:`
lines name a record's file and line, a language key `config.json` lacks, or the
work item's directory: repair that record or write that key and run
the command again before the commit and the preflight, so that the repair is
read by the inspector and lapses no verdict. Where a repair follows a `cleared`
verdict, it lapses that verdict and owes the inspector again, which is the cost
this run is placed to avoid.

**Pass the base as a plain branch name, and quote the lines only the gate can
tell.** The gate resolves the base to the ref CI reads, in the order
`docs/running/the-broad-gate.md` *What the gate runs* gives. The
orchestrator quotes, as printed, in its report to the person and not in
the pull request body, where
resolving the base moved it, where the run handed itself to the tree's copy
of the gate, and its `outputs kept under agentic-gate-<random>/` line. Each is
a fact a reader learns from nowhere else, and no record holds it, so
`pr.md`, which quotes records alone, cannot quote it.

**The preflight is the orchestrator's, and it is not the broad gate.** It runs every
arm of the gate except the `Broad gate` command, in the gate's order and over
the same resolved base, once every refusal of the key has been applied; the
key is read and its command is not run. It takes seconds where the broad
run takes a suite, so a refusal on a record arm, which the broad run would
return after that suite, arrives before it. The chain arm judges as at a
ready pull request whatever the pull request's state, so a refusal on a
record arm, a verifying round owed among them, fails the preflight before
the pull request exists. The arms that read what is written after the gate,
`trail/gate.md`, `inspection.md` and the body, print and do not fail, and
so does a records line in the words of
`skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED`, which the
inspector answers in `inspection.md`. Read
its exit code directly and take the broad run only on 0. On 1 its
`PREFLIGHT FAILED` lines name each failing arm with its first lines and the
file holding the rest. Where a line names a round record with the words
`skills/code-review/scripts/chain_check.py#VERIFYING_ROUND` holds, no edit
of a record answers it: start the verifying round it owes, as
`skills/code-review/the-rounds.md` *Orchestrator: the rounds end with a
verifying round* states, commit its record, and run the preflight again.
The records arm (`skills/verify/scripts/gate_records.py`) names a record
of a judged work item that its own reader refuses, or a fact of it the tree
does not hold: a `gaps.md` the reader of `agentic unverified` refuses, a
`## Phases` table the reader of `agentic path` refuses, a phase whose
`trail/phases/phase-N.md` stands while its Status cell is empty, under a
`crafter` route a phase whose Status cell names a commit while no such
record stands, under the same route a work item that holds no frame, which
is no `frame/design.md`, no `frame/plan.md`, or a plan whose `## Phases`
table holds no phase row, and an open row of `gaps.md` whose
`answerer:` value holds none of the openings of the kinds
`skills/implement/SKILL.md` *4. The closing memo holds only what the diff
cannot show* gives, opens `before the preflight`, or names a coordinate
that does not resolve: a phase the `## Phases` table does not hold, or a
path where no file stands; and a closed row of the memo whose `closure:`
value opens with neither of the openings `skills/implement/SKILL.md` *A
closed row's `closure:` line names exactly what closed the item* gives, or
names a commit the work item's branch does not hold or a record of the work
item where no file stands. A memo, a table, a Status cell or a phase record is
repaired in the work item's records. A `crafter` route with no frame is the
combination the row *`crafter` building with no frame* of
`skills/implement/agentic-route.md` *Under agentic* says does not stand, and
is repaired as that row says. An `answerer:` value that holds no opening is
spelt in the opening of its row's kind; a
row spelt `before the preflight` is closed by its run, or closed on the
record that gives its run to a later act and opened again in that kind, as
`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
real path* states; and a coordinate is corrected. A value that names a
person is no opening: the person's item stands in `frame/questions.md`, and the row of
the memo is closed `` recorded in `frame/questions.md` ``. A closed row in
neither opening is spelt in the one that names what closed it, from what
its `closure:` line already says, with the command and the commit a command
read or the record that holds the closing; where the line names neither, the
row is opened again until its run is taken. A closed row's commit or path that does not
resolve is corrected. Commit each repair, and run the preflight again.
On any other refusal, correct the record, commit, and run it again. On 2
it refused before anything ran, and
a refusal about the key goes to a person, as
*A refusal about the `Broad gate` key* below says. It writes no file and
prints no `BROAD GATE` line, so nothing it prints reads as the broad run's.
A line the check names as not read, a fence near the opener of an `aicd`
block, changes no exit code, and its lines are fields of nothing. Where the
preflight's output or the proofer's hand-back names one, read it against the
record's template: where it meant a block, correct its opener to three
backticks and `aicd` alone, commit, and run the preflight again.
An orchestrator that skips the preflight loses only time: the broad run asks
the same arms, and refuses the same way after its suite.

**Every spawn of the inspector follows the preflight at the commit it
audits.** The first spawn and each one again, the spawn after a repair of
the records alone among them, follows an exit 0 of `agentic gate --preflight
--base <base>` run at the commit the spawn audits, so the records arm has
read the records of every tree an inspector audits. Each run of the
inspector after the work item's first, by this file, by
`skills/code-review/after-the-inspection.md`,
`skills/code-review/broad-run.md` or
`skills/code-review/open-pull-request.md`, or by
`skills/code-review/merge-of-the-base.md`, is a resume or a fresh spawn as
the paragraph opening **A verifying round and an inspection** of
`skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh
crafter, and a fix pass resumes the implementer* gives, and the preflight
precedes it either way. No inspection after the work item's first starts
while a reason waits on the owner, as the paragraph opening **Each reason is
sorted before any is repaired** of
`skills/code-review/after-the-inspection.md` states. Where the preflight
already exited 0 at that commit,
as for a spawn at the commit the last spawn audited, it is not run again.
Where it exits other than 0, spawn no inspector: repair what its lines name,
commit the repair, and run it again, and the spawn is at the commit that
passes it.

**A refusal about the `Broad gate` key goes to a person, and the run stops
until they answer.** The orchestrator's broad run comes back exit 2 two
ways that are about the key rather than about the work: the repository
declares no key, or its key holds a command the gate would not run as the
command it reads as. Neither is the orchestrator's to settle, and no
agent's: the key is the one value in this flow only a person may write,
because there is no default and the broad run covers exactly what a person
wrote. The orchestrator puts the gate's own sentence in front of whoever
owns the repository, names `/agentic:config` as where they answer it, and
opens no pull request until they have. A key filled in to get past the
refusal makes the broad run cover a command the person never saw.
