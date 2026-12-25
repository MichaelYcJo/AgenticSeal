# code-review, a merge of the base into the branch

The orchestrator opens this file before it merges the base into the work
item's branch, and before it hands over or merges a pull request whose
branch holds such a merge. It opens it too as soon as a work item that the
plan's *Overlap with the release* sets before this one has landed, so the
merge comes ahead of the branch's next round, or ahead of the broad run
where the work runs no round. `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared* names
it, and that section holds the rest of what the pull request owes before it
opens.

## Orchestrator: a merge of the base into the branch

**A conflict with the base is integrated by merging the base into the
branch, never by a rebase.** `skills/implement/SKILL.md` *A work item's
branch is never rewritten, and a correction is a new commit* states the
rule and its reason. The orchestrator merges once, after the branch whose
changes conflict with this one has landed on the base. Where a work item's
`frame/plan.md` *Overlap with the release* orders this branch after another
work item, the orchestrator merges the base into this branch once that item
has landed, before this branch's next round, or before its broad run where
no round is to follow. So a round already owed reads the resolution, and
the broad run and the inspector read the merged tree once: a merge before
the newest broad run owes no broad run beyond the one ahead.

**What a merge owes a round is read from the merge commit, by what its
resolution changed.** The chain check's records arm reads each merge commit
after the last round record's `target:` that HEAD holds and the base the
arm is asked with does not
(`skills/code-review/scripts/chain_check.py#records`), through
`lib/merge_resolution.py`, which runs
`git show --remerge-diff --ignore-submodules=none --format= --name-only <merge>`.
It prints each path where the committed result differs from git's own
merge of the two parents, the merge the git running the command makes
under its own configuration: a path resolved by hand, and no path for a
clean merge or for a file that git merges the same way. A path a merge
driver or a `merge.*` setting of the machine that runs the command
resolved is one that machine's run does not print, and a git without that
driver or setting prints. The flag keeps a moved
submodule pointer in the listing. Where the command does not run, or the
merge has more than two parents, for which the command exits 0 and prints
its warning in place of a listing, the arm treats the merge as one
whose resolution changed a path outside the work item's records. Where
the command names a path outside `agentory/threads/<work-item-id>/`, the
arm refuses the last record, naming each such merge, in the words that a
verifying round is owed, whatever the count of the branch's own commits.
The orchestrator reads that answer from the step `agentic path` marks
after the merge and from the check's own refusal, and it runs no command
of its own for it. It starts a verifying
round on the resolution, as the paragraph opening **A verifying round and an
inspection** of `skills/code-review/orchestration.md` gives, before the broad
run or its stand-in below. The broad gate arm takes the branch's commits
with `--no-merges` and leaves the base's own commits out, so it reads no merge commit
(`skills/code-review/scripts/chain_check.py#follows`). The check's
inspection arm reads the same command for each merge after the
inspection's commit (`skills/code-review/scripts/chain_check.py#inspection`),
for the inspector. That round's scope
is `skills/code-review/merge-round.md` *A round after a merge of the base
reviews the branch's own commits and the merge's resolution, and holds the
work item against the merged tree*. Where the command names paths in the records
alone, no round is owed, and the inspector reads them. Where it names
nothing, no round is owed.

**Where `agentory/config.json` names a check in `Test runner`, a merge owes
no broad run and no stand-in.** The check runs again at the merge's push,
and `agentic pr-wait <N>` reads it at HEAD before the orchestrator treats
the pull request as checked. The paragraphs below on the broad run, the
stand-in and the broad run's record read where the key reads `local` or is
absent; the read of the base's tip below holds the same for the check, since
GitHub runs it once at each push.

**A merge after the newest broad run owes the broad run again, unless the
pull request's checks stand in for it.** They stand in where three
conditions hold. The pull request is open. Its `pull_request` run runs
each check the `Broad gate` command runs, which the orchestrator judges in
the workflow files at HEAD as `skills/verify/SKILL.md` *The answerer has to
exist* judges an answerer. And `agentic pr-wait <N>` exits 0 at HEAD, where
HEAD is the merge commit or a commit after it that changes only the work
item's records, and `gh pr checks <N>` lists as passed, not skipped, each
job the orchestrator judged to run those checks, because the wait's exit 0
counts a skipped check as one that passed. The stand-in applies whatever
the command above names. A
commit of the branch's own after the newest broad run that changes a path
outside the records owes the broad run all the same, as the broad gate arm
reads it. Under `stop before the pull request`, before the pull request
opens, or where the run reads less than the `Broad gate` command, the
orchestrator runs the broad gate again and commits its record.

**The stand-in counts only while the base's tip is in HEAD, read when the
orchestrator hands the pull request over.** GitHub runs a pull request's
checks once at each push, on the head or on the head merged into the base
as the base stood at that push, and does not run them again when the base
moves. So before the
orchestrator treats the pull request as checked and ends its run, it
fetches the base and runs `git -C <root> merge-base --is-ancestor <base> HEAD`,
with `<base>` resolved as `agentic gate` resolves it
(`skills/verify/scripts/gate_base.py#resolve_base`). Exit 0 means every
run at HEAD tested the tree that merging HEAD into the base as it stands
gives. Exit 1 means the base has moved past the run, and the stand-in has
lapsed: the orchestrator merges the base again, that merge owes what this
section gives a merge after the newest broad run, and its push starts the
run that stands in, read again the same way. Any other exit code means the
base was not read, and the stand-in does not count. The merge comes after
this read: the owner's, which no read the orchestrator takes holds, or,
where the work item's `routing.md` reads `Merge` `the orchestrator`,
`agentic pr-merge`'s, which reads the base's tip again at the merge and
refuses where HEAD does not hold it
(`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*).

**A merge after the inspector's verdict owes `agentic pr-body --base <base>`
on the body file, and owes the inspector again only where its resolution
changed what the inspector read.** `<base>` is the ref the gate's report
names on its `base` row, such as `origin/<branch>` after a fetch, and not a
bare branch name, which `agentic pr-body` resolves to the local branch; so
the inspection mark is read against the base the pull request's check
reads. Where the command
above names a path other than the closing records, under
`agentory/threads/<work-item-id>/`, or the merge is one
the command cannot read, the inspection has lapsed and the inspector is
owed again. Its readers run the same command on the merge and read it so:
the inspection arm of the pull request's check refuses
(`skills/code-review/scripts/chain_check.py#inspection`), `agentic pr-body`
composes no inspection mark, and `agentic pr-merge` refuses to merge. The
pull request's check runs the command on its runner, under that git's
configuration, which holds no merge driver and no `merge.*` setting of the
orchestrator's machine. So a path such a driver or setting resolved is
named at the check and not by the orchestrator's run, the inspection arm
refuses, and the inspector is owed as for a path resolved by hand
(`lib/merge_resolution.py`); `agentic pr-body` and `agentic pr-merge`'s
read of the inspection read it with the orchestrator's git and name
nothing, and `agentic pr-merge` refuses at the pull request's checks. A
merge whose command names nothing at the check, or only closing records,
brings the base's commits, each inspected in its own pull request, and
git's own merge of them, and those readers read the work item as cleared
after it. A
broad run after the verdict, a merged base that fails a file being the likely
cause, owes the inspector again as `docs/forms/the-inspection.md` *The
inspection* states: the orchestrator compares the files its report names with
those of the block the inspector read, and starts the inspector as for a merge
that owes one. The
orchestrator starts the inspector where one is owed, naming the issue body
file `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* gives where `gh` cannot read the issue,
and then runs
`agentic pr-body` on the body file, after the verifying round's record is
committed where one is owed, and after the
broad run's record is committed or, where the stand-in is taken, once its
conditions above hold at HEAD. Before it starts the inspector after a merge
past the newest broad run, the orchestrator writes one row of
`frame/plan.md` *Judgments of the run* for that merge. The row names the
merge commit, the paths the command above printed, what the merge owed,
and, where the stand-in was taken, the workflow and job whose run stood in,
with the grounds of that judgment. Each spawn
of the inspector in this paragraph follows the preflight at the commit it
audits, as `skills/code-review/gate-to-pull-request.md` *Orchestrator: from
the preflight to the open pull request* states in the paragraph opening
**Every spawn of the inspector follows the preflight**. A merge
after the verdict that owes no inspector writes no row, since the row's
commit of `frame/plan.md` would lapse the inspection the merge keeps. Its
record is the merge commit, on which a reader runs the command above
again, and a stand-in taken for it shows as no `trail/gate.md` run block
after the merge; which job stood in is read again from the workflow files
at the merge commit and the pull request's checks on it.
