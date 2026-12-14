# settle, the draft

The settling session opens this file before it runs `agentic settle --draft`,
which step 4 of `skills/settle/SKILL.md` *The settling session's procedure*
takes where the session chooses to.

## What `--draft` writes

**`agentic settle --draft` writes a starting text for step 4 of the procedure,
and no section it writes is settled.** It reads what the dry run reads, and
writes each operation of each design the dry run groups into the policy root
in the working tree, where `skills/settle/rule-changes.md` *Rule changes*
places its kind, except an `add` or a `change` whose `to` the root already
holds. The designs
come in merge order, a design's operations in the order it lists them, and
each operation is written over the text the earlier ones left. A superseded
operation is written like any other, because the script has no notion of
which decision is latest. It creates the document an `add` with no `section`
names, deletes one a `remove` leaves empty, keeps each document's line ends,
and writes nothing outside the policy root.

- **What it prints.** One line for each `add` and `change` whose `to` its
  section already holds, by the reading the dry run prints as `to found`,
  taken over the text the operations before it left: `already written`, the
  operation's kind, its work item and its design's coordinate. It writes
  nothing for that operation, so a build that wrote its design's operations
  into the policy root leaves them as they stand. The same line covers a
  `change` whose `to` holds its own `from`, and an `add` with no `section`
  whose document holds the `to` anywhere. One line for each operation it did
  not place: `not placed`, the operation's kind, its work item, its design's
  coordinate, and the reason. The reason is one of these: the document or the
  heading is not there, the heading is there twice, the `from` is not in its
  section exactly once, or an `add` with no `section` names a document that
  exists and does not hold its `to`. A `remove` whose `from` is gone is among
  them, and the script cannot tell a `remove` a build wrote from one whose
  text another change reworded, so the settling session reads each.
  The operations after one not placed are written all the same. Then the
  dry run's `same text:` lines, read from the working tree before the draft
  wrote: each names two designs with an operation each whose `from`s quote
  one text, and the line where that text begins. The last two
  lines count the operations placed of all of them with the number already
  written, and send the settling session to step 4. It exits 0 whatever it
  placed, since an operation not placed is no verdict.
- **What it refuses.** `--draft` beside `--apply`, or beside `--from`, exits
  2 with one sentence and writes nothing. A root holding no work item prints
  its settled line and writes nothing.
- **It is run once, before the first edit of the policy root.** A second run
  writes no `add` and no `change` whose `to` the first left standing. It
  writes again an `add` whose `to` a later operation of the first run
  rewrote, and no guard stops that, and a `remove` the first run took out is
  `not placed` the second time.
  `git checkout HEAD -- <policy root>` followed by
  `git clean -f -- <policy root>` returns the root to `HEAD` before a second
  run.

**The script answers what a script answers exactly, and the settling session
judges the rest.** The draft answers where the grammar places each
operation, and whether its heading and its `from` stand there once. Every
question of meaning stays the settling session's, as step 4 states: which
operation is a group's latest decision, and what an earlier one it restates
leaves standing; how a section keeps what each `to` of a pair named on a
`same text:` line adds, where the draft wrote the later `to` over the
earlier one's or did not place it; whether a section the draft wrote reads
as one rule, or
holds a check line with the old paragraph still running on below it; whether
a sentence still names what another design removed; how each operation not
placed is written; whether the `to` of each operation named already written
stands in its section as that rule, and not as words another sentence also
holds; and whether the code has moved past the decision. A
section the draft wrote is a listing of what the designs said, in place, and
is decided no more than the dry run's groups are.
