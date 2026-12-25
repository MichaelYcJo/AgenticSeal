# code-review, the dispatch and the opening

The orchestrator opens this file when the build's last phase closes. It holds
when the pull request opens, what a commit after the broad run owes, and the
dispatch of the repository's CI with what it gates. Where this file says that
the check refuses or judges, it means
`skills/code-review/scripts/chain_check.py`.

## Orchestrator: the pull request opens once the work item is cleared

**The pull request opens ready, once the work item is cleared, and CI runs
then.** Where `Destination` reads `open the pull request`, the
orchestrator may push the branch at any point while the work is built and
reviewed: the `hygiene` workflow the plugin ships starts only on a
`pull_request` event, so a push before the pull request starts none of
it, and what else a push starts is the repository's own. Under `stop
before the pull request`
nothing is pushed, and the branch is handed back committed and unpushed.
Its steps follow in order: `skills/code-review/preflight.md` *Orchestrator:
from the preflight to the inspector's spawn*, then
`skills/code-review/after-the-inspection.md` *Orchestrator: once the inspector
hands back*, then `skills/code-review/open-pull-request.md` *Orchestrator: the
open pull request*.

The check refuses at a ready pull request, where its GitHub Actions workflow
is installed, and in `agentic gate`'s preflight and broad run whatever the pull
request's state. The rows below are those of the table of
`skills/core/SKILL.md` *Judgment is not licence to skip a party*. Before
the pull request, the gate's run refuses on *No review without a build*
and on *No fix that no round reads*, apart from a confirmation owed to the
inspector, which it prints. It prints and does not refuse on *No
merge without the broad gate* and on *No pull request without a
cleared inspection*. Until the pull request, what the run only prints is
held by the inspector, at steps 1 and 4 of `agents/inspector.md` *Order of
work*, and by the orchestrator following this section. In local mode,
where the check judges no work item, the inspector and the orchestrator
hold all four rows.

**A merge of the base into the branch is weighed in a file of its own.**
The orchestrator first opens `skills/code-review/merge-of-the-base.md`
*Orchestrator: a merge of the base into the branch* in three cases: where
it is about to merge the base into the work item's branch; once a work item
that this item's `frame/plan.md` *Overlap with the release* orders it after
has landed, before the branch's next round, or before its broad run where
no round is to follow; and where it is about to hand over or merge a pull
request whose branch holds such a merge. That file states when and how a
conflict with the base is integrated, and what the merge owes a round and the
inspector; what it owes the broad run is `skills/code-review/broad-run.md`
*Orchestrator: a merge after the newest broad run*'s, where `Test runner` reads
`local` or is absent.

**A commit after the newest broad run that changes only files under
`agentory/threads/<work-item-id>/` owes no broad run.** Where
`agentory/config.json` names a check in `Test runner`, no broad run is
taken and no commit owes one, since the check runs again at each push and
`agentic pr-wait` reads it at HEAD, and the sentences below on the broad run
read where the key reads `local` or is absent. Where such a commit
changes a record other than `trail/gate.md`, `inspection.md`, `pr.md` and
`pr.<lang>.md` after the inspector has written its verdict, it owes the
inspector again and then the body's write
(`skills/code-review/after-the-inspection.md` *Orchestrator: once the
inspector hands back*), and the inspector reads HEAD as
`agents/inspector.md` *Order of work* states. No run of `agentic pr-body`
on a body file comes before that inspection. Those files may follow the verdict's
commit, as the inspection arm reads it
(`skills/code-review/scripts/chain_check.py#CLOSING_RECORDS` and
`#CLOSING_PATTERN`), so their commits owe neither another broad run nor
another inspector. A commit
that changes any other path owes the broad run again, after the round that
the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment
is not licence to skip a party* gives it.
The reading in `skills/code-review/gate-record.md`, which the step of
`agents/inspector.md` whose lead is **Read the gate's record.** opens, and
the pull request check's broad gate arm read the same rule over the branch's
own commits
(`skills/code-review/scripts/chain_check.py#follows`), so neither reads a
merge, which `skills/code-review/broad-run.md` *Orchestrator: a merge after
the newest broad run* holds to its own rule. What a `Broad gate`
command that reads the records misses then is `templates/setup/config.md`
*Broad gate*'s.

**A dispatch of the repository's CI on the work item's branch reads a
failing leg before the inspector's verdict.** Under `stop
before the pull request` the orchestrator pushes nothing and dispatches
nothing, whatever `Test runner` reads. A dispatched run cannot have a pull
request's merge commit, and it does not start the `hygiene` workflow, which
starts only on a `pull_request` event. The result of a dispatched run is
recorded as `skills/implement/before-the-preflight.md` *Orchestrator: the
runs on the real path* records each run the orchestrator takes: each
`gaps.md` row the run answered closes through `agentic close-row` on the
command that read the run's result, which is `gh run watch <run>
--exit-status`, a command that waits for the run to complete and exits
non-zero where it failed. A platform on which the run reached none of a
row's cases, a case it lists as skipped there among them, stays open in a
row of its own, a person's row of `frame/questions.md`, where the
orchestrator's machine lacks that platform too. The dispatch writes no
record of its own.

**Where `Test runner` names a check, files decide whether to dispatch, and
no judgment of risk does.** The key names a check where it holds any value
but `local`, and an absent key reads as `local`. The orchestrator reads the
files under `.github/workflows/` for a job of the key's name, which is the
job's `name:`, or its key where it has none. Where exactly one of those
files defines such a job, that file declares `workflow_dispatch`, as
`skills/verify/SKILL.md` *The answerer has to exist* reads a trigger, and
`routing.md` reads `Destination` `open the pull request`, the orchestrator
pushes the work item's branch and runs `gh workflow run <that workflow>
--ref <branch>` at HEAD: once the build's last phase closes, and again once
each fix pass ends, whether a verifying round follows the pass or not.
Where no file defines the job, more than one does, or the file that does
declares no `workflow_dispatch`, the orchestrator dispatches nothing and
names that in its report, and the pull request's checks are the first full
run.

**The newest dispatched run is waited on before the runs on the real path,
and gates each spawn of the inspector.** The orchestrator
finds it with `gh run list --workflow <that workflow> --branch <branch>
--event workflow_dispatch --json databaseId,headSha`, which is also how a
session that resumes after a stop finds it, and it dispatches again where
none stands at HEAD. It waits with `gh run watch <run> --exit-status`
before it takes the runs on the real path that
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*, step 2, places. Before it spawns the inspector, that run has passed
at HEAD, or at a commit that only commits changing files under
`agentory/threads/<work-item-id>/` follow, which `git diff --name-only
<run's commit> HEAD` lists, unless a paragraph below leaves the inspector
unheld on it. Where a later commit changes another path, such
as the orchestrator's own fix of a `should`, a row committed to
`agentory/follow-up.md` or a merge of the base, the orchestrator dispatches
again and waits before the spawn. A run that a newer dispatch on the same
branch has superseded is left to finish and decides nothing, and each work
item reads only its own branch's run.

**A dispatched run passes where it completed with the conclusion `success`
and lists a job of the key's name that concluded `success`**, as `gh run
view <run> --json conclusion,jobs` reads them. On a run that failed, the
orchestrator first lists the jobs of the newest attempt that neither succeeded
nor were skipped, and opens a log only after it:

```
gh api --paginate 'repos/{owner}/{repo}/actions/runs/<run>/jobs?per_page=100' --jq '.jobs[] | select(.conclusion != "success" and .conclusion != "skipped") | {name, conclusion, runner_id, steps: (.steps | length)}'
```

No runner took a job whose `conclusion` is `cancelled`, whose `runner_id` is
the number 0 and whose `steps` is 0, and a `runner_id` of null is another
state. A job cancelled while queued, by a person or a newer run, holds the
same three values and is treated the same, at the cost of one rerun. Such a
job names no defect of the work, so no log of it is opened, it goes to no fix
pass, and it counts as no return of `skills/verify/orchestration.md` *The
broad gate*'s *Three returns and stop*. Where every listed job is such a job
or needs one, directly or through another job, by the `needs:` of the
workflow file, the orchestrator opens no log, reruns once with `gh run rerun
<run> --failed`, waits on the same run again with `gh run watch <run>
--exit-status`, and holds the inspector until that wait ends. A failed job
that does not need it has its log read and judged as the next paragraph
gives: where it goes to a fix pass, the run is not rerun, since the dispatch
after the pass runs every leg again, and where the diff does not reach the
failing file, the one `gh run rerun <run> --failed` serves both jobs. A leg
that the rerun gave a runner and that failed there is read as a first failure
of that leg, so the rerun for want of a runner does not use up the one rerun
of a failure in a file the diff does not reach. Where the rerun's list again
holds a job no runner took, the orchestrator reruns no more for it, names the
job in its report, and does not hold the inspector on it. Where `gh` refuses
the list, the failed jobs' logs are read as the next paragraph gives. Where
`gh` refuses the rerun and the run is already running again, as where the
repository's own workflow reran it, the orchestrator waits on that attempt,
and where `gh` refuses it otherwise, it names the job in its report and does
not hold the inspector on it.

**Every other failure of the run is read as a failed check of the pull
request is**, by the row of exit 1 of the table in
`skills/code-review/open-pull-request.md` *Orchestrator: the open pull
request*: the orchestrator reads its log and reruns a failure in a file the
diff does not reach once with `gh run rerun <run> --failed`. A failure for a
defect of the work goes to a fix pass before any inspection: the fix pass of
the round in progress where that pass is still
to be spawned, and otherwise a repair of its own. That repair takes no close
block, a round reads it unless the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives it to
the inspector, and the orchestrator dispatches again after it. The failure is
a return of `skills/verify/orchestration.md` *The broad gate*'s *Three returns
and stop*.

**Where no run can be read, and once the pull request is open, no dispatched
run holds the inspector.** Where `gh` refuses the dispatch, no run of the
branch at HEAD can be found, or the run lists no job of the key's name or
lists it skipped, the orchestrator says so in its report and spawns the
inspector without holding it on that run, and `agentic pr-wait` stays the
gate at the pull request. Where `Test runner` names a check and the pull
request has opened, the orchestrator dispatches nothing, since a repair's
push starts the pull request's own checks. The inspector's next spawn waits
for the run of the workflow that defines the job at the pushed HEAD to pass:
the orchestrator finds it with `gh run list --workflow <that file> --commit
<HEAD> --event pull_request --json databaseId`, waits with `gh run watch
<run> --exit-status`, and reads a pass and a failure as a dispatched run's
above. Where no single file defines the job, or no such run is found, the
inspector is not held on it. The spawn does not wait for `agentic pr-wait
<N>` to exit 0, since the pull request's check of the records refuses the
lapsed inspection and the body until the inspector has cleared HEAD and the
body is written again. `agentic pr-wait <N>` runs once the inspection and the
body's write are pushed, as `skills/code-review/open-pull-request.md`
*Orchestrator: the open pull request* gives.

**Where `Test runner` reads `local` or is absent, dispatch only where the
work's risk is platform-specific, before the broad run.** Line endings, the
shell and the Python version are such risks. The run is a dispatch of the
repository's workflow that runs its tests on the other platforms. The
orchestrator reads in that workflow's file whether it declares
`workflow_dispatch`, as above. Under `stop before the pull request` it names
the platform risk in the hand-back, for whoever opens the pull request.
Under `open the pull request`, where that workflow declares
`workflow_dispatch`, the orchestrator pushes the branch once the build's
last phase closes, runs `gh workflow run <that workflow> --ref <branch>`,
and reads that run's result before it takes the broad run. A leg that fails
there is a defect like any a round finds, and it is repaired before the
runs on the real path. Under `open the pull request`, where the repository
has no such workflow, or that workflow declares no `workflow_dispatch`, the
orchestrator dispatches nothing and names the platform risk in its
hand-back.
