# code-review, from the preflight to the open pull request

This file is the orchestrator's, opened at the step
`skills/code-review/SKILL.md` names. `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared* states when
the pull request opens, and `skills/code-review/pr-first-part.md`
*Orchestrator: the pull request body's first part* what the body's first
part holds. This file
holds the steps that get it there and the repairs an open pull request
takes. What this file has the orchestrator tell the person, a refused merge
and a failed check among it, is worded as `skills/implement/reports-and-lessons.md`
*Orchestrator: what the person is told during a run* states.

## Orchestrator: from the preflight to the open pull request

Once `inspection.md` reading `cleared` is committed, write and commit `pr.md`,
with `pr.<lang>.md` where the two language keys differ, run `agentic pr-body`
to write the body file, and open the pull request with it,
`gh pr create --body-file <that file>`. That run writes the inspection mark
where the repository turns it on (`docs/forms/the-inspection.md` *The
inspection*). CI runs then, and again on every push to it. The pull request's
check reads the body against what `agentic pr-body` composes at HEAD and
refuses a ready pull request at each line where they differ
(`skills/code-review/scripts/chain_check.py#body`). Such a refusal asks for
`agentic pr-body` once more on the body file, and the file sent to the open
pull request with the `gh api -X PATCH` call below. No inspector runs for it,
since the body is not a record.

**The orchestrator runs `agentic pr-wait <N> --once` before each push to the
pull request's branch, and `agentic pr-wait <N>` when the pull request opens
and after each push, and acts on the exit code as the table below gives
it.** The wait reads pull request N's checks at the checkout's HEAD, which
is the commit the orchestrator pushed last. It reads the checks of every
workflow on the pull request, because a single workflow's run, watched
alone, can pass while another workflow's check fails. Its one limit is on
the start, the time for a check of a `pull_request` run to be listed on
HEAD. Once one is listed, no time limit applies: the wait ends when no
check is pending, or at exit 3 where the pull request's head leaves HEAD,
since no check of HEAD can be read after that. Where the repository's
`config.json` declares `Rerun wait` (`templates/setup/config.md` *Rerun
wait*), a cancelled check whose job no runner took counts as pending for
the seconds the key names, so the repository's own rerun can start and the
wait answers from it. A repository that declares no key gets no such hold.
The read before a push
reads the pull request's state alone, waits on nothing, and exits 0, 4 or
5.

| Exit | When | What the orchestrator does |
|---|---|---|
| 0 | every check on HEAD passed or was skipped; under `--once`, the pull request is open | treats the pull request as checked at HEAD, except after a merge whose broad run the pull request's checks stood in for, where it first takes the conditions `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* gives that stand-in; under `--once`, pushes |
| 1 | a check on HEAD failed or was cancelled, or, where `agentory/config.json` names a check in `Test runner`, that check is skipped or not listed, and the output names each such check | for a named check that was cancelled and whose line does not say that no runner took its job, reads that check's run by `skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens once the work item is cleared* before any log, and for a job no runner took reruns once and runs the wait again, and at a second time says so in its report, does not treat the pull request as checked and does not return the work to the loop; takes a named check of that run that failed and whose job needs the job no runner took, the check `Test runner` names among them, as part of the same state, so it opens no log of it and counts neither its first nor its second failure as a failure of the work; does not rerun where that section withholds the rerun for another failed job; for every other named check, reads its log and repairs the work, except where the check failed only in a test file the newest run block of `trail/gate.md` names on its `on-base:` or `on-base-by-hand:` line, where a gate record stands and it repairs nothing, says in its report the file and the check, does not treat the pull request as checked, asks the person nothing and leaves the pull request open for the person; for the check `Test runner` names, where its logs show a failure in a file the diff does not reach, reruns the failed jobs once with `gh run rerun <run> --failed` and waits again, and at a second failure, or at a failure the diff reaches, returns the work to the implement and review loop, which `skills/verify/orchestration.md` *The broad gate*'s *Three returns and stop* counts; for a check whose line says that no runner took its job, which names no defect of the work, reads no log, runs the wait once more, and at a second exit 1 that names the same check says so in its report and does not treat the pull request as checked |
| 2 | the command could not ask `gh` or `git`, or could not read the answer, and the output names the command and what it printed | reads the output, and takes nothing about the pull request as known |
| 3 | within the limit on the start, the pull request's head never became HEAD, GitHub never said whether the pull request is mergeable, or no check of a `pull_request` run was listed on HEAD; or, after the start, the head left HEAD. The output names the one cause that held and the commits it concerns | says in its report the cause the output names about those commits, waits no longer, and does not treat the pull request as checked |
| 4 | `state` is `MERGED` | pushes nothing more to the branch, and puts the repair on a new branch cut from the base, which holds the work |
| 5 | `state` is `CLOSED` | pushes nothing, and says in its report that the pull request was closed with a repair pending |
| 6 | `state` is `OPEN` and `mergeable` is `CONFLICTING` | merges the base into the branch, as `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* states for a conflict with the base |

**Where the work item's `routing.md` reads `Merge` `the orchestrator`, the
orchestrator runs `agentic pr-merge <N>` from a checkout of the work item's
branch at the point where it would otherwise hand the pull request over**:
after `agentic pr-wait <N>` exits 0, and where the pull request's checks
stand in for the broad run, once the conditions
`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base
into the branch* gives that stand-in hold at HEAD. The
command reads the checks, the inspection, the base's tip and the pull
request's base again at the merge, and `docs/running/the-run.md` *The
run* states what it allows. At exit 0 the pull request is merged into
the release branch. At exit 1 a read did not
hold, and the output names each; at exit 2 the command could not ask
`gh` or `git`, or could not read the answer. At either, the orchestrator
takes what `docs/running/the-run.md` *The run* gives a refusal, names in
its report what the output names, and leaves the pull request open for
the person. A pull request that still waits on a person's look at the
result is merged by no command: `skills/implement/agentic-route.md`
*Under agentic* leaves its merge to the person.

**Where every work item the release brought reads `Merge` `the
orchestrator`, the orchestrator runs `agentic pr-merge <N>` for the pull
request that moves the version alone**, from a checkout of that pull
request's branch, after `agentic pr-wait <N>` exits 0. No inspector reads
it, and the command reads its checks, its one changed file and the
release's `Merge` rows instead of an inspection. At exit 1 or 2 the
orchestrator takes what the paragraph above gives a refusal.

**The stated limit: a defect that only one platform shows is found when the
pull request opens, after the inspector, where no dispatched run is read
before the inspector.** The paragraphs of
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens
once the work item is cleared* that dispatch the repository's CI state in
which cases that is. Its fix is a commit outside the work item's records, so
it takes the repair path below: a verifying round on its diff where the
row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is
not licence to skip a party* gives it to a round, the runs on the real
path, the broad run again where one is taken, and the inspector again, which follows the
preflight as the paragraph opening **Every spawn of the inspector follows the
preflight** below states. Nothing else is built for it. The pull request
stays open through that repair, the inspector's next spawn waits as that
section of `skills/code-review/dispatch-and-opening.md` states for a repair pushed
to an open pull request, and no run of `agentic pr-body` on its body
file comes before the repair's inspection.
Whenever the inspector's next `cleared` verdict is committed while the pull
request is open, after this repair, a merge from the base or any other
repair, and after a merge from the base that owes no inspector
(`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the
base into the branch*), run `agentic pr-body --base <base>` on the
body file and give the file to the open pull request with
`gh api -X PATCH repos/<owner>/<repo>/pulls/<N> -F body=@<file>`, not
`gh pr edit`: that command's GraphQL query has stopped on an error about
Projects (classic), and the REST call sends the body alone. The body sent
before that verdict carries no inspection mark, since the inspection it stood
on had lapsed, and only a run after the verdict can write the mark the
`Pull request inspection mark` key asks for.

**A repository that still opens a draft is not refused.** On a draft
`chain_check` prints what it would refuse and exits 0, and `hygiene`'s
`ready_for_review` event re-runs it when the draft is marked ready, so the
record is still owed then. No pull request marked ready is exempt,
whatever its base.

**Where `agentory/config.json` holds `Test runner` at `local` or no such
key, `trail/gate.md` and `inspection.md` are read at the pull request**, so five
more steps come before it opens: the preflight, the check of the records the
body is composed from, the broad run and the inspector's spawn, which start
together, and the pull request body, written once the inspector has cleared
the work. The
orchestrator takes them
once the runs on the real path that `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* places before the preflight are
taken, the work item's `changelog.md` states what the work item ships, and
every row
`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows before
the broad run, and keep the records* names has reached its destination.
Then it runs `agentic unverified <item>`, `<item>` being the work item's
directory, and reads the exit code directly; on 1 it repairs the memo at
the line the output names, a memo of the old form as
`skills/implement/SKILL.md` *4. The closing memo holds only what the diff
cannot show* states in the paragraph opening **A memo of the old form is
rewritten**, and the repair waits uncommitted for the one commit of the
paragraph opening **Run `agentic pr-body <item> --records` on the working
tree** below, since the command reads the files and not HEAD. Each row the
command prints as open whose answerer opens `before the
preflight`, in the kinds `skills/implement/SKILL.md` *4. The closing
memo holds only what the diff cannot show* gives, is a run the
orchestrator takes and closes before the preflight, as
`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
real path* states for a run on the real path, and no row of another
opening is, the broad run's row, spelt `the broad run`, and the pull
request's checks row, spelt `` the pull request checks, `<path>` ``, among
them. The broad gate of contract rule 2 runs after the preflight, so the
broad run's row stays open through the inspection, whose step 5 reads the
gate's record that answers it where a gate ran. The pull request's checks row, which
gives a platform's cases to the checks of this work item's own pull
request, stays open through the inspection and the pull request, and
`agentic pr-wait` reads its answer once the pull request opens, unless
the dispatched run of `skills/code-review/dispatch-and-opening.md`, read before
the inspector's spawn, answered it and closed its row. Every
other row stays as it stands. The command decides nothing.
`docs/layout/the-record-layout.md` *A change writes fragments, never a shared
file* names the party that writes that fragment. The preflight and the broad
run are the orchestrator's, and no agent takes either.
**Run `agentic pr-body <item> --records` on the working tree and repair each
record it refuses, commit every record written since the last point in one
commit, run `agentic gate --preflight --base <base>` at that commit, and on its
exit 0 start `agentic gate --base <base> --record <item>` in the background
and spawn `inspector` at the same commit**, the audited commit, with the base,
the work item's directory, the issue and the path of `trail/gate.md` in the
branch's working tree, where the gate writes, and with no pull request body.
Each spawn of the inspector waits on the dispatched run that
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request opens
once the work item is cleared* gives it to wait on. No other run of the
suite and no build runs beside the gate, and the
inspector does. The gate takes the one broad pass now that the build and
any review rounds have ended and, on a run that passed or on one whose
failures are all in files the base fails too, appends its run block to
`trail/gate.md`. `skills/verify/orchestration.md` *The broad gate* says
what the run covers and what each word beside a failing file means. Send
its output to `<scratchpad>/<work-item-id>/gate.log`, making the directory
first. The command that starts the run first removes a `gate.exit` an earlier
run of the work item left there, then writes to `gate.pid` beside the log the
PID of a process that stays alive until the exit code is written, and as its
last act writes the gate's exit code, a decimal number alone, to `gate.exit`.
With `<dir>` for `<scratchpad>/<work-item-id>`, `rm -f <dir>/gate.exit;
(agentic gate --base <base> --record <item> >"<dir>/gate.log" 2>&1; echo $?
>"<dir>/gate.exit") & echo $! >"<dir>/gate.pid"` is such a command. Spawn
the inspector once `gate.pid` stands, and name in its prompt the PID the
file holds, as a number, and no path of `gate.pid`, `gate.exit` or
`gate.log`. Where nobody
attends the session, the inspector's spawn is a foreground call and a
resumed inspector is waited for with the call the `Stop` hook gives, both as
`docs/running/the-run.md` *The handoff* states, and no call of the
orchestrator waits on the gate meanwhile. Once the run ends,
as `gate.exit` or the PID's absence shows, read the whole log and the exit code
from `gate.exit` directly. Where
`gh` cannot read the issue, in the cases `agents/inspector.md` *Job* names,
name `<scratchpad>/<work-item-id>/issue.md` in every spawn of the inspector
the run makes: this one, each one again that this section gives, and the one
after a merge from the base that `skills/code-review/merge-of-the-base.md`
*Orchestrator: a merge of the base into the branch* gives.
Before each such spawn, write the issue body there, as the session read it,
where the scratchpad of the session that spawns does not hold the file, as
before the first spawn and in a later session that resumes the run. Where
`gh` reads the issue, write no file and name none. The inspector audits the
work against the issue and the tree, waits for the gate's run to end on the
PID its prompt names, reads the gate's record once, before its verdict, and
writes `inspection.md` (`docs/forms/the-inspection.md` *The inspection*); it
runs nothing broad. Where the run beside it ends with no run block at the
audited commit, it writes no verdict and hands back with nothing written
(`agents/inspector.md` step 5); where its prompt named no PID, a record with
no run block at the audited commit comes back
`Verdict: withheld reason: no broad run at HEAD`. A spawn that no gate runs
beside, as after a merge of the base, after an `Answered` line or after a run
that ended, names no PID, and the inspector reads the record at once.
**Commit `trail/gate.md` once the gate has written it, and `inspection.md`
once the inspector has**, in one commit. Where the verdict is
`withheld reason: no broad run at HEAD` and the gate has since recorded a run
at the audited commit, passed or failed only in files that fail at the base,
start the inspector again at HEAD, which reads the gate's
record and the earlier verdict's reasons as `agents/inspector.md` *The
inspection covers HEAD, and a re-run audits what came after* states. Where
`gate.exit` holds `0` and the inspector beside the run handed back with no
verdict, as where it opened another path than the one the gate wrote,
start it again at the audited commit naming no PID, and its step 5 reads
the record at once. Each spawn of this paragraph follows the preflight, as
the paragraph opening **Every spawn of the inspector follows the preflight**
below states.

**Where `agentory/config.json` names a check in `Test runner`, no broad run is
a step of the order above, and the inspector is spawned with no PID.** The
orchestrator takes the same steps with no `agentic gate --record` and no
`gate.pid`, `gate.exit` or `gate.log`: after the preflight's exit 0 it spawns
`inspector` at the audited commit, which reads no gate record
(`agents/inspector.md` step 5), and no `trail/gate.md` is committed, since none
is written. The `--base` of `agentic pr-body` is the ref
`skills/verify/scripts/gate_base.py#resolve_base` gives for the base, where
no report of a gate names it. The broad run's row of the closing memo, spelt
`the broad run`, stays open into the pull request, where `agentic pr-wait <N>`
reads the check's result, as the pull request's checks row stays open. The
paragraph opening **On the broad run's exit 1 spawn nothing more.** reads where
a gate runs, and a failure of the declared check is the exit 1 row of the
table above.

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

**The orchestrator writes the pull request body once `inspection.md` reading
`cleared` is committed, as a report of the result, which no round and no
inspection reads.** It writes `pr.md`, and `pr.<lang>.md` where the two
language keys differ, as `skills/code-review/pr-first-part.md`
*Orchestrator: the pull request body's first part* gives them, commits
them, and runs
`agentic pr-body <item> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>`,
where `<item>` is the work item's directory and `<base>` the ref the
`base` row of `agentic gate`'s report names, such as `origin/<branch>`. A
bare branch name is not enough here: the gate resolves it to the branch it
tracks, and `agentic pr-body` reads the local branch, which can stand
behind it. It writes `pr.<lang>.md` where the
two language keys differ, then `pr.md`, then the line
`skills/code-review/scripts/pr_body.py#HEADING` holds, then the inspection
mark where the repository turns it on, then the quotes' section
`skills/code-review/pr-first-part.md` *Orchestrator: the pull request
body's first part* describes, then the changelog
fragment, then `## Removes` of `frame/design.md` and *Operational impact*
of `frame/plan.md`, then, where git carries files under the work item's
`screenshots/` at HEAD, a link to each, then, where the work item holds a
round record, the drawing of its ended steps in a `<details>` of its own,
then the rest of the records' copy in one fold, as
`docs/forms/the-inspection.md` *The inspection* states, and replaces whatever
the file held. On exit 1 its `refused:` lines name a record's file
and line, `pr.md` and `pr.<lang>.md` among the records, a language key
`config.json` lacks, or the work item's directory with the files to repair
named in the line: repair that record or file or write that key, commit it,
and run the command again. A repair of `pr.md` or `pr.<lang>.md` is a commit of
the closing records, which owes no inspector. A repair of any other record is
a commit that owes the inspector again, and the body is written after that
verdict. Edit nothing in the file; the pull request's check refuses the body
sent from it on the lines where it is not what the command composes at HEAD,
the part above the line as `pr.<lang>.md` and `pr.md` give it as the keys ask
for them, and the part below it as the records' text, the screenshots' links
and the path's drawing at HEAD. A refusal over a screenshot's link names the
file, and the repair is this command run again once the screenshot is
committed.
**Run the command again before every `gh api -X PATCH` of the body**, so the
body holds `pr.md`, its `pr.<lang>.md` where one stands, and the records as the
repair left them.
`skills/commit-pr-convention/SKILL.md` *Pull request bodies* says which
language each part is in.

**On the broad run's exit 1 spawn nothing more.** Stop the inspector
beside it: the run recorded nothing at the audited commit, and its exit
code has told the orchestrator so, which no verdict needs to repeat. Where
the inspector's spawn still runs, stop it before any repair, expect no
verdict block for that run and commit none. An inspector that reached its
step 5 before the stop writes nothing to `inspection.md` and hands back
(`agents/inspector.md` step 5), and its report decides nothing. The same
holds where `gate.exit` holds any number other than `0`, or where the gate's
process is gone and no `gate.exit` stands, as after a kill. A session that
resumes and finds at HEAD neither a verdict block for the audited commit nor
a run block takes the order again from the preflight. An inspector of an
earlier release that wrote `withheld reason: no broad run at HEAD` beside
the failed run has its block committed and answered as the paragraph
opening **Commit `trail/gate.md` once the gate has written it** states.
Where nobody attends the session, the orchestrator stops no inspector, on
exit 1 or on exit 2, in place of the stop above: it reads `gate.exit` once
the inspector has handed back, and then goes on as this section gives for
that exit.
Where a failing file reads `new?`,
or the command left no record,
`skills/verify/orchestration.md` *The broad gate* says what the orchestrator
runs and writes, and then it runs the gate again with
`--on-base-by-hand <path>` for each file and `--keep-output` with a directory
under `<scratchpad>/<work-item-id>/`, and starts and spawns as the paragraph
opening **Run `agentic pr-body <item> --records` on the working tree** states,
naming that directory in the inspector's spawn. Where the failure form ends
with the line `skills/verify/scripts/broad_gate.py#LINES_UNCOMMITTED`
gives, the run wrote a line into `trail/gate.md` for each file it read
`failing in one run of two` and appended no run block: commit that file
alone, in a records commit of its own, before the orchestrator spawns
anything or runs the gate again, so that no later party's commit carries
it. What the word beside each failing file tells the orchestrator, and
what it does at each word, are
`skills/verify/orchestration.md` *The broad gate*'s. A failing suite that
names no file and counts sessions that stopped part-way, at exit 0 too, had
a pytest session at `HEAD` stop before its end: `records/` in the kept
output says what stopped it, and a stop the branch added is this work's to
repair.
A repair of the failure takes one of the three readers the paragraph
opening **Commit `inspection.md`; a verdict other than `cleared` opens no
pull request.** gives it. The inspector spawned beside the next run reads
`inspection.md` as its step 2 states, after a preflight at the audited
commit (the paragraph opening **Every spawn of the inspector follows the
preflight** below): where the file holds no verdict
block, it audits as a first run does, and where it holds one, as an
earlier inspection of the work item or an inspector of an earlier release
beside the failed run left it, it reads that block and the commits since,
the repair's among them, as `agents/inspector.md` *The inspection covers
HEAD, and a re-run audits what came after* states. On the
broad run's exit 2 nothing ran, and the inspector beside it is stopped as
at exit 1; a refusal about the key goes to a person, as
*A refusal about the `Broad gate` key* below says.

**Pass the base as a plain branch name, and quote the lines only the gate can
tell.** The gate resolves the base to the ref CI reads, in the order
`docs/running/the-broad-gate.md` *What the gate runs* gives. The
orchestrator quotes, as printed, in its report to the person and not in
the pull request body, where
resolving the base moved it, where the run handed itself to the tree's copy
of the gate, and its `outputs kept under agentic-gate-<random>/` line. Each is
a fact a reader learns from nowhere else, and no record holds it, so
`pr.md`, which quotes records alone, cannot quote it.

**Commit `inspection.md`; a verdict other than `cleared` opens no pull
request.** `withheld` names the claim and the coordinate, and the row *No
fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence
to skip a party* gives the repair one of three readers. The repair changes
the words the reason names and adds no clause the reason did not name, for
a repair to the records alone and for one outside them; each other statement
of the same fact is corrected as contract rule 19 states, and each sentence
the repair writes is read as
`skills/implement/sentences-against-the-code.md` *The sentences the change
wrote* states. A repair to the work item's records alone, as a repair to a
phase record or the changelog fragment is, goes to the inspector: make it as
`skills/implement/decisions-after-the-frame.md` *A commit that changes a
statement reaches every statement of the fact* states for a change of the
orchestrator's own to the records, run `agentic pr-body <item> --records` on
the working tree and repair what it refuses, commit what it changed in the
records in one commit, run `agentic gate --preflight --base <base>` at that
commit, and on its exit 0 start the inspector again at the new HEAD, giving
a repaired body to a pull request already open once the verdict
is `cleared`, as the stated limit above says. No verdict is located in `pr.md`
or `pr.<lang>.md`, which the inspector does not read. Whether the broad run is owed
again for that commit is `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared*'s.
A repair outside the records goes to the inspector as well where the commits
after the last round record, the repair's among them, are small by count by
`skills/implement/start-of-a-run.md` *A small change* and the reason does not
say that a verifying round reads the pass, and to a round otherwise. Commit
it and run `agentic gate --preflight --base <base>`,
which reads the count: where a line names the last round record in the
words of `skills/code-review/scripts/chain_check.py#VERIFYING_ROUND`, the
core's row gives the repair to a round, and otherwise to the inspector's
next run, which reads it in place of a round as step 4 of
`agents/inspector.md` reads a fix no round read.
A path the `tests` globs of the `Small change` key match is not counted, so a
repair that touches such paths alone adds nothing to the count, and the
inspector's next run reads it, with no verifying round. A test file no glob
matches is counted as any other file. Where the reason says that a verifying
round reads the pass, a round reads the repair whatever the count gives.
Where the core's row gives it to a round, or the reason does, it is a fix
nobody reviewed: start
a verifying round on its diff, as the paragraph opening **A verifying round
and an inspection** of `skills/code-review/orchestration.md` gives, and once
that round leaves no finding open take
the runs on the real path that `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* places before the preflight, since
the pass that made the fix can hand one back `unverified`, then run
`agentic pr-body <item> --records`, commit every record written since the last
point, the round's record among them, in one commit, run the preflight at that
commit, and on its exit 0 start the broad gate again and start the inspector
beside it at the same commit, as above. Where it goes to the
inspector, take the same runs, `agentic pr-body <item> --records`, the broad
gate again and the spawn beside it, with no round. The orchestrator's broad
run asks the records arm after its suite, and where the commits are not
small by count that arm refuses each commit outside the work item after the
last round's `target:` commit, so a run taken straight after such a fix
returns the same refusal.
`undecided` is a question
for the owner, put after the run rather than during it; write the answer
below the newest verdict block as `Answered <date> by <who>: <answer>`,
commit, run the preflight at that commit, and start the inspector again on
its exit 0.
`withheld reason: the base <name> resolves to no commit here` needs no
commit: a `git clone` of the branch worktree copies its branches and none
of its `origin/` refs, so start the inspector again with the branch worktree
itself as its clone, where `origin/<base>` or, with no remote, `<base>`
resolves.
Where the inspection's newest verdict block names a commit the branch does
not hold, which the pull request's check refuses as stale, start the inspector
again at HEAD and commit what it writes; never edit a block by hand. The
inspector's `agentic stamp --inspection` recorded the refusal, so the new audit,
whose block stands below the refused verdict's block, draws the work item's
stamp (`docs/checks/the-stamp.md` *The stamp*). Each spawn of this paragraph
follows the preflight, as the paragraph opening **Every spawn of the
inspector follows the preflight** below states.

**A note of `inspection.md` opens no repair before the pull request.** The
orchestrator reads the rows of `## Notes` once the verdict is `cleared`. Where
it judges that a reader of a noted record outside the run, the settle, a
script or the person who reads the pull request body, would act on the
record wrongly, it repairs the record as a repair of the records alone is
made above. That repair lapses the `cleared` verdict and owes the inspector
again, so the judgment is whether the repair pays. A note it leaves stays in
`inspection.md`. A note that the diff outgrew the route of `routing.md` is no
records repair: the orchestrator raises the route as the paragraph of
`skills/implement/agentic-route.md` *Under agentic* states that opens **A route
is raised when the work outgrows it**, before the pull request opens.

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
the records alone among them, follows an exit 0 of
`agentic gate --preflight --base <base>` run at the commit the spawn audits,
so the records arm has read the records of every tree an inspector audits.
Each run of the inspector after the work item's first, by this file or by
`skills/code-review/merge-of-the-base.md`, is a resume or a fresh spawn as
the paragraph opening **A verifying round and an inspection** of
`skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh
crafter, and a fix pass resumes the implementer* gives, and the preflight
precedes it either way.
Where the preflight already exited 0 at that commit, as for a spawn at the
commit the last spawn audited, it is not run again. Where it exits other
than 0, spawn no inspector: repair what its lines name, commit the repair,
and run it again, and the spawn is at the commit that passes it.

**The stamp is drawn at the end of the turn in which the inspector's
report arrives, and the orchestrator never draws one.** The broad run
draws nothing: its stdout opens `BROAD GATE PASSED` or `BROAD GATE FAILED`,
which say whether the broad command passed and judge nothing. The stamp is
drawn once per work item from the inspector's verdict
(`docs/checks/the-stamp.md` *The stamp*): where the newest verdict block of
`inspection.md` reads `Verdict: cleared` and the block reader refuses none of
its lines, the inspector's `agentic stamp --inspection` queues the stamp's values,
under either root, and the plugin's `Stop` hook draws them after the
orchestrator's text. The line naming them arrives in the inspector's
hand-back. So the orchestrator puts the result text first in that turn:
what was cleared, the lines worth quoting, and what happens next. Then it
ends the turn, and the drawing lands last with nothing after it. The
orchestrator draws none itself, neither with `agentic stamp` nor by
relaying a log: a relayed log shows the person the stamp twice, the copy
without its colour and cut. The `BROAD GATE PASSED` line names the branch
and the tree the run measured and the ref and the commit it was compared
against, the panel's rows follow it as text, and the report's last line
says `trail/gate.md` is written and not committed: CI reads HEAD, so the
orchestrator commits it before it pushes, or the one broad run is recorded
nowhere CI looks. On a red run the orchestrator relays the `BROAD GATE
FAILED` lines. Wherever a line the orchestrator reads names `agentic stamp
--from`, it quotes the line as it stands: that command is the person's to
type, and never the orchestrator's. The inspector's hand-back carries that
line, and the orchestrator quotes it in the turn's text. The line
names the command because the plugin's `Stop` hook draws nothing where it
cannot: a `python3` that cannot load `stamp.py`, or a working
directory outside the clone. Where the hand-back carries no line that names
`agentic stamp --from`, the inspection queued neither a stamp nor a note, and
the pull request's check is what says the work item was cleared. A line that
says the work item's stamp is drawn already, and at which head, goes into the
turn's text as it stands, since it is why the stamp the person saw names an
earlier commit than the one the pull request opens on. Where that line names a
note and `agentic stamp --from`, the `Stop` hook draws the note after the
orchestrator's text, with no disc, and the command is the person's to
type, as the stamp's is.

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
