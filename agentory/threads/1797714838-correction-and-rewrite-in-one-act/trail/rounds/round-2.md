# Review round 2: 1797714838-correction-and-rewrite-in-one-act

```aicd
target: a20f4481a, fixes dab36a0e0..a20f4481a
```

`<scratch>` below is this round's scratch directory. `<scratch>/clone` is a
`git clone --no-local` of the repository checked out at `a20f4481a`, and
every run of this round took place there. This is a verifying round. The
code it reviewed is the fix diff `dab36a0e0..a20f4481a`: the change to
`skills/implement/scripts/correction.py#place` and its docstring, the new
case of `tests/skills/test_correction.py`, the sentence of
`docs/running/the-run.md` *The run*, and the records the fix pass and the
orchestrator changed. The round answered round 1's two findings first. It
then read the work item's records at the target, each to its end.

Carried from round 1 and not established again: the break of the seam in
`skills/implement/scripts/agentic.py#TOOLS`, which the fix diff does not
touch; the build's mutation claims on the units of `correction.py` that
phase 1 added and the fix did not change; and where the reader of the table
lives, `skills/settle/scripts/settle.py#plan_rows`. Round 1's probe of two
items was written again from its `## Probes` row and run (`## Probes`), and
so was round 1's search for the wording of finding 2.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `correction.py#place` (`correction.py:433-460`) reads the placed
text back once. Where it does not come back as composed, it reads each
item's row back alone under the plan as given, and names only an item whose
row fails alone, with the reader's sentence after `; the reader says:`. The
probe ran round 1's file of two items again, the first holding `a \| b` and
the second plain. The command exited 1 with the plan unchanged and printed
one line at `correction.txt:1`, which held the reader's sentence, and no
line at `correction.txt:8`. A file of three items whose first and third
rows do not read back printed one line at `correction.txt:1` and one at
`correction.txt:15`, each with its own reader's sentence (executed). The
close names what the replaced lines handled: a text the reader stops in, a
read-back of fewer rows than were placed, and a row whose cells differ from
those composed. The joint test `unread or back != written` keeps all three
(`correction.py:436`, read). `written` and `back` are both lists of tuples,
since `correction.py#cells` returns a tuple (`correction.py:297-302`), so the
comparison is the one the replaced lines made.

The fix's mutation run left one mutant standing, `if not refusals:` turned
into `if False:`, which the close judges equivalent. The probe tested that
judgment over 30 values with markup that a reader could carry from one
line to the next: an HTML comment opener and closer, fences, raw HTML,
CDATA, an escaped pipe, a form feed, a U+2028 and a leading pipe. Each
ordered pair went into the `holds`, `date` and `against` cells, under the
test file's plan and under that plan with a section below it holding a
comment block, a fence and a heading inside a fence. No pair was refused
together while each of its rows read back alone. No pair was placed where
either row was refused alone. In every pair that was refused, the lines
named exactly the items that fail alone. This is a probe over a sample of
an unbounded set of values, not a proof. It agrees with the reading of
`lib/tables.py#gfm_table` (`lib/tables.py:541-582`): whether a row line
reads depends on that line alone, and on whether the line directly above it
was hidden. A row placed by the command opens with `| `, so no fence or
comment block hides it. The new case,
`test_refuses_only_the_item_whose_row_does_not_read_back_alone`, fails
against the code before the fix: there, both items were named, so its
`len(lines) == 1` assertion fails (read, `correction.py` at `dab36a0e0`,
lines 432-435).

```aicd
confirms: round-1#2
```
What holds: `docs/running/the-run.md:174` and the second operation's `to`
of `frame/design.md` `## Rule changes` (`frame/design.md:269`) now say that
the command reads the `Judgment` cell of each row to refuse a row the table
already holds. They also say it reads the four cells of each row it placed,
to confirm that the reader returns them as written. That is what
`correction.py:420-430` and `correction.py:433-436` do (read). The search
round 1 ran, run again at the target, prints the row at `frame/plan.md:81`
and round 1's own record. The row at `frame/plan.md:84`, placed below it,
corrects the same statement, and of two correction rows on one statement
the lower one is the statement (`skills/implement/SKILL.md` *Document
layout*, the paragraph opening **A correction row is what the frame
states.**). Other statements of the fact in other words still agree with
the code: the `agentic correct` row of `docs/running/what-a-script-gates.md`
*The checks*, `frame/plan.md` *Operational impact*, and the module
docstring at `correction.py:48-50` (read; the search is a sample under
contract rule 12).

What matched: whether the change does what the issue asks. The fix diff
changes only which items a read-back refusal names and what it says, so
the answer round 1 gave for the issue's first *Done when* item stands: the
command places the row and refuses it while a named part stands
unrewritten (read, `git diff dab36a0e0..a20f4481a` in `<scratch>/clone`).

What matched: whether what worked before still works. A file with one item
whose row does not read back is still refused with its line at
`correction.txt:1`. In the pair probe, every pair whose rows each read back
alone was placed (executed, `## Probes`).

What matched: whether the tests protect the change. The fix diff touches
no seam, in the sense of the seams row of `skills/verify/SKILL.md` *The
narrow command still has to be able to fail*. It wires no unit across a
split, and it removes or narrows no assertion of an existing case:
`test_refuses_a_value_that_does_not_read_back` still asserts the line at
`correction.txt:1`. So the round broke no seam. The logic the fix adds is
held by the new case and by the fix pass's mutation claim, which this
round read against the code: removing the joint test, the per-item test or
the reader's sentence each turns a case of `Test_main` red. `bin/agentic
layout --pairs tests` pairs no case of `tests/skills/test_correction.py`
with another (executed).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's second *Done when* item: the pull request body counts how many of the 21 grounds the change would have prevented. The phase record holds the count, and the body is written after the verdict | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md` *Alternatives considered*, the `left to the build` row of the count | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at the audited commit. The memo gives them to the broad run, and that label is honest | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/gaps.md` `## Not verified` | the orchestrator, by its broad run |
| The cases on Linux and Windows | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml` |
| Q1, whether the body goes on copying the `Verified by` cells, which was built on its default | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/questions.md` Q1 | a person |

This round leaves nothing open. What comes due next is the orchestrator's
runs on the real path and then its broad run, in the order
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round2_probe.py -p no:xdist -s -q` in `<scratch>/clone`. It holds round 1's run of two items written again, a run of three items, and `correction.py#place` over every ordered pair of 30 values in the `holds`, `date` and `against` cells, under two plans | 8 passed. Two items: exit 1, the plan unchanged, one line at `correction.txt:1` holding `; the reader says:`, and none at `correction.txt:8`. Three items: lines at `correction.txt:1` and `correction.txt:15` only. Pairs: of the 30 values only `a \| b` was refused alone; 59 pairs were refused in each cell and plan, each of them holding that value; no pair was refused together while both rows read back alone, none was placed with a row refused alone, and none named an item other than those refused alone |
| `git grep -n -F 'Judgment` cells alone' a20f4481a -- .` in `<scratch>/clone` | `frame/plan.md:81`, which the lower row at `frame/plan.md:84` corrects, and lines of `trail/rounds/round-1.md` |
| `bin/agentic layout --pairs tests` in `<scratch>/clone` | exit 0; no pair names `tests/skills/test_correction.py` |
