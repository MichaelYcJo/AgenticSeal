# Design: the gate refuses the part of two record faults that a script reads exactly (#2042)

## Grounding

The tree as read at `4512b5580`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script refuses only on an exit code, a parser's result or a line in a spelling its form gives, and decides nothing on a line that looks like a form's and is not one. This bounds *Scope* items 1 and 2, and it is the ground of A2 to A6 of `frame/plan.md` *Alternatives considered* |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Judgment is spent where meaning is the question** | A script that answers "these differ" where the meaning is the same is the worst result. A2 of `frame/plan.md` *Alternatives considered* is rejected on it |
| `skills/implement/SKILL.md` *Document layout*, the row of `docs/` | A build is not finished while an `add` or `change` operation's `to` does not stand in the policy root, nor while the text or the section a `remove` takes out still stands there. S7 holds this rule as it is written |
| `skills/settle/rule-changes.md` *Rule changes* | The settle's dry run compares `from` and `to` with runs of whitespace collapsed. S7 reads an operation by that reading and by no second one |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* | `## Not verified` has one shape, and a memo outside it is refused and never read as zero rows. A row whose first word looks like `closed` and is not it counts open. S1 and S2 stand on both |
| `skills/implement/SKILL.md` *3. The SDD file set*, the paragraph opening **`plan.md`'s Phases table is the task list** | A Status cell is empty, holds the commit that closed the phase, or reads `deferred #N`. S5 and S6 read those three states and no other |
| `agents/inspector.md` *Order of work*, step 4 | Which open row of `gaps.md` may stand, what closed a row, and whether a correction row and a part of the frame agree are read for what the cells mean, never for their spelling. *Scope*, *Out* item 2 leaves them there |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and what the arm reads, and `## Removes` states what leaves |

The facts below were read or run on 2026-12-20. `<scratch>` is the framer's
scratch directory, `<root>` this repository and `<owlery>` the clone of
Owlery on the framer's machine. A probe ran from a `git clone --no-local`
of `<root>` under `<scratch>`, wrote under `<scratch>` alone, and ran no
check of the repository's.

- **G1, what produces the symptom (read).** The issue reports withholds as
  a cost. Each of the 47 grounds is a record that the party keeping it left
  in a state the inspector then read, and no step before the spawn reads
  the facts S1 to S7 name. The arms of `agentic gate --preflight` are the
  chain check under `--inspecting` and the mode check
  (`skills/verify/scripts/broad_gate.py`, its module docstring). The chain
  check reads no `gaps.md`, no `## Phases` table and no operation against
  its document: its docstring lists its arms, and of `## Rule changes` it
  reads whether the section parses and its `check:` lines.
  `agentic pr-body --records`, which runs before the preflight's commit,
  copies the lines of `gaps.md` and parses none
  (`skills/code-review/scripts/pr_body.py`). The producer is what the issue
  asks to change.
- **G2, the reading's list (executed).** A copy of
  `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py`
  ran as `python3 <scratch>/reading/test_tmp_probe.py <root> <owlery>`. It
  wrote 200 verdict rows, the reading's 188 and those committed since. 176
  of their `target:` commits resolve, 115 of them `cleared` and 61
  `withheld`. 24 targets of this repository's do not resolve: their
  branches were squashed and no ref holds them.
  `kinds.tsv` of that directory sorts 26 grounds as `open-row` and 21 as
  `frame-cell`, which are the issue's 47.
- **G3, the memo (executed).** A probe read `gaps.md` at each resolving
  target through the memo's reader in `lib/gaps.py`. The reader refuses the
  memo at one target, Owlery's work item `1797363383`, at the commit its
  `cleared` verdict names: two rows of three cells. It refuses none at a
  `withheld` target. So no ground of the 26 is a memo its reader refuses.
- **G4, the open rows (executed).** The same probe printed the `Who must
  answer` cell of each of the 130 open rows at the `cleared` targets. They
  are prose: "the orchestrator, at the broad run (contract rule 2)", "the
  owner, by the run Q1 of `frame/questions.md` states", "the settle after
  the release that carries this work". No form gives a spelling that tells
  one of the four kinds of `agents/inspector.md` step 4 from a row of none.
- **G5, the `## Phases` table (executed).** The probe read each plan's
  table through `lib/tables.py` under the header `agentic path` finds. The
  reader refuses the table at three `withheld` targets, one of them the
  ground `bff8bbe4` of Owlery's `1797234242`, and at two `cleared` targets,
  this repository's `1797320443` and Owlery's `1797232020`.
- **G6, the Status cell and the phase record (executed).** At the target of
  ground `dd24fcfd`, Owlery's `1797542348`, `trail/phases/phase-1.md`
  stands and phase 1's Status cell is empty. At the target of verdict
  `402765c4`, Owlery's `1797310251`, phase 1's Status cell names a commit
  and no phase record stands; the reading sorts that ground as
  `missing-record`, outside the 47. Neither state stands at a `cleared`
  target.
- **G7, the operations (executed).** A probe parsed each design's
  `## Rule changes` through `skills/settle/scripts/rule_changes.py` and
  read each operation against its document at the target as the settle's
  dry run reads it. Of 173 targets with a design, an operation reads as not
  written at 15 `withheld` and 15 `cleared` targets. 12 of the 15
  `cleared` targets belong to work items numbered `179723…`, whose
  designs' operations no build wrote into the policy root. The other three
  are two work items: at Owlery's `1797642904` the document holds the
  `to`'s paragraph without the `check:` line the `to` ends with, so the
  settle would write the paragraph a second time. The `withheld` targets
  hold the grounds `11e1c187`, the eight operations its reason names, and
  `642b134d`, both `to` lines its reason names.
- **G8, a correction row that names a part a script reads (executed).** A
  probe took each row whose `Judgment` cell opens `Which frame statement
  this corrects:` and names `*Phases*`, `*Operational impact*`,
  `## Removes` or `## Rule changes`, and compared that section, the Status
  cells left out, with the file's first commit. The section stands
  unchanged at 14 `withheld` targets and at 7 `cleared` ones. Of the 7,
  three rows name the part as the corrected statement and the inspector
  cleared; two name it inside the name of another statement, a row of the
  same table and a sentence of a phase record.
- **G9, the count as far as the frame reads it (executed).** The reads of
  S1 to S7 refuse the record of 4 of the 47 grounds: `bff8bbe4` (S4),
  `dd24fcfd` reason 1 (S5), `11e1c187` reason 1, its first part (S7), and
  `642b134d` (S7). All four are of the 21, and none is of the 26. A fifth,
  `cfdc8c09` reason 2, stands at a target where S7 refuses every operation
  of the design, and S7 refuses that work item's `cleared` target too.
- **G10, each reader loads as a module (read).**
  `skills/code-review/scripts/pr_body.py` loads
  `skills/code-review/scripts/run_path.py` through `lib/sibling.py`, and
  `skills/settle/scripts/settle.py` guards its entry with
  `__name__ == "__main__"`. A9 of `frame/plan.md` *Alternatives considered*
  stands on this.
- **G11, the places that state the gate's arms (executed).**
  `grep -rn -i preflight` and `grep -rn -e "arm 2" -e "arm 3" -e "arms 2
  and 3"` over the tree at the commit above, the work items' records left
  out. *Scope* items 2 to 4 name the places that state which arms the gate
  runs or what the preflight refuses. The others hold as they stand: they
  cite the step, or say that the preflight runs the gate's record arms,
  runs no suite and writes nothing, which stays true
  (`templates/setup/config.md` *Broad gate*, `skills/verify/orchestration.md`,
  `docs/checks/the-pull-request-check.md`).
- **G12, the checks that read the whole tree (read).** The `Fast checks`
  key of `agentory/config.json`; `bin/test tests/text tests/behaviour -q`,
  which `CONTRIBUTING.md` *What a contribution is asked for* names for the
  tree-wide files; `bin/agentic layout --check tests`, which places the
  case file of *Scope* item 1; `bin/agentic rules --check`, which refuses a
  `check:` line naming no file, so the case file and the operation of
  `## Rule changes` that names it reach the tree in one commit. The config
  declares no `File length` key. `Document token ceiling` reads 25000, a
  document's bytes halved: `docs/running/what-a-script-gates.md` holds
  41,488 bytes (`wc -c`), and the row this work adds keeps it under 50,000.
- **G13, the two repositories are public (executed).**
  `gh repo view --json visibility` printed `PUBLIC` in `<root>` and in
  `<owlery>`. A10 of `frame/plan.md` *Alternatives considered* stands on
  this.
- **G14, the records are held by no `main` or release ref (executed).**
  `git for-each-ref --contains` over the targets of G3 and G5 to G7 lists
  branches of the work items alone, and none for this repository's
  `1797320443`. The frame names each record by the reading's key, the
  repository, the work item and the `vid` of `kinds.tsv`, and the copy of
  the reading's probe prints its commit.

## Scope

In:

1. **The arm.** A module of its own, `skills/verify/scripts/gate_records.py`,
   answers one question: whether the records of each work item the chain
   arm judges pass the reads S1 to S7. Its cases stand in
   `tests/skills/test_gate_records.py`. It writes nothing.
2. **The gate runs it.** `skills/verify/scripts/broad_gate.py` runs the arm
   in the preflight and in the broad run (S8, S10), and
   `skills/verify/scripts/gate_check.py` names it. The gate's module
   docstring lists it among the arms, and its sentence that opens
   "`--preflight` runs arms 2 and 3 alone" is rewritten to name the arms
   the preflight runs.
3. **The orchestrator's step.** `skills/code-review/gate-to-pull-request.md`
   *Orchestrator: from the preflight to the open pull request*, the
   paragraph opening **The preflight is the orchestrator's, and it is not
   the broad gate.**, says what the arm refuses and what repairs each
   refusal. A memo, a table or a Status cell is corrected in the record. An
   operation the tree does not hold has two repairs: the document is
   written as the `to` states, which is a change outside the work item's
   records and owes the reading the row *No fix that no round reads* of
   `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives
   it; or, where the tree's text is the decision, a correction row states
   it and the `to` is rewritten in place, as
   `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
   made after the frame is committed* has a part a script reads rewritten.
4. **The policy documents** (`## Rule changes`).
5. **The cases on the reading's records.** Each of S1, S4, S5, S6 and S7
   has a case whose input is the part of a record of G3 and G5 to G7 that
   makes the fault, copied as the record holds it, with the document's
   section for S7 (A10 of `frame/plan.md` *Alternatives considered*).

Out:

1. **`agents/inspector.md`.** The release's item that rewrites it, issue
   #2043, removes what this work makes dead, and this design stands without
   a change there: until then both parties read the same fact. The arm
   makes dead, in *Order of work* step 4:
   - the sentence that opens "Where `routing.md`'s `Implementation` row
     reads `crafter`, every phase of `frame/plan.md` whose Status cell holds
     a commit has its `trail/phases/phase-N.md`", whole (S6);
   - of the read of `## Rule changes` among the outgoing records, the part
     that asks whether an operation's `to` stands in its section, and
     whether what a `remove` takes out is gone (S7). Whether a `to` says
     what the code does stays;
   - of the read of the rows of *Phases*, the part that asks whether the
     table reads and whether a phase with a record has its commit in the
     Status cell (S4, S5). No sentence of the step states either, so
     nothing is deleted for it.
   No sentence on `gaps.md` is made dead: the step never asked whether the
   memo reads.
2. **What stays a judgment.** Whether an open row of `gaps.md` is one of
   the four kinds that may stand, whether a closed row's second cell shows
   what closed it, and whether a correction row and a part of the frame
   agree (A2 to A6 of `frame/plan.md` *Alternatives considered*).
3. **The pull request's check.** `skills/code-review/scripts/chain_check.py`
   and `.github/workflows/` are unchanged: the issue asks for the preflight
   (A7b).
4. **The form of `gaps.md`.** The table and its two cells stay as they are
   (A3 of `frame/plan.md` *Alternatives considered*).
5. **`agentic unverified`, `agentic settle`, `agentic path` and
   `agentic pr-body`.** Each keeps its reading and its exit codes; the arm
   calls their readers (A9).
6. **The inspector's read that a `crafter` route has a frame.** A script
   could read it, the reading sorts its one ground as `route`, and the
   issue names two faults that do not hold it.
7. **The reading.** `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`
   and its directory are a dated measurement and stay as they stand.

## User scenarios & acceptance *(mandatory)*

"The gate" below is `agentic gate --preflight --base <ref>` and
`agentic gate --base <ref>` alike. "Refused" means the arm fails, the gate
exits 1, and its failure form names the arm with the lines of H1.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A memo its reader refuses | Given a judged work item whose `gaps.md` the reader of `agentic unverified` returns an error for, when the gate runs, then it is refused. The members: a row of other than two cells; an empty cell, a row whose Item cell opens `closed` and whose second cell is empty among them; the template's placeholder; a bare `closed`; no `## Not verified` section or a second one; a line that opens a comment; a section that is neither the table nor the no-change block | a case of `tests/skills/test_gate_records.py` for each member, the first on the rows of G3's record |
| S2. A memo that reads | Given a memo the reader reads, with open rows, closed rows, or a row whose first word looks like `closed` and is not it, then nothing is refused and the arm names no row | a case |
| S3. No memo | Given a judged work item with no `gaps.md`, then nothing is refused for the memo | a case |
| S4. A `## Phases` table its reader refuses | Given a `frame/plan.md` with one `## Phases` section whose table the reader of `agentic path` refuses, or with two such sections, then it is refused. A plan with no such section, and a work item with no plan, are not read for S4 to S6 | a case on the row of G5's record `bff8bbe4`, and one for each other member |
| S5. A phase record without its commit | Given a phase row `N` whose Status cell is empty while `trail/phases/phase-N.md` stands, then it is refused, naming the phase and the record. A Status cell that reads `deferred #N`, or holds text of another shape, is not refused | a case on the row of G6's record `dd24fcfd` |
| S6. A commit without its phase record | Given `routing.md` whose `Implementation` row reads `crafter` and a phase row whose Status cell names a commit, as `agentic path` reads one, while no `trail/phases/phase-N.md` stands, then it is refused. Under any other `Implementation` answer, and where `routing.md` does not parse, S6 refuses nothing | a case on the row of G6's record `402765c4`, and one under `the session` |
| S7. An operation the tree does not hold | Given a design whose `## Rule changes` parses, when an `add` or `change` operation's `to` is not in its section by the settle's reading, or the text a `remove`'s `from` quotes is still in its section, or the section a `remove` with no `from` names still stands, then it is refused, naming the operation's line in the design, its document and section, and which of those holds. Each operation is read against the tree alone, so an operation whose `to` a later operation of the same design rewrites is refused. The no-change block, a design with no such section, and a section that does not parse, which the chain arm refuses, give nothing here | cases on the operations of G7's records `11e1c187` and `642b134d` with their sections, and one for each other member |
| S8. The preflight writes nothing | Given any of S1 to S7, when the preflight runs, then it writes no file and prints no line that opens `BROAD GATE` | the existing cases of `tests/skills/test_broad_gate.py` on the preflight, which the arm joins |
| S9. No judged work item | Given a branch no `routing.md` names, then the arm passes and says it judged none. Given several judged work items, each is read, and one the chain arm reads as retired is not | a case |
| S10. The broad run asks the same | Given any of S1 to S7 at the commit the broad run starts at, then `BROAD GATE FAILED` names the arm as the preflight's form does | a case of `tests/skills/test_broad_gate.py` |
| S11. A read that cannot be made | Given a reader that does not load, a record that is no UTF-8 text, or a git command that does not answer, then the arm fails and names what it could not read. It never passes on a record it did not read, except the absences S3, S4 and S7 name | a case |
| S12. Concurrent runs, interruption, an older build | The arm reads and writes nothing, so two runs do not meet and a stopped run leaves nothing. A work item framed and built under an earlier release meets the arm at its next gate: its forms are the ones the arm reads, and a design whose build wrote no operation is refused under S7 until the build writes them | `frame/plan.md` *Operational impact* states it; no case |

## User flow

The work changes no flow a user follows: the orchestrator types the same
command at the same step, and the command refuses more.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The arm exits 0 where nothing is refused and 1 where anything is. Each refusal is one line that names the record by its path from the repository's top, the line where the reader gives one, and the reader's own sentence or the fact of S5 to S7. The gate's failure form quotes the arm's first lines and names the file that holds the rest, as it does for every arm. The full text of a line is the build's | the orchestrator, at the step *Scope* item 3 states; a person who types the command |

## Rule changes

- add
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  to: **The gate refuses a record of the work item that the record's own reader refuses, and a rule change the tree does not hold, before the inspector reads either.** An inspection that withholds on such a record comes after the build and the rounds have ended, and costs a repair and a second inspection, though a script reads each of these facts exactly. `skills/verify/scripts/gate_records.py` runs as an arm of the preflight and of the broad run, over each work item the chain arm judges. It refuses a `gaps.md` whose `## Not verified` the reader in `lib/gaps.py` refuses; a `frame/plan.md` whose `## Phases` table the reader of `agentic path` refuses; a phase whose `trail/phases/phase-N.md` stands while its Status cell is empty; under an `Implementation` row reading `crafter`, a phase whose Status cell names a commit while no such record stands; and an operation of `## Rule changes` that the settle's dry run would still write. Whether an open row may stand through the inspection, whether a closed row's second cell shows what closed it, and whether a correction row and a part of the frame agree are judgments of meaning, and stay the inspector's.
    check: tests/skills/test_gate_records.py
- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | `skills/verify/scripts/gate_records.py`, as an arm of `agentic gate` | the preflight and the broad run | `gaps.md` `## Not verified` through `lib/gaps.py`; the `## Phases` table of `frame/plan.md` through the reader of `agentic path`, its Status cells, and the files under `trail/phases/`; the `Implementation` row of `routing.md`; each operation of `## Rule changes` against its document, by the reading of the settle's dry run | fails where a reader does not load or a record is no text; a work item with no `gaps.md`, no `## Phases` section or no `## Rule changes` section is not read for that part; a row whose first word looks like `closed` and is not it stays an open row, and a Status cell that is neither empty, a commit nor `deferred #N` decides nothing | whether an open row may stand through the inspection, whether a closed row's second cell shows what closed it, and whether a correction row and a part of the frame agree: the inspector |

## Removes

- nothing
  why: no mechanism leaves the tree in this pull request. The inspector's reads of the facts the arm now refuses stand in `agents/inspector.md`, which issue #2043 rewrites, and *Scope*, *Out* item 1 names each sentence the arm makes dead. Until that text goes, a fault the gate refused never reaches the inspector, so its read of the same fact finds nothing and costs no withhold. The reading counts what those reads caught: the grounds of G9, and the `missing-record` ground of G6.

Framed 2026-12-20 by framer, before the build.
