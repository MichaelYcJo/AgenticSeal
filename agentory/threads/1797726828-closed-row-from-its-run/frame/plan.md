# Implementation Plan: a closed row's second cell is written from the run that closed it (#2053)

## Technical context

The tree as read at `660945045`.

- `skills/implement/SKILL.md` *4. The closing memo holds only what the diff
  cannot show* and *The second cell of a closed row names exactly what
  closed the item*: the memo's form and the home of what a closed cell
  holds (`frame/design.md` G1).
- `lib/gaps.py`: the memo's reader, which gives each closed row with its
  line and its second cell, and which the work does not change (G4).
- `lib/answerer.py`: the reader of an open row's cell, whose shape
  `lib/closed_row.py` follows for a closed row's.
- `skills/verify/scripts/gate_records.py`: the records arm, which reads the
  work items the chain arm judges and no other (G5).
- `skills/implement/scripts/correction.py` and
  `skills/implement/scripts/agentic.py`: the command #2049 added and the
  list that reaches it, whose shape the new command takes (G7, G8).
- `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
  real path*, `skills/code-review/orchestration.md`,
  `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request*, `agents/inspector.md` *Order of
  work*, step 4, and `templates/setup/config.md` *What no key governs*: the
  texts that tell a party how a row closes or what the arm reads (G9).
- `docs/running/the-broad-gate.md` *What the gate runs* and
  `docs/running/what-a-script-gates.md` *The checks*: the policy on the arm
  and on each command, which `frame/design.md` `## Rule changes` changes.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. Both designs of the issue: the form gives the cell of a closed row a spelling the arm reads (H1, S1 to S3 of `frame/design.md`), and a command takes the run and writes that spelling from what it ran (H3) | The arm passes a cell spelt by hand in an opening whose command never ran, and the inspector meets it as it does today | chosen: the two answer different halves. Only the arm can refuse a row closed by hand, so the issue's first *Done when* item needs it. Only the command makes the commit and the exit code facts a command read, and it writes the mark and the cell in one act, where G3 counts 11 rows closed with the answerer left in place. The command needs the spelling in any case, so the form costs the pair one reader, `lib/closed_row.py` |
| A1b. Detect alone: the spelling and the arm, and the orchestrator writes each cell by hand | A hand copies the command and types the commit after the run. The arm checks that the commit is on the branch and cannot check that the run was taken at it, or that it passed | rejected |
| A1c. Prevent alone: the command, and no read by the arm | The orchestrator closes a row by hand, as every row of G3 was closed, and nothing refuses it. A command can take, or read, what closed 114 of the 181 rows of G3, and the other 67 have no writer but a hand | rejected: the issue's first *Done when* item asks that a cell naming no command or commit be refused or made impossible |
| A2. The spelling stands in the second cell of the two-cell table, as an opening before a colon, and the cell stays one a hand may write | A cell holds one opening, so a row that two runs closed names one of them in its opening and the other in the writer's words | chosen: `lib/gaps.py` reads the header `Item`, `Who must answer` exactly and a row of two cells, and `agentic unverified`, `agentic pr-body` and `agentic settle` read a memo of either age through it (G4). That is the premise that keeps the table, and it was read in the reader and in its three callers. An open row's cell already takes its opening in this shape |
| A2b. The structure is replaced: each run is a block of a record of its own, written by the command alone, and the memo's cell names the block | Two places hold one closing, and a row closed on no run, 56 of the 181 of G3, has no block to name. Every reader of the memo then reads a second file | rejected |
| A3. An unspelt closed cell is refused by the arm (S1) | A work item in flight is refused at its next gate until each closed row is spelt, a records edit and one run of the preflight | chosen: the fact read is exact, that a cell of the form's own table opens with neither of the form's openings, and the arm already refuses an open row's cell on the same fact. The sentence names both openings, so the repair needs no search |
| A3b. An unspelt closed cell is named as not read and the arm passes it | A builder or an orchestrator under an earlier text writes prose, the arm refuses neither row of S1, and the inspector meets each as it does today | rejected |
| A4. The arm sorts a prose cell by its words, a code span that looks like a command and a word that looks like a commit | G3's sort by words is such a reading. It takes `` `trail/gate.md` `` and `` `OWLERY_BACKGROUND=1` `` for what they are not, and the rows it would refuse are rows the inspector cleared | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* has a script read no label in a spelling no form gives |
| A5. Two openings, `ran` and `recorded in`, built from what can close an item: a run a command took, or a record of the work item that holds what closed it | A writer with no command to name spells a run `recorded in` on a record that stands and does not hold the run, and the arm passes it (G2, the cell of `dd24fcfd`) | chosen: every kind of G3's table but the row that names nothing takes one of the two, and each opening carries a coordinate the arm resolves |
| A5b. An opening for each kind of G3: the broad gate, a workflow's run, an absence search, a reading, a move | More spellings for every writer to choose among. A workflow's run and an absence search are each a command at a commit, and the broad gate's record, a round's reading and a move's row are each a record of the work item, so the added openings give the arm no fact to read | rejected |
| A6. An item that moves to an issue is closed `recorded in` on `frame/plan.md`, whose row of *Judgments of the run* names the home | The orchestrator moves an item and writes no such row, and the arm passes the cell, since the plan stands | chosen: `docs/running/the-run.md` *The run* already has the orchestrator write that row, and the inspector reads it |
| A6b. A third opening, `moved to #<n>` | The arm reads the tracker over the network at every preflight, or resolves nothing and holds a gate on digits | rejected |
| A7. No opening for a look at a screen | A person's look has no command. It closes a row only once a record holds it: an answered row of `frame/questions.md`, a round record, or a row of *Judgments of the run* | chosen: of the 181 rows of G3, 3 state a look, and each names a command or a round record beside it. An opening with no coordinate would take every cell that names no command, which is the cell S1 refuses |
| A8. A run's commit is one HEAD is or descends from (S2) | A run taken on another repository, or on a build of the base, names the commit of the work item's branch that stood when it ran, and the cell's own words say what was built | chosen: the branch is never rewritten, so a commit a run read stays an ancestor of HEAD through every merge of the base. The read is `git`'s and exact |
| A8b. The arm checks only that the name is hexadecimal | A commit typed from memory, or one a rewrite took out of the branch, passes | rejected |
| A9. A record's path runs from the work item's directory, and is not the memo's own (S3) | A row closed on a file of the code, such as a test case, has no path to give, and takes `ran` on the command that ran the case | chosen: a file of the code is not a record of a run, and `agentic correct` names a part of the frame by the same kind of path |
| A9b. The path runs from the repository's top | `` recorded in `tests/x.py` `` passes the arm for a case nobody ran, which is the cell of `dd24fcfd` | rejected |
| A10. The command runs the run itself, from the words after `--`, with no shell (H3) | A run that needs a pipe or a variable is given as `sh -c` or `env`, and the cell holds that spelling. A run taken before, which costs too much to take again, is written by hand (*Scope* item 6) | chosen: the exit code and the commit are then what the command read, and the cell holds each word as it ran, with no second quoting by a shell |
| A10b. The command takes a command's text and an exit code that the orchestrator reports | The cell is hand-written through a command, and names a run that nothing took | rejected |
| A10c. The command takes one string and runs it through a shell | The string is quoted twice, once for the caller's shell and once for the one the command starts, and the cell holds a text that is neither | rejected |
| A11. `lib/gaps.py` reads the cell as it does today, and the arm alone reads the opening | A closed row in no opening reaches the settle unrefused, as every released memo holds one | chosen: the arm reads the work items in flight on the branch, and the memo's reader reads every released memo (S7) |
| A11b. `lib/gaps.py#check_text` refuses a closed cell in no opening | `agentic settle` refuses every released directory whose memo holds a closed row written before the openings, and `agentic unverified` exits 1 over the same tree | rejected |
| A12. A row the settling session closes takes no opening | The form has two shapes of closed cell, by who closed it | chosen: the settle closes on the kinds of its own table, most of which name no run, its rows leave with the directory, and neither the arm nor the inspector reads them (G5, G6) |
| A13. The command names its row by text the Item cell holds, and refuses where no open row or more than one holds it | A long item needs a long enough text to be the only match | chosen: the refusal is exact and names the rows that matched |
| A13b. The command names its row by its line in the memo | An edit above the row moves it, and the command closes another row on the run | rejected |
| A14. The tree is clean where `git status --porcelain` prints no path outside the work item's directory | An untracked probe file that the run does not read still refuses the run | chosen: the cell says the run read the commit's tree, and a changed or added file outside the records is a tree no commit holds. The orchestrator closes one row after another with no commit between them, so the records themselves are let stand changed |
| A15. The command writes the opening `ran` alone, and `recorded in` is written by hand | A hand writes `closed:` for the mark on a row it closes on a record, and the row stays open | chosen: a record's path is a fact the arm reads whole at the preflight, so a command would add nothing to it, and `agentic unverified` names a row whose first word looks like `closed` and is not it |
| A16. The read of a closed row is a unit of `skills/verify/scripts/gate_records.py`, beside its read of an open row | The file grows by one read | chosen: the file answers for the records arm, and a read of the memo's other rows over the same judged work items is that subject. The form's own subject has its module, `lib/closed_row.py` |
| A16b. The read stands in a module of its own, which the gate starts as a second arm | Two arms find the judged work items and print for one memo, and the gate's record gains a line | rejected |
| A17. The count of the issue's item 1 is taken at the target of each work item's last verdict (G3) | 16 of this repository's targets resolve in no clone, and their memos are read at the commit that holds the last version of `inspection.md` | chosen: that memo is the one the inspector read |
| A17b. The count is taken at the last version of each memo in history | It counts 285 rows, and the rows a settling session closed before it removed a directory are among them | rejected |
| The length at which the command writes the commit, from 7 to 40 digits | | left to the build: the arm resolves a name of any such length through git (S2), and no other reader matches the commit by its spelling |
| What the command does with an open row whose first word looks like `closed` and is not it | | left to the build: `lib/gaps.py` reads the row as an open row before the command and as a closed row after it either way, and the arm reads the second cell alone |
| Each further place, outside the policy root, that states or cites what a closed cell holds or what the arm reads of it, which the searches of G9 did not print | | left to the build: the proofer and the inspector stand on what the build takes, and read it in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The preflight and the broad run refuse a closed row of `gaps.md` whose second cell opens with neither of two spellings, a run's commit that the branch does not hold, and a record's path where no file stands, and the memo's form gives the two spellings. *Scope* items 1, 2, 5 and 7 of `frame/design.md`, item 4 less its last sentence, and the open rows of item 9; the first five operations of `## Rule changes`; the rows of `## Removes`; H1, H2, and of H4 the file `tests/lib/test_closed_row.py` | `bin/test tests/lib/test_closed_row.py tests/lib/test_gaps.py tests/skills/test_gate_records.py tests/skills/test_settle.py tests/skills/test_unverified_check.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's first *Done when* item, S1 of `frame/design.md` on the real path: in a `git clone --no-local` of the branch under the builder's scratch directory, with the closed rows of `dd24fcfd` reason 3 and `56ccd756` reason 2 written into this work item's `gaps.md` in that clone's working tree, each copied from Owlery's history as G2 reads it, `bin/agentic gate --preflight --base <the release branch>` is read for a line of the records arm at each row and a non-zero exit; then each cell is given an opening of H1 and the run is read again for no line at either row. The cases of S1 hold the same rows, and each is shown red against the arm before the change. The form's text is held by the cases of S14, which read `skills/implement/SKILL.md` in the tree | 6ab94ea2c |
| 2 | H1, H4 | The orchestrator closes a run's row with a new command, `agentic close-row`, which runs the command it is given, reads the commit, and writes the row's `closed` mark and the cell's opening from what it ran, and the orchestrator's rule says to close a run's row through it. *Scope* items 3 and 6 of `frame/design.md` and the last sentence of item 4; the sixth operation of `## Rule changes`; H3, and of H4 the file `tests/skills/test_close_row.py` | `bin/test tests/skills/test_close_row.py tests/skills/test_agentic.py tests/skills/test_gate_records.py -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's first *Done when* item, S8 and S10 on the real path: in a clone as phase 1's, with an open row written into this work item's `gaps.md` and committed there, `bin/agentic close-row` with a command that exits 0 is read for exit 0 and the row as H3 gives it, and `bin/agentic gate --preflight --base <the release branch>` for no line of the records arm at that row; then the same on a second open row with a command that exits 1, read for exit 1 and a memo that `git diff` shows unchanged by it. The orchestrator's rule is held by the cases of S14, which read `skills/implement/before-the-preflight.md` in the tree. For the second item, the counts stand in *Operational impact* below, which `agentic pr-body` copies, and the orchestrator writes them into the first part of the pull request body | c8b4d93f0 |

## Overlap with the release

The spawn names #2049 and #2050 as the items this work follows, and both
had merged into the release branch when the tree was read on 2026-12-20, so
no open work item of the release meets this work.

## Operational impact

No migration, no new environment variable and no new dependency. This pull
request does not carry the release's version move. It adds one command,
`agentic close-row`.

**The counts the issue asks for.** Of the 5 closed-row grounds of
`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`, the
change answers 2: `dd24fcfd` reason 3 and `56ccd756` reason 2, each a cell
that named no command or no commit. The arm refuses each cell as its record
holds it, and `agentic close-row` would have written the command and the
commit of each from the run. The other 3 say that a cell claimed more than
its run showed, which stays the inspector's. Of 181 rows closed in the 129
work items inspected in this repository and in Owlery since `v0.60.0`, 78
name a shell command, 27 tell a run in steps and name no command, 9 name a
workflow's run on GitHub, 23 a party's reading, 17 the broad gate's record,
16 a move to an issue or to no record, and 11 name nothing. By words, 7
state an absence and 3 a look at a shot or a screen. A command could have
taken, or read, what closed 114 of the 181. `frame/design.md` G2 and G3
name each ground and say how the rows were sorted.

**The failure direction.** The change makes `agentic gate` block more. A
wrong deny holds a work item before its inspection until the closed row is
spelt or its coordinate corrected, which costs the orchestrator one edit of
the records and one run of the preflight. A wrong allow costs what such a
row costs today, a withheld inspection after the build and the rounds. So
the read refuses on the opening and its coordinate alone, and never on the
words after the colon. `agentic close-row` refuses more than a hand does: a
wrong refusal leaves the row open and the memo as it stood, and the
orchestrator repairs the cause and runs it again.

**An existing `gaps.md`.** A work item in flight, built under an earlier
release, meets the read at its next gate under this release: each closed
row in prose is refused with a line that names the two openings, and the
orchestrator spells each from what the cell already says. `agentic
unverified`, `agentic pr-body` and `agentic settle` read a memo of either
age as they did, so a released work item settles with its memo as written,
and a row the settling session closes takes no opening. The pull request's
check does not run the read, so no open pull request turns red. A
repository runs the read from the release it has installed.

**The prompt budget.** Neither the read nor the command puts a question in
front of a person. A refusal goes to the orchestrator.

**Platforms.** The read opens files and asks git whether a name is one commit and
whether HEAD descends from it. The command starts one child process with no shell and inspects no
other process. The build runs both on the builder's machine; the pull
request's checks run their cases on Linux and Windows.

**What it reads.** The second cell of each closed row of `gaps.md`
`## Not verified`, in the openings `skills/implement/SKILL.md` *The second
cell of a closed row names exactly what closed the item* gives; whether git
reads a commit and whether HEAD descends from it; and whether a file stands
at a path under the work item's directory. It names no line as not read: a
cell with no opening is refused, inside the one table where the form gives
the openings. The inspector judges the meaning of the same rows at
`agents/inspector.md` *Order of work* step 4.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-20 | What did the reading of the frame against the issue propose? 0 proposals: 0 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's hand-back over `660945045`, read before this commit, which holds it unchanged. The issue's first *Done when* item is held by S1 with the rows of `dd24fcfd` reason 3 and `56ccd756` reason 2 as inputs and by phase 1's *Verified by* cell, and its second by *Operational impact*, which counts 2 of the 5 grounds and the 181 closed rows of item 1. The issue's choice between its two designs is A1 of *Alternatives considered*, and the escape G2 names, a cell spelt `recorded in` on a record that stands, is the inspector's read under *Scope*, *Out* item 1, as the issue's item 3 leaves it. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-20 | Is the route raised against `## Removes`? Raised to the default of three. | The row "Two members of a parametrised case" removes members of `tests/skills/test_gate_records.py#test_accepts_what_the_read_does_not_reach`, and the row "The pin `"No check judges the cell"`" removes an assertion of `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py#test_the_second_rules_other_home_keeps_a_part_the_run_did_not_show_open`; each narrows an existing test. The row on `skills/implement/SKILL.md` removes rule sentences, which keep the route. The reading is taken at the spawn, before the first phase. | `skills/implement/agentic-route.md` *Under agentic*, the paragraph after the one opening **A route is raised when the work outgrows it** |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Rule changes*, the first operation's `to` and check line and the fourth operation's `to`; `frame/design.md` *Scope*, items 1, 2 and 5; `frame/design.md` *User scenarios & acceptance *(mandatory)**, S4 and S14; `frame/design.md` *Data & interfaces*, H1 and H4; `frame/plan.md` *Phases*, row 1's Delivers and Verified by cells; `frame/plan.md` *Alternatives considered*, A1 and A16; `frame/plan.md` *Technical context*, the bullet on `lib/answerer.py`. In their place: The reader of a closed row's second cell is `lib/closed_row.py`, with its cases in `tests/lib/test_closed_row.py`; each part named states that path. | Phase 1's crafter named it as a statement HEAD contradicts (`trail/phases/phase-1.md`): `lib/closing.py` and `tests/lib/test_closing.py` stand at `eac69bc55` as the reader of a pull request body's closing keywords and its cases, which other modules load, so the build placed the new reader at `lib/closed_row.py`. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Removes*, the row "Two members of a parametrised case". In their place: The members `closed a run` and `the orchestrator` of `tests/skills/test_gate_records.py#test_accepts_what_the_read_does_not_reach` stay, since the case calls `answerers`, which reads no closed row under A16, and the row is taken out of *Removes*. The route stays raised to three rounds on the remaining row that removes the pin `"No check judges the cell"`, which narrows an existing test. | Phase 1's crafter named the row's ground, "the behaviour held is the one this work removes", as false at HEAD and kept both members (`trail/phases/phase-1.md`). | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Data & interfaces*, H3, the commit the cell names. In their place: Where the run's working directory stands in a work tree of the work item's repository other than its checkout, such as a clone under `--scratch`, `agentic close-row` refuses before the run where that tree's HEAD is not the checkout's HEAD or where that tree holds changes, so the commit the cell names is the one whose tree the run read, as H1 states; a work tree of another repository keeps A8's case. | Round 1's finding round-1#1: H3 wrote the checkout's HEAD while H1 names the commit whose tree the run read, and the two part where the run stands in a stale clone under `--scratch`, which the round's probe showed at `cd7ea5f18`. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Data & interfaces*, H3, the sentence on a run from another work tree. In their place: `agentic close-row` asks no longer whether the other work tree's HEAD is a commit the work item's repository holds. Where the run starts in any git work tree other than the checkout, it refuses before the run where that tree's HEAD is not the checkout's HEAD or that tree holds changes, and after the run where that tree's HEAD moved; a run taken in another repository's tree is closed by hand, as *Scope* item 6 has a run taken before closed. | Round 2's finding round-2#1 reopened round-1#1: the test of which repository a tree belongs to, `git cat-file -e` of its HEAD in the checkout, let a clone with a commit of its own and a clone holding a merge pass as another repository's, and the run's own move of that tree's HEAD was not read. A second fix of the same branch's edge cases is the signal `skills/core/SKILL.md` *The rule a mechanism is kept against* names to ask what the branch decides: the cell is right only where the tree the run read is the checkout's HEAD, which the command reads exactly for any work tree, with no judgment of the tree's repository. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Rule changes*, the sixth operation's `to`. In their place: The `agentic close-row` row reads, beside the checkout, the HEAD before and after the run and the `git status --porcelain` of another git work tree the run starts in, and lists every refusal of S9, S10 and H3: a HEAD that names no commit, a working directory outside both the repository and `--scratch`, a run from another work tree whose HEAD is not the checkout's or whose tree holds a change, and a row the memo's reader does not return as written, before the run; a HEAD the run moved in the checkout or in the work tree it started in, after it. `docs/running/what-a-script-gates.md` *The checks* holds the same row. | Round 2's finding round-2#2: the row's `Reads` and `Unread` cells no longer said what the command reads and refuses after round 1's fix, and the row is the operation's `to`, which the records arm reads against the document. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Rule changes*, the sixth operation's `to`, its list of refusals; `frame/design.md` *Scope*, item 6, the hand-written `ran`. In their place: The `agentic close-row` row also lists a tree whose status git does not give, before the run, and a command that does not start and a HEAD the run left naming no commit, after it, so it lists every refusal the command makes; `docs/running/what-a-script-gates.md` *The checks* holds the same row. *Scope* item 6 has the orchestrator write `ran` by hand for a run taken before or taken in another repository's work tree, which `agentic close-row` refuses since the correction on H3. | The fix pass of round-2#1 named both as statements HEAD contradicts (its hand-back): the row placed by the correction of round-2#2 left out three refusals the command makes, phase 2's and the fix pass's, and *Scope* item 6 still gave the hand-written `ran` to a run taken before alone while `skills/implement/before-the-preflight.md` gives it to a run in another repository's tree too. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Rule changes*, the sixth operation's `to`, its list of refusals. In their place: The `agentic close-row` row also lists, before the run, a work item outside the repository the command runs in, so it lists every refusal the command makes; `docs/running/what-a-script-gates.md` *The checks* holds the same row. | Round 3's nit: the row placed by the previous correction said it listed every refusal and left out the refusals `close_row.py` makes where git names no repository holding the work item or the item stands under neither its tree nor its common git directory. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which prefix the pull request's title takes: `feat:`. | The orchestrator meets a new command, `agentic close-row`, through which it closes a run's row of `gaps.md`, and the preflight refuses a closed row whose second cell holds neither of two new openings, which it passed before; a new tool and a new refusal of a gate are something new to meet, whatever the issue's `perf:` title. | `skills/commit-pr-convention/SKILL.md` |
