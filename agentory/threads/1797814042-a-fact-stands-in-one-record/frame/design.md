# Design: a fact decided after the frame stands in one record, a leftover in one record, and a memo line a script reads is written by a command (#2065)

## Grounding

The tree as read at `7616bad68`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source and history goes to git, so H1 rewrites the frame in place. A mechanism stays only while what it caught outweighs its cost, so a command is built only for a line a withhold named (A11) |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **A judgment stands on a source document, and is written down with both** | A decision written in place keeps its grounds in a record (A5) |
| `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* | The rule item 1 of the issue changes; *Scope* item 1 |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the code and the forms, so each policy document changes through `## Rule changes`; the paragraph opening **A correction row is what the frame states.** is replaced (*Scope* item 2) |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* | The memo's form has one home; *Scope* items 7 and 11 |
| `skills/settle/rule-changes.md` *Rule changes* | The grammar of the operations; no two operations quote one text |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* and `## Removes` answer it |
| `agents/framer.md` *A new subject lives in a module of its own* | `agentic open-row` is a module of its own (A14); the new forms of `agentic close-row` join its module (A15) |
| `docs/running/what-a-script-gates.md` *The checks* | Each command has a row there: operations 12, 15, 18 and 19 |

- **G1, what produces the symptom (read).** Three rules write one fact
  twice: `skills/implement/decisions-after-the-frame.md` (a correction row
  beside a rewritten part); `skills/implement/SKILL.md` *4. The closing
  memo holds only what the diff cannot show* with
  `skills/implement/before-the-preflight.md` and
  `skills/implement/framing.md` (a memo row `a person, Q<n>` beside the row
  `Q<n>` of `frame/questions.md`); `skills/implement/agentic-route.md`
  *Under agentic* and `docs/running/the-run.md` *The run* (a row of
  *Judgments of the run* beside a row of `frame/questions.md`, and beside
  a close block's `deferred <home>`). They are what the issue asks to
  change.
- **G2, the withhold grounds on a line's form (executed).** `awk -F'\t'
  'NR>1{print $6"/"$7}'` over
  `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/kinds.tsv`
  printed `26 b/open-row` and `21 b/frame-cell`. Of the 21, 19 name a part
  disagreeing with a correction row; the other two name a *Phases* table
  that lost a cell separator and a Status cell left empty, each of which
  the records arm's `phases` and `status` reads now refuse at the
  preflight (`skills/verify/scripts/gate_records.py` docstring). Two of the
  26 name a memo row for the owner with no row of `frame/questions.md`.
  The prefix row's one ground names what the row said, not its form. No
  ground names a row of `frame/questions.md` or *Judgments of the run* by
  its form (read, `kinds.tsv`).
- **G3, the decision this overturns (read).** A4 of
  `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md`
  *Alternatives considered* rejected the rewrite in place; the owner's
  decision on #2064 takes it, on #2064's table of 2026-12-21. The cost A4
  named, a framer spawn per round, is gone: H1 gives the rewrite to the
  orchestrator's `Edit`, and the `PostToolUse` hook on `Edit` names the
  other places holding the replaced words (`docs/running/what-a-script-gates.md`
  *The checks*).
- **G4, the readers of a correction row (executed).**
  `git grep -n -P 'Which frame statement this corrects|agentic correct|correction\.py|correction file' -- . ':!agentory/threads'`
  printed lines only in `correction.py`, its registration, two comments of
  `close_blocks.py`, the template, the rule and policy texts and the tests
  *Scope* items 3, 4 and 13 name. No other script reads the row (read,
  `skills/implement/decisions-after-the-frame.md`).
- **G5, the settle (executed).** `grep -n -i 'questions\|open row'` over
  `skills/settle/scripts/settle.py` prints reads of the memo's open rows,
  which keep a directory, and no read of `frame/questions.md`; it reads
  every row of *Judgments of the run* alike and no correction opening.
- **G6, `pr.md` holds no leftover (read).** `skills/code-review/pr-first-part.md`
  *Orchestrator: the pull request body's first part*; `agentic pr-body`
  quotes each person's row of `frame/questions.md` and copies `gaps.md`.
- **G7, the lines the three readers read exactly (read).** The docstrings
  of `skills/verify/scripts/gate_records.py`, of
  `skills/code-review/scripts/chain_check.py` (its `records` arm) and of
  `skills/code-review/scripts/pr_body.py`; H5 lists them.
- **G8, the texts that state the facts (executed).**
  `git grep -n -i -e 'correction row' -e 'Which frame statement this corrects' -e 'agentic correct' -e 'correction file' -e 'correction\.py' -- ':!agentory' ':!docs/experiments'`
  and `git grep -n -P 'a person, Q' -- . ':!agentory/threads'` print the
  files *Scope* items 3, 7 and 13 and `## Rule changes` name. No `gaps.md`
  of the tree holds `a person, Q` (`git grep -n 'a person, Q' --
  'agentory/threads/*/gaps.md'` prints nothing).
- **G9, the checks of the tree (executed).** `agentory/config.json` holds
  no `File length` key. `.github/workflows/test.yml` runs `pytest` on
  `ubuntu-latest` and `windows-latest` (read).
- **G10, the operations parse (executed).** `rule_changes.py#parse`, run in
  a scratch clone at `7616bad68` over this file, returns the operations
  below with no error, and `settle.py#reading` finds each `from` in its
  section.

## Scope

**In.**

1. **The rule of a decision after the frame**, in
   `skills/implement/decisions-after-the-frame.md` *Orchestrator: a
   decision made after the frame is committed*, states H1. The paragraphs
   opening **A decision made after the frame is committed stands as a
   correction row** and **The orchestrator writes its row before it sends
   a decision** are rewritten to it, and every other sentence of the file
   that names a correction row or `agentic correct` states H1. The
   paragraphs opening **A name is not folded**, **A commit that changes a
   statement reaches every statement of the fact**, **A fold is a fresh
   framer's** and **A decision the framer rejects** keep their rules, in
   H1's words.
2. **The reading of the frame**, in `skills/implement/SKILL.md`: the
   paragraph opening **A correction row is what the frame states.** of
   *Document layout* gives way to H1's reading, and the paragraph before
   it, *The frame is judged before it is built to*, the follow-up bullet
   of *1. Read the documents that outrank the code first* and the
   phase-record paragraph of *3. The SDD file set* state the rewrite in
   place where they state a correction row.
3. **Every other text that states a correction row or `agentic correct`**
   (G8): `skills/implement/fold-and-reframe.md`,
   `skills/implement/frame-reading.md`, `skills/implement/framing.md`,
   `skills/implement/fix-pass.md`, `skills/implement/orchestration.md`,
   `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md`,
   `skills/code-review/gate-to-pull-request.md`,
   `skills/verify/orchestration.md`, `agents/crafter.md`, `agents/framer.md`,
   `agents/inspector.md`, `agents/proofer.md`,
   `templates/records/sdd-plan.md`, `README.md`, `README.ko.md`, and the two
   comments of `skills/implement/scripts/close_blocks.py`, which name the
   settle's reader alone. The policy documents change through operations 2
   and 4 to 12.
4. **`agentic correct` goes**: `skills/implement/scripts/correction.py`,
   its entry in `skills/implement/scripts/agentic.py#TOOLS`, and its cases.
5. **A leftover finding's home and an answer after the batch take no row
   of *Judgments of the run*** (H2): `docs/running/the-run.md` through
   operations 1 and 3, `skills/implement/agentic-route.md` *Under
   agentic*, and the template's placeholder for the section.
6. **This work item's own frame** follows H1 from its frame's commit (A18).
7. **A person's item leaves the memo** (H2): the opening `a person, Q<n>`
   goes from `lib/answerer.py`, its resolution from
   `skills/verify/scripts/gate_records.py`, and its statement from
   `skills/implement/SKILL.md`, `skills/implement/before-the-preflight.md`,
   `skills/implement/fix-pass.md`, `skills/code-review/SKILL.md`,
   `skills/code-review/orchestration.md`,
   `skills/code-review/gate-to-pull-request.md`, `agents/crafter.md`,
   `agents/inspector.md` step 4, `templates/setup/config.md` *What no key
   governs*, the cases of `tests/lib/test_answerer.py`,
   `tests/skills/test_gate_records.py`,
   `tests/behaviour/test_the_inspector_inspects.py`,
   `tests/text/test_the_memo_form_gives_the_answerer_openings.py` and a
   docstring of `tests/text/test_review_axes.py`, and the policy documents
   through operations 13 to 15.
8. **A run only a person can take, and a question whose default the build
   took, stand as a row of `frame/questions.md` alone**:
   `skills/implement/framing.md`, `skills/implement/before-the-preflight.md`
   and `agents/inspector.md` step 4 stop asking a memo row beside it.
9. **`agentic open-row`** (H3) is a new module,
   `skills/implement/scripts/open_row.py`.
10. **`agentic close-row` gains `--record` and `--taken-at`** (H4), in
    `skills/implement/scripts/close_row.py`.
11. **The memo's form names the commands and the kinds, and teaches no
    spelling**: `skills/implement/SKILL.md` *4. The closing memo holds
    only what the diff cannot show*, `skills/implement/before-the-preflight.md`,
    `skills/implement/fix-pass.md`, `agents/crafter.md`, `agents/inspector.md`,
    `templates/records/sdd-gaps.md`, and the policy documents through
    operations 16 to 19.
12. **`skills/implement/scripts/agentic.py#TOOLS`** registers
    `agentic open-row`, and `agentic --help` describes it in one line.
13. **Each case that pins a sentence this work rewrites** pins the new
    sentence (contract rule 14), and a case that pins only a removed
    sentence goes, as `## Removes` names it. The test files G8's first
    search prints are `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`,
    `tests/behaviour/test_the_inspector_inspects.py`,
    `tests/skills/test_agentic.py`, `tests/skills/test_correction.py`,
    `tests/skills/test_run_path.py`,
    `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py`,
    `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py`,
    `tests/text/test_a_fix_of_a_symptom_names_its_producer.py`,
    `tests/text/test_a_frame_names_what_the_build_fills.py`,
    `tests/text/test_a_moved_rule_leaves_its_definition.py`,
    `tests/text/test_a_rule_reaches_the_copies_it_names.py`,
    `tests/text/test_review_axes.py`,
    `tests/text/test_the_person_is_told_where_each_issue_stands.py` and
    `tests/text/test_the_rules_have_one_owner.py`, and the build adds
    `tests/behaviour/test_waiver_decided_at_start.py`, which pins the
    sentence of *Under agentic* that item 5 rewrites. A docstring that names an
    earlier work item's correction row as a case's source states that work
    item's history and stays.

**Out.**

1. **The inspector's withhold grounds, the broad run's evidence and the fix
   of a `should`** are #2066's, #2067's and #2068's.
2. **A line no withhold named by its form keeps its writer** (A11, A12): a
   Status cell of `## Phases`, a row of *Judgments of the run* (the prefix,
   stop and restart rows among them), a row of `frame/questions.md`,
   `routing.md`, the frame's mark and `## Rule changes`, a round record, a
   block of `inspection.md` and a quote line of `pr.md`. H5 lists each with
   its writer.
3. **A frame's `## Rule changes` `to` and its document** stay two
   statements: the settle reads the operation and the records arm compares
   the two (A22).
4. **The issue's *Done when* item 3** is the owner's later act
   (`frame/plan.md` *Phases*, row 3).
5. **A row that keeps a correction the person gave**, the reading of the
   frame at the spawn and every other row of *Judgments of the run* that no
   frame statement holds stay rows.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A decision after the frame is written in place | Given a decision the orchestrator makes after the frame's commit that leaves no design choice open, when it commits it, then each frame file states the new fact wherever it stated the old one, no row of *Judgments of the run* corrects the frame, and the commit's body names the decision's source record and the document judged against (H1) | A case reading `skills/implement/decisions-after-the-frame.md` and `skills/implement/SKILL.md` *Document layout*; the orchestrator's decisions on this work item (`frame/plan.md` *Phases*, row 1) |
| S2. `agentic correct` is gone | `agentic --help` lists no `correct`, and `agentic correct <item> <file>` exits 2 | A case of `tests/skills/test_agentic.py`; the tree's `bin/agentic` |
| S3. Each reader reads the frame at HEAD | The crafter's, proofer's, inspector's and framer's definitions read no correction row before the frame | Cases reading `agents/*.md` and `skills/implement/SKILL.md` |
| S4. A fold rewrites in place | A framer answering a decision rewrites in place each statement its answer changes, the orchestrator leaves no row uncommitted for it, and a rejected decision stands as a row of *Judgments of the run* | A case reading `skills/implement/fold-and-reframe.md` and `skills/implement/decisions-after-the-frame.md` |
| S5. A plan of an earlier release | Given a plan in flight holding correction rows, the orchestrator of this release rewrites in place each statement a row corrects before its next spawn, and leaves the rows | A case reading `skills/implement/decisions-after-the-frame.md` |
| S6. A leftover finding's home | A finding moved out of the run has its home and party in its close block alone | A case reading `docs/running/the-run.md` *The run* and `templates/records/sdd-plan.md` |
| S7. An answer after the batch | A question after the batch is one row of `frame/questions.md` with its default, and no row of *Judgments of the run* | A case reading `skills/implement/agentic-route.md` *Under agentic* |
| S8. A memo row naming a person | An open memo row whose cell opens `a person, Q1`, or `a person` alone, is refused by the records arm as holding no opening; closed `` recorded in `frame/questions.md` ``, it passes | Cases of `tests/lib/test_answerer.py` and `tests/skills/test_gate_records.py`; `frame/plan.md` *Phases*, row 2 |
| S9. `agentic open-row` writes each kind | Each kind of H3 with a coordinate that resolves gives one open row whose cell opens as `lib/answerer.py` spells it, which the records arm passes with no hand-written line | Cases of `tests/skills/test_open_row.py`, read back through `gate_records.py` |
| S10. `agentic open-row` refuses | A phase the plan does not hold, a workflow file that does not stand, a text an open row's text holds or that holds an open row's text, a line break, a path of this machine, or a memo its reader refuses: exit 1, the memo as it stood | Cases of `tests/skills/test_open_row.py` |
| S11. A memo begun by the command | With no `gaps.md`, the memo is written from `templates/records/sdd-gaps.md` with the row in place of the placeholder; `--nothing` on a memo with no row writes the no-change block | Cases of `tests/skills/test_open_row.py` |
| S12. A row closed on a record or a past run | `--record <path>` closes `` recorded in `<path>` ``, and a path outside the work item, the memo or no file is refused; `--taken-at <commit>` closes `` ran `<command>` at `<commit>` `` with nothing run, and a commit HEAD does not descend from is refused | Cases of `tests/skills/test_close_row.py` |
| S13. Interruption | A command stopped while it writes leaves the memo's old text or its new text whole | A case of each command's test file |
| S14. Older builds | A session on an earlier release writes the memo's lines by hand, which each reader reads alike; a memo of an earlier release holding `a person, Q<n>` is refused as S8 states and closed as H2 states | Cases of `tests/skills/test_gate_records.py`; `frame/plan.md` *Operational impact* |

## User flow

The work changes no flow a user follows. It changes what the orchestrator,
the builder and the framer write and run between the frame and the pull
request.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The frame after its commit.** The frame's statement is `frame/design.md`, `frame/plan.md`, `frame/questions.md` and each keep file as HEAD holds them. A decision made after the frame's commit, of the kinds `skills/implement/decisions-after-the-frame.md` lists, is written by rewriting in place, with `Edit`, each statement of the frame that states its fact, in every section of every frame file: by the orchestrator where it leaves no design choice open, by a fresh framer's fold where it does. No row of *Judgments of the run* opens with `Which frame statement this corrects:`, and no reader reads a row as correcting the frame. The search of the paragraph opening **A commit that changes a statement reaches every statement of the fact** runs before the rewrite's commit, whose body holds its account, the decision as made, the record it came from (a finding as `round-<N>#<n>`, a phase record, a verdict, an issue comment's address, or the owner's words with their date where no record holds them) and the document judged against. A decision between approaches is also a row of *Alternatives considered* with its reason. A row of *Judgments of the run* stands only for a judgment no frame statement holds. Two frame statements that disagree after a rewrite are a defect of the frame, found as a finding located in its file. The orchestrator hands a decision to a framer in the spawn prompt with its coordinates and leaves no row uncommitted for it. A section dated to the commit the framer read keeps its date | the crafter, the proofer, the inspector, a framer spawned for a fold, the settling session; phases 2 and 3 |
| H2 | **Each leftover's one record.** A claim a run or a later act answers is an open row of `gaps.md` `## Not verified`, its cell opening `a later act, phase <N>`, `the broad run`, `` the pull request checks, `<path>` `` or `before the preflight`. What a person answers, a question, an act left for the person or a run only a person can take, is a row of `frame/questions.md` whose `Who can answer` reads `a person`, with no memo row beside it. A finding moved out of the run is its close block, `deferred <home>` with an `answer:` naming the party. No row of *Judgments of the run* names the home of a finding moved out of the run or answers a question after the batch, and `pr.md` holds no leftover. A memo cell opening `a person, Q<n>` or `a person` holds no opening, and the orchestrator closes such a row `` recorded in `frame/questions.md` `` | the records arm, `agentic pr-body`, the settle, the inspector, the orchestrator and the builder; phase 3 |
| H3 | **`agentic open-row`.** `agentic open-row <item> --row <text> --answer later-act --phase <N> [--words <text>]`, and the same with `--answer broad-run`, `--answer pr-checks --workflow <path>` or `--answer before-preflight`; and `agentic open-row <item> --nothing [--why <text>]`. It writes in `## Not verified` one row whose Item cell is the text and whose second cell is the opening as `lib/answerer.py` spells the kind, its coordinate filled in, alone or followed by a colon, a space and the words; a pipe is written as a backslash before it. With no `gaps.md` it writes the memo from `templates/records/sdd-gaps.md`, the row in place of the placeholder; a no-change block gives way to the table. `--nothing` writes the no-change block, with `why:` where given, and refuses a section holding a row. It refuses at exit 1, writing nothing: a phase `## Phases` does not hold once, as `run_path.py`'s reader reads it; a workflow path where no file stands; a text an open row's Item cell holds, or one that holds an open row's Item cell, since `agentic close-row` then finds no row by its text alone; a line break, or a path of this machine as `lib/machine_paths.py` reads one; a memo its reader refuses; and a row the reader does not return as written. Exit 2 on refused arguments or an unreadable or unwritable file. It replaces the memo whole through a file beside it, and makes no commit | the builder and the orchestrator; phase 3's texts and cases |
| H4 | **`agentic close-row`'s two new forms.** `agentic close-row <item> --row <text> --record <path>` runs nothing and writes the row's `closed` mark and `` recorded in `<path>` ``, refusing at exit 1 a path that leaves the work item's directory, names the memo or names no file, as `lib/closed_row.py` reads one. `agentic close-row <item> --row <text> --taken-at <commit> -- <command> [<argument> ...]` runs nothing and writes `` ran `<command>` at `<commit>` ``, the words joined as the run form joins them, refusing at exit 1 a commit HEAD does not descend from (`git merge-base --is-ancestor`) and a command the cell cannot hold. Each takes `--words <text>` for the words after the colon and refuses what the run form refuses of the row and its cell before its run; the run form's refusals of the tree and the working tree do not bear, since nothing runs. The run form is as it stands | the orchestrator; phase 3's texts and cases |
| H5 | **The lines the three readers read exactly, and their writers** (the issue's item 3), in the table below. Each form's home states its line's writer | the orchestrator, phase 3's builder, the inspector reading *Done when* item 2 |

| Line | Read exactly by | Written by |
|---|---|---|
| `## Not verified`: heading, header row, no-change block | the records arm (`lib/gaps.py`); `agentic unverified`; the settle | `agentic open-row` |
| An open memo row's opening and coordinate | the records arm (`lib/answerer.py`) | `agentic open-row` |
| A closed memo row's mark and opening | the records arm (`lib/closed_row.py`) | `agentic close-row` |
| A Status cell, and the other cells of `## Phases` | the records arm and `agentic path` (`run_path.py`) | the builder, and the framer and H1's rewrite for the others (*Out* item 2) |
| `trail/phases/phase-N.md`, by its presence | the records arm | the builder |
| `routing.md`'s `Implementation` row | the records arm | the orchestrator (*Out* item 2) |
| An operation of `## Rule changes`, and its `to` in its document | the records arm; the chain check | the framer, and the build (*Out* items 2 and 3) |
| A round record's blocks, headings and reference lines | the chain check's records arm (`lib/fields.py`) | the proofer (*Out* item 2) |
| A close block | the chain check's records arm | `agentic close` |
| `inspection.md`'s `confirms:` line | the chain check's records arm | the inspector (*Out* items 1 and 2) |
| A quote line of `pr.md` | `agentic pr-body` | the orchestrator (*Out* item 2) |
| The prefix, stop and restart rows of *Judgments of the run* | `agentic pr-body` (`lib/body_quotes.py`); `agentic close` (`lib/chain_stop.py`) | the orchestrator (*Out* item 2) |
| A row of `frame/questions.md` | `agentic pr-body` and `agentic path` (`lib/questions.py`) | the framer and the orchestrator (*Out* item 2) |
| `trail/gate.md`'s run blocks | the chain check; `agentic pr-body` | `agentic gate` |

## Rule changes

- change
  file: docs/running/the-run.md
  section: The run
  from: The row the orchestrator writes in `frame/plan.md` *Judgments of the run* names the home and the party:
  to: The finding's close block names the home on its `verdict:` line and
    the party on its `answer:` line, and no other record of the work item
    restates either:
- change
  file: docs/running/the-run.md
  section: The run
  from: it stands as a correction row of `frame/plan.md` *Judgments of the run*, or it goes into the code, and it is never deferred to the pull request body.
  to: the orchestrator writes it into the frame in place, as
    `skills/implement/decisions-after-the-frame.md` *Orchestrator: a
    decision made after the frame is committed* states, or it goes into the
    code, and it is never deferred to the pull request body.
- change
  file: docs/running/the-run.md
  section: The run
  from: The decisions this section leaves to the orchestrator, to go on past the third round or to stop, a regression's route, a leftover's home, and a correction of the frame after the frame was committed, are judgments and not sequences, and `skills/core/SKILL.md` *A judgment stands on a source document, and is written down with both* asks that each be written where the next session reads it.
  to: The decisions this section leaves to the orchestrator, to go on past
    the third round or to stop and a regression's route, are judgments and
    not sequences, and `skills/core/SKILL.md` *A judgment stands on a
    source document, and is written down with both* asks that each be
    written where the next session reads it. A decision that changes the
    frame after its commit is written into the frame itself, and a
    leftover's home into its finding's close block, so neither takes a row
    here: a fact written into two records is a pair a later reader finds
    disagreeing, as 47 of the 88 grounds the inspector withheld on between
    `v0.60.0` and 2026-12-19 did (#2064).
- remove
  file: docs/running/the-run.md
  section: The run
  from: `agentic correct` writes a correction row from a file the orchestrator gives it, and it reads that file, the parts of the frame the file names and git; of the table it reads the `Judgment` cell of each row, to refuse a row the table already holds, and the four cells of each row it placed, to confirm that the reader returns them as written, and it judges no row (#2049).
- change
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  from: A decision made later in the run stands as a correction row that the orchestrator writes.
  to: A decision made later in the run is written into the frame in place,
    and git keeps the text it replaced.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: A scope a spawn gives beyond the plan's row reaches the plan as a correction row of *Judgments of the run* and in the phase's row of *Phases*, before that spawn
  to: A scope a spawn gives beyond the plan's row reaches the plan in the
    phase's row of *Phases*, rewritten in place before that spawn
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: a judgment it makes in the run, to go on or stop, to route a regression, to file a leftover, to correct the frame after it is committed, would reach the next session only through a spawn prompt or memory, so it writes each as one row of the plan's table, which the settle reads (`docs/running/the-run.md` *The run*).
  to: a judgment it makes in the run, to go on or stop or to route a
    regression, would reach the next session only through a spawn prompt
    or memory, so it writes each as one row of the plan's table, which the
    settle reads (`docs/running/the-run.md` *The run*). A correction of the
    frame is written into the frame, and a leftover's home into its
    finding's close block.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: **A decision made after the frame is committed stands as a correction row of `frame/plan.md` *Judgments of the run*, which each reader of the frame reads as what the frame states, and only a part of the frame a script or a human output reads is rewritten in place.** Those parts are listed where the row's form is. A rewrite of every sentence that stated the fact took a framer spawn of three to six minutes after each round, and seven of the eighteen folds read for #1939 changed no part a script reads. The orchestrator places the row through `agentic correct`, which places no row that names `## Rule changes`, `## Removes`, `## Phases`, `## Operational impact` or `frame/questions.md` while that part stands as the commit it is compared with holds it. The row and the rewrite were two acts of one hand with nothing between them: of the 21 grounds the inspector withheld on for a part of the frame between `v0.60.0` and 2026-12-19 (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`), 10 were a row that named the part while the part stood as it had before the row (#2049). The framer judges what the work should be, so a decision whose words admit more than one design reaches it, and so does a unit a fix needs that no frame sentence names; its answer stands as the rows it adds. No row answers a statement the build contradicts only in a name, an argument or a coordinate of the code: the phase record's line on the departure, or a close block's `answer:` after a fix pass, holds it. The row's form, what sends a decision to a framer and the order are `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*, how a row is read is `skills/implement/SKILL.md` *Document layout*,
  to: **A decision made after the frame is committed is written into the
    frame in place, and git keeps the text it replaced.** The orchestrator,
    or a framer where the decision leaves a design choice open, rewrites
    each statement of the decision's fact in every frame file, and no row
    of `frame/plan.md` *Judgments of the run* states it again. Between
    `v0.60.0` and 2026-12-19, 21 of the 88 grounds the inspector withheld
    on were a part of the frame that disagreed with a correction row beside
    it (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`).
    0.64.0 then refused a row while a part it named stood unrewritten
    (#2049), and of the 12 Owlery work items the inspector had judged after
    `v0.64.0` was published, read on 2026-12-21, 8 still took two verdicts
    or more (#2064): a fact
    written once has no second statement to disagree with. The framer
    judges what the work should be, so a decision whose words admit more
    than one design reaches it, and so does a unit a fix needs that no
    frame sentence names. No rewrite answers a statement the build
    contradicts only in a name, an argument or a coordinate of the code:
    the phase record's line on the departure, or a close block's `answer:`
    after a fix pass, holds it. Who rewrites, what sends a decision to a
    framer and the order are `skills/implement/decisions-after-the-frame.md`
    *Orchestrator: a decision made after the frame is committed*, how the
    frame is read is `skills/implement/SKILL.md` *Document layout*,
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: A framer that answers a decision rewrites no sentence outside the parts of the frame a script reads, and its hand-back names the frame statements its answer corrects, which the orchestrator's correction row then names (`skills/implement/fold-and-reframe.md`, #1939).
  to: A framer that answers a decision rewrites in place each statement of
    the frame its answer changes, and its hand-back names each by
    coordinate (`skills/implement/fold-and-reframe.md`).
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: Whether an open row is truly of the kind its cell spells, whether a closed row's second cell says more than its run or its record showed, and whether a correction row and a part of the frame agree are judgments of meaning, and stay the inspector's.
  to: Whether an open row is truly of the kind its cell spells, and whether
    a closed row's second cell says more than its run or its record showed,
    are judgments of meaning, and stay the inspector's.
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: a `frame gap` to the frame, which the orchestrator answers with a correction row unless a framer's answer is owed,
  to: a `frame gap` to the frame, which the orchestrator rewrites in place
    unless a framer's answer is owed,
- remove
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | `agentic correct` (`skills/implement/scripts/correction.py`) | the orchestrator, for each decision made after the frame is committed, once it has rewritten the parts of the frame that state the decision's fact and before it commits | the correction file it is given, in the item grammar of `skills/settle/rule-changes.md` *Rule changes*; each `corrects` line's path against the work item's directory and, for `frame/design.md` and `frame/plan.md`, its heading against the file's level-2 headings; each part a line names among `## Rule changes`, `## Removes`, `## Phases`, `## Operational impact` and `frame/questions.md`, in the working tree against the copy git holds at HEAD or at the commit `--since` names; the table of *Judgments of the run* through the settle's reader | refuses at exit 1, writing nothing, a file or a `corrects` line its grammar refuses, a path or a heading the work item does not hold, a named part that stands as the commit holds it, a plan whose table the reader does not read, a row the table already holds, and a row whose cells the reader does not return as written; names as not compared a part whose file the commit does not hold or git does not answer for, and places the row | whether a part no line names states the fact, whether the row names each statement the decision corrects, and whether a rewritten part says what the row says: the orchestrator as it writes, and the inspector at step 4 of `agents/inspector.md` *Order of work* |
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: Whether an open row may stand through the inspection turns on which of four kinds it is,
  to: Whether an open row may stand through the inspection turns on its
    kind,
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: `a person, Q<n>` resolves where the work item's `frame/questions.md` holds a row `Q<n>` whose `Who can answer` cell reads `a person`; `a later act, phase <N>` where the `## Phases` table of `frame/plan.md` holds phase `<N>`; and `the pull request checks` where a file stands at the path the cell names.
  to: `a later act, phase <N>` resolves where the `## Phases` table of
    `frame/plan.md` holds phase `<N>`, and `the pull request checks` where a
    file stands at the path the cell names. A person's item stands in
    `frame/questions.md` alone, so no open row of the memo names a person,
    and the gate refuses a cell that opens `a person` as one that holds
    none of the openings.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: with the row of `frame/questions.md`, the phase or the file its coordinate names,
  to: with the phase or the file its coordinate names,
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* gives the openings. The records arm reads the cell of each open row through `lib/answerer.py`.
  to: `agentic open-row` writes the opening from the kind and the
    coordinate it is given, and refuses a coordinate that does not resolve,
    and `skills/implement/SKILL.md` *4. The closing memo holds only what
    the diff cannot show* gives the kinds. The records arm reads the cell
    of each open row through `lib/answerer.py`.
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: The records arm reads the cell of each closed row through `lib/closed_row.py`.
  to: `agentic close-row` writes each opening: from the run it takes, from
    the commit it is given for a run taken before, or from the record it
    is given. The records arm reads the cell of each closed row through
    `lib/closed_row.py`.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: It writes the row's `closed` mark and the opening `` ran `<command>` at `<commit>` `` from what it ran and read
  to: It writes the row's `closed` mark and the opening
    `` ran `<command>` at `<commit>` `` from what it ran and read. Under `--taken-at` it runs
    nothing and writes that opening with the commit it is given, refusing a
    commit HEAD does not descend from; under `--record` it runs nothing and
    writes the opening `` recorded in `<path>` ``, refusing a path that
    leaves the work item's directory, names the memo or names no file
- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | `agentic open-row` (`skills/implement/scripts/open_row.py`) | the
    builder, when it decides not to run something, and the orchestrator,
    before the preflight | the memo through `lib/gaps.py`; the openings as
    `lib/answerer.py` spells them; for `a later act, phase <N>`, the
    `## Phases` table through the reader of `agentic path`; for
    `the pull request checks`, the file the path names under the
    repository's top |
    refuses at exit 1, writing nothing, a coordinate that does not resolve,
    a text an open row's Item cell holds or that holds an open row's Item
    cell, a text or words holding a line break or a path of this machine, a memo its reader refuses, and a
    row the reader does not return as written; writes the memo from
    `templates/records/sdd-gaps.md` where none stands | whether the row's
    kind is the item's: the inspector |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| `agentic correct`, the command that places a correction row | `skills/implement/scripts/correction.py` | No correction row is placed (H1), and G4 shows no other reader of one |
| The `correct` entry of the tools' table | `skills/implement/scripts/agentic.py#TOOLS` | The command it registers is gone; S2's case holds its absence from `agentic --help` |
| The command's cases | `tests/skills/test_correction.py` | They held the placement and refusal of a row no rule asks for any more; S2's case holds the absence |
| The `--help` line's case | `tests/skills/test_agentic.py#test_the_correct_line_names_what_it_refuses` | The same; the `("correct", ...)` member of the tools' list case goes with it |
| The `agentic correct` entry | `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py#READERS` | The command is gone, so it reads no root |
| The `agentic correct` row | `docs/running/what-a-script-gates.md` *The checks* | Operation 12 |
| The paragraph opening **A correction row is what the frame states.** | `skills/implement/SKILL.md` *Document layout* | H1's reading of the frame stands in its place (*Scope* item 2) |
| The paragraphs opening **A decision made after the frame is committed stands as a correction row** and **The orchestrator writes its row before it sends a decision** | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* | Rewritten in place to H1 (*Scope* item 1); the refusal of `agentic correct`, which they taught, goes with the command |
| The correction row's opening, the home of a finding moved out of the run and the answer after the batch in the placeholder of *Judgments of the run* | `templates/records/sdd-plan.md` *Judgments of the run* | No row takes them (H1, H2); the home of a leftover that holds no close block stays in the placeholder |
| The case that pins the placement through `agentic correct` | `tests/text/test_the_rules_have_one_owner.py#test_a_correction_row_is_placed_by_agentic_correct_after_the_rewrite` | The rule is gone; S1's case pins H1's sentences |
| The case that pins the template's correction opening | `tests/text/test_the_rules_have_one_owner.py#test_the_plan_template_gives_the_correction_rows_opening` | The opening is gone; the template's prefix opening stays pinned by the cases of `lib/body_quotes.py` |
| The case that pins the fold's row becoming a correction row | `tests/text/test_the_rules_have_one_owner.py#test_the_row_sent_to_a_framer_becomes_the_correction_row_once_it_agrees` | The orchestrator leaves no row for a fold (H1); S4's case pins the spawn prompt's coordinates |
| The census member "41 a correction row is what the frame states" | `tests/text/test_the_rules_have_one_owner.py` *the census of owners* | Its rule is gone; S3's case holds the reading that replaces it |
| The assertion of the correction opening in the template | `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py#test_the_plan_template_gives_the_kept_correction_its_opening` | The case is narrowed: the kept correction's opening stays asserted, and the correction row's opening is gone from the template |
| The rule that a leftover finding's home is a row of *Judgments of the run* | `docs/running/the-run.md` *The run* | Operation 1; the close block holds the home and the party (H2) |
| The rule that an answer after the batch is a row of *Judgments of the run* beside its row of `frame/questions.md` | `skills/implement/agentic-route.md` *Under agentic* | The row of `frame/questions.md` holds the question and its default alone (H2) |
| The opening `a person, Q<n>` and its hole `Q<n>` | `lib/answerer.py#PERSON` | A person's item stands in `frame/questions.md` alone (H2) |
| The resolution of `a person, Q<n>` against `frame/questions.md` | `skills/verify/scripts/gate_records.py#Coordinates.person` | No opening names a row of `frame/questions.md`; the sentences it refused with (`PERSON_NAMES` to `NOT_A_PERSON`) go with it |
| The case of a row whose `Q1` a measurement answers | `tests/skills/test_gate_records.py#Test_answerers.test_refuses_the_row_of_ad3300bd_whose_q1_a_measurement_answers` | The resolution is gone; S8's case holds the refusal of the opening |
| The case of a row whose questions hold no `Q1` | `tests/skills/test_gate_records.py#Test_answerers.test_refuses_the_row_of_a0eced7d_whose_questions_hold_no_q1` | The same |
| The case of the rows spelt by their questions | `tests/skills/test_gate_records.py#Test_answerers.test_accepts_the_rows_of_502e1e89_spelt_by_their_questions` | The same: those rows are refused under H2, and S8's case holds it |
| The case of each person row that does not resolve | `tests/skills/test_gate_records.py#Test_answerers.test_refuses_each_person_row_whose_question_does_not_resolve` | The same |
| The case of a questions file that is no UTF-8 text | `tests/skills/test_gate_records.py#Test_answerers.test_refuses_a_questions_file_that_is_no_utf8_text` | The arm reads no `frame/questions.md` any more |
| The members of `a person, Q<n>` among the accepted openings | `tests/lib/test_answerer.py#Test_read.test_accepts_each_opening_with_its_coordinate` | The case is narrowed to the openings that stay; S8's members of `tests/lib/test_answerer.py#Test_read.test_refuses_a_cell_that_opens_with_no_opening` hold the refusal |
| The rule sentences that teach the memo's openings for a writer to spell | `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* | `agentic open-row` and `agentic close-row` write them (H3, H4); the section names the kinds and the commands, and `lib/answerer.py` and `lib/closed_row.py` hold the spellings |
| The sentence that lets the orchestrator write an opening by hand, the one opening "It writes an opening by hand in two cases only" | `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* | `agentic close-row --record` and `--taken-at` (H4) |
| The pins of the openings' spellings in the rule text | `tests/text/test_the_memo_form_gives_the_answerer_openings.py` | Rewritten to pin the kinds and the command the section names; the spellings stay pinned where the reader holds them, in `tests/lib/test_answerer.py` |

The work adds `agentic open-row` and two forms of `agentic close-row`,
which stand on the 26 memo grounds of G2 and the issue's item 4. In
return it removes `agentic correct` and its refusal, the resolution of a
person's memo row, and the rule sentences that taught each spelling to its
writer, as the rows above name. What `agentic correct` caught is 10 of
the 21 grounds at the most, the count `docs/running/the-agent-set.md`
*What each party writes, and when* gives for it (#2049), and #2064's
reading after `v0.64.0` shows no fall in the rate it aimed at (G3).

Framed 2026-12-21 by framer, before the build.
