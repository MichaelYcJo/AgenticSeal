# implement, the merge order of a release

The orchestrator opens this file when it starts a work item of a release
that holds another, before that item's first edit, and not otherwise.
`skills/implement/start-of-a-run.md` *Orchestrator: how the work is routed*
holds the rest: the branch a pull request lands on, and the version move
that the first pull request into the release branch carries where the
repository names the version when it cuts that branch.
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* says where the orchestrator writes the
move for the crafter that builds it.

## Orchestrator: the order the work items of a release merge in

Where several work items of the release run side by side, the
orchestrator's prompt that spawns each framer names the release's other
work items: each one's issue, its branch, and its frame's path where the
frame is committed. The items merge in the order their plans'
`frame/plan.md` *Overlap with the release* sections state: the
orchestrator merges an item through `agentic pr-merge` where its
`routing.md` reads `Merge` `the orchestrator` and no row waits on a
person's look at the result (`skills/implement/agentic-route.md` *Under
agentic*), and the person merges it otherwise. Where two
plans state opposite orders for one pair, or where the item ordered first
cannot be cleared before the other, the orchestrator chooses the order,
with the item that carries the move first where a work item of the
release carries it, and writes the choice as a row of `frame/plan.md`
*Judgments of the run* in the plan of the item that merges out of the
stated order.

Where a work item of the release carries the move, the move goes to an
item that no plan orders after another, which the orchestrator chooses
where several are, and that item merges before every other item of the
release, because the first pull request into the branch
carries the move. Once it has landed, items that no plan orders against
each other merge as each is cleared. A move made
after a work item's last round owes a verifying round of its own unless
the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment
is not licence to skip a party* gives it to the inspector, so where the
chosen item's rounds have already ended and the move would owe that
round, the move goes to another item that no plan orders after another
and whose rounds still read it, and where no such item is, the chosen
item takes the move and the verifying round it owes. Where no work item
of the release carries the move, the items merge in the order their plans
state, and items that no plan orders against each other merge as each is
cleared. The pull request that moves the version alone merges after every
work item of the release, through `agentic pr-merge` where the reads of
`skills/code-review/scripts/pr_merge.py` hold for it, and by the person
otherwise.
