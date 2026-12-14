# The inspector's stamp

What `skills/verify/scripts/stamp.py` draws, and the plugin's `Stop` hook
that draws it, for a person who changes them; no agent acts on it.

## The stamp

**The stamp is drawn once per work item, from the inspector's `cleared`, at the end
of the main session's turn after the inspector queued it, in either mode, by the
plugin's `Stop` hook.** The stamp means every party
verified the work item, the inspector last, and the work is done, so it is drawn
from that verdict and never from the broad gate's run, which comes before the
inspector has read anything and draws nothing (`docs/running/the-broad-gate.md`
*One act, one owner*). The inspector runs
`agentic stamp --inspection <path>` once, after it writes `inspection.md` with
`Verdict: cleared`, under either root. Where the reader the pull request's check
reads it through refuses none of its lines and its newest verdict block reads
`Verdict: cleared`, the command writes the stamp's values under
`<git-common-dir>/agentic-stamp/` of the clone the path is in, and prints one
line naming the file and `agentic stamp --from <path>`, which the inspector's
hand-back carries to the orchestrator. The queue is keyed by the clone and by
nothing else, so the stamp script reads no environment variable. The `Stop`
hook runs `agentic stamp --stop`, which draws each undrawn file of the clone the
payload's `cwd` is in, once, after that turn's text, and a subagent's end draws
nothing. `withheld` and `undecided` queue nothing. A work item cleared
again after its stamp is told so, and draws no second stamp. Where the
newest block reads `cleared` and a stamp for the work
item is counted already, by a values file, an earlier block or the
history, `--inspection` queues no stamp and prints one line saying the
work item is stamped and at which head, the head of the stamp a person
saw, where the records name one. Where the newest block's audited commit
is another commit that the work item's branch holds, or the clone holds no
such branch to ask, it also queues one note, once for that commit: a
values file marked as a note, which the `Stop` hook draws with no disc at
the next turn's end and `agentic stamp --from` draws by hand, naming the
work item, the stamped head and that commit. Where the clone holds the
branch and the branch does not hold that commit, it queues no note and
records no refusal, and the line says so. The note is no second stamp:
the stamp stays the work item's one disc, and no count of stamps reads a
note. Once per work item is held
by what the clone and the tree carry, with no count beside them: a values file
of a stamp already named for the work item, pending or drawn, in the clone's values
directory is not written twice, whatever commit it named; a `cleared` whose
audited commit is not an ancestor of the branch the work item's `routing.md`
names queues nothing; and in shared mode an inspection that read `cleared` at an
earlier commit of HEAD's history, or one of whose earlier verdict blocks reads
`cleared`, counts as stamped then, which holds across clones; the earlier blocks
alone skip a `cleared` this clone recorded refusing (the next rule). An inspection
in the history that holds no verdict block, written before the fields stood in
blocks, counts nothing. It does not hold for a `cleared` committed over a
history that carries no earlier `cleared` in a clone that holds no values file
for the work item, which draws the stamp again in that clone: the inspected
commit amended or rewritten there over its own parent, or a second inspection on a
copy of the branch that had not fetched the first. A `cleared` that drew in
another clone, brought onto a copy of its declared branch that does not hold
its audited commit, by hand or by `checkout`, `cherry-pick -n` or
`merge --squash`, is refused when it is queued and recorded, and the new audit
the refusal asks for draws again there; it joins that class. The clone that
drew the stamp keeps its values file, so an amend there draws nothing. That is
a stated limit, since across clones the history is the only record the rule
reads, and nothing beside the tree counts stamps. In local mode no history is
read, because none exists: the root and the values directory share the common
dir, so a values file for the work item, pending or drawn, is a complete record
of its stamp in that clone. There once is held by that, by the earlier verdict
blocks, and by the audited commit being an ancestor of the branch the work
item's `routing.md` names in its `Branch` row, a branch the clone must still
hold. That last keeps a `cleared` written long ago quiet, since a local-mode
work item stays under the root until the settle after its release removes it.
The stamp carries what the records say: the audited commit and its branch, the
base, the work item, the newest broad run and the count of round records.
Two limits follow from the queue's key. Where two sessions work in one clone,
the one whose turn ends first draws every stamp pending there. A values file an
earlier release wrote into a per-session directory under
`<git-common-dir>/agentic-stamp/` is neither drawn nor counted, and
`agentic stamp --from` draws it by hand.
check: stamp-drawn-once

**A `cleared` refused because its audited commit is not on the branch leaves a
refusal record in the clone that refused it, and an earlier verdict block
reading `cleared` that this clone recorded refusing is skipped, so the inspector's
new audit draws the work item's one stamp.** The new audit's block stands below
the refused verdict's block, and without a record that earlier block would
count as the stamp. The record is an empty file,
`<git-common-dir>/agentic-stamp-refused/<id>-<target>`, beside the values
directory and never listed with it. One writer leaves it, for a row that stands
in its own clone and nowhere else: `agentic stamp --inspection`, in either
mode, where no stamp for the work item is counted already and the `Branch`
row's branch stands and does not hold the audited commit. It says one line
naming the commit and the branch. A work item whose stamp is counted
already records none: its line says the branch does not hold that commit,
and no note is queued. In shared mode the pull
request's check refuses the same row as stale; in local mode no check reads it.
A recorded target matches a SHA when one is a prefix of the other and both are
at least seven characters long; any other spelling finds no record, and the
verdict counts as stamped. `cleared_before` skips a `cleared` this clone recorded
refusing, as the earlier-run chain does, because nothing stops a refused row
from becoming history before the pull request's check refuses it; any other
`cleared` in the history drew where it was made, and counts. So a `cleared` that
drew, went stale under a rebase and was refused when it was queued again still
holds the work item's stamp, and its repair draws nothing.
check: refused-cleared-leaves-a-record

**The stamp's `Stop` hook is the plugin's, and it follows every update.**
`hooks/hooks.json` registers the stamp's `Stop` entry first in its `Stop`
array, with no matcher, beside the entry of `hooks/wait-for-spawned-agents.py`
(`docs/running/the-run.md` *The handoff*), and the stamp's command is
`python3 "${CLAUDE_PLUGIN_ROOT}/skills/verify/scripts/stamp.py" --stop || py -3 "${CLAUDE_PLUGIN_ROOT}/skills/verify/scripts/stamp.py" --stop || exit 0`.
The harness substitutes `${CLAUDE_PLUGIN_ROOT}` with the root of the copy it
loaded, so an update moves the command with it and nothing is written into
the person's settings. The command exits 0 whatever happens, through its
closing ` || exit 0`, since a `Stop` hook that exits 2 keeps the turn going;
the `py -3` half runs where the `python3` half exits non-zero. The hook runs at the end of every turn in every
repository; where nothing is pending in the clone of the payload's `cwd`, it
returns before the opt-in is read.
check: tests/skills/test_stamp.py

**`--stop` holds its whole message under a limit named in the code, and steps
the drawing down rather than letting the harness persist it.** The harness
writes a `Stop` hook's `systemMessage` longer than 10,000 characters to a file
and shows the person a 2 KB preview, so a stamp past that size is not seen.
`stamp.MESSAGE_LIMIT` is that number, measured with a scratch hook, and
nothing else shares the message. The harness counts UTF-16 units, so a
character outside the BMP is two, and so does `--stop`. One message carries as
many of the oldest pending stamps as fit together with their disc. A stamp has
two rungs, with its disc and then without it: the owner's disc is drawn 28
cells across and has one size, so there is no smaller disc to step to, and no
scale either. That disc is most of a stamp's size, so one stamp of a real work
item's size goes out per message and a second waits for the next turn. A stamp
past what one message can carry stays pending and is drawn at the next turn's
end, and a single stamp that does not fit with its disc by itself is the only
one drawn as the text block with no disc. A stamp can come out without its disc
or a turn later, and a session that ends first leaves it for
`agentic stamp --from`. `agentic stamp` is not limited, because it is no hook's
message.
check: tests/skills/test_stamp.py

**What the person's screen shows is not checked, and neither is the order of
the text above it.** The cases prove that `--stop` emits the right bytes for
the right payload. A screenshot of the probe proved once that such bytes render
unfolded, in colour, after the turn's final text, and
`docs/experiments/2026-11-06-what-draws-the-stamp-without-a-plugin-hook.md`
records that a `Stop` command hook runs from a plugin and from the person's
own settings alike. Whether a given work item's stamp was seen, and
whether the orchestrator wrote its result in the turn the stamp closed, are
read by the person and by nobody else. So is how the stamp reads on a light
background as well as a dark one. Nothing outside the disc is painted, so its text is in the
terminal's own colours and theme — dim labels, a green `✓`, the title in the
stamp's red — and the owner reads the first real stamp on each background. The
line reaches the person through the inspector's hand-back and the orchestrator's
quote of it, and nobody has watched a stamp the plugin's `Stop` hook draws on
a screen yet.
**Nor is the drawer's silence where it cannot draw.** No stamp is queued, and
nothing is said, for an `inspection.md` the inspector wrote without
running `agentic stamp --inspection`, as an inspector of an earlier
release does, or one that arrived by a commit fetched from elsewhere or
`agentic import`; or for a verdict whose work item names no branch, or a
branch the clone no longer holds. A work item stamped already is not among
them: `--inspection` says so and at which head. A
`cleared` over a commit the branch does not hold still counts as the work item's
stamp, so its repair draws none, where nothing queued it: by a person, or under
an inspector that runs no `--inspection`. The pull request's check still refuses
that landed row as stale. `--inspection` judges the file's newest verdict block
alone, never the earlier blocks, so a `cleared` that drew and whose audited
commit a later rebase, amend or cherry-pick moved out of the history counts as
stamped, which it is. In local mode the record is the clone's own: a values
directory emptied by hand, or an inspection brought by `agentic import` from a clone
that drew and cleared again here, draws again. A wrong row that names, by
coincidence, the very commit a copy of the item on another branch was cleared
and drawn over draws a second time once `--inspection` refuses and records it,
a class this rule accepts as a second run of the item. So does a `cleared` that
drew in another clone and was brought onto a copy of its declared branch that
does not hold its audited commit, whatever brought it: `--inspection` refuses
and records it, and the new audit it asks for draws again. No guard can tell
that copy from a stale row the same clone wrote after a push and a rebase.
Nothing draws, and nothing says so, where the main session's working
directory is outside the clone the stamp was queued in. Nothing draws either
where the `python3` the harness finds cannot load `stamp.py`, or
where the disc's mark sprite, `skills/verify/scripts/stamp-mark.txt`, is
malformed, and the command still exits 0. A values file the sprite kept
from drawing stays pending, and `agentic stamp --from` refuses it with a line
naming the sprite's fault until the sprite is repaired. Where a file was written, the line
`--inspection` printed names `agentic stamp --from <path>`, and a stamp that did
not appear is drawn by hand from it, once. Where none was, the pull request's
check is what says the work item was cleared.
No case, hook or workflow can observe a screen.
