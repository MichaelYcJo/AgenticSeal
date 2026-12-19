# Design: the `Who must answer` cell of `gaps.md` takes a spelling that says which kind of row may stand open (#2050)

## Grounding

The tree as read at `5cfb10cd0`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate only on a line of the plugin's own forms in a spelling its form gives, and reads no label in a spelling no form gives. So the arm refuses on the opening of a cell (H1) and on a coordinate it resolves, and never sorts a cell's own words into a kind (A2 of `frame/plan.md` *Alternatives considered*) |
| `agents/inspector.md` *Order of work*, step 4 | It names the four kinds of open row that give no `withheld` reason, and what each kind's cells must mean. H1 gives each kind one opening, and *Scope*, *Out* item 1 leaves what the cells mean to the inspector |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* | It is the home of the memo's form, which every writer and reader cites. *Scope* item 3 states the openings there, once |
| `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* | A later act's row clears against the *Verified by* cell of the phase that delivers the promise. So the coordinate of a later act is that phase (H1), and no list of acts is given (A5) |
| `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* | The orchestrator closes each row that is none of the four kinds before the preflight. The fifth opening is named for that moment, and S2 refuses the row left open at it |
| `docs/running/the-broad-gate.md` *What the gate runs* | The records arm runs in the preflight and in the broad run, over the work items the chain arm judges. The new read is a read of that arm (A6), and reads no other work item's memo (S9) |
| `skills/settle/rule-changes.md` *Rule changes* | The work's subject is the code, so the two policy documents change through `## Rule changes`, and the build writes each operation |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms and what the arm reads, and `## Removes` names the reads that go with what they caught |

- **G1, what produces the symptom (read).** The issue reports 26 `withheld`
  grounds as a cost. `agents/inspector.md` *Order of work* step 4 lets an
  open row stand under four kinds and tells the inspector to read what the
  cells mean, never their spelling.
  `templates/records/sdd-gaps.md` gives the second cell the placeholder
  `<who or what can answer it>`, and no form gives it a spelling. So no
  script can read a row's kind, and the first party that reads it is the
  inspector. The producer is the form, which is what the issue asks to
  change.
- **G2, the reading's list (executed).** A copy of
  `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py`
  ran on 2026-12-20 as
  `python3 <scratch>/reading/test_tmp_probe.py <root> <owlery>`, `<scratch>`
  being the framer's scratch directory and `<owlery>` Owlery's clone. It
  wrote 216 verdict rows, 72 of them `withheld`.
  `awk -F'\t' '$7=="open-row"'` over `kinds.tsv` of that directory prints 26
  rows, 3 of this repository's and 23 of Owlery's.
- **G3, the rows of the 26 (executed).** A probe,
  `python3 <scratch>/reading/test_tmp_rows.py <root> <owlery>`, joined each
  of the 26 to its verdict and read, at the verdict's target, `gaps.md`
  through `lib/gaps.py` and the rows of `frame/questions.md`. The three
  targets of this repository's grounds resolve in no clone, so those three
  are read from the verdict's reason alone. The memo's reader refuses no
  memo of the 23. 5 of the 26 grounds are about a closed row: `52861cf7`,
  `b99d7a1b`, `dd24fcfd` reason 3, `56ccd756` reason 2 and `a0242918`. The
  other 21 are about a row that stands open.
- **G4, the count (executed for the cells, read for the kind).** The arm
  reads spellings that no record of the reading holds, so the count needs
  one judgment for each row: which opening of H1 its writer would have
  written. The rule taken is the party the cell names first. The
  orchestrator's broad run or broad gate gives `the broad run`. A person or
  the owner with a row of `frame/questions.md` gives `a person, Q<n>`, and
  one with no such row has no coordinate to give. An act after the merge
  named with no party before it gives `a later act, phase <N>`. The checks of
  the work item's own pull request give `the pull request checks`. The
  orchestrator for any other run, the proofer and an issue give
  `before the preflight`. Each ground is named by its key in `kinds.tsv`,
  the `vid` and, where a verdict holds several, the reason's number.

  | Ground | The row, by what its cell names first | The arm |
  |---|---|---|
  | `e266053c` | an open row whose second cell opens `closed:` | refuses (S1) |
  | `940c7d67` reason 1 | three rows naming the orchestrator for a run on the real path | refuses (S2) |
  | `940c7d67` reason 2 | a row naming the orchestrator for a screenshot run | refuses (S2) |
  | `11dbfdec` | a row naming the orchestrator, when a check of the pull request runs | refuses (S2) |
  | `2a7d2e5c` | two rows naming the orchestrator | refuses (S2) |
  | `422dc04e` | two rows naming the proofer | refuses (S2) |
  | `3c21306d` | a row naming issue #1405 | refuses (S2) |
  | `33bb39ff` | a row naming the orchestrator for a run after the verdict | refuses (S2) |
  | `55cf992c` | a row naming the orchestrator, reading a job after the merge | refuses (S2) |
  | `ad3300bd` | a row naming the orchestrator and citing Q1, whose `Who can answer` cell reads `a measurement` | refuses (S2; S3 where it is spelt a person's) |
  | `66b68d35` reason 1, its second ground | a row naming issue #1209 | refuses (S2) |
  | `971b7cff` reason 3 | a row naming the orchestrator at the release's close | refuses (S2) |
  | `502e1e89` | a row naming the owner "by the run this row states", with no row of `frame/questions.md` for it | refuses (S1: no coordinate to give) |
  | `a0eced7d` | a row naming a person in a work item with no `frame/questions.md` | refuses (S3) |
  | `e736f58f` reason 2 | the pull request's checks row, with `.github/workflows/test.yml` standing | passes |
  | `cfdc8c09` | a row naming the owner, in the run of Q2, a person's row | passes |
  | `9a484dc5` | a row naming the owner by Q1, a person's row | passes |
  | `dd24fcfd` reason 2 | the broad run's row, with another item joined to it | passes |
  | `517804b4` | a row naming a check's run on the release's pull request, after the merge | passes |
  | `971b7cff` reason 4 | a row naming the release's later runs | passes |
  | `7fc66469` reason 1, its second ground | a row naming a person by Q2, a person's row; the ground is a defect of the code behind it | passes |

  So the arm would have refused 14 of the 26: 11 as a row of none of the
  four kinds left open, 1 as an open row whose second cell opens `closed:`,
  and 2 as a person's row with no row of `frame/questions.md` to name. It would have passed 12: the 5 closed rows
  of G3, and 7 open rows whose spelling and coordinate hold while the row is
  not truly of its kind. In 3 of the 14, `11dbfdec`, `55cf992c` and
  `971b7cff` reason 3, the cell names the orchestrator for an act on the
  pull request or after the merge. A writer who spelt such a row
  `a later act` or `the pull request checks` would have passed the arm and
  met the inspector.
- **G5, the earlier decision (read).** A3 of
  `agentory/threads/1797694830-preflight-refuses-record-faults/frame/plan.md`
  *Alternatives considered* rejected a line that states a row's kind, on two
  grounds: the writers kept the rows open on purpose, so they would label
  them, and the inspector would still judge whether the label holds. Issue
  #2050 was opened after that frame and asks for the spelling, and G4
  answers the first ground: in 11 of the 21 open rows the cell names the
  orchestrator, the proofer or an issue, which is no kind that may stand.
  The second ground holds and is *Scope*, *Out* item 1.
- **G6, the readers the arm stands on (read).**
  `lib/gaps.py` gives each open row of a memo with its line and its second
  cell, and returns no error for a second cell of any wording.
  `lib/questions.py` gives each row of the questions' table with its `#`
  cell and its `Who can answer` cell, and `lib/body_quotes.py` quotes a row
  into the pull request body where that cell, trimmed, is exactly
  `a person`. `skills/verify/scripts/gate_records.py` already reads the
  `## Phases` table through the reader of `agentic path`, by phase number,
  and reads only the work items the chain arm judges.
- **G7, the other readers of the cell (read).**
  `skills/verify/scripts/unverified_check.py` and
  `skills/settle/scripts/settle.py` print the second cell of an open row as
  it stands, and `skills/code-review/scripts/pr_body.py` copies the
  section's lines. None of the three parses the cell.
- **G8, the pull request's check does not run the arm (executed).**
  `grep -n gate_records skills/code-review/scripts/chain_check.py` prints
  nothing, and `skills/verify/scripts/broad_gate.py` loads the arm. So an
  open pull request of a repository does not turn red on the day the
  release is installed.
- **G9, the places that state how the cell is written or read (executed).**
  `grep -rn -l -i 'who must answer\|Not verified\|gaps\.md'` over the tree,
  the work items' records left out, and a second `grep -n -i` for
  `checks row`, `broad run's row`, `open row` and `answerer` over the
  skills, the agent definitions and the policy root. *Scope* items 3 to 9
  name the places that tell a party what to write in the cell or how to
  read an open row. The others hold as they stand: they cite the memo, its
  heading or how a row closes. `skills/agent-contract/SKILL.md` rule 2 is
  about the hand-back's label and stays. The search is a sample.
- **G10, the checks that read the whole tree (read).** The `Fast checks`
  key of `agentory/config.json`. `bin/agentic layout --check tests` places
  the module's case file at `tests/lib/test_answerer.py`
  (`CONTRIBUTING.md` *The test layout*). `bin/agentic rules --check` refuses
  a `check:` line naming no file, so that file and the operation that names
  it reach the tree in one commit. `Document token ceiling` reads 25000:
  `wc -c` gives `docs/running/what-a-script-gates.md` 42,469 bytes and
  `docs/running/the-broad-gate.md` 17,118, and the operations below add
  under 2,500 bytes to the two together. The config declares no
  `File length` key.
- **G11, the commit above (executed).**
  `git for-each-ref --format='%(refname)' --contains 5cfb10cd0` lists
  `refs/remotes/origin/release/next`.
- **G12, something that already does this (read).** `agentic deferrals`
  (`skills/verify/SKILL.md` *The answerer has to exist*) matches runner
  words in CI files and exits 0 whatever it matched. It reads no memo and
  gates nothing, so it is not extended.

## Scope

In:

1. **The cell's reader.** A module of its own, `lib/answerer.py`, answers
   one question: which opening of H1 a `Who must answer` cell holds, with
   its coordinate. Its cases stand in `tests/lib/test_answerer.py`.
2. **The arm's read.** `skills/verify/scripts/gate_records.py` reads the
   cell of each open row of a judged work item's memo through that module,
   and resolves each coordinate against the work item's records and the
   tree (S1 to S9, H2). Its module docstring names the read.
3. **The form's home.** `skills/implement/SKILL.md` *4. The closing memo
   holds only what the diff cannot show* states H1: the five openings, what
   each coordinate names, and that a closed row's second cell takes none.
4. **The template.** The placeholder of the second cell in
   `templates/records/sdd-gaps.md` names the openings by citing item 3's
   section, and stays a placeholder the memo's reader refuses.
5. **The cases on the reading's records.** Each of S1, S2 and S3 has a case
   whose input is a row of a record of G4, copied as the record holds it.
   S1 takes the row of Owlery's `1797363384`, `2a7d2e5c`, whose Item cell
   opens "That a failed run of a check of a workflow", with its cell as the
   record holds it. S2 takes the same row with `before the preflight:` put
   before the record's cell. S3 takes the row of Owlery's `1797573809`,
   `ad3300bd`, whose Item cell opens "S8 of `frame/design.md`", with
   `a person, Q1:` put before the record's cell and the record's Q1 row,
   and the open row of Owlery's `1797457420`, `a0eced7d`, with
   `a person, Q1:` before its cell in a work item that holds no
   `frame/questions.md`, as that record holds none. A passing case takes
   the rows of Owlery's `1797232018`, `502e1e89`, that name the owner by Q1
   and Q2, each spelt `a person, Q<n>:` before the record's cell, with the
   record's rows Q1 and Q2.
6. **The builder's texts.** `agents/crafter.md` *Order of work*, step 7,
   and the paragraph of `skills/implement/fix-pass.md` that opens "Where a
   cell gives the run of such a promise to the orchestrator" say which
   opening the builder writes: `a person, Q<n>` where a row of
   `frame/questions.md` names a person for the run, `a later act, phase
   <N>` where the phase's *Verified by* cell gives the run to a later act,
   `the broad run` for the suite, the repository-wide lint and the
   typecheck of contract rule 2, `the pull request checks` for a platform's
   cases that a workflow runs on the work item's own pull request, and
   `before the preflight` otherwise, followed by the party and the citation
   those texts give today.
7. **The orchestrator's texts.**
   `skills/implement/before-the-preflight.md` *Orchestrator: the runs on
   the real path* says that the rows the orchestrator closes are those
   spelt `before the preflight`, and that a row it cannot close takes
   another opening only with what that kind owes: a person's row of
   `frame/questions.md`, or a phase's *Verified by* cell that gives the run
   to a later act. `skills/code-review/gate-to-pull-request.md`
   *Orchestrator: from the preflight to the open pull request* names the
   rows by their openings where it says which rows `agentic unverified`
   prints are the orchestrator's to close, and its paragraph opening **The
   preflight is the orchestrator's, and it is not the broad gate.** says
   what the read refuses and what repairs each refusal: an unspelt cell is
   spelt, a row spelt `before the preflight` is closed by its run or
   respelt with what its kind owes, and a coordinate is corrected or its
   row of `frame/questions.md` written.
8. **The round's text.** `skills/code-review/SKILL.md` *A promise is read
   four ways* reads the promise's row by its opening: `before the
   preflight` where the cell gives the run to the orchestrator,
   `a person, Q<n>` to a person, `a later act, phase <N>` to a later act.
9. **The inspector's text.** `agents/inspector.md` *Order of work*, step 4:
   - an open row is read under the kind its cell spells, and the form's
     home is cited for the openings;
   - the facts the arm reads, which are whether each open row is spelt,
     whether one spelt `before the preflight` stands open and whether each
     coordinate resolves, join the facts the step already gives to the
     arm's exit code, with the step's present rule for an arm that read
     nothing of the work item;
   - the broad run's row is the row spelt `the broad run`, and the checks
     row the row spelt `the pull request checks`, whose path is the
     workflow file the inspector opens for the trigger and the platforms;
   - what each kind's cells must mean stays as the step states it, and a
     row spelt as a kind it is not is a `withheld` reason naming the row;
   - the sentences `## Removes` names go.
10. **The policy documents** (`## Rule changes`).
11. **This work item's own memo.** Its `gaps.md` is written in the openings
    of H1 from its first row, since the tree's arm reads it.

Out:

1. **Whether a row is truly of its kind.** Whether the row of
   `frame/questions.md` holds that item as the person's, whether the cell
   and the row name the same later act and party, whether the act could be
   taken before the pull request, whether a workflow runs those cases on
   that platform on the pull request's event, and a row that joins two
   items stay the inspector's, as the issue's second item says.
2. **A closed row.** Whether its second cell shows what closed it stays
   the inspector's, and the arm reads no closed row. 5 of the 26 grounds
   are of this kind (G3).
3. **`lib/gaps.py`, `agentic unverified`, `agentic pr-body` and
   `agentic settle`.** Each keeps its reading, its lines and its exit
   codes (S10, A3). A memo of a released work item is read at its settle,
   and a reader that refused a cell written before the openings would stop
   that settle.
4. **The pull request's check.** `skills/code-review/scripts/chain_check.py`
   and `.github/workflows/` are unchanged (G8).
5. **The `## Phases` table and `frame/questions.md`.** Their forms stay. A
   *Verified by* cell takes no spelling for a later act (A5).
6. **`skills/agent-contract/SKILL.md`.** Rule 2 names the hand-back's
   label, and item 6 gives the memo's row its opening.
7. **The memos of the work items already merged**, under
   `agentory/threads/` on the release branch. The arm does not judge them
   (S9), and their settle reads them as it does today.
8. **The reading.** `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`
   and its directory are a dated measurement and stay as they stand.

## User scenarios & acceptance *(mandatory)*

"The gate" below is `agentic gate --preflight --base <ref>` and
`agentic gate --base <ref>` alike, and the inspector's own run of the arm.
"Refused" means the arm prints one line for the row in the form H2 gives
and exits 1. Each row is about an open row of the `## Not verified` table
of a judged work item's `gaps.md`.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A cell in no spelling | Given an open row whose second cell opens with none of the five openings of H1, when the gate runs, then the row is refused, and the line names the five openings. The members: a cell of prose, as every memo written before this work holds; an opening in another case; an opening followed by a character other than a colon; `a person` or `a later act` or `the pull request checks` with no coordinate or one of another shape; an open row whose first word looks like `closed` and is not it, whose second cell is read as any open row's | a case of `tests/lib/test_answerer.py` for each member, and the case of *Scope* item 5 on the record of `2a7d2e5c` |
| S2. A row of none of the four kinds left open | Given an open row spelt `before the preflight`, then it is refused, and the line says the row closes before the preflight or takes the opening of its kind | the case of *Scope* item 5 on the record of `2a7d2e5c` |
| S3. A person's row whose coordinate does not resolve | Given an open row spelt `a person, Q<n>`, then it is refused, naming `Q<n>` and which member holds, where: the work item holds no `frame/questions.md`; the questions' table is one its reader refuses, or its header holds no `Who can answer` cell, as a record of an earlier release may; no row's `#` cell is `Q<n>`; or that row's `Who can answer` cell, trimmed, is not exactly `a person`. The row's `Status` cell is not read: whether an answer closes the item is a reading of meaning | the cases of *Scope* item 5 on the records of `ad3300bd` and `a0eced7d`, and one for each other member |
| S4. A later act's row whose coordinate does not resolve | Given an open row spelt `a later act, phase <N>`, then it is refused, naming the phase and which member holds, where: the work item holds no `frame/plan.md`; the plan holds no `## Phases` section, as a plan of the ladder's second rung holds none; the table is one its reader refuses; or it holds no phase `<N>` | a case of `tests/skills/test_gate_records.py` for each member |
| S5. A checks row whose coordinate does not resolve | Given an open row spelt `the pull request checks` with a path, then it is refused, naming the path, where no file stands at the path under the repository's top in the working tree: nothing stands there, a directory stands there, or the path leaves the repository | a case for each member |
| S6. A row that may stand | Given an open row spelt `the broad run`, or one of S3 to S5 whose coordinate resolves, with or without a colon and words after the opening, then the arm refuses nothing for it | the passing case of *Scope* item 5 on the record of `502e1e89`, and a case for each other opening |
| S7. What the read does not reach | Given a closed row with a second cell of any wording, the no-change block, or a work item with no `gaps.md`, then the read refuses nothing | a case for each |
| S8. Several rows | Given a memo with several rows that S1 to S5 refuse, then each has a line of its own, at its own line of the memo | a case |
| S9. A work item the gate does not judge | Given a memo, on the branch, of a work item the chain arm does not judge, whose open rows are prose, then the arm prints nothing for it | a case through the arm's entry point on a repository holding a judged work item beside a merged one |
| S10. A memo written before this work, at its other readers | Given a memo whose open rows hold prose in the second cell, when `agentic unverified`, `agentic pr-body` or `agentic settle` reads it, then each prints and exits as it does at the commit *Grounding* names | the existing cases of `tests/lib/test_gaps.py`, `tests/skills/test_unverified_check.py`, `tests/skills/test_pr_body.py` and `tests/skills/test_settle.py`, which pass with no edit of this work's |
| S11. A work item in flight | Given a work item built under an earlier release, whose memo holds an open row in prose, when its next gate runs under the release that carries this work, then S1 refuses each such row, and the orchestrator's step of *Scope* item 7 says how each is spelt. A repository runs the arm from the release it has installed, so nothing changes for it before that | the case of S1 on a record as it stands, and the text case of S13 |
| S12. The form states the openings | Given the tree, then `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* holds each opening of H1 as the module reads it, and `templates/records/sdd-gaps.md` cites that section | a case that reads both files in the tree and compares each opening with the module's |
| S13. The parties' texts | Given the tree, then the texts of *Scope* items 6 to 9 name the openings as H1 spells them, and `agents/inspector.md` holds none of the sentences `## Removes` names | cases of `tests/behaviour/test_the_inspector_inspects.py` and of the files `bin/agentic layout --check tests` places for the other texts |
| S14. Failure of the read itself | Given a reader that does not load, or a `frame/questions.md` that is no UTF-8 text, then the arm exits 1 and names it in one line, as it does for every record it cannot read | a case for each |

## User flow

The work changes no flow a user follows. The parties of a run write one
cell of the closing memo in an opening the form gives, and the gate they
already run refuses on it.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The second cell of an open row of `gaps.md` `## Not verified` opens with one of five openings, in lower case, with single spaces, after the blanks at the cell's ends are dropped. After the opening the cell ends, or a colon follows and then the writer's own words, which no script reads. **`a person, Q<n>`**: a person's item, where `Q<n>` is the letter `Q` and decimal digits, the `#` cell of the row of the work item's `frame/questions.md` that holds the item as that person's. **`a later act, phase <N>`**: a promise that an act after the pull request's merge first applies, where `<N>` is decimal digits, the number of the phase of `frame/plan.md` *Phases* whose *Verified by* cell gives the promise's run to that act. **`the broad run`**: the broad gate of contract rule 2, which the orchestrator's broad run answers. **`` the pull request checks, `<path>` ``**: a platform's cases that the checks of the work item's own pull request run, where `<path>` is the path, from the repository's top and in backticks, of the workflow file that runs them. **`before the preflight`**: a row of none of the four, which its answerer closes before the preflight. A closed row's second cell takes no opening | phase 2's texts, which name each opening; every party that writes or closes a row; `lib/answerer.py` and the arm; the inspector; a person who reads the row in the pull request body |
| H2 | Each refusal of the read is one line in the arm's present form, `<path>:<line>: <sentence>`, the path being the memo's from the repository's top and the line the row's. The arm exits 1 where it prints one, and its passing line for a work item stands only where no read refused anything of it. The gate's failure form quotes the arm's lines as it does today. The full text of a sentence is the build's, beyond what S1 to S5 say it names | the orchestrator, at the step of *Scope* item 7; the inspector, which quotes each line as a `withheld` reason; a person who types the command |

## Rule changes

- add
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  to: **An open row of `gaps.md` `## Not verified` says in its `Who must answer` cell which kind of row it is, in an opening the form gives, and the gate refuses an open row whose cell holds no opening, one spelt `before the preflight`, and one whose coordinate does not resolve.** Whether an open row may stand through the inspection turns on which of four kinds it is, and while the cell was prose only the inspector could read that, after the build and the rounds had ended: 26 of the 88 grounds its verdicts withheld on between `v0.60.0` and 2026-12-19 were rows of the memo (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`). `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* gives the openings. The records arm reads the cell of each open row through `lib/answerer.py`. `a person, Q<n>` resolves where the work item's `frame/questions.md` holds a row `Q<n>` whose `Who can answer` cell reads `a person`; `a later act, phase <N>` where the `## Phases` table of `frame/plan.md` holds phase `<N>`; and `the pull request checks` where a file stands at the path the cell names. The arm reads no closed row and no memo of a work item it does not judge, and `agentic unverified`, `agentic pr-body` and `agentic settle` do not read the opening, so a memo written before the openings meets a refusal only at the gate of a work item still in flight. Whether a row is truly of the kind its cell spells stays the inspector's.
    check: tests/lib/test_answerer.py tests/skills/test_gate_records.py
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: Whether an open row may stand through the inspection, whether a closed
  to: Whether an open row is truly of the kind its cell spells, whether a closed
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: `gaps.md` `## Not verified` through `lib/gaps.py`;
  to: `gaps.md` `## Not verified` through `lib/gaps.py`, and the opening of the `Who must answer` cell of each open row through `lib/answerer.py`, with the row of `frame/questions.md`, the phase or the file its coordinate names;
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: stays an open row, and a Status cell that is neither
  to: stays an open row, whose second cell is read as any open row's; a closed row's second cell is read for no opening; and a Status cell that is neither

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The inspector's read of whether a person's open row has its row of `frame/questions.md`: the sentence that opens "A row that names a person for whom no such row of" | `agents/inspector.md` *Order of work* | The arm reads it exactly (S3). The read caught the grounds `502e1e89` and `a0eced7d` of G4, each after the build and the rounds had ended |
| The words that let the broad run's row and the checks row be given "in any words": "in any words, the orchestrator named alone among them" and "in any words, `agentic pr-wait` among them" | `agents/inspector.md` *Order of work* | H1 gives each row one opening, and S1 refuses a row with none. Reading the kind from the cell's words is what gave one row two readings: ground `e736f58f` of G4 withheld on a checks row |
| The pin of the first sentence above, the string that opens "A row that names a person for whom no such row of" | `tests/behaviour/test_the_inspector_inspects.py#test_an_open_row_giving_a_run_to_the_pull_requests_checks_has_one_reading` | The pin held that a person's open row with no row of `frame/questions.md` does not clear. The cases of S3 hold it, on the records of `ad3300bd` and `a0eced7d` |
| The pin "the orchestrator named alone among them" | `tests/behaviour/test_the_inspector_inspects.py#test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` | The pin held that a row giving the broad gate to the orchestrator alone is the broad run's row. After the change that row is the one spelt `the broad run`: the case of S13 pins the step's sentence, and the case of S6 holds that the arm lets the row stand |

Framed 2026-12-20 by framer, before the build.
