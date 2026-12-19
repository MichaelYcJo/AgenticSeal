# Implementation Plan: the `Who must answer` cell of `gaps.md` takes a spelling that says which kind of row may stand open (#2050)

## Technical context

The tree as read at `5cfb10cd0`.

- `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md` *4. The
  closing memo holds only what the diff cannot show*: the memo's form and
  its home (`frame/design.md` G1).
- `lib/gaps.py`, `lib/questions.py`, `lib/body_quotes.py` and the reader of
  `agentic path` that `skills/verify/scripts/gate_records.py` loads: the
  readers the new read stands on (G6).
- `skills/verify/scripts/gate_records.py`: the records arm, which reads the
  work items the chain arm judges and no other (G6, G8).
- `agents/inspector.md` *Order of work*, step 4, `agents/crafter.md` *Order
  of work*, step 7, `skills/implement/fix-pass.md`,
  `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
  real path*, `skills/code-review/gate-to-pull-request.md` *Orchestrator:
  from the preflight to the open pull request* and
  `skills/code-review/SKILL.md` *A promise is read four ways*: the texts
  that tell a party what to write in the cell or how to read an open row
  (G9).
- `docs/running/the-broad-gate.md` *What the gate runs* and
  `docs/running/what-a-script-gates.md` *The checks*: the policy on the
  arm, which `frame/design.md` `## Rule changes` changes.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The kind is an opening of the second cell, with its coordinate, and the writer's own words follow a colon (H1 of `frame/design.md`). The table keeps its two cells | A writer picks an opening the row is not truly of, and the arm passes it (7 of the 26 grounds, G4) | chosen: the header `Item`, `Who must answer` is read exactly by `lib/gaps.py`, so a memo of either age stays readable by the settle, `agentic unverified` and `agentic pr-body` (G6, G7), which is the premise that keeps the table as it stands. The row still reads as a sentence where the pull request body copies it |
| A1b. A third cell, `Kind`, replaces the two-cell table | `lib/gaps.py` refuses a header other than the one it reads, and a row of other than two cells. Every memo written before the release then fails at its settle, or every memo after it fails under a release not yet installed | rejected |
| A1c. The kind stands on a line outside the table, keyed to a row | Two places for one row, which part on the first edit that touches one of them | rejected |
| A2. The cell stays prose and the arm sorts it into a kind by its words, such as "orchestrator" or "broad run" | The cells of G3 name two parties in one cell, and name the orchestrator for the broad run, for a run on the real path and for an act after the merge alike. A reading guessed from words refuses rows the inspector clears | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* has a script read no label in a spelling no form gives |
| A3. The opening is read by the records arm alone, and `lib/gaps.py` reads the cell as it does today | A row in no opening reaches the settle unrefused, where the settling session decides it as it decides every open row | chosen: the arm reads the work items in flight on the branch, and the memo's reader reads every released memo. S10 of `frame/design.md` holds the readers as they are |
| A3b. `lib/gaps.py#check_text` refuses a second cell in no opening | `agentic settle` refuses every released directory whose memo holds an open row written before the openings, and `agentic unverified` exits 1 over the same tree | rejected |
| A4. An open row whose cell holds no opening is refused (S1) | A work item in flight is refused at its next gate until each open row is spelt, a records edit and one run of the preflight (S11) | chosen: the fact read is exact, that a cell of the form's own table opens with none of the form's openings, and the reader's present rule for the same table is that a line it cannot read fails rather than reports nothing. The sentence names the five openings, so the repair needs no search |
| A4b. A cell in no opening is named as not read and the arm passes it | A builder under an earlier text, or one that forgets the opening, writes prose, the arm refuses none of the 14 rows of G4, and the inspector meets each as it does today | rejected |
| A4c. Four openings, and every other cell is the row of none of them | An opening with a wrong case or a missing coordinate reads as a row its writer meant as none of the four, and the refusal cannot say which the writer has to repair. The issue asks for a spelling for the row of none | rejected |
| A5. A later act's coordinate is the number of the phase whose *Verified by* cell gives the promise's run to the act | The arm resolves a phase whose cell names no later act, and the inspector meets the row (`517804b4` of G4) | chosen: the inspector clears such a row against that one cell, so the coordinate hands it the cell to open, and a row with no phase to name cannot take the opening |
| A5b. A list of later acts, such as `the settle`, that the cell names by word | The records of G3 name the settle, a workflow's run at the release's tag, a check's run on the release's pull request and the release's later runs. The list is open | rejected |
| A5c. The *Verified by* cell takes a spelling for a later act, which the arm matches against the row | A second grammar, for the framer, and a frame in flight is refused for a cell written before it. Whether the cell and the row name the same act stays a reading of meaning either way | rejected |
| A6. The cell's grammar is a module of its own, `lib/answerer.py`, and the arm's read of it is a read of `skills/verify/scripts/gate_records.py` | One more file under `lib/`, and one more reader the arm fails on where it does not load (S14) | chosen: the grammar is one judgment, which `agents/framer.md` *A new subject lives in a module of its own* places in its own file. The read belongs to the file that answers for the arm: that file's subject is reading each record of a judged work item through the reader named, and resolving a coordinate against `frame/questions.md`, the plan and the tree is such a read, as its read of a Status cell against the phase records is |
| A6b. The grammar is written into `lib/gaps.py` | That file answers for the section's shape and how a row closes, and what it refuses stops the settle (A3b) | rejected |
| A6c. The read is an arm of its own, in a script beside `gate_records.py` | A second process and a second list of the judged work items for one memo, and the inspector runs two commands | rejected |
| A7. The checks row names the workflow file that runs its cases, and the arm resolves that a file stands there | The file stands and runs no such case on the pull request's event, which the inspector reads in it | chosen: `agents/inspector.md` step 4 has the inspector read the trigger and the platforms in the workflow files, so the path is the coordinate that kind has, and a row that gives a run to checks no file holds is refused |
| A7b. The checks row takes no coordinate | The inspector searches the workflows for each such row, and a row naming checks that no workflow runs reaches it | rejected |
| A8. `a person, Q<n>` resolves on the row's `Who can answer` cell alone, read as `lib/body_quotes.py` reads it for the pull request body | A row already answered leaves its memo's row open, which the inspector reads | chosen: the person meets the question where the body quotes it, and the body quotes a row whose cell is exactly `a person`. Whether an answer closes the memo's item is a reading of meaning |
| A8b. The row's `Status` cell must read `open` | An answer that settles the default and leaves the run owed would refuse a row that rightly stands | rejected |
| A9. The fifth opening is `before the preflight`, named for when the row closes, and its answerer follows the colon | A row whose answerer is the proofer or a round closes earlier than the name says | chosen: the preflight is the moment the gate refuses the row at, and `skills/implement/before-the-preflight.md` is where the orchestrator closes such rows |
| A10. The count of G4 sorts each ground's row by the party its cell names first | The sort is one reader's, and 3 of the 14 turn on the opening a writer would have picked | chosen: the rule is stated, each ground is named, and the 3 are named as such |
| A10b. The count is the arm run over the records as they stand | Every open row of every record is prose, so the arm refuses all 21 open rows under S1 and the count says nothing of the kinds | rejected |
| A11. The cases copy the rows of the records, as A10 of `agentory/threads/1797694830-preflight-refuses-record-faults/frame/plan.md` *Alternatives considered* decided for that arm | The copied lines are another repository's text | chosen, on that row's grounds |
| Whether the read gives lines for the rows of a memo that the memo's reader also refuses | Either | left to the build: no other person, program or later phase breaks on either way, because the memo is refused in both and repaired before the next run |
| The members of S1 and S3 to S5 that the rows do not name, such as two rows of `frame/questions.md` with one `#` cell | Either | left to the build: the rule of each row is that the opening is not read or the coordinate does not resolve, so no reader breaks on which further member gets a case |
| Each further place, outside the policy root, that tells a party what to write in the cell or how to read an open row | The search of G9 is a sample | left to the build: the reader is the proofer, in `trail/phases/phase-2.md` under `## What this phase found`, where the build names each place it changed beyond *Scope* items 6 to 9 |
| Each existing case or fixture, beyond the two pins `## Removes` names, whose memo holds an open row in prose that passes through the arm, or that pins words *Scope* items 6 to 9 rewrite | The cases were read in part (`tests/behaviour/test_the_inspector_inspects.py`, `tests/skills/test_gate_records.py`) | left to the build: the reader is the proofer, in the record of the phase that changes the case, `trail/phases/phase-1.md` or `trail/phases/phase-2.md` under `## What this phase found`, with the behaviour each changed case held and the case that holds it after |
| The count the built arm gives over the rows of G4, each spelt as G4's rule gives | G4 was counted before the arm exists | left to the build: the reader is the orchestrator, in `trail/phases/phase-1.md` under `## What this phase found`, with each ground named by its key in `kinds.tsv`; where it differs from *Operational impact*, the orchestrator corrects that section |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The closing memo's form gives five openings for the answerer cell of an open row, and the gate refuses, before the inspector is spawned, an open row with no opening, one marked as due before the preflight, and one whose coordinate names no person's question, no phase or no file. *Scope* items 1 to 5 and 10, with the four operations of `## Rule changes`; H1 and H2 | `bin/test tests/lib/test_answerer.py tests/lib/test_gaps.py tests/skills/test_gate_records.py tests/skills/test_broad_gate.py tests/skills/test_unverified_check.py tests/skills/test_pr_body.py tests/skills/test_settle.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's first *Done when* item: the case of S12, which reads the form's two files in the tree; and one run of the tree's `agentic gate --preflight` in a scratch clone of the repository whose branch holds a work item with the memo rows *Scope* item 5 names for S1, S2 and S3, read for the gate's failure form naming the records arm and the arm's line for each row. For the second item: the built arm run over the rows of G4, as the last `left to the build` row states | 4d01bf996 |
| 2 | H1, H2 | The builder, the orchestrator, the round and the inspector write and read an open row by its opening, and the inspector no longer reads what the gate now refuses. *Scope* items 6 to 9 and 11, with the rows of `## Removes` | `bin/test tests/text tests/behaviour tests/evals -q`; `bin/test tests/skills/test_gate_records.py -q`; the `Fast checks` key's command. The phase delivers no *Done when* item of the issue. For *Scope* item 11, one run of `python3 skills/verify/scripts/gate_records.py --base <base> --root <root>` on the branch at the phase's close, `<base>` being the base the spawn names, read for no line about this work item's memo but one for a row spelt `before the preflight` | ae838fea4 |

## Overlap with the release

Read on 2026-12-20: issue #2049 with `gh issue view 2049`, open in the
milestone `release: 0.64.0`; its branch with `git ls-tree -r`, which held
no file of its work item then; and its `frame/design.md` in its worktree,
which held the template with its mark and no row. So the row below stands
on #2049's issue alone. The release's items #2041, #2042 and #2043 had
merged into the release branch, and the tree *Technical context* names
holds them.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2049 | `skills/verify/scripts/gate_records.py`, where this work adds a read and #2049's second option adds one of a correction row's coordinates; `agents/inspector.md` *Order of work* step 4, where this work rewrites the paragraph on the rows of `gaps.md` and #2049 the paragraph on correction rows; `docs/running/the-broad-gate.md` *What the gate runs*, the sentence that opens "Whether an open row may stand through the inspection", of which this work changes the first clause and #2049's subject is the clause on a correction row; and the row of `docs/running/what-a-script-gates.md` *The checks* for the records arm | #2050 | This work adds one read and rewrites paragraphs #2049 does not own, and its route holds one review, so it is the likelier to be cleared first. #2049's issue weighs three structures before it builds one, so the merge of the release branch falls inside rounds it spends anyway. Where #2049's design quotes text this work's operations write, it quotes this design's `to`, as `skills/settle/rule-changes.md` *Rule changes* states |

## Operational impact

No migration, no new environment variable and no new dependency. This pull
request does not carry the release's version move.

**The count the issue asks for.** Of the 26 `open-row` grounds of
`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`, the
new read would have refused 14 at the preflight, with each row spelt by the
party its cell names first: 11 rows of none of the four kinds left open, 1
open row whose second cell opens `closed:`, and 2 rows naming a person with
no row of `frame/questions.md`. In 3 of the 14 the cell names the
orchestrator for an act on the pull request or after the merge, so they
turn on the opening the writer would have picked. It would have passed 12:
5 are about a closed row, which the read does not reach, and 7 are open
rows whose opening and coordinate hold while the row is not truly of its
kind. Both stay the inspector's. `frame/design.md` G4 names each ground.

**The failure direction.** The change makes `agentic gate` block more. A
wrong deny holds a work item before its inspection until the row is spelt,
closed or its coordinate corrected, which costs the orchestrator one edit
of the records and one run of the preflight. A wrong allow costs what such
a row costs today, a withheld inspection after the build and the rounds.
So the read refuses on the opening and the coordinate alone, and never on
the words after the colon.

**An existing `gaps.md`.** A work item in flight, built under an earlier
release, meets the read at its next gate under this release: each open row
in prose is refused with a line that names the five openings, and the
orchestrator spells each. A closed row is not read. `agentic unverified`,
`agentic pr-body` and `agentic settle` read a memo of either age as they
did, so a released work item settles with its memo as written. The pull
request's check does not run the read, so no open pull request turns red.
A repository runs the read from the release it has installed.

**The prompt budget.** The read puts no question in front of a person. A
refusal goes to the orchestrator.

**Platforms.** The read opens files and inspects no process. The build
runs it on the builder's machine; the pull request's checks run its cases
on Linux and Windows.

**What it reads.** The second cell of each open row of `gaps.md`
`## Not verified`, in the openings `skills/implement/SKILL.md` *4. The
closing memo holds only what the diff cannot show* gives; the `#` and
`Who can answer` cells of `frame/questions.md`; the phase numbers of the
`## Phases` table; and whether a file stands at a path. It names no line as
not read: a cell with no opening is refused, inside the one table where the
form gives the openings. The inspector judges the meaning of the same rows
at `agents/inspector.md` *Order of work* step 4.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-20 | What did the reading of the frame against the issue propose? 0 proposals: 0 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's hand-back over `5cfb10cd0`. Each part the issue's second item names has a scenario, S1 to S5, and the first *Done when* item's case on a record of the reading's list stands in *Scope* item 5 for S1 to S3; S4 and S5 take cases of their own, since no ground of the 26 is of those members. The second item's count stands in *Operational impact*, 14 of the 26, with the 3 that turn on the opening a writer picks named there, and the issue's third item in S10 and S11. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Scope* item 5, the sentence on "the open row of Owlery's `1797457420`, `a0eced7d`, with `a person, Q1:` before its cell in a work item that holds no `frame/questions.md`, as that record holds none", and the row `a0eced7d` of *Grounding* G4. In their place: at the target of `a0eced7d` the work item holds a `frame/questions.md` whose questions' table has a header and no row, and the case on that record copies the file as the record holds it, so S3 refuses the row under the member "no row's `#` cell is `Q<n>`"; the member "the work item holds no `frame/questions.md`" takes a case of its own. The ground still counts among the 2 rows of *Operational impact* that name a person with no row of `frame/questions.md`. | Phase 1's crafter named the statement as one HEAD contradicts, by `git show` of that work item's `frame/questions.md` at the target of the ground `a0eced7d` in Owlery's clone, the target the reading's `kinds.tsv` key names (`trail/phases/phase-1.md`, its first departure). The corrected statements stand in no part a script reads. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *User scenarios & acceptance*, S10's `Verifiable how` cell, "which pass with no edit of this work's". In their place: the existing cases of `tests/lib/test_gaps.py`, `tests/skills/test_unverified_check.py`, `tests/skills/test_pr_body.py` and `tests/skills/test_settle.py` pass, and the one case that fills the template by replacing its placeholder text, `tests/lib/test_gaps.py#test_the_template_is_the_shape_the_checker_reads`, replaces the placeholder *Scope* item 4 writes; no case that reads a memo in prose is edited. | Phase 1's crafter named the statement as one HEAD contradicts (`trail/phases/phase-1.md`, its second departure). The edit changes the string the case replaces and keeps both of its assertions, so it narrows no test and the route's one review stands, as `skills/implement/agentic-route.md` *Under agentic* weighs the **Review** bullet. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Is the route raised against `## Removes`? Raised to the default of three. | The rows "The pin of the first sentence above, the string that opens "A row that names a person for whom no such row of"" and "The pin "the orchestrator named alone among them"" each remove an assertion of an existing case of `tests/behaviour/test_the_inspector_inspects.py`, which narrows that test; the rows on `agents/inspector.md` remove rule sentences, which keep the route. The reading is taken before the first round, since none was taken at the spawn. | `skills/implement/agentic-route.md` *Under agentic*, the paragraph after the one opening **A route is raised when the work outgrows it** |
| 2026-12-20 | Which frame statement this corrects: `frame/plan.md` *Overlap with the release*, the row #2049's `Grounds` cell, "its route holds one review, so it is the likelier to be cleared first". In their place: this work's route was raised to the default of three rounds against its `## Removes`, as the row above records, and #2050 still merges first: its build began first, its first round ended before #2049's, and #2049's plan states the same order since the reading at #2049's spawn. | Round 1's nit (`trail/rounds/round-1.md`) located the stale ground in the frame. The order the row gives stands, and `frame/plan.md` *Overlap with the release* is no part a script reads, so only the row is written. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which prefix the pull request's title takes: `feat:`. | The records arm refuses rows it passed before, and the builder, the orchestrator, the round and the inspector write and read the `Who must answer` cell by a form they did not have; a new refusal of a gate and a new behaviour of an agent are something new to meet, whatever the issue's `perf:` title. | `skills/commit-pr-convention/SKILL.md` |
