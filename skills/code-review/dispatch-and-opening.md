# code-review, the dispatch and the opening

The orchestrator opens this file when the build's last phase closes. It holds
when the pull request opens, what a commit after the broad run owes, and the
dispatch of the repository's CI with what it gates. Where this file says that
the check refuses or judges, it means
`skills/code-review/scripts/chain_check.py`.

## Orchestrator: the pull request opens once the work item is cleared

**The pull request opens ready, once the work item is cleared, and CI runs
then.** Where a dispatched run is read, as the paragraphs below give, its pass
is the opening's second condition, except where they leave the opening unheld
on it. Where `Destination` reads `open the pull request`, the orchestrator may
push the branch at any point while the work is built and reviewed: the
`hygiene` workflow the plugin ships starts only on a `pull_request` event, so
a push before the pull request starts none of it, and what else a push starts
is the repository's own. Under `stop before the pull request` nothing is
pushed, and the branch is handed back committed and unpushed. Its steps follow
in order: `skills/code-review/preflight.md` *Orchestrator: from the preflight
to the inspector's spawn*, then `skills/code-review/after-the-inspection.md`
*Orchestrator: once the inspector hands back*, then
`skills/code-review/open-pull-request.md` *Orchestrator: the open pull
request*.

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

**A dispatch of the repository's CI on the work item's branch reads its legs
while the work is finished and inspected, and its run holds the opening of the
pull request as the paragraphs below give.** Under `stop before the pull
request` the orchestrator pushes nothing and dispatches nothing, whatever
`Test runner` reads. A dispatched run cannot have a pull request's merge
commit, and it does not start the `hygiene` workflow, which starts only on a
`pull_request` event. The dispatch writes no record of its own.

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

**A dispatched run covers the commit it ran at, and a later commit that the
work item's records alone separate from it.** It covers a commit where `git
diff --name-only <run's commit> <commit>` lists only files under
`agentory/threads/<work-item-id>/`, or nothing. The audited commit is the one
the inspector is spawned at. Where the paragraph above dispatches and the pull
request is not yet open, a preflight may exit 0 at a commit no dispatched run
covers, since a later commit changed another path, such as the orchestrator's
own fix, a row committed to `agentory/follow-up.md` or a merge of the base:
the orchestrator then pushes, dispatches and spawns the inspector in the same
turn, the dispatch first. A merge of the base that leaves a `cleared` verdict
standing (`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of
the base into the branch*) owes no dispatch, since the opening reads the run
at the audited commit and the pull request's checks read the merged tree.

**No spawn of the inspector waits on the run.** The orchestrator reads its
state before it takes the runs on the real path that
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*, step 2, places, and again before it makes the commit that precedes
the preflight, each time once, with `gh run view <run> --json
status,conclusion,jobs`, which does not wait. A run that has failed by then
is answered as the paragraphs on a failure below give, and the repair of a
defect comes before any spawn. A run still in progress holds neither act,
and once the preflight exits 0 the inspector is spawned or resumed with no
wait on the run. The orchestrator finds the run with `gh run list --workflow
<that workflow> --branch <branch> --event workflow_dispatch --json
databaseId,headSha`. A session that resumes after a stop finds it the same
way, by the branch, the event and the commit, reads the verdict from the
newest block of `inspection.md`, and takes what the two give. Where the pull
request is not yet open and no dispatched run it finds covers the audited
commit, it dispatches at HEAD where a dispatch is owed, and the opening waits
on that run; under `local` a run it finds owes no second dispatch, as the last
paragraph of this section states. A run that a newer dispatch on the same
branch has superseded is left to finish and decides nothing, and each work
item reads only its own branch's run. An unattended session spawns the
inspector in a foreground call and waits on the run for the opening only after
the hand-back, while the wait for a row only a dispatched run answers stands
before the preflight. An attended one may watch the run in the background.

**The pull request opens once the work item is cleared and the run the opening
reads has passed, in whichever order the two came.** That run is the newest
dispatched run that covers the audited commit, and under a `Test runner` that
reads `local` or is absent the newest dispatched run whether or not it covers
it, as the last paragraph of this section states. Where no dispatch was made,
or a paragraph below leaves the opening unheld on the run, the opening waits
on none. While that run is in progress the orchestrator may write and commit
`pr.md` and write the body, and it waits on the run with `gh run watch <run>
--exit-status` before `gh pr create`, with nothing between the two but the
look for skipped cases that the paragraph on the rows of `gaps.md` gives.

**A dispatched run passes where it completed with the conclusion `success`
and, under a named check, lists a job of the key's name that concluded
`success`**, as `gh run view <run> --json conclusion,jobs` reads them. On a
run that failed, the orchestrator first lists the jobs of the newest attempt
that neither succeeded nor were skipped, and opens a log only after it:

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
workflow file, the orchestrator opens no log and reruns once with `gh run
rerun <run> --failed`, and the opening waits on that attempt of the same run.
A failed job that does not need it has its log read and judged as the
paragraph below on every other failure gives: where it goes to a fix pass,
the run is not rerun, since the dispatch after the pass runs every leg again,
and where the diff does not reach the failing file, the one `gh run rerun
<run> --failed` serves both jobs. A leg that the rerun gave a runner and that
failed there is read as a first failure of that leg, so the rerun for want of
a runner does not use up the one rerun of a failure in a file the diff does
not reach. Where the rerun's list again holds a job no runner took, the
orchestrator reruns no more for it, names the job in its report, and does not
hold the opening on it. Where `gh` refuses the list, the failed jobs' logs
are read as that paragraph gives. Where `gh` refuses the rerun and the run is
already running again, as where the repository's own workflow reran it, the
opening waits on that attempt, and where `gh` refuses it otherwise, the
orchestrator names the job in its report and does not hold the opening on it.
A rerun holds the opening and no spawn, and the orchestrator makes it beside
a working inspector too.

**Every other failure of the run is read as a failed check of the pull
request is**, by the row of exit 1 of the table in
`skills/code-review/open-pull-request.md` *Orchestrator: the open pull
request*: the orchestrator reads its log and reruns a failure in a file the
diff does not reach once with `gh run rerun <run> --failed`. A failure for a
defect of the work opens no pull request, whatever the verdict, whether it is
read before the spawn, beside the inspector or after `cleared`. It goes to
the fix pass of the round in progress where that pass is still to be spawned,
and otherwise to a repair of its own. That repair takes no close block, a
round reads it unless the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives it to
the inspector, and the orchestrator dispatches again at the repair. The
failure is a return of `skills/verify/orchestration.md` *The broad gate*'s
*Three returns and stop*. The repair's commit lapses a `cleared` verdict, so
the inspector is started again at the repaired commit, and a `pr.md` already
written is written again after the new verdict.

**A failure read while the inspector works stops no inspector.** The
orchestrator may list the jobs, read the logs and make the one rerun, and it
edits and commits nothing in the branch until the inspector has handed back.

**A verdict of `withheld` or `undecided` opens no pull request, whatever the
run gives.** Before a repair for such a verdict the orchestrator reads the
run's state once: a run that has failed for a defect is answered in the same
repair, with one dispatch and one inspection after it, and a run in progress
holds no repair. After a repair of the records alone the run still covers the
new audited commit, and after a repair outside them under a named check a
new dispatch supersedes the run.

**A row of `gaps.md` that the run answers closes in the commit before the
preflight where a run that covers HEAD has passed by then.** For an open row
spelt `the broad run` or `` the pull request checks, `<path>` ``, where a run
that covers HEAD has passed at the read before that commit, each `gaps.md` row
the run answered closes through `agentic close-row` on the command that read
the run's result, which is `gh run watch <run> --exit-status`, a command that
waits for the run to complete and exits non-zero where it failed, and that
returns at once on a completed run. The commit holds those closings. Where no
such run has passed by then, the rows stay open through the inspection, the
opening and the merge, and `agentic pr-wait` reads their answer. No commit
closes a row of either kind on the dispatched run between the audited commit
and the merge, unless a later repair owes a new preflight, whose commit takes
these rows again. A platform on which the run reached none of a row's cases, a
case it lists as skipped there among them, stays open in a row of its own, a
person's row of `frame/questions.md`, where the orchestrator's machine lacks
that platform too. The orchestrator looks for such cases where it closes the
rows, and where the run passed later, once: directly after the wait that
precedes `gh pr create`, over each row still open. A platform it finds there
takes its row in a commit that is a repair of the records alone and owes the
inspector again. Where the opening waits on no run, it takes no such look, and
once the pull request is open none is owed. An open row spelt `before the
preflight` that a dispatched run alone answers is another case: the
orchestrator waits on such a run that covers HEAD, dispatching it first where
none does, and closes the row before the preflight.

**Where no run can be read, neither the spawn nor the opening is held, and
once the pull request is open no repair is dispatched.** Where `gh` refuses
the dispatch, a dispatch leaves no run of the branch that can be found, or,
where `Test runner` names a check, the run lists no job of the key's name or
lists it skipped, the orchestrator says so in its report, and `agentic
pr-wait` stays the gate at the pull request. Where `Test runner` names a check
and the pull request has opened, the orchestrator dispatches nothing for a
repair, since a repair's push starts the pull request's own checks. The
inspector is started again with no wait on the pushed commit's checks. Once
the verdict is `cleared` and the inspection and the body's write are pushed,
`agentic pr-wait <N>` reads every check at HEAD, and its exit 1 names a
failure the repair left, as `skills/code-review/open-pull-request.md`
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
last phase closes and runs `gh workflow run <that workflow> --ref <branch>`.
Neither the broad run nor the spawn waits on that run, and the opening does,
except where a paragraph above leaves it unheld, whether or not the run covers
the audited commit, since this key owes no dispatch after a fix pass. A
dispatched run passes here where it completed with the conclusion `success`. A
leg that fails for a defect is answered as the paragraphs above give for a
defect, and the dispatch after its repair is the run the opening waits on.
Under `open the pull request`, where the repository has no such workflow, or
that workflow declares no `workflow_dispatch`, the orchestrator dispatches
nothing and names the platform risk in its hand-back.
