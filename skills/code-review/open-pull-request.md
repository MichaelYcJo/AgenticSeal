# code-review, the open pull request

The orchestrator opens this file once `inspection.md` reading `cleared` is
committed, before `pr.md` is written. It holds the opening of the pull
request, the wait on its checks, the merge where it is the orchestrator's,
the repairs an open pull request takes and the body the orchestrator writes
for it.

## Orchestrator: the open pull request

Once `inspection.md` reading `cleared` is committed, write and commit `pr.md`,
with `pr.<lang>.md` where the two language keys differ, run `agentic pr-body`
to write the body file, and open the pull request with it,
`gh pr create --body-file <that file>`. Where
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request
opens once the work item is cleared* holds the opening on a dispatched run,
the wait on it stands before `gh pr create`, followed only by the look for
skipped cases that section gives, and `pr.md` and the body may be written
before that wait. The run of `agentic pr-body` writes the inspection mark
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
| 0 | every check on HEAD passed or was skipped; under `--once`, the pull request is open | treats the pull request as checked at HEAD, except after a merge whose broad run the pull request's checks stood in for, where it first takes the conditions `skills/code-review/broad-run.md` *Orchestrator: a merge after the newest broad run* and `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* give that stand-in; under `--once`, pushes |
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
`skills/code-review/broad-run.md` *Orchestrator: a merge after the newest
broad run* and `skills/code-review/merge-of-the-base.md` *Orchestrator: a
merge of the base into the branch* give that stand-in hold at HEAD. The
command reads the checks, the inspection, the base's tip and the pull
request's base again at the merge, and `docs/running/the-run.md` *The run*
states what it allows. At exit 0 the pull request is merged into the release
branch. At exit 1 a read did not hold, and the output names each; at exit 2
the command could not ask `gh` or `git`, or could not read the answer. At
either, the orchestrator takes what `docs/running/the-run.md` *The run*
gives a refusal, names in its report what the output names, and leaves the
pull request open for the person. A pull request that still waits on a
person's look at the result is merged by no command:
`skills/implement/agentic-route.md` *Under agentic* leaves its merge to the
person.

**Where every work item the release brought reads `Merge` `the
orchestrator`, the orchestrator runs `agentic pr-merge <N>` for the pull
request that moves the version alone**, from a checkout of that pull
request's branch, after `agentic pr-wait <N>` exits 0. No inspector reads
it, and the command reads its checks, its one changed file and the
release's `Merge` rows instead of an inspection. At exit 1 or 2 the
orchestrator takes what the paragraph above gives a refusal.

**The stated limit: a defect that only one platform shows is found when the
pull request opens, after the inspector, where no dispatched run is read
before the pull request opens.** The paragraphs of
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request
opens once the work item is cleared* that dispatch the repository's CI state
in which cases that is. Its fix is a commit outside the work item's records,
so it takes the repair path below: a verifying round on its diff where the
row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not
licence to skip a party* gives it to a round, the runs on the real path, the
broad run again where one is taken, and the inspector again, which follows
the preflight as the paragraph of `skills/code-review/preflight.md` opening
**Every spawn of the inspector follows the preflight** states. Nothing
else is built for it. The pull request stays open through that repair, the
inspector is started again with no wait on the pushed commit's checks, as
that section of `skills/code-review/dispatch-and-opening.md` states for a
repair pushed to an open pull request, and no run of `agentic pr-body` on its
body file comes
before the repair's inspection. Whenever the inspector's next `cleared`
verdict is committed while the pull request is open, after this repair, a
merge from the base or any other repair, and after a merge from the base
that owes no inspector (`skills/code-review/merge-of-the-base.md`
*Orchestrator: a merge of the base into the branch*), run `agentic pr-body
--base <base>` on the body file and give the file to the open pull request
with `gh api -X PATCH repos/<owner>/<repo>/pulls/<N> -F body=@<file>`, not
`gh pr edit`: that command's GraphQL query has stopped on an error about
Projects (classic), and the REST call sends the body alone. The body sent
before that verdict carries no inspection mark, since the inspection it
stood on had lapsed, and only a run after the verdict can write the mark the
`Pull request inspection mark` key asks for.

**A repository that still opens a draft is not refused.** On a draft
`chain_check` prints what it would refuse and exits 0, and `hygiene`'s
`ready_for_review` event re-runs it when the draft is marked ready, so the
record is still owed then. No pull request marked ready is exempt,
whatever its base.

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
