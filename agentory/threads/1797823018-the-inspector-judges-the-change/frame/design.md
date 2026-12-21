# Design: the inspector withholds on the change, a record of the run is a note, and the preflight takes the form it read (#2066)

## Grounding

The tree as read at `671b0812e`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A step of `agents/inspector.md` stays only where what it caught outweighs its cost (G2, G3); the preflight's new read is weighed against the inspector's read it replaces (`## Removes`) |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | The four invariants stay as written: the inspector still clears every pull request, reads a records-only fix and a small pass's closes (*Scope* item 4), and reads the gate's record (*Out* item 1) |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Each agent judges its own target** | It names the inspector's target; *Scope* item 7 rewrites that clause |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the code and the forms, so each policy document changes through `## Rule changes` |
| `skills/settle/rule-changes.md` *Rule changes* | The grammar of the operations; no document they name has a `.ko.md` edition in `docs/README.md` |
| `agents/framer.md` *A new subject lives in a module of its own* | The records arm's new read joins the arm's module (A8) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* and `## Removes` answer it |

- **G1, what produces the withholds (read).** `agents/inspector.md` step 4
  makes a `withheld` reason of: a sentence of an outgoing record (parts of
  the frame, the rows of `frame/questions.md`, a keep file,
  `changelog.md`, `user-flow.md`, the rows of `gaps.md` `## Not verified`,
  the prefix row) that HEAD or the issue contradicts; each line the
  records arm prints; a frame that departs from the issue; two frame
  statements that disagree; a `user-flow.md` the frame owes and HEAD lacks;
  an open or closed memo row by its kind; a declared crafter's missing
  phase record and missing frame; and the route's rows against the diff.
  These are what the issue asks to change.
- **G2, the catch record (executed).** `awk -F'\t' 'NR>1{print $6"\t"$7}'`
  over `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/kinds.tsv`,
  sorted and counted, printed kind `a` 9 (`test-unpinned` 2, `test-race`
  2, `shipped-text` 2, `code` 1, `test-side-effect` 1, `test-never-red`
  1), kind `b` 62 (`open-row` 26, `frame-cell` 21, `record-sentence` 4,
  `missing-record` 4, `departure` 4, `close` 2, `route` 1), and kind `c`
  17. Each of the 9 stands on a read H1 keeps: a `seen red` re-run, a case
  read by `skills/code-review/when-a-case-acts.md`, the clone's listing,
  the residue of a removal, and a text of the diff the code contradicts
  (read, the `ground` column).
- **G3, what #2065 already made impossible (read).**
  `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md`
  G2: 19 of the 21 `frame-cell` grounds named a cell beside a correction
  row, which #2065 removed, and the records arm refuses the other two. The
  openings of the memo's rows are written by `agentic open-row` and
  `agentic close-row` and read by the records arm. Of the 4
  `record-sentence` grounds, two name `changelog.md` (Owlery 1797457423
  and 1797542342), one a round record and one the prefix row's `Grounds`
  cell (read, `kinds.tsv`). The one `route` ground names a crafter route
  with no frame (Owlery 1797310251), and none names a route the diff
  outgrew.
- **G4, `changelog.md` ships (read).** `docs/releasing/branch-and-release.md`
  *The changelog entries arrive as fragments, and the release note is built
  from them at the tag*: `.github/scripts/publish_release_note.py` writes
  each fragment into the release note.
- **G5, where the records arm runs (read and executed).**
  `skills/verify/scripts/broad_gate.py`'s docstring runs
  `gate_records.py` in the preflight and the broad run. The inspector runs
  it too because a repair of the records alone reaches the inspector with
  no gate before it (`skills/verify/scripts/gate_records.py` docstring):
  the paragraph opening **Commit `inspection.md`; a verdict other than
  `cleared` opens no pull request** of
  `skills/code-review/gate-to-pull-request.md` spawns the inspector again
  after `agentic pr-body --records` and a commit, with no preflight.
  `grep -n gate_records skills/code-review/scripts/chain_check.py .github/workflows/*.yml`
  printed nothing (executed), so no check of the pull request runs the arm.
- **G6, a crafter route with no frame has no reader but the inspector
  (read).** The `gate_records.py` docstring's `record` read needs a
  `## Phases` table, and a work item with no `frame/plan.md` or no
  `## Phases` is not read for that part. `skills/implement/agentic-route.md`
  *Under agentic*, the row *`crafter` building with no frame*, says the
  combination does not stand and cites step 4. `lib/routing.py` reads the
  `Implementation` row exactly, and `skills/code-review/scripts/run_path.py#_plan`
  reads the `## Phases` table.
- **G7, a Status cell of another shape (read).**
  `docs/running/what-a-script-gates.md` *The checks*, the records arm's
  row: a Status cell that is neither empty, a commit nor `deferred #N`
  decides nothing.
- **G8, `## User flow` has no spelling (read).**
  `templates/records/sdd-design.md` `## User flow` asks for prose, and the
  `pr_body.py` docstring says it reads no `## User flow` of the frame.
- **G9, no script reads `inspection.md`'s tables (executed).**
  `git grep -n 'Claims re-run\|The outgoing records' -- '*.py' ':!tests'`
  printed nothing, and `grep -n '##\|outgoing\|Claims'` over
  `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py`
  printed nothing. `skills/code-review/scripts/pr_body.py` copies no
  `inspection.md` (read).
- **G10, the texts that state a removed ground (executed).** At
  `671b0812e`:
  `git grep -n -i 'outgoing record' -- skills agents docs templates lib README.md README.ko.md ':!docs/experiments'`
  printed lines of `agents/inspector.md`, `docs/forms/the-inspection.md`,
  `docs/running/the-agent-set.md` and `templates/records/sdd-inspection.md`;
  `git grep -n -F -e "inspector's own run" -e 'inspector runs it too' -e "stay the inspector's" -e "stays the inspector's" -- skills agents docs templates lib ':!docs/experiments'`
  printed lines of `docs/running/the-broad-gate.md` (operations 2 and 5),
  `docs/running/what-a-script-gates.md` (operation 6) and
  `gate_records.py` (*Scope* item 8); and
  `git grep -n -P 'inspector\.md`(\s+\*Order of work\*)?,?\s+step\s+4|step\s+4\s+of\s+`agents/inspector\.md' -- . ':!agentory/threads' ':!docs/experiments'`
  printed the files *Scope* items 9, 10 and 12 name. Each printed line is
  named there or in `## Rule changes`.
- **G11, the checks of the tree (read).** `agentory/config.json` holds
  `Broad gate` and `Fast checks`, and no `File length` key; its
  `Document token ceiling` is a report of `agentic fold`
  (`skills/settle/scripts/fold_check.py` docstring), never a failure.
  `.github/workflows/test.yml` runs the suite on `ubuntu-latest` and
  `windows-latest`.
- **G12, the operations parse (executed).** `rule_changes.py#parse`, run in
  a scratch clone at `671b0812e` over this file
  (`python3 -I <scratch>/test_tmp_ops.py <clone> <design>`, `<scratch>` the
  framer's scratch directory, `<clone>` the clone and `<design>` a copy of
  this file), returns each operation below with no error, and
  `settle.py#reading` finds each `from` in its section.

## Scope

**In.**

1. **The grounds of a withhold** are H1, stated once as a rule of
   `agents/inspector.md` *Rules*, and every other sentence of the file
   that names a ground cites it. The frontmatter's `description` and
   *Job* say the inspector judges the change against the issue and the
   tree.
2. **Step 2 reads the change**: the issue body, the diff outside the work
   item's directory, `changelog.md`, the rows of `routing.md` (`Review` and
   `Implementation`, which the route's note reads), `user-flow.md` where it stands, and another record only for the claims
   step 3 samples and the fixes step 4 reads (H1, the sentence on what
   the inspector opens).
3. **Step 3 keeps its reads**, each of which H1 (b) cites.
4. **Step 4 is the change against the issue** (H5): each decision and
   *Done when* item of the issue read against the diff, the diff's text
   read against the code, and `changelog.md` read against HEAD and the
   issue. It keeps its reading of a fix no round read, a records-only fix
   and a small pass's closes, with the `confirms:` lines, as the core's
   row *No fix that no round reads* gives them. A records-only fix that
   does not do what its finding asked is a note, except in `changelog.md`;
   a change the finding asked outside the records and did not get stays a
   reason.
5. **The rules *`cleared` is earned by the audit* and *The inspection
   covers HEAD, and a re-run audits what came after*** read H1's grounds:
   the re-run runs no records arm, reads the sentences the second command
   adds or rewrites in `changelog.md`, and reads each reason against HEAD
   alone.
6. **`templates/records/sdd-inspection.md`** takes H2's sections.
7. **`skills/core/SKILL.md`**, the paragraph opening **Each agent judges
   its own target**: the inspector judges whether the change holds against
   the issue and the tree, in place of whether every party's account
   agrees with them.
8. **The records arm refuses a crafter route with no frame** (H4), in
   `skills/verify/scripts/gate_records.py`, and its docstring drops the
   inspector's own run of the arm.
9. **The preflight before each spawn of the inspector** (H3) is stated
   once, in `skills/code-review/gate-to-pull-request.md` *Orchestrator:
   from the preflight to the open pull request*, and every paragraph of
   that file and of `skills/code-review/merge-of-the-base.md` that spawns
   the inspector cites it. `skills/implement/agentic-route.md` *Under
   agentic*, the row *`crafter` building with no frame*, names the records
   arm's refusal in place of step 4.
10. **Every other text that states a ground H1 drops**, re-pointed to H1 or
    rid of the ground: `agents/proofer.md` (the nit sentence),
    `agents/crafter.md` (the inspector that reads the row),
    `skills/code-review/orchestration.md` (the nit sentence and the
    drawing's paragraph), `skills/code-review/gate-to-pull-request.md`
    (the open rows the inspector judges, and the note a verdict carries),
    `skills/commit-pr-convention/SKILL.md` (the prefix row),
    `skills/implement/agentic-route.md` (a route its inspector withholds
    on), `skills/implement/before-the-preflight.md`,
    `skills/implement/fix-pass.md`, `skills/implement/frame-reading.md`
    (the orchestrator reads whether the frame states a departure the
    inspector names), `skills/implement/framing.md` (the inspector that
    clears past a later act's row), `skills/implement/orchestration.md`
    (*Why this way* read against the diff), `skills/implement/SKILL.md`
    (the `user-flow.md` row of *3. The SDD file set*, the closed row's
    reader, the reader of an open row's kind and of a phase record), the
    `lib/routing.py` docstring, the comment of `evals/scripts/rule_cases.py`
    that cites step 4 with the grader it generates, and, beyond what G10's
    searches print, `agents/crafter.md` *Job* (a drawing repaired after a
    `withheld` verdict), `docs/layout/the-record-layout.md` (the records
    the inspector reads), the `agentic close-row`, `agentic open-row` and
    `chain_check.py` rows of `docs/running/what-a-script-gates.md`, the
    sentence of `docs/forms/the-inspection.md` on the body the inspector
    reads, and the `skills/code-review/scripts/pr_body.py` docstring on
    who judges a drawing owed.
11. **The policy documents** change through the operations of
    `## Rule changes`.
12. **The cases.** Each case that pins a sentence this work rewrites pins
    the new sentence (contract rule 14), and a case that pins only a
    removed behaviour goes, as `## Removes` names it. The test files G10's
    searches print are `tests/behaviour/test_the_inspector_inspects.py`,
    `tests/behaviour/test_waiver_decided_at_start.py`,
    `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`,
    `tests/text/test_a_moved_rule_leaves_its_definition.py`,
    `tests/text/test_review_axes.py`, `tests/evals/test_rule_cases.py`
    (the `record-sentence` case) and a docstring of
    `tests/skills/test_chain_check.py`; `tests/skills/test_gate_records.py`
    takes S4's cases, and the build adds
    `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py`,
    which pins the sentence on a spawn of the inspector that H3 rewrites.
13. **`README.md` and `README.ko.md`**: the inspector's row of the agent
    table, and the paragraph on the broad gate and the verdict, say the
    inspector reads the change against the issue and the tree.

**Out.**

1. **The broad run and its record** are #2067's: step 5, the readings of
   `skills/verify/one-run-of-two.md` and `skills/verify/failing-on-base.md`,
   the core's row *No inspection without the broad run*, and the
   *Judgments of the run* row of a merge that
   `skills/code-review/merge-of-the-base.md` has the inspector read.
2. **The fix of a `should`** is #2068's. Step 4's confirmation of a small
   pass stays as it reads.
3. **The memo's forms and commands** are #2065's. This work adds no
   command and no form a party writes by hand.
4. **The rounds' reading of the records** stays:
   `agents/proofer.md` *A round reads the records a later step acts on, for
   what their reader will do with them* keeps its test, and only its
   sentence on the inspector changes (*Scope* item 10).
5. **`user-flow.md`'s absence** moves to no script (A14).
6. **The issue's *Done when* item 2** is the owner's later act
   (`frame/plan.md` *Phases*, row 2).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. The grounds | `agents/inspector.md` names H1's grounds once, in *Rules*, and no step makes a reason of a record of the work item other than `changelog.md` (Done when 1) | A case reading `agents/inspector.md` in the tree |
| S2. A record of the run is a note | A sentence of a record the inspector opened that HEAD or the issue contradicts, outside H1, is a row of `## Notes`, and the verdict does not depend on it; the inspector opens no record to look for one but `user-flow.md` (H1) | A case reading `agents/inspector.md` and `templates/records/sdd-inspection.md` |
| S3. No arm in the audit | `agents/inspector.md` names no `gate_records.py` and no records arm; each spawn of the inspector follows an exit 0 of the preflight at the audited commit, the spawn after a repair of the records alone among them (H3) | Cases reading `agents/inspector.md` and `skills/code-review/gate-to-pull-request.md` |
| S4. A crafter route with no frame | Given `Implementation` `crafter`, a work item with no `frame/design.md`, no `frame/plan.md`, no `## Phases`, or a table with no phase row is refused by `agentic gate --preflight` at exit 1 on one line naming the row and what is missing; `the session`, no `Implementation` row, or a crafter route with a frame of one phase row gives no such line; an unreadable `routing.md` or plan is refused as the arm refuses one now | Cases of `tests/skills/test_gate_records.py`; a run of `bin/agentic gate --preflight` in a scratch clone (`frame/plan.md` *Phases*, row 1) |
| S5. The change departs | A *Done when* item the diff does not deliver, or a decision it departs from, is a reason naming the item and the diff's coordinate; the orchestrator, and not the inspector, reads whether the frame states the departure | Cases reading `agents/inspector.md` and `skills/implement/frame-reading.md` |
| S6. The release note | A sentence of `changelog.md` that HEAD or the issue contradicts is a reason, at a first run and at a re-run | A case reading `agents/inspector.md` |
| S7. The invariants hold | The core's table is unchanged; step 4 still reads a records-only fix, a fix no round read and a small pass's closes, and writes `confirms:` lines; step 5 is unchanged | A case reading `skills/core/SKILL.md` and `agents/inspector.md` |
| S8. Older builds | An `inspection.md` of an earlier release, holding `## The outgoing records` and its blocks, is read by the check as before, and the next run writes H2's sections and appends its block; a work item in flight with a crafter route and no frame is refused at its next preflight | `tests/behaviour/test_the_inspector_inspects.py`'s case that reads every committed inspection; S4's cases |
| S9. A failed preflight | Where the preflight before a spawn exits non-zero, no inspector is spawned until the repair's commit passes it | A case reading `skills/code-review/gate-to-pull-request.md` |
| S10. No text states a dropped ground | No text outside the work items' records says the inspector withholds on a record's form, runs the records arm, or reads the outgoing records | The searches of `frame/plan.md` *Phases*, row 2 |

## User flow

The work changes no flow a user follows. It changes what the inspector
withholds on and what the preflight refuses, between the last round and the
pull request.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The grounds of a withhold**, stated as the rule of `agents/inspector.md` *Rules* whose lead is **A withhold names the change, and a record of the run is a note.** A `withheld` reason names one of these, and nothing else is one. (a) **The change against the issue**: a *Done when* item the diff outside the work item's directory does not deliver, or a decision of the issue body it departs from, named by the issue's item and the diff's coordinate. (b) **A defect of the code or its tests that no round named**: a claim step 3 re-runs that does not hold; a case that acts before its state or writes a path into the tree, as step 3 reads them; a removal of `## Removes` or of `changelog.md` of which a unit or a sentence still stands; a sentence of the diff outside the work item's directory, in a document, a definition, a docstring or a message, that the code at HEAD contradicts; and a fix no round read whose change does not hold, as step 4 reads it. (c) **The release note**: a sentence of `changelog.md` that HEAD or the issue body contradicts. (d) **The gate's record, the base and the original**, as *Job* and step 5 read them. Where HEAD and the issue body cannot decide (a), the verdict is `undecided` with the question. Every other record of the work item only describes the run, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, a keep file, `routing.md`, a phase record, a round record, `gaps.md` and `user-flow.md` among them, and is no ground: a sentence of one that the inspector opened for its audit and that HEAD or the issue body contradicts is a row of `## Notes` (H2), and the verdict does not depend on it. The inspector opens no record to look for a note, except `user-flow.md` where it stands, which the builder draws after the last round and no round reads | phase 2's builder, who writes it as a rule of `agents/inspector.md` *Rules* and cites it from the other texts *Scope* item 10 names; the orchestrator; #2067 and #2068 |
| H2 | **`inspection.md`'s sections.** `## Claims re-run`, as it stands; `## The change against the issue`, a table `\| Item of the issue \| Read against \| Result \|`, one row for each decision and *Done when* item; `## Notes`, a table `\| Record \| What HEAD or the issue gives \|`, one row for each note, or the line `No note.` in place of the table. The verdict block and its lines are unchanged | the inspector; the orchestrator, which reads the notes; the cases of S2 and S8; no script (G9) |
| H3 | **The preflight before each spawn.** Every spawn of the inspector, the first and each one again, follows an exit 0 of `agentic gate --preflight --base <base>` run at the commit the spawn audits; where the preflight already exited 0 at that commit, it is not run again | the orchestrator; phase 2, whose inspector runs no arm; #2067 |
| H4 | **The records arm's read of a crafter route.** Where `routing.md`'s `Implementation` row reads `crafter` as `lib/routing.py` reads it, the arm refuses a work item where `frame/design.md` does not stand, `frame/plan.md` does not stand, the plan holds no `## Phases` section, or its table holds no phase row as `run_path.py#_plan` reads it. The refusal is one line in the arm's form, `<path>: <sentence>`, the path the work item's `routing.md` from the repository's top, the sentence naming the `Implementation` row and what is missing. A table the reader refuses stays the `phases` read's refusal, and any other `Implementation` answer, or none, decides nothing | the orchestrator at the preflight and the broad run; phase 2's texts |
| H5 | **The steps keep their numbers.** Steps 1 to 7 of `agents/inspector.md` *Order of work* keep their numbers; step 3 keeps its lead **A claim against the fact.**, step 5 its lead **Read the gate's record.**, and step 4's lead becomes **The change against the issue.** | phase 2's texts and every case that slices the definition by a lead; #2067, which cites step 5 |

## Rule changes

- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: and an operation of `## Rule changes` that the settle's dry run would still write.
  to: an operation of `## Rule changes` that the settle's dry run would
    still write; and, under an `Implementation` row reading `crafter`, a
    work item that holds no frame: no `frame/design.md`, no
    `frame/plan.md`, or a plan whose `## Phases` table holds no phase row.
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: are judgments of meaning, and stay the inspector's.
  to: are judgments of meaning on records that only describe the run, and
    no verdict is withheld on them: the inspector withholds on the change
    alone (#2066).
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: The inspector also runs the arm itself, at the commit it audits (`agents/inspector.md` *Order of work*, step 4): a repair of the records made after the gate's run reaches the inspector with no gate before it, and the arm's exit code answers there what the inspector would otherwise derive by reading.
  to: The orchestrator runs the preflight at the commit each spawn of the
    inspector audits, the spawn after a repair of the records alone among
    them, so the arm has read the records before every audit, and the
    inspector runs no arm itself.
- remove
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: Whether a row is truly of the kind its cell spells stays the inspector's.
- remove
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: Whether the cell says more than its run or its record showed stays the inspector's.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | `skills/verify/scripts/gate_records.py`, as an arm of `agentic gate` and as the inspector's own run of it | the preflight and the broad run; the inspector's audit, at step 4 of `agents/inspector.md` *Order of work* |
  to: | `skills/verify/scripts/gate_records.py`, as an arm of `agentic gate` | the preflight, before each spawn of the inspector, and the broad run |
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the `Implementation` row of `routing.md`; each operation of `## Rule changes` against its document,
  to: the `Implementation` row of `routing.md`, with the presence of
    `frame/design.md` and `frame/plan.md` under a `crafter` row; each
    operation of `## Rule changes` against its document,
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | the judgments of meaning `docs/running/the-broad-gate.md` *What the gate runs* names: the inspector |
  to: | none: the judgments of meaning `docs/running/the-broad-gate.md` *What the gate runs* names are on records that only describe the run, and no verdict is withheld on them |
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: **It checks a claim against the fact, and the records that leave the work item against the tree and the issue.** The acts are `agents/inspector.md` step 3's and step 4's, and this section names none of them, so the list has one home. Each act is one row of `## Claims re-run` or `## The outgoing records` in `inspection.md`. It does not re-judge the design or the code's quality.
  to: **It checks a claim against the fact, and the change against the
    issue and the tree.** The acts are `agents/inspector.md` step 3's and
    step 4's, and this section names none of them, so the list has one
    home. Each act is one row of `## Claims re-run` or
    `## The change against the issue` in `inspection.md`, and a record of
    the run that HEAD contradicts is a row of `## Notes`. It does not
    re-judge the design or the code's quality.
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: the claims re-run and the outgoing records compared, in tables for people,
  to: the claims re-run, the change read against the issue and the notes,
    in tables for people,
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: **The inspector compares with the tree and the issue only the records that leave the work item, and an inspection after an earlier verdict reads that verdict's reasons and what changed since.** Those records are the ones step 4 of `agents/inspector.md` lists: the parts of the frame a script or a human output reads, `changelog.md`, `user-flow.md` and the rows of `gaps.md` `## Not verified`. Every other record sentence is a claim that tells the inspector what to re-run, and it compares none of them with another or with HEAD. Over two repositories' history to 2026-12-10, 166 of 246 withheld verdicts named a difference in the records that no change outside them followed, and 27 named a defect outside the records that no round had found, each found by a re-run, by the issue's *Done when* or by a run's result (#1925).
  to: **The inspector withholds on the change alone, and an inspection
    after an earlier verdict reads that verdict's reasons and what changed
    since.** The grounds are the rule of `agents/inspector.md` *Rules*
    that opens **A withhold names the change**: the diff against the
    issue and its *Done when*, a defect of the code or its tests that no
    round named, the release note's fragment `changelog.md`, and the
    gate's record. A record that only describes the run is no ground: a
    sentence of one that the inspector read and that HEAD contradicts is
    a note, and the verdict does not depend on it. Of the 88 grounds the
    inspector withheld on between `v0.60.0` and 2026-12-19, 62 named a
    record or a step of the process and 9 a defect of the code or its
    tests that no round had named
    (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`),
    and a withhold costs a fix, a broad run and a second inspection
    (#2064, #2066).
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: Whether five stories agree is a judgment, so a disagreement it does not see is missed.
  to: Whether the change delivers an item of the issue is a judgment, so a
    departure it does not see is missed. A record of the run written after
    the last round is read by no round, so a wrong one reaches the merge
    unless the inspector opened it and named it as a note.
- change
  file: docs/running/the-run.md
  section: The run
  from: the inspector withholds on a frame that departs from the issue (`agents/inspector.md` step 4), so no verdict clears it.
  to: the inspector withholds on a change that departs from the issue
    (`agents/inspector.md` step 4), so no verdict clears it.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: The inspector reads it against the tree and the issue and withholds where they disagree or where the frame owes it and it is missing. So the party that drew is not the party that checks, as with every other record a builder writes.
  to: The orchestrator obtains it before the inspector runs, and the
    inspector reads it against the tree and the issue and names a step
    they contradict as a note, since the drawing describes the change to
    the person and ships nowhere. So the party that drew is not the party
    that reads it.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: the inspector's in `inspection.md` *The outgoing records*.
  to: the inspector's in `inspection.md` *The change against the issue*.
- change
  file: docs/method/aicd.md
  section: What AICD is
  from: Last, the inspector reads every party's record against the issue and the tree at one commit and writes its verdict.
  to: Last, the inspector reads the change against the issue and the tree
    at one commit and writes its verdict.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: whether the row's kind is the item's: the inspector |
  to: whether the row's kind is the item's: none, since the memo only
    describes the run and no verdict is withheld on it |
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: gives the fix to it; whether the parties agree: the inspector; what a named unread line meant
  to: gives the fix to it; what a named unread line meant
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: The inspector reads no body: the records the copy holds are what it audits, and in the run of one release three verdicts were withheld on a hand copy of a row's cell (#1888).
  to: The inspector reads no body, and in the run of one release three
    verdicts were withheld on a hand copy of a row's cell (#1888).
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: The frame's files and the keep files are read by the builder, the round, the inspector, `agentic pr-body`, `agentic path` and the settle,
  to: The frame's files and the keep files are read by the builder, the
    round, `agentic pr-body`, `agentic path` and the settle,
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: later step acts on**; the framer that answers a later decision reads the rest.
  to: later step acts on**, and the inspector opens `## Removes` of
    `frame/design.md` only for the removals it confirms; the framer that
    answers a later decision reads the rest.
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: resumes the run, the round and the inspector, for each departure from the frame, each choice taken from a `left to the build` row, what the next phase needs and each claim that a case was seen red.
  to: resumes the run and the round, for each departure from the frame,
    each choice taken from a `left to the build` row, what the next phase
    needs and each claim that a case was seen red; the inspector opens it
    only for the claims it samples.
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: fix pass, the next round, `chain_check.py`, `agentic pr-body` and the inspector, for its `aicd` blocks, each finding's grounds and paste-ready fix, and the rows of `## Nits`, `## Not judged` and `## Probes`.
  to: fix pass, the next round, `chain_check.py` and `agentic pr-body`, for
    its `aicd` blocks, each finding's grounds and paste-ready fix, and the
    rows of `## Nits`, `## Not judged` and `## Probes`; the inspector opens
    it only for the closes it confirms.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The outgoing records as grounds: the list and the reading of the frame's parts, the rows of `frame/questions.md`, a keep file, the prefix row and the rows of `gaps.md` `## Not verified` by kind | `agents/inspector.md` *Order of work*, step 4 | H1: each is a record that only describes the run, a note where the inspector opened it. G3: the forms these grounds named are command-written or refused by the records arm |
| The inspector's run of the records arm, and its reading of the arm's silence | `agents/inspector.md` *Order of work*, step 4, and the rule *The inspection covers HEAD, and a re-run audits what came after* | H3: the preflight before each spawn runs the arm at the audited commit |
| The withhold on a crafter route with no frame | `agents/inspector.md` *Order of work*, step 4 | H4, in the records arm. The preflight's new read is the mechanism this work adds, and this step is what it takes out |
| The withhold on a declared crafter's phase whose Status cell is in another shape and has no record | `agents/inspector.md` *Order of work*, step 4 | Nothing: the arm's `record` read holds the commit shape, and another shape decides nothing (G7) |
| The withhold on a frame that departs from the issue, on two frame statements that disagree, and the paragraph on a name no fold answers | `agents/inspector.md` *Order of work*, step 4 | H1 (a) for the change's departure; the orchestrator reads the frame's part in it (*Scope* item 10); the rounds read the frame |
| The withhold on `user-flow.md` missing or drawing what HEAD contradicts | `agents/inspector.md` *Order of work*, step 4 | The orchestrator's step obtains it; a drawn step HEAD contradicts is a note (A14) |
| The withhold on the route's rows against the diff | `agents/inspector.md` *Order of work*, step 4 | A note; no ground of G2 named a route the diff outgrew (G3) |
| The reading of an operation's `to` against the code | `agents/inspector.md` *Order of work*, step 4 | H1 (b): the build writes each `to` into its document, so the diff's text read against the code reads it |
| Step 2's reading of the outgoing records whole | `agents/inspector.md` *Order of work*, step 2 | *Scope* item 2 |
| `## The outgoing records` | `templates/records/sdd-inspection.md` | H2 |
| The four sentences of `docs/running/the-broad-gate.md` and the row of `docs/running/what-a-script-gates.md` that give the inspector the arm and the meaning of a memo row | `docs/running/the-broad-gate.md` *What the gate runs*; `docs/running/what-a-script-gates.md` *The checks* | `## Rule changes` |
| The sentence that the inspector runs the arm at the commit it audits | `skills/verify/scripts/gate_records.py`, its docstring | H3 |
| The clause that whether an open row may stand is the inspector's judgment at step 4, and that step 4 reads the broad run's row | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* | H1: the memo's rows are records of the run; step 5 reads the gate's record whatever the memo says |
| The clause naming the inspector as the reader of a `before the preflight` row | `agents/crafter.md` *Order of work* | The orchestrator, which the same sentence names, is its reader |
| The clause that step 4 reads the prefix row and withholds on a prefix the change does not bear out | `skills/commit-pr-convention/SKILL.md` *Commit messages* | H1: the row only describes the run |
| The clause that the inspector clears past a later act's row where the cell and the row agree | `skills/implement/framing.md` *Rules* | H1: the memo's rows are records of the run |
| The clause that the inspector reads *Why this way* against the diff | `skills/implement/orchestration.md` *What the answer writes* | A note (A19) |
| The clause that the inspector reads a closed row's cell for what its run showed | `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* | H1: a closed row is a record of the run |
| The clause that the inspector reads the `Implementation` row at step 4 | `lib/routing.py#parse`, its docstring | H4: the records arm is the row's reader |
| `test_step_4_compares_only_the_outgoing_records`, `test_step_2_reads_the_outgoing_records_whole_and_others_for_claims` | `tests/behaviour/test_the_inspector_inspects.py#TestDefinition` | The list of the outgoing records and step 2's reading of them go; S1's and S2's cases hold step 4's grounds and step 2's reads |
| `test_step_4_reads_the_routes_rows_against_the_diff` | the same | The route's withhold goes; S2's case holds the note |
| `test_step_4_reads_the_frame_as_head_holds_it`, `test_step_4_gives_no_reason_for_a_name_no_fold_answers` | the same | The frame's grounds go; S1's case holds that no step makes a reason of the frame |
| `test_step_4_names_a_frame_that_departs_from_the_issue_as_such` | the same | Narrowed to the change's departure, S5's cases, and the orchestrator's reading of the frame in `skills/implement/frame-reading.md` |
| `test_step_4_withholds_where_the_drawing_the_frame_owes_is_missing_or_false` | the same | The withhold goes; S2's case holds the note; `test_the_orchestration_has_the_builder_draw_the_flow_before_the_inspector` keeps the orchestrator's step |
| `test_step_4_reads_the_rows_of_the_runs_on_the_real_path`, `test_step_4_clears_an_open_row_of_a_promise_a_later_act_first_applies`, `test_step_4_reads_an_open_row_under_the_kind_its_cell_spells`, `test_step_4_reads_past_the_opening_the_arm_read_of_a_closed_row` | the same | The memo rows' grounds go; the records arm's cases in `tests/skills/test_gate_records.py` keep the openings and coordinates |
| The definition's half of `test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` and `test_an_open_row_giving_a_run_to_the_pull_requests_checks_has_one_reading` | the same | Narrowed to the texts that keep the rows' readings, `skills/implement/before-the-preflight.md` and `skills/code-review/gate-to-pull-request.md` |
| `test_step_4_withholds_where_a_declared_crafter_left_no_phase_record` | the same | The withhold goes (G7) |
| `test_step_4_withholds_where_a_declared_crafter_has_no_frame` | the same | S4's cases in `tests/skills/test_gate_records.py`, which hold the refusal at the preflight |
| `test_the_title_prefix_row_is_read_as_a_record_that_leaves` | the same | The prefix row's ground goes |
| `test_a_re_run_runs_the_records_arm_as_step_4_does`, `test_step_4_runs_the_records_arm_and_compares_none_of_its_facts` | the same | S3's cases hold the preflight before each spawn and no arm in the audit |
| `test_step_4_reads_a_rule_change_against_the_code` | the same | S1's case holds H1 (b), the diff's text read against the code |
| The records' half of `test_a_run_after_a_verdict_reads_what_the_repair_wrote_in_the_records` | the same | Narrowed to `changelog.md`, S6's case |
| `## The outgoing records` in `test_the_template_carries_the_tables_sections_and_verdict_block` | `tests/behaviour/test_the_inspector_inspects.py#TestTemplate` | H2's sections |

Framed 2026-12-21 by framer, before the build.
