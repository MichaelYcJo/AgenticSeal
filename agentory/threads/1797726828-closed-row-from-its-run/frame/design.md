# Design: a closed row's second cell is written from the run that closed it (#2053)

## Grounding

The tree as read at `660945045`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process* | A script reads what a command wrote, and does not re-encode a judgment as a grammar rule. So the opening of a run's cell is what a command writes from the run it took (H3), and the arm reads that opening and nothing after its colon (H1, *Scope*, *Out* item 1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate only on a line of the plugin's own forms in a spelling its form gives. So the arm refuses on the opening and on a coordinate it resolves, and sorts no cell's own words into a kind (A4 of `frame/plan.md` *Alternatives considered*) |
| `skills/implement/SKILL.md` *The second cell of a closed row names exactly what closed the item* | It is the home of what a closed cell holds: the command as it ran, the commit it ran at and what the run showed. H1 gives the first two a spelling, and *Scope* item 4 states it there, once |
| `skills/implement/SKILL.md` *A record names a commit, a pull request or a workflow's run only after a command read it* | A commit in a record is one a command read. H3 has the command read the commit, and S2 refuses one the branch does not hold |
| `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* | The orchestrator closes each row spelt `before the preflight`, and the record of each run it takes is the row it closes. *Scope* item 6 has it take the run through the command |
| `docs/running/the-run.md` *The run*, the paragraph opening **A leftover finding goes where somebody will act on it** | A row of `frame/plan.md` *Judgments of the run* names the home of what leaves the run. So an item that moves to an issue is closed on that record, and the form gives a move no opening of its own (A6) |
| `docs/running/the-broad-gate.md` *What the gate runs* | The records arm runs in the preflight and in the broad run, over the work items the chain arm judges. The new read is a read of that arm, and reads no other work item's memo (S5) |
| `skills/settle/rule-changes.md` *Rule changes* | The work's subject is the code, so the two policy documents change through `## Rule changes`, and the build writes each operation |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms and what the arm reads, and `## Removes` names what goes |

- **G1, what produces the symptom (read).** The issue reports 5 `withheld`
  grounds as a cost. `skills/implement/SKILL.md` *The second cell of a
  closed row names exactly what closed the item* says what the cell holds
  and that no check judges it. `templates/records/sdd-gaps.md` gives a
  closed row no form, and
  `skills/implement/SKILL.md` *4. The closing memo holds only what the diff
  cannot show* says a closed row's second cell takes no opening. The
  orchestrator writes the cell by hand after its run. So no script can read
  whether the cell names a command and a commit, and the first party that
  reads it is the inspector. The producer is the form and the hand that
  writes the cell, which is what the issue asks to change.
- **G2, the five grounds (executed for the cells, read for the reasons).**
  Each ground is named by its key in
  `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/kinds.tsv`.
  `git -C <owlery> show <target>:<item>/gaps.md`, run on 2026-12-20 with
  `<owlery>` Owlery's clone, `<target>` the commit the withheld verdict's
  `target:` line names and `<item>` the work item's directory, gave the
  cells of the four Owlery grounds. The target of `52861cf7` resolves in no
  clone, so that ground is read from its reason alone.

  | Ground | Work item | The cell, as its record holds it | What H1 does |
  |---|---|---|---|
  | `dd24fcfd` reason 3 | Owlery `1797542348-the-short-wait-case-asserts-after-a-fixed-time` | opens "Answered by the case of"; names a test case and a round record, no command in backticks and no commit | refuses the cell. A run takes the opening `ran`, which holds the command and the commit. The half of the reason that says the cell misattributes the red stays the inspector's |
  | `56ccd756` reason 2 | Owlery `1797573812-a-failed-inspection-check-shows-the-daemon-state` | opens "Answered by the orchestrator's run on the real path"; names a commit and no command | refuses the cell. The repair the orchestrator made after the verdict named the command, `node drive.mjs --mode real --pr-url <the probe pull request>` |
  | `b99d7a1b` | Owlery `1797542333-a-from-matching-a-line-start-places` | opens "Run by the orchestrator"; names a commit and no command; the reason is that it closes parts its run did not reach | refuses the cell for its spelling. The ground stands once the command is named, and stays the inspector's |
  | `a0242918` | Owlery `1797602919-a-skipped-framer-reads-as-no-framer` | names `pnpm run screenshots` and a commit; the reason is that it says more than its run showed | passes once spelt. The ground stays the inspector's |
  | `52861cf7` reason 1, ground 2 | this repository's `1797303091` | not read; the reason is that it closes S3 though its condition did not arise | the ground stays the inspector's |

  So the form answers 2 of the 5 grounds, `dd24fcfd` reason 3 and
  `56ccd756` reason 2, which are the two that say the cell names no command
  or no commit. The other 3 say that a cell claims more than its run showed.
  A writer who spelt the cell of `dd24fcfd` `` recorded in `trail/rounds/round-1.md` ``
  would have passed the arm and met the inspector, since that record
  stands.
- **G3, how the rows were closed (executed for the rows, a sort by words
  for the kind).** A probe,
  `python3 <scratch>/test_tmp_at_verdict.py <root> <owlery> <scratch>/final.tsv`,
  run on 2026-12-20 with `<scratch>` the framer's scratch directory, read
  every version of a work item's `inspection.md` in each repository's
  history, on every ref, committed on or after the commit of the `v0.60.0`
  tag (2026-12-15 05:49 +0900). For each work item it took the `target:` of
  the last verdict block and read `gaps.md` at that commit through
  `lib/gaps.py#check_text`. It found 129 work items with a verdict, 28 here
  and 101 in Owlery. 16 of this repository's targets resolve in no clone, so
  their memos were read at the commit that holds the last version of
  `inspection.md`. One Owlery work item held no memo at its target, and the
  reader refused one Owlery memo. The memos hold 181 closed rows, 31 here
  and 150 in Owlery, in 88 memos.

  `python3 <scratch>/test_tmp_features.py <scratch>` and
  `python3 <scratch>/test_tmp_sort.py <scratch>` then sorted each cell by
  the first of these rules its words meet. The sort is one reader's rule
  over words, checked on a reading of the cells and not row by row. It
  grounds the choice of openings and no check.

  | What the cell names as what closed the item | Rows | Here | Owlery | The opening of H1 it takes |
  |---|---|---|---|---|
  | A move: an issue the item was given to, a correction row that dropped the promise, or a sentence that no record asks for the answer | 16 | 1 | 15 | `recorded in`, on the row of `frame/plan.md` *Judgments of the run* that names the home |
  | Nothing: the answerer left in place, as "the orchestrator, who takes the run and closes this row" | 11 | 1 | 10 | none, and the arm refuses it |
  | The broad gate's record, `trail/gate.md` | 17 | 3 | 14 | `recorded in` |
  | A workflow's run on GitHub, by its run number or a draft pull request's checks | 9 | 0 | 9 | `ran`, on the command that read the run |
  | A party's reading of the code, of a record or of a shot, a round record's among them | 23 | 3 | 20 | `recorded in` where a round record or a phase record holds it, and `ran` on the command that read the file |
  | A shell command in backticks | 78 | 20 | 58 | `ran` |
  | A run told in steps, with no command in backticks | 27 | 3 | 24 | `ran`, once the command is named |

  Of the 78, 9 name a command that starts an agent's session, 23 name
  Owlery's screenshot run, 46 name the orchestrator in their first words
  and 15 a builder or a proofer. 45 of the 181 cells hold no commit, and 87
  hold no command in backticks. By words, 7 cells of the 181 state an
  absence and 3 state a look at a shot or a screen, and each of the 3 names
  a command or a round record beside the look. So a command could have
  taken, or read, what closed 114 of the 181 rows (the last two rows of the
  table and the workflow runs), a record of the work item holds what closed
  56, and 11 name nothing.
- **G4, the readers of the cell (read).** `lib/gaps.py#check_text` gives
  each closed row of a memo with its line and its second cell, and refuses
  the cell only where it is empty or the template's placeholder.
  `skills/verify/scripts/unverified_check.py` counts closed rows and prints
  none. `skills/settle/scripts/settle.py` prints the cell as it stands.
  `skills/code-review/scripts/pr_body.py` copies the memo's
  `## Not verified` section whole. None of them reads the cell's
  words, so a cell that opens with an opening reads in each as any cell
  does.
- **G5, the arm (read).** `skills/verify/scripts/gate_records.py` reads
  the working tree's records of the work items the chain arm judges, each
  through a reader it loads when it runs, and holds the git reader
  `lib/gitcmd.py` among them. Its read of an open row's cell takes the open
  rows `lib/gaps.py#check_text` gives and drops the closed rows. Its
  docstring says that a declaration git does not carry at HEAD, a settled
  one among them, is not read, so the arm reads no memo the settle has
  taken.
- **G6, the settle's closings (read).** `skills/settle/SKILL.md` *The
  settling session's procedure*, step 6, has the settling session close
  each open row of a released memo under a kind of its own table, and
  `agentic settle --apply` then removes the directory. The inspector reads
  none of those rows, and none of the 5 grounds is about one. *Scope*,
  *Out* item 3 stands on this.
- **G7, the command's name (read).** `skills/implement/scripts/agentic.py`
  lists a tool `close`, which places a fix pass's close blocks into a round
  record. So the new command is `close-row`.
- **G8, the shape #2049 gave a command that writes a row (read).**
  `skills/implement/scripts/correction.py` writes nothing where it refuses,
  replaces its file whole through a file beside it, reads the new text back
  through the table's reader, makes no commit, and exits 0, 1 or 2. H3
  takes these properties.
- **G9, the places that state the closing (executed, a sample).**
  `git grep -n -i "closed row\|what closed\|names exactly what closed\|second cell" 660945045 -- . ':!agentory/threads' ':!docs/experiments'`
  and
  `git grep -n -i "no closed row\|closed row is not\|takes no opening\|No check judges the cell\|closed row's second cell\|for no opening" 660945045 -- . ':!agentory/threads' ':!docs/experiments'`
  printed the places below. *Scope* items 4 to 8, `## Rule changes` and
  `## Removes` name each one the work changes. These hold as they stand,
  since each speaks of the word `closed` or of the settle's closing, or
  cites the home by its heading, which keeps its text:
  `docs/checks/the-fold.md`, `docs/releasing/release-checklist.md`,
  `skills/settle/SKILL.md`, `skills/settle/scripts/settle.py`,
  `skills/verify/SKILL.md`, `skills/code-review/SKILL.md`, `lib/gaps.py`,
  and the cases of `tests/lib/test_gaps.py`, `tests/skills/test_settle.py`
  and `tests/skills/test_unverified_check.py`, whose reader does not read
  the cell's words.
- **G10, what a check of the tree holds a phase's commit to (read).**
  `agentory/config.json`'s `Fast checks` key runs `ruff`, `bin/agentic
  layout --check tests` and `bin/agentic rules --check`. The second holds a
  new module to a test file in the place the layout gives it, and the third
  refuses a `check:` line that names a path where no file stands. So each
  operation of `## Rule changes` is written in the phase that writes the
  test files its check line names (H4).

## Scope

In:

1. **The form's reader.** A module of its own, `lib/closed_row.py`, answers
   for one kind of input, the second cell of a closed row. It reads which
   opening of H1 a cell holds, with its coordinates, and composes the
   opening `ran` from a command and a commit, so the arm and the command
   share one spelling. It reads no file and calls no git.
2. **The arm reads each closed row.** `skills/verify/scripts/gate_records.py`
   reads the second cell of each closed row the memo's reader gives,
   through `lib/closed_row.py`, and resolves its coordinate against git and
   the work item's directory (S1 to S6, H2).
3. **The command.** A module of its own,
   `skills/implement/scripts/close_row.py`, answers for one effect: it
   takes a run and closes a row of a memo on it, or refuses and leaves the
   memo as it stood (H3, S8 to S13). `skills/implement/scripts/agentic.py`
   lists it as `close-row`, and the cases that list the shipped tools take
   it, those of `tests/skills/test_agentic.py` and of
   `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`.
4. **The form's home.** In `skills/implement/SKILL.md` *4. The closing memo
   holds only what the diff cannot show*, the paragraph that opens "A
   closed row's second cell takes no opening" says that the cell takes one
   of the two openings of H1 and cites the paragraph below for them, and
   says what the arm reads of a closed row. The example row under "An item
   is closed by marking it" takes an opening of H1. The paragraph that
   opens **The second cell of a closed row names exactly what closed the
   item.** keeps its lead sentence, since other files and a case cite it,
   and keeps what a cell holds and what it may not claim. It gains H1's two
   openings, each with what it names, and which party writes each. Its
   sentence "No check judges the cell." and the one after it give way to
   what the arm reads, what `agentic unverified`, `agentic pr-body` and
   `agentic settle` do not read, and what stays a reader's: whether the
   cell says more than its run or its record showed. Phase 2 adds the
   sentence that names `agentic close-row` as the writer of `ran`.
5. **The other texts that say what the arm reads.** The sentence of
   `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
   preflight to the open pull request* that lists what the records arm
   names, with the repair of each, gains the closed row and its repair. The
   item **The markers and anchors.** of `templates/setup/config.md` *What
   no key governs* gains the two openings and `lib/closed_row.py`. The
   docstrings of `skills/verify/scripts/gate_records.py` and
   `lib/answerer.py` that say a closed row is not read, or takes no
   opening, say what holds after the change.
6. **The orchestrator's rule.** In `skills/implement/before-the-preflight.md`
   *Orchestrator: the runs on the real path*, the paragraph that opens "The
   record of each run the orchestrator takes" says that the orchestrator
   takes each run it closes a row on through `agentic close-row`, that it
   then writes what the run showed after the colon, and that it writes an
   opening by hand in two cases only: `recorded in`, and `ran` for a run
   taken before or taken in another repository's work tree, whose command
   and commit a command read. In
   `skills/code-review/orchestration.md`, the sentence that has a
   dispatched run's result close each row "naming the run" says that the
   row closes through `agentic close-row` on the command that read the run.
7. **The inspector's read.** In `agents/inspector.md` *Order of work*, step
   4, the sentence that opens "A closed row is read against what" says that
   the records arm has read the cell's opening and its coordinate, and that
   the inspector reads what follows: whether the command or the record
   named can show the item, and whether the cell claims a part its run or
   its record did not show.
8. **The policy documents.** The operations of `## Rule changes`.
9. **This work item's own memo.** Each open row of this work item's
   `gaps.md` `## Not verified` opens with an opening
   `skills/implement/SKILL.md` *4. The closing memo holds only what the
   diff cannot show* gives, and each closed row with an opening of H1. The
   orchestrator closes each run's row with the tree's
   `bin/agentic close-row` once phase 2 has closed. The builder of this run
   works from a definition that gives neither form, and the tree's gate
   reads this memo (S15).

Out:

1. **What a cell says of its run.** Whether a cell claims more than its run
   showed, whether the command named can show the item, and whether a
   record named holds what closed it are judgments of meaning. They stay
   the inspector's at step 4, as the issue's item 3 asks. 3 of the 5 grounds
   of G2 are of this kind.
2. **Whether an open row is truly of its kind.** The issue changes nothing
   there.
3. **The settle's closings.** `skills/settle/SKILL.md` step 6 keeps its
   own kinds, and a row the settling session closes takes no opening
   (G6, A12).
4. **The readers of a memo.** `lib/gaps.py`, `agentic unverified`,
   `agentic pr-body` and `agentic settle` read a closed row as they read it
   today (G4, A11, S7).
5. **A closed row already written.** No memo of a merged work item is
   rewritten. A work item in flight meets S1 at its next gate
   (`frame/plan.md` *Operational impact*).
6. **An opening for a move and one for a look.** A6 and A7.
7. **Two writers of one memo at once.** The orchestrator closes rows once
   the build has ended, so the command takes no lock.
8. **The reading.** `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`
   and its directory are a dated measurement and stay as they stand. The
   count of G3 stands here and in the pull request body, and the work adds
   no document for it.

## User scenarios & acceptance *(mandatory)*

In each row the arm is `skills/verify/scripts/gate_records.py`, and "the
arm refuses" means a line in the form of H2 and exit 1.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A closed row in no opening | Given a judged work item whose memo holds a closed row whose second cell opens with neither opening of H1. When the arm runs. Then it refuses the row at its line, and the sentence names both openings and the section that gives them. The rows of `dd24fcfd` reason 3 and of `56ccd756` reason 2, each copied as its record holds it (G2), are two of the inputs. A cell that names nothing, as "the orchestrator", is a third | Cases in the arm's test file whose input is each row. Phase 1's run on the real path |
| S2. A run's commit | Given a closed row whose cell opens `ran`. When the commit it names is HEAD or a commit HEAD descends from, then the arm passes the row. When git resolves the name to no commit, to more than one, or to a commit HEAD does not descend from, then the arm refuses the row and names the commit and which of these holds | Cases over a repository made for the case, one for each outcome |
| S3. A record's path | Given a closed row whose cell opens `recorded in`. When a file stands at the path under the work item's directory, then the arm passes the row. When no file stands there, a directory stands there, the path leaves the work item's directory, or the path is the memo's own, then the arm refuses the row and names the path and which of these holds | Cases, one for each outcome |
| S4. What is an opening and what is not | A cell that is an opening alone, and one that goes on with a colon and any words, hold the opening, and nothing after the colon changes the result. `Ran`, a commit in upper case, a commit of 6 digits, a command or a commit with no backticks, `ran` with no commit, and words before the opening hold none | Cases in the test file of `lib/closed_row.py` |
| S5. What the read does not reach | An open row is read as before this work, and the cases of #2050 stay green. A memo of a work item the arm does not judge is not read. A work item with no memo gives nothing. Each refused row of a memo, open or closed, has a line of its own | The arm's existing cases, and one case with an open and a closed row refused in one memo |
| S6. Git does not answer | Given a closed row that opens `ran`, where git gives no answer for the work item's checkout. Then the arm names the row's commit as not read and exits 1, and never 0 | A case with the git reader made to give no answer |
| S7. The other readers | `lib/gaps.py#check_text`, `agentic unverified`, `agentic pr-body` and `agentic settle` give for a closed row whose cell holds an opening what they give for one that holds none. An `agentic gate` of a release before this one reads no closed row, so a memo in the new form passes it | The existing cases of those four stay green, unchanged. One case each of `lib/gaps.py` and the settle over a cell of H1 |
| S8. A run closes a row | Given a memo with an open row, a tree that `git status --porcelain` shows clean outside the work item's directory, and a command that exits 0. When the orchestrator runs `agentic close-row` (H3). Then the command has run once, the row's Item cell opens `closed ` followed by the item as it stood, its second cell is the opening `ran` with the command and the commit HEAD names, followed by what H3 writes after the colon, every other line of the memo is as it was, the exit code is 0, and the arm passes the row | Cases in the command's test file. Phase 2's run on the real path |
| S9. A refusal before the run | When no open row or more than one holds the text `--row` gives, the memo's reader refuses the memo, the tree is not clean outside the work item's directory, the command's text holds a backtick or a line break, the memo's reader does not return the new row as written, or the working directory stands outside both the repository and the directory `--scratch` names. Then the command is not run, the memo is unchanged, one line on stderr names the cause, and the exit code is 1 | Cases, one for each cause, each asserting that the command did not run |
| S10. A run that does not close | When the command exits non-zero, or HEAD names another commit after the run than before it. Then the memo is unchanged, a line names the command's exit code or the two commits, and the exit code is 1 | Cases for both |
| S11. An interrupted write | The memo is replaced whole, through a file beside it. A run that stops leaves the old text or the new text, and no part of either | A case that makes the replace fail and reads the memo |
| S12. A path of this machine | The repository's top in the command's text or in the working directory is written `<root>`, and the directory `--scratch` names is written `<scratch>`. Where the cell would still name a path `agentic pr-body` refuses in a record, the command refuses before the run, as S9 | Cases for each substitution and for the refusal |
| S13. `agentic` reaches the command | `agentic --help` lists `close-row` with what it does, and `agentic close-row` starts the module | The cases of *Scope* item 3 |
| S14. The texts | `skills/implement/SKILL.md` gives the two openings of H1 in the spelling `lib/closed_row.py` reads. `skills/implement/before-the-preflight.md` has the orchestrator close a run's row through `agentic close-row`. `agents/inspector.md` step 4 says the arm has read the opening. Each cites the home and restates none of H1 | Cases that read each file in the tree, and one that reads the openings out of the home's text and hands each to `lib/closed_row.py` |
| S15. This work item's memo | At the preflight of this work item, the tree's arm refuses no row of its `gaps.md` | The orchestrator's preflight |

## User flow

The work changes no flow a user follows: it changes what the orchestrator
runs to close a row and what the preflight refuses, and no screen or
command a person meets.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The second cell of a closed row of `gaps.md` `## Not verified` opens with one of two openings, in lower case, with single spaces, after the blanks at the cell's ends are dropped. After the opening the cell ends, or a colon follows and then the writer's own words, which no script reads. **`` ran `<command>` at `<commit>` ``**: a run closed the item. `<command>` is the command as it ran, between single backticks, and holds no backtick. `<commit>` is 7 to 40 hexadecimal digits in lower case, between single backticks, naming the commit of the work item's branch whose tree the run read. **`` recorded in `<path>` ``**: a record of the work item holds what closed the item, such as the broad gate's record, a round record, a phase record, or the row of `frame/plan.md` *Judgments of the run* that names the issue an item moved to. `<path>` is the record's path from the work item's directory, joined with `/`, between single backticks, and is not the memo's own. A row the settling session closes takes no opening | `lib/closed_row.py`, the arm and the command; phase 2's texts; every party that closes a row; the inspector; a person who reads the row in the pull request body |
| H2 | Each refusal of the read is one line in the arm's present form, `<path>:<line>: <sentence>`, the path being the memo's from the repository's top and the line the row's. The arm exits 1 where it prints one, and its passing line for a work item stands only where no read refused anything of it. The gate's failure form quotes the arm's lines as it does today | the orchestrator, at the preflight; the inspector, which quotes each line as a `withheld` reason; a person who types the command |
| H3 | `agentic close-row <item> --row <text> [--scratch <directory>] -- <command> [<argument> ...]`. `<item>` is the work item's directory. `<text>` is text the Item cell of exactly one open row of the memo holds. The words after `--` are run as one command with no shell, from the caller's working directory and with its environment and its standard streams, with no limit of time. Where the command exits 0, the row is replaced in place: the Item cell is `closed `, then the item as it stood; the second cell is the opening `ran` of H1, with the command's words joined as a shell would read them and the commit HEAD named in the work item's checkout, then `: exit 0`, and where the working directory is not the repository's top, `, in ` and that directory in backticks. The writer's own words go after that, by hand. The memo is replaced whole through a file beside it. The command makes no commit. Where the working directory stands in a git work tree other than the checkout, such as a clone under `--scratch`, the command refuses before the run where that tree's HEAD is not the commit HEAD names in the checkout, or where that tree holds changes, and after the run where that tree's HEAD moved, so the commit the cell names is the one whose tree the run read, as H1 has it; it does not ask which repository that tree belongs to, and a run taken in another repository's tree is closed by hand, as *Scope* item 6 has a run taken before closed. It refuses as S9, S10 and S12 state, each cause on its own stderr line. Exit codes: 0 the row closed; 1 a refusal, a failed run among them; 2 a file that cannot be read or written, a directory that is not one, or arguments the parser refuses. The memo is unchanged at 1 and at 2 | the orchestrator, under the text of *Scope* item 6; phase 2's texts and its row of the policy; a person who types the command |
| H4 | The cases of `lib/closed_row.py` stand in `tests/lib/test_closed_row.py`, and those of the command in `tests/skills/test_close_row.py`. The check lines of `## Rule changes` name these two paths and `tests/skills/test_gate_records.py` | the build of each phase, which writes each operation in the phase that writes the file its check line names; `agentic rules --check` |

## Rule changes

- add
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  to: **A closed row of `gaps.md` `## Not verified` says in its second cell what closed it, in an opening the form gives, and the gate refuses a closed row whose cell holds no opening, a run's commit the branch does not hold, and a record's path where no file stands.** The cell was prose that the orchestrator wrote by hand after its run, so the first party to read whether it named a command and a commit was the inspector: 5 of the 26 grounds on a row of the memo that its verdicts withheld on between `v0.60.0` and 2026-12-19 were closed rows (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`), and 2 of the 5 were a cell that named no command or no commit. `skills/implement/SKILL.md` *The second cell of a closed row names exactly what closed the item* gives the openings. The records arm reads the cell of each closed row through `lib/closed_row.py`. `` ran `<command>` at `<commit>` `` resolves where git reads `<commit>` as one commit that is HEAD or that HEAD descends from, and `` recorded in `<path>` `` where a file other than the memo stands at the path under the work item's directory. The arm reads nothing after the opening's colon. Whether the cell says more than its run or its record showed stays the inspector's.
    check: tests/lib/test_closed_row.py tests/skills/test_gate_records.py
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: whether a closed row's second cell shows what closed it, and whether a correction row and a
  to: whether a closed row's second cell says more than its run or its record showed, and whether a correction row and a
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: The arm reads no closed row and no memo of a work item it does not judge,
  to: The arm reads no memo of a work item it does not judge,
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: with the row of `frame/questions.md`, the phase or the file its coordinate names;
  to: with the row of `frame/questions.md`, the phase or the file its coordinate names, and the opening of the second cell of each closed row through `lib/closed_row.py`, with the commit or the record its coordinate names;
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: whose second cell is read as any open row's; a closed row's second cell is read for no opening; and a Status cell that is neither
  to: whose second cell is read as any open row's; and a Status cell that is neither
- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | `agentic close-row` (`skills/implement/scripts/close_row.py`) | the orchestrator, for each run it closes a row of `gaps.md` `## Not verified` on, before the preflight | the memo through `lib/gaps.py`, for the one open row whose Item cell holds the text it is given; `git status --porcelain` of the work item's checkout, and the commit HEAD names before and after the run; where the run starts in another git work tree, such as a clone under `--scratch`, that tree's HEAD before and after the run and its `git status --porcelain`; the exit code of the command it runs | refuses at exit 1, leaving the memo as it stood: before the run, a work item outside the repository the command runs in, a text that no open row or more than one holds, a memo its reader refuses, a tree not clean outside the work item's directory, a tree whose status git does not give, a HEAD that names no commit, a working directory outside both the repository and the directory `--scratch` names, a run that starts in another git work tree whose HEAD is not the checkout's or whose tree holds a change, a command whose text the cell cannot hold, a cell that would name a path of this machine, and a row the memo's reader does not return as written; after it, a command that does not start, a command that exits non-zero, and a HEAD the run moved or left naming no commit, in the checkout or in the work tree it started in. It writes the row's `closed` mark and the opening `` ran `<command>` at `<commit>` `` from what it ran and read | what the run showed of the item, which the orchestrator writes after the opening's colon, and whether that says more than the run showed: the inspector at step 4 of `agents/inspector.md` *Order of work* |
    check: tests/skills/test_close_row.py

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The rule that a closed row's second cell takes no opening and that the arm reads no closed row: the sentences that open "A closed row's second cell takes no opening" and "No check judges the cell." | `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* and *The second cell of a closed row names exactly what closed the item* | H1 gives the cell two openings and S1 to S3 have the arm read them. The old rule left the inspector as the first reader of the cell, which caught `dd24fcfd` reason 3 and `56ccd756` reason 2 of G2 after the build and the rounds had ended |
| The pin `"No check judges the cell"` | `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py#test_the_second_rules_other_home_keeps_a_part_the_run_did_not_show_open` | The pin held that the home says no check judges the cell. After the change the home says what the arm reads and what stays a reader's, and the case of S14 that hands the home's openings to `lib/closed_row.py` holds that text. The case keeps its other pins: the command as it ran, the commit it ran at, and a part the run did not show staying open |

The work adds a gate's read and a command. What goes in return is the
inspector's read of whether a run's cell names a command and a commit, by
*Scope* item 7, and the first row above.

Framed 2026-12-20 by framer, before the build.
