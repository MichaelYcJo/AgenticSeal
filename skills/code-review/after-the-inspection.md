# code-review, once the inspector hands back

The orchestrator opens this file once the inspector has handed back. It
holds what the orchestrator commits and repairs on each verdict, what a note
of the inspection owes, and how the stamp reaches the person. `<item>` is
the work item's directory, and "the records arm" is the arm of the chain's
checks that reads the records, which `skills/code-review/preflight.md`
describes.

## Orchestrator: once the inspector hands back

**Commit `inspection.md`; a verdict other than `cleared` opens no pull
request.** `withheld` names the claim and the coordinate, and the row *No
fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence
to skip a party* gives the repair one of three readers. Before any repair
the orchestrator reads the dispatched run as
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request
opens once the work item is cleared* gives, so that one repair answers the
verdict's reason and a run that failed for a defect. The repair changes
the words the reason names and adds no clause the reason did not name, for a
repair to the records alone and for one outside them; each other statement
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
commit, and when that exits 0 start the inspector again at the new HEAD,
giving a repaired body to a pull request already open once the verdict is
`cleared`, as the paragraph opening **The stated limit** of
`skills/code-review/open-pull-request.md` says. No verdict is located in
`pr.md` or `pr.<lang>.md`, which the inspector does not read. Whether the
broad run is owed again for that commit is
`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull request
opens once the work item is cleared*'s. A repair outside the records goes to
the inspector as well where the commits after the last round record, the
repair's among them, are small by count by
`skills/implement/start-of-a-run.md` *A small change* and the reason does
not say that a verifying round reads the pass, and to a round otherwise.
Commit it and run `agentic gate --preflight --base <base>`, which reads the
count: where a line names the last round record in the words of
`skills/code-review/scripts/chain_check.py#VERIFYING_ROUND`, the core's row
gives the repair to a round, and otherwise to the inspector's next run,
which reads it in place of a round as step 4 of `agents/inspector.md` reads
a fix no round read. A path the `tests` globs of the `Small change` key
match is not counted, so a repair that touches such paths alone adds nothing
to the count, and the inspector's next run reads it, with no verifying
round. A test file no glob matches is counted as any other file. Where the
reason says that a verifying round reads the pass, a round reads the repair
whatever the count gives. Where the core's row gives it to a round, or the
reason does, it is a fix nobody reviewed: start a verifying round on its
diff, as the paragraph opening **A verifying round and an inspection** of
`skills/code-review/orchestration.md` gives, and once that round leaves no
finding open take the runs on the real path that
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* places before the preflight, since the pass that made the fix can
hand one back `unverified`, then run `agentic pr-body <item> --records`,
commit every record written since the last point, the round's record among
them, in one commit, run the preflight at that commit, and on its exit 0
start the broad gate again and start the inspector beside it at the same
commit, as `skills/code-review/preflight.md` gives. Where it goes to the
inspector, take the same runs, `agentic pr-body <item> --records`, the broad
gate again and the spawn beside it, with no round. The orchestrator's broad
run asks the records arm after its suite, and where the commits are not
small by count that arm refuses each commit outside the work item after the
last round's `target:` commit, so a run taken straight after such a fix
returns the same refusal. `undecided` is a question for the owner, put after
the run rather than during it; write the answer below the newest verdict
block as `Answered <date> by <who>: <answer>`, commit, run the preflight at
that commit, and start the inspector again on its exit 0. `withheld reason:
the base <name> resolves to no commit here` needs no commit: a `git clone`
of the branch worktree copies its branches and none of its `origin/` refs,
so start the inspector again with the branch worktree itself as its clone,
where `origin/<base>` or, with no remote, `<base>` resolves. Where the
inspection's newest verdict block names a commit the branch does not hold,
which the pull request's check refuses as stale, start the inspector again
at HEAD and commit what it writes; never edit a block by hand. The
inspector's `agentic stamp --inspection` recorded the refusal, so the new
audit, whose block stands below the refused verdict's block, draws the work
item's stamp (`docs/checks/the-stamp.md` *The stamp*). Each spawn of this
paragraph follows the preflight, as the paragraph opening **Every spawn of
the inspector follows the preflight** of `skills/code-review/preflight.md`
states.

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
