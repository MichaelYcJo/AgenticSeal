# Review round 1: 1797714838-correction-and-rewrite-in-one-act

```aicd
target: dab36a0e0 against 5cfb10cd0
```

`<scratch>` below is this round's scratch directory, and `<scratch>/clone` a
`git clone --no-local` of the repository checked out at `dab36a0e0`, where
every run of this round took place. No earlier round exists, so this round
carried no fact from one. The build's mutation claim for
`skills/implement/scripts/correction.py` was read as a claim and not run
again; the break of the seam in `skills/implement/scripts/agentic.py#TOOLS`
was run again (`## Probes`).

## Findings

### 1. Where one item's row does not read back, `agentic correct` names every item of the file as the cause, and never prints the reader's sentence

```aicd
severity: should
kind: handover mismatch
location: `skills/implement/scripts/correction.py:430-437`, `tests/skills/test_correction.py`
evidence: executed `bin/test tests/skills/test_tmp_round1_probe.py -p no:xdist -s -q` in `<scratch>/clone`; read `skills/implement/scripts/correction.py:430-437`, `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/design.md:253`, `agentory/threads/1797714838-correction-and-rewrite-in-one-act/trail/phases/phase-1.md:19`
```

Why it matters: `place` composes every item's row into one text, reads it
back once through `settle.py#plan_rows`, and then refuses each item where
`unread` holds anything (`correction.py:431-435`). The reader stops at the
first row it cannot read and returns no row after it, so one bad item makes
every item fail the read-back. The probe ran a file of two items, the first
holding `a \| b` in `holds` and the second holding `plain second`. The
command exited 1 with two lines, one at `correction.txt:1` and one at
`correction.txt:8`, and each line said "its row would not read back ... so
a value holds text the table's reader does not return as given". The line
at `correction.txt:8` is false: that item's row reads back alone. Neither
line prints the reader's own sentence, which says what stopped it, so the
orchestrator is told every item is wrong and is not told why. The run of
`dab36a0e0` met exactly this: its first run refused both items, and the
second item held no escaped pipe.

The phase record claims the build "refuses with exit 1 each item whose row
does not come back as composed, naming its line"
(`trail/phases/phase-1.md:19`); `correction.py:433` refuses every item
whenever the text as a whole does not read back. H1 gives exit 1 "with one
line for each cause" (`frame/design.md:253`), and the line for the second
item names no cause. No case of `tests/skills/test_correction.py` holds a
file of several items where one does not read back:
`test_refuses_a_value_that_does_not_read_back` has a single item.

Read each item's row back on its own where the joint read fails, name only
the items that fail alone, and add the reader's sentence. Where every row
reads back alone and the joint text still does not, keep today's line for
every item, since no single item is the cause. The lines replaced decide
three inputs: a text the reader stops in (`unread`), fewer rows back than
were placed (`k >= len(back)`), and a row back whose cells differ from those
composed. The snippet refuses all three by its joint test, and names the
items by each one read alone.

```python
    text = _placed(plan_text, written)
    after, unread = SETTLE.plan_rows(text)
    back = [tuple(cells_of) for _at, *cells_of in after[len(rows) :]]
    if unread or back != list(written):
        # The reader stops at the first row it cannot read, so each row is
        # read back alone under the plan as given, and only a row that fails
        # alone is named, with the reader's sentence.
        for line, cells_of in zip(lines, written, strict=True):
            alone, why = SETTLE.plan_rows(_placed(plan_text, [cells_of]))
            own = [tuple(c) for _at, *c in alone[len(rows) :]]
            if why or own != [cells_of]:
                said = READ_BACK.format(plan=plan_name) + "".join(
                    f"; the reader says: {w}" for w in why
                )
                refusals.append(LINE.format(correction=correction, line=line, why=said))
        if not refusals:
            # Each row reads back alone and not together: no item is the cause.
            refusals += [
                LINE.format(correction=correction, line=line, why=READ_BACK.format(plan=plan_name))
                for line in lines
            ] + [UNREAD.format(plan=plan_name, why=w) for w in unread]
    if refusals:
        return None, refusals, notices, 0
    return text, [], notices, len(written)
```

The case belongs in `tests/skills/test_correction.py` `Test_main`, beside
`test_refuses_a_value_that_does_not_read_back`: a file of two items, the
first with `holds="a \\| b"` and the second plain, asserting exit 1, the plan
unchanged, a line at `correction.txt:1` that holds the reader's sentence,
and no line at `correction.txt:8`. The module docstring at
`correction.py:42-44` and the phase record's sentence then hold as written.

```aicd
verdict: fixed 53efd00b2
answer: `correction.py#place` now reads the placed text back once and, where it does not come back as composed, reads each item's row back alone under the plan as given, naming only an item whose row fails alone, with `; the reader says:` and the reader's sentence; where every row reads back alone and the text whole does not, every item is named with the reader's sentences, as the round's fix gives it. The case is `tests/skills/test_correction.py` `Test_main` *test_refuses_only_the_item_whose_row_does_not_read_back_alone*, a file of two items, the first holding `a \| b`, asserting exit 1, the plan unchanged, one line at `correction.txt:1` holding the reader's sentence and none at `correction.txt:8`; it was red before the fix (2 lines, `assert 2 == 1`). What the replaced lines handled, read from them and from what `settle.py#plan_rows` returns: a text the reader stops in, kept by the joint test `unread or back != written` and held by *test_refuses_a_value_that_does_not_read_back*, green before the change; fewer rows back than placed, and a row back whose cells differ from those composed, both kept by `back != written`, with no case, since each row is one line of four non-empty cells placed directly after the table's last line, so the reader returns fewer or other rows only where it stops, and the round's probe placed six other shapes that each read back. Mutation run of the fix, `bin/agentic mutate skills/implement/scripts/correction.py` with four breaks under `bin/test tests/skills/test_correction.py -q -x -p no:xdist`: the joint test, the per-item test and the reader's sentence were red; the break of `if not refusals:` survived and is equivalent, since the reader's verdict on a row depends only on that row's line and on the row line above it, which is a readable row in the text whole and the table's last line when read alone, so no input reads back alone row by row and fails together, and no caller observes the branch. The module docstring states the per-item read. The phase record's sentence the finding names was false of its own commit and is corrected in `0c2b8bdea` to say what `9e20ec590` refused and what this fix names.
location: `skills/implement/scripts/correction.py`, `tests/skills/test_correction.py`, `agentory/threads/1797714838-correction-and-rewrite-in-one-act/trail/phases/phase-1.md`
```

### 2. The run's policy, the frame's `to` and a correction row say `agentic correct` reads only the `Judgment` cells, and its read-back compares all four cells

```aicd
severity: should
kind: acted-on record
location: `docs/running/the-run.md:174`, `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/design.md:269`, `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md:81`
evidence: executed `git grep -n -F 'Judgment` cells alone' dab36a0e0 -- .` in `<scratch>/clone`; read `skills/implement/scripts/correction.py:416`, `skills/implement/scripts/correction.py:430-433`
```

Why it matters: the sentence `dab36a0e0` wrote into
`docs/running/the-run.md` *The run* says "of the table it reads the
`Judgment` cells alone, to refuse a row the table already holds and to
confirm the row it placed". The duplicate check reads the `Judgment` cell
alone (`correction.py:416`). The read-back does not: `correction.py:431-433`
takes all four cells of each placed row from the reader and refuses the item
where any of them differs from what it composed, so a `Grounds` or
`Judged against` value holding `\|` is refused as a `holds` value is. This
paragraph of `docs/running/the-run.md` is where the tree records which
scripts read the rows of *Judgments of the run* (#1639). A later work item
that weighs a script reading those rows, as #1639 and this work did, reads
here that only the `Judgment` cell is read. Acting on it, it would treat a
change to the other cells' form as one the command does not meet. The
search printed three places, and each states the same fact: the policy
document, the second operation's `to` of `frame/design.md` `## Rule
changes`, and the correction row at `frame/plan.md:81`, whose grounds cell
itself says the command "reads the cells through
`skills/settle/scripts/settle.py#plan_rows` ... for its re-read after
placing". A search on the fact's words is a sample under contract rules 12
and 19: a statement of it in other words escapes it.

The sentence, written the same in `docs/running/the-run.md` and in the
second operation's `to`:

```
`agentic correct` writes a correction row from a file the orchestrator gives it, and it reads that file, the parts of the frame the file names and git; of the table it reads the `Judgment` cell of each row, to refuse a row the table already holds, and the four cells of each row it placed, to confirm that the reader returns them as written, and it judges no row (#2049).
```

The row at `frame/plan.md:81` is history once a lower row corrects it, so
the orchestrator places one more row through `agentic correct`, with the
operation rewritten first:

```
- correct
  date: 2026-12-20
  corrects:
    `frame/design.md` *Rule changes*, the second operation's `to`, "of the table it reads the `Judgment` cells alone"
  holds: Of the table of *Judgments of the run* the command reads the `Judgment` cell of each row, to refuse a row the table already holds, and the four cells of each row it placed, to confirm that the reader returns them as written; it judges no row. The second operation's `to` and `docs/running/the-run.md` *The run* state this.
  grounds: Round 1, finding 2: `skills/implement/scripts/correction.py` compares all four cells of each placed row on its read-back.
  against: `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*
```

```aicd
verdict: fixed 67e004586
answer: The finding holds: the sentence `dab36a0e0` wrote said the command reads the `Judgment` cells alone, while `skills/implement/scripts/correction.py` compares the four cells of each placed row on its read-back. `67e004586` writes the round's sentence, the same, into `docs/running/the-run.md` *The run* and the second operation's `to` of `frame/design.md` `## Rule changes`, and places one correction row through `bin/agentic correct`, which printed `agentic correct: placed 1 correction row in agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md` and exited 0 with the operation rewritten first. `bin/test tests/text -q` printed `730 passed`. The correction row at `frame/plan.md:81` stays as history beneath the newer row.
```

## Confirmations

What matched: whether the change does what the issue asks, for its first
*Done when* item. One approach is chosen with its grounds: a command that
places the row and refuses it while a named part stands as the commit holds
it, which takes the issue's first option's single act and its second
option's coordinate. It is built as `skills/implement/scripts/correction.py`
and reached through `bin/agentic correct`. Read at `correction.py:264-279`
and `correction.py:388-406`, and executed through `bin/agentic correct
--help` in `<scratch>/clone`.

What matched: whether what worked before still works. Outside the new
module, the diff adds one entry to `skills/implement/scripts/agentic.py#TOOLS`,
one census entry in
`tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, and
policy text; no existing code path changes. Read over `git diff
5cfb10cd0..dab36a0e0` in `<scratch>/clone`.

What matched: whether the tests protect the seam the diff touches. The seam
is the wiring of `correct` in `skills/implement/scripts/agentic.py#TOOLS`.
Broken to point at `close_blocks.py`, it turned
`test_accepts_each_tool_and_hands_its_script_every_argument[correct-...]`
red (`## Probes`). The tests of the new module's own logic are short by the
case finding 1 names.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's second *Done when* item, the count in the pull request body of the 21 grounds the change would have prevented. The phase record holds the count (10 prevented, 11 refused); the body is written after the verdict | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md` *Alternatives considered*, the `left to the build` row of the count | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at the audited commit; the memo labels them for the broad run, and that label is honest | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/gaps.md` `## Not verified` | the orchestrator, by its broad run |
| The cases on Linux and Windows | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml` |
| Q1, whether the body goes on copying the `Verified by` cells; built on its default | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/questions.md` Q1 | a person |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round1_probe.py -p no:xdist -s -q` in `<scratch>/clone`, a probe that runs `correction.py#main` over a file of two items, the first holding `a \| b` and the second plain, and `correction.py#place` over eight single values | exit 0 for the probe. For the two items: exit 1, the plan unchanged, and a read-back line at `correction.txt:1` and at `correction.txt:8`, with no reader's sentence. Of the single values, `a \| b` and a code span holding `\|` were refused; a code span holding a bare pipe, a trailing backslash, `<!--`, `<br>`, a double backslash and a run of three backticks were placed and read back |
| `skills/implement/scripts/agentic.py#TOOLS`, the `correct` entry's path replaced by `skills/implement/scripts/close_blocks.py` through `Edit`, then `bin/test tests/skills/test_agentic.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -k "correct or tool or SHIPPED or shipped"`, and the edit restored | 1 failed, `test_accepts_each_tool_and_hands_its_script_every_argument[correct-skills/implement/scripts/correction.py]`; 21 passed |
| `bin/agentic correct --help` | exit 0, the usage line and the description |
| `bin/agentic layout --pairs tests` | the new case `test_the_correct_line_names_what_it_refuses` pairs with the help-line cases of `gate` and `close` by normalised body; each pins a different tool's help line, so it covers what neither of them covers |
