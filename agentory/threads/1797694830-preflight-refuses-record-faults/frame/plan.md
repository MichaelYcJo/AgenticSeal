# Implementation Plan: the gate refuses the part of two record faults that a script reads exactly (#2042)

## Technical context

The tree as read at `4512b5580`.

The work builds on these files, and each assumption about one is a row of
`frame/design.md` *Grounding*:

- `skills/verify/scripts/broad_gate.py` and
  `skills/verify/scripts/gate_check.py`, which run and name the gate's
  arms. The preflight runs each arm but the `Broad gate` key's command, by
  a condition and not by a second list of arms (G1).
- `lib/gaps.py`, the reader of a memo's `## Not verified` (G3).
- `skills/code-review/scripts/run_path.py`, whose reading of the
  `## Phases` table and of a commit in a Status cell `agentic path` draws
  from (G5, G6, G10).
- `skills/settle/scripts/rule_changes.py` and
  `skills/settle/scripts/settle.py`, the parser of `## Rule changes` and
  the reading by which the settle's dry run finds a `to` in its section
  (G7, G10).
- `skills/code-review/scripts/chain_check.py`, which resolves the work
  items a branch's gate judges (G1).
- `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/`,
  whose `probe.py` and `kinds.tsv` name the records of the 47 grounds (G2,
  G14).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The arm refuses on four facts, each through a reader the plugin already acts on: a memo its reader refuses, a `## Phases` table its reader refuses, a Status cell that disagrees with the phase records, and an operation the settle's dry run would still write | It refuses the record of 4 of the 47 grounds (`frame/design.md` G9), so 43 still reach the inspector | chosen: each is a parser's result or a state a form gives, as `skills/core/SKILL.md` *The rule a mechanism is kept against* asks, and `agentic settle`, `agentic path` and `agentic unverified` already act on the same readings. The 43 are judgments of meaning (A2 to A5) |
| A2. Refuse a correction row whose cell names a part a script reads that no commit rewrote, the issue's second example | The cell is prose: it names the corrected statements and then states what holds, with no spelling between them. The probe of G8 flags 7 `cleared` targets beside 14 `withheld` ones. In three of the 7 the row names the part as corrected and the inspector cleared, since it withholds where the reader of the part would act wrongly and not wherever a row names a part. In two the part stands inside the name of another statement | rejected: the reading is guessed from words and refuses records the inspector clears, the result `skills/core/SKILL.md` *The first value: efficient development through the AICD process* calls the worst |
| A3. Give an open row of `gaps.md` a line that states which of the four kinds it is, and refuse a row with none | A new grammar for every writer of a memo. The grounds read are rows their writer kept open on purpose (G4), so the writer would label them and the inspector would still judge whether the label holds. The withhold stays and a mark is added | rejected: `agents/framer.md` *A mark is not the answer to a blocked step*. The issue asks for the part a script reads exactly in the forms as they stand |
| A4. Refuse a row whose first word looks like `closed` and is not it, or whose second cell opens with such a word | `skills/core/SKILL.md` *The rule a mechanism is kept against* has a script name such a line as not read and decide nothing on it. In the one ground of this kind, `e266053c`, the word stood in the second cell, which no reader names | rejected |
| A5. Refuse a closed row whose second cell names no command or no commit | The form's own example closes a row on "seen on screen, session of 2026-08-25", and a row closed on an absence names a search (`skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*). Which word of a cell is a commit is a guess | rejected |
| A6. Print the reading of A2, or the list of open rows, as a notice that refuses nothing | The gate's forms quote no line of a passing arm. Of the 21 targets the reading of A2 flags, 7 are `cleared` (G8). The open rows at the `withheld` targets were written or kept by the orchestrator, so a list tells it nothing it did not write | rejected: the issue asks for refusals, and its third item leaves these readings to the inspector |
| A7. The arm runs inside `agentic gate`, in the preflight and in the broad run alike | A work item whose records fault is stopped at its next gate after the release (`frame/design.md` S12) | chosen: the gate keeps one list of arms for both forms, so the broad run asks what the preflight asked, and an orchestrator that skips the preflight loses only time, as `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* states of the present arms |
| A7b. The arm is an arm of `skills/code-review/scripts/chain_check.py` | It would run at every pull request too, and turn red each open pull request of a repository whose records fault on the day the release is installed, where the issue asks for the preflight. It also adds a subject to a file that answers for the chain | rejected |
| A7c. The reads join `agentic pr-body --records` | The broad run does not run that command, so a fault committed after it passes. An operation against its document is no reading of the body | rejected |
| A8. The arm is a module of its own, `skills/verify/scripts/gate_records.py` | One more file under `skills/verify/scripts/` | chosen: the arm answers for one judgment, which `agents/framer.md` *A new subject lives in a module of its own* places in its own file |
| A8b. The reads are written into `skills/verify/scripts/broad_gate.py` | That file is the root that wires the arms and decides nothing of a record, and it would grow by a second subject | rejected |
| A9. Each fact is read by the reader that already reads it, loaded where that reader stands: the memo's in `lib/gaps.py`, the table's and the Status cell's commit in `skills/code-review/scripts/run_path.py`, the operation's in `skills/settle/scripts/settle.py` over `skills/settle/scripts/rule_changes.py` | The arm loads two large scripts to reach a few units, and fails where one does not load (`frame/design.md` S11) | chosen: one reading for each fact, so the arm refuses exactly what `agentic settle`, `agentic path` and `agentic unverified` would act on. The premise that keeps the readers where they stand is that each loads as a module, checked in G10 |
| A9b. The arm holds readers of its own | Two readings of one form drift, and the gate then refuses a record the settle reads, or passes one it does not | rejected |
| A9c. The readers move under `lib/` and each caller is re-pointed, replacing the structure A9 keeps | A refactor of three scripts and their cases, read by the rounds of a work the issue sizes as an arm and its cases. It buys nothing A9 lacks while G10 holds | rejected |
| A10. Each case of `frame/design.md` *Scope* item 5 holds the part of the record that makes the fault, copied into the case, and the build runs the gate once over the whole record in a scratch clone | The copied lines are another repository's text. Both repositories are public (G13) | chosen: the records are held by branches of their work items and by no `main` or release ref (G14), so the copied part is what keeps the case true after a branch is deleted |
| A10b. A case reads the record from the other clone, or the tree holds a copy of the record's whole directory | The first fails on the day a branch is deleted or on a machine with no such clone, and the second holds far more of another repository's text than the fault needs | rejected |
| A11. The Status cell is read against the phase records both ways, S5 and S6 | S6's ground is sorted `missing-record`, outside the 47 (G6) | chosen: the two are one pair of facts, and `agents/inspector.md` step 4 states S6 as an exact read |
| A11b. S5 alone, the half that a ground of the 47 holds | The inspector keeps the other half of one pair of facts, read from the same cell and the same directory | rejected |
| A12. S7 holds every design, one whose build wrote no operation included | A work item built before the rule of `skills/implement/SKILL.md` *Document layout* reached a build is refused until its operations are written (G7's 12 targets are such designs) | chosen: the rule in force says that build is not finished, and no fact a script reads tells such a design from one that forgot an operation |
| A13. The memo read, S1, is built though no ground of the 26 is a memo its reader refuses (G3) | The arm's record on the reading's list is one `cleared` verdict, which the inspector did not catch | chosen: the read costs one call of an existing reader, the issue's own example is of this class, and the memo of G3 reached a settle that cannot read it. `frame/questions.md` Q1 holds whether such a record meets the issue's *Done when* |
| Whether the arm reads the records and the policy documents from HEAD's tree or from the working tree | Either | left to the build: no reader breaks on either way, because the orchestrator commits before it runs the gate (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*), so the two trees hold the same text there. In local mode the records are read where they stand |
| The members of S1 the row does not name | Either | left to the build: the rule of S1 is the reader's error, whatever its kind, so no reader breaks on which further member gets a case |
| Each further place, outside the policy root, that states which arms the gate runs or what the preflight refuses, and each existing case that stubs the gate's arms by name | The search of G11 is a sample | left to the build: the reader is the proofer, in `trail/phases/phase-1.md` under `## What this phase found`, where the build names each place it changed beyond *Scope* items 2 and 3 |
| The count of the 47 grounds the built arm refuses | The frame's count, G9, was made by probes that copy the readers, before the arm exists | left to the build: the reader is the orchestrator, which writes the count into the first part of the pull request body, in `trail/phases/phase-1.md` under `## What this phase found`, with each ground counted named by its key in `kinds.tsv` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The gate gains an arm that refuses, before the inspector is spawned and again in the broad run, a closing memo or a phases table its reader cannot read, a phase whose record and Status cell disagree, and a rule change the tree does not hold, and the orchestrator's step says how each is repaired. *Scope* items 1 to 5; both operations of `## Rule changes`; H1 | `bin/test tests/skills/test_gate_records.py tests/skills/test_broad_gate.py tests/skills/test_gate_check.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's first *Done when* item, one run for each of S1, S4, S5 and S7 of the tree's `agentic gate --preflight` in a scratch clone of the repository that holds the record of `frame/design.md` G3 and G5 to G7, standing at the record's commit so that the gate judges that work item, read for `PREFLIGHT FAILED` and the arm's line naming the record. Where no clone the build can read still holds a record's commit, the phase record says so and the case of *Scope* item 5 is that record's showing. S6 refuses nothing at the record G6 names, whose Status cell is no commit, so S6 is shown by its cases on records the build wrote alone. For the second item, the built arm run over the records of the 47 grounds that the clones still hold, whose count the phase record holds; the orchestrator writes that count into the first part of the pull request body | ab445d5f2 |

## Overlap with the release

Read on 2026-12-20: issue #2041 with `gh issue view 2041`, and its branch
with `git ls-tree`, which held no file of its work item then, so its frame
was not committed; issue #2043 with `gh issue view 2043`, for which no
branch stood.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2041 | `skills/verify/scripts/broad_gate.py`, where this work adds an arm and rewrites the docstring's sentence on the preflight; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, where this work changes the paragraph opening **The preflight is the orchestrator's, and it is not the broad gate.** and #2041's issue asks for the step after a failed broad run | #2042 | This work adds to both files and moves nothing in them, and its route holds one review, so it is the likelier to be cleared first. #2041 weighs the inspector's wait from transcripts and may rewrite the step around the gate, so merging the release branch falls inside rounds it spends anyway |
| #2043 | `agents/inspector.md` *Order of work* step 4, which this work leaves and #2043 rewrites: it removes the reads `frame/design.md` *Scope*, *Out* item 1 names as dead | #2042 | #2043's issue orders itself after #2041 and #2042, since it removes what they move, and it reads this work's list |

## Operational impact

No migration, no new environment variable and no new dependency. This pull
request does not carry the release's version move.

**The failure direction.** The change makes `agentic gate` block more. A
wrong deny holds a work item before its inspection until the record is
repaired or the arm is fixed, and costs the orchestrator one repair and one
run of the preflight, which takes seconds. A wrong allow costs what each of
these faults costs today, a withheld inspection after the build and the
rounds. So the arm refuses only what a reader the plugin already acts on
refuses, and is silent on every line it does not read.

**A work item in flight.** A work item framed and built under an earlier
release meets the arm at its next gate. A design whose build wrote none of
its `## Rule changes` operations into the policy root is refused until the
build writes them, which is the rule of `skills/implement/SKILL.md`
*Document layout*. A repository runs the arm from the release it has
installed, so nothing changes for it before that.

**The prompt budget.** The arm puts no question in front of a person. A
refusal goes to the orchestrator, which repairs the record and runs the
preflight again.

**Platforms.** The arm reads files and git's output and inspects no
process. The build runs it on the builder's machine; the pull request's
checks run its cases on Linux and Windows.

**What it reads.** `gaps.md` `## Not verified` in the form
`skills/implement/SKILL.md` *4. The closing memo holds only what the diff
cannot show* gives; the `## Phases` table and its Status cells in the form
`templates/records/sdd-plan.md` gives; the `Implementation` row of
`routing.md`; and the operations of `## Rule changes` in the grammar of
`skills/settle/rule-changes.md` *Rule changes*. It names no line as not
read: a row whose first word looks like `closed` stays an open row, which
`agentic unverified` names, and a Status cell of another shape decides
nothing. The inspector judges the meaning of the same text at
`agents/inspector.md` *Order of work* step 4.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-20 | What did the reading of the frame against the issue propose? 0 proposals: 0 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's hand-back over `4512b5580`, before the routing commit. `## Removes` holds the no-change block, so the route's one review is not read against it. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-20 | Which party builds the work item: `crafter`. | The plan holds one phase, built while the orchestrator builds #2041; `routing.md` was written with `crafter` before its first commit. | `skills/implement/agentic-route.md` *Under agentic* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` `## Rule changes`, the second `add` operation, on `docs/running/what-a-script-gates.md` *The checks*, whose `to` ended its last cell with the sentence that names the judgments of meaning. That cell now reads `the judgments of meaning `docs/running/the-broad-gate.md` *What the gate runs* names: the inspector`, and `## Rule changes` states the `to` in place as the document holds it. | A gap of the frame the phase 1 crafter filled, named in its hand-back and in `gaps.md`: the two `to`s held one sentence of 30 words, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses, and the records arm refused the operation once the document cited the first in its place. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Grounding*, G6's sentence that at the target of verdict `402765c4`, Owlery's `1797310251`, phase 1's Status cell names a commit, and *Scope* item 5 as it gives S6 a case on that record, and `frame/plan.md` *Phases*, phase 1, the *Verified by* cell, which gave S6 a run of the preflight at that record; the cell states it in place. That Status cell reads `` built `fd8fc6af8`, fixed `de4760825` ``, which `skills/code-review/scripts/run_path.py#COMMIT_CELL` does not read as a commit, so S6 refuses nothing at that record; S6 is held by cases on records the build wrote, and its ground stays outside the 47 the issue counts. | The phase 1 crafter's hand-back: `agentic gate --preflight` at `5eb0d3d29b` of the Owlery clone printed `PREFLIGHT PASSED`. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which work item of the release merges first, against *Overlap with the release*: #2041, as pull request #2045, before this one. | #2041's plan states #2041 first and this plan #2042 first; #2041 was cleared first, and this branch merged `origin/release/next` in `c62556d79` with no conflict in `skills/verify/scripts/broad_gate.py` or `skills/code-review/gate-to-pull-request.md`, so the paragraphs both change stand side by side. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| 2026-12-20 | Which prefix the pull request's title takes: `feat:`. | The preflight and the broad run gain a records arm that refuses five faults of a work item's records the orchestrator met only at the inspection before, a refusal on rules the tree already states, and a new arm of a gate is something new to meet. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
