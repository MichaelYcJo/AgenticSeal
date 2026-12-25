# implement, a work item merged in parts

The orchestrator opens this file where a work item one of whose pull requests has
merged goes on in another, before the first commit of the later branch, and not
otherwise. `skills/implement/start-of-a-run.md` holds the rest of starting a work
item.

## Orchestrator: a later part of a work item

An *earlier part* is a pull request of the work item that has merged into the base,
and the *later part* is the branch the work item goes on in. The items below are for
an earlier part that merged by a squash or a rebase, after which the later branch does
not descend from the commits that the earlier records name. Where the earlier part
merged by a merge commit, the later branch descends from them, the checks judge each
earlier close and row as on one branch, and only items 1, 4 and 6 apply.

1. **Cut the later branch from the base after the earlier part merged.** It keeps the
   work item's directory, and the `Branch` row of `routing.md` names it. Where the
   later branch was cut before that merge, merge the base into it first, as
   `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into
   the branch* states.
2. **The earlier rounds' closes stand by the record the base holds**, as
   `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*
   states. A closed row of `gaps.md` whose run was at an earlier commit stands by the
   row the base holds, as `docs/running/the-broad-gate.md` *What the gate runs* states.
   The earlier branch may be deleted. Join no commit of it to the later branch.
3. **Leave each round record and each closed row of `gaps.md` that the base holds as
   it merged.** A close whose commit, or whose `location:` on the finding or on the
   close, you change is a close the base does not hold, and the check judges it as a
   close the later branch wrote, which may not name a commit HEAD does not descend
   from. A closed row whose `item:` or `closure:` value you change is a row the base
   does not hold, and `agentic gate` refuses it where its run is at such a commit. An
   earlier close that turns out not to hold is answered by a new finding of a new
   round.
4. **The later part owes what commits after a last round owe on one branch**, over its
   own commits and not the base's, as `skills/code-review/orchestration.md`
   *Orchestrator: the rounds end with a verifying round* states.
   - With no round of its own, no round is owed where its commits touch the work
     item's records alone or are small by count, and no merge of the base owes one as
     the next item states. The inspector then confirms, on a `confirms:` line of the
     later part's own verdict block, each `fixed` finding of the last record that is
     not a fix of the records alone. A close that stands by the base's record is a fix
     of the records alone where every path of the finding's `location:` and of its
     close's lies in the work item's directory.
   - With no round of its own, a round is owed where its commits are more than that,
     and whatever the count where a merge of the base changed, in its resolution, a
     path outside the work item's records, or has a resolution that cannot be read.
   - With one round or several, the numbers go on from the last record. The first of
     them is a finding round over the later part's own commits, and it names each
     `fixed` or `rejected` finding of the record before it on a `confirms:`, a
     `reopens:` or a `regression:` line. The rounds end as on one branch.
5. **Write in the spawn prompt of the first round, and of the inspector,** that git may
   hold no commit an earlier close names, so such a fix is read in the tree at HEAD.
   Write there too that git may not hold the commit the last earlier record's `target:`
   names. Where it does not, a diff from that `target:` is taken from a commit that
   `git merge-base --all HEAD <base>` prints and that holds the record.
6. **The later part takes a gate run, or the check `Test runner` names, and an
   inspection of its own.**
7. **Until the later part has its own inspection, `agentic path` draws no step to
   come**, since the newest verdict it reads is the earlier part's, at a commit HEAD
   does not descend from. Read what is owed from the chain check that the preflight
   runs (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight
   to the open pull request*).

check: tests/text/test_a_work_item_merged_in_parts_has_a_method.py
