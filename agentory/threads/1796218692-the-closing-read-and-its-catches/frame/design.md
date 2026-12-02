# Design: the closing read and its catches

## Grounding

The tree as read at `1983c1c80`. The records of a work item the settle removed are read at the last release tag that holds them. Each probe ran in a `git clone --no-local` under the framer's scratch directory, `<scratchpad>/1796218692-the-closing-read-and-its-catches/framer/`, with the host's `refs/pull/*/head` fetched into the clone, since a squash drops a branch's commits. The probe files `test_tmp_catches.py`, `test_tmp_sizes.py`, `test_tmp_corrections.py`, `test_tmp_flag.py` and `test_tmp_handbacks.py` stand in that directory with their outputs.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* (read) | The closing read stays only where its record of catches outweighs its cost. *Scope* items 1 to 4 cut the part of the read whose record G4 and G5 show empty since the command exists, and keep the parts that made catches. |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Judgment is spent where meaning is the question** (read) | Whether a printed statement is one HEAD contradicts stays the builder's judgment. The command decides nothing new: it prints or does not print a record by a flag the builder passes (H1), and it names a size (A3). |
| `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraph opening **Before the builder closes a phase or a fix pass** and the paragraph opening **The account of that read** (read) | The two paragraphs *Scope* item 3 rewrites in place. The first has the builder read the file to its last line and lists the six records the file prints whole in every read. The second has the account quote the command's lines and names where each builder writes it. |
| `skills/implement/fix-pass.md` *The narrow set, then the read of the range* (read) | The one place that gives a fix pass its `--from`, so the one place that gives it H1's flag (*Scope* item 4). |
| `agents/proofer.md` *Order of work* step 3 (read) | Every round reads `routing.md`, the three frame files, `gaps.md` and `changelog.md` whole at its target. So a frame statement that a fix pass's read no longer prints is still read whole by the round that follows the pass (D2). |
| `docs/running/what-a-script-gates.md` *The checks*, the row of `agentic range` (read) | The policy root states what the command reads, so `## Rule changes` carries the row's new text. |
| `skills/implement/SKILL.md` *1. Read the documents that outrank the code first*, the item on `agentory/follow-up.md` (read) | The row #1751 left in `agentory/follow-up.md` asks for the weighing this work makes, so this work rewrites the row (*Scope* item 6). |

**G1. What the range file prints** (read: `skills/implement/scripts/range_read.py`, its module docstring and its constant `RECORDS`). After the hunks, the file prints `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and `changelog.md` whole at HEAD in every read, whatever the range changed. A hunk prints with its paragraph or unit up to 40 lines on either side of its own lines. A rename is read with `--no-renames`, so both sides of a move print. The command prints its file's lines on stdout and no byte count.

**G2. The mechanism's stages** (executed: `git log --diff-filter=A` and `git log -S'read whole against HEAD'`; read: issues #1318, #1623, #1624, #1628 and #1629 with `gh issue view`). #1327, for #1318, put the rule in `agents/crafter.md` on 2026-11-04, in 0.31.0. #1623 bound a session's fix pass in 0.39.1. #1637, for #1624, #1628 and #1629, added the command in 0.39.2 (`cf9212d51`). #1728 added the 40-line bound. #1318's own frame counted the findings the rule was built against by path, at `5005355d8` in its `frame/design.md` G9: of 37 `regression:` findings of 0.27.0 to 0.30.1, 17 stood in the records alone, 18 in the records or the fix's diff, and 2 outside both. That count does not say whether the range had changed the record, which is what the issue asks.

**G3. The findings the read was built against, by the part of the file that would have printed them** (executed, 2026-12-02: `python3 test_tmp_catches.py <clone>`, which printed `242 items; 213 regression/reopens findings; 155 account paragraphs`). The probe read every round record of every work item at the last of the tags `v0.27.0` to `v0.48.0`, or HEAD, that holds the item. A finding counts where its block carries a `regression:` or a `reopens:` line. Each path of its `location:` line is set against the `fixes <a>..<b>` range of the round record that holds it: *hunk* where `git diff -U0 <a> <b>` changes the path within 40 lines of the located lines; *record unchanged* where the path is one of G1's six records and the range does not change it; *record away from a hunk* where the range changes such a record farther than 40 lines from the located lines; *another record* for `pr.md` or a file under `trail/` that the range does not change; *outside* for any other path the range does not change, or changes farther than 40 lines away. The 40 lines stand in for the paragraph or unit the file prints, so the class is where the statement stood and not whether a builder would have seen it. Of the 213 findings, 7 name a range whose commits neither the clone nor the host's pull refs hold, and 206 are classed:

| Work items first released | Findings | Every path in a hunk | A path in a record the range did not change | A path in a changed record, away from its hunks | Another record | Outside |
|---|---|---|---|---|---|---|
| up to 0.30.1, before the rule | 47 | 34 | 3 | 3 | 0 | 7 |
| 0.31.0 to 0.39.2, the rule with no command | 107 | 81 | 3 | 3 | 3 | 17 |
| 0.39.3 to HEAD, the command | 52 | 43 | 2 | 1 | 0 | 6 |
| all | 206 | 158 | 8 | 7 | 3 | 30 |

A finding with a path in both of the two record columns counts in the first. Of the 15 findings of those two columns, 11 name a frame file or `routing.md` and 4 name `gaps.md` or `changelog.md`. The first row holds 37 `regression:` findings and 10 `reopens:` findings; G2's count is of 37 `regression:` findings. The findings of the second and third rows arose with the rule in force, so they are what the read did not prevent, not what it caught.

**G3b. The same count over the other repository #1623 cites** (executed, 2026-12-02: `python3 test_tmp_catches.py <a clone of that repository> pulls`, which printed `158 items; 191 regression/reopens findings; 81 account paragraphs`). That repository's tags hold no work item, so the probe read each work item at the last pull request head that holds it, with the host's pull refs fetched into a `git clone --no-local` of the copy on this machine, at its `932b5e45`. Of the 191 findings, 8 name a range the clone does not hold and 183 are classed as G3 classes them: every path in a hunk 154, a path in a record the range did not change 9, a path in a changed record away from its hunks 2, another record 3, outside 15. Of the 11 record findings, 9 name a frame file or `routing.md` and 2 name `gaps.md` or `changelog.md`. So the share of findings with a frame or `routing.md` path beyond a hunk's reach is 9 of 183 there and 11 of 206 here, 5 % in each.

**G4. What the builders' accounts say the read found, since the command** (executed: the same probe wrote each paragraph of a phase record, a close block's `answer:` and a `gaps.md` that names the read; the 59 paragraphs that quote the range command were read whole or by their sentences on what the read found; then `python3 test_tmp_corrections.py` classed each correction commit against the range the read ran over, as G3 classes a path). The accounts name these corrections and no other:

| Read | Correction | Where the corrected lines stood |
|---|---|---|
| Phase 6 of `1795798115-the-plugin-is-named-for-the-seal`, at `v0.40.0` | `aaf24a82`, a follow-up row a rename script had rewritten | a hunk |
| Phase 1 of `1796017518-a-person-delegates-the-merge` | `bc756713a`, two sentences of a docstring; `956eb8f61`, a count in a test's docstring | a hunk; the second was printed by the `git grep` sample and by no part of the file |
| Phase 2 of the same work item | `cbc8b978a`, a sentence and line wraps in two documents and a test file | hunks |
| Phase 1 of `1796088912-a-range-reads-the-change` | `48379c6f`, `2e58ed8f` and `fe3b8b97`, a docstring bullet, case docstrings, the phase record, `gaps.md` and a Status cell | hunks |
| The same read | `frame/design.md` line 14, named for the orchestrator and folded in `0b249e90` | a record the range did not change; the phase's census case named the same line |
| The fix pass of round 3 of `1796076730-a-frame-says-what-it-leaves-to-the-build` | two `to:` texts of the design, named for the fold `c4af0e384` | hunks of a fold the range held, which the pass says the chain check printed; the pass did not read the records part of its file, and round 4's findings 1 and 3 name two frame statements that stood there |
| The fix pass of round 2 of `1796189415-a-crafter-pays-for-the-files-it-reads` | `68cdd96ca`, a sentence of `gaps.md` | a hunk of `gaps.md` |

The other fix-pass accounts read say the read corrected nothing. Two of them name a frame statement to the orchestrator and say HEAD does not contradict it (round 1 of `1796100101-the-light-route-wins-where-a-change-is-small`, round 1 of `1796171340-the-gate-quote-keeps-the-refusal`).

**G5. The frame statements a builder's hand-back named, as the orchestrators' judgment rows hold them** (executed: a `python3` read of the *Judgments of the run* table of each `frame/plan.md` of the work items of 0.39.3 to HEAD, for the rows that name a statement HEAD contradicts; read: each row printed). A builder writes no frame line but a Status cell, so a frame statement it names stood in a record its range did not change, or away from its one hunk. Five rows since the command send such statements to the framer, each after a phase: phase 1 of `1795759276-the-orchestrators-records-after-the-last-round`, phase 1 of `1795841830-find-leftovers-before-a-round`, phase 2 of `1796076730-a-frame-says-what-it-leaves-to-the-build`, phase 3 of `1796100101-the-light-route-wins-where-a-change-is-small` and phase 1 of `1796125880-a-failure-only-under-load-is-not-new`. No row since the command sends one after a fix pass. Before the command, under the rule, one fix pass named six `frame/design.md` statements (round 1 of `1795595957-the-next-round-is-a-fixs-first-reader`, at `v0.39.2`), and one phase named one (`1795742082-a-records-only-fix-is-keyed-on-its-finding`). 

**G5b. The hand-backs themselves, where this machine holds them** (executed, 2026-12-02: `python3 test_tmp_handbacks.py` over the subagent transcripts under the harness's project directory for this repository; read: the sentences it printed, those of each hand-back that name a statement HEAD contradicts, a fold, or a file not read). The directory holds 28 crafter transcripts, of work items built from 2026-11-10 to 2026-12-02, and 12 of them were resumed for a fix pass and hold its hand-back. A heading or a sentence that names frame statements for the orchestrator to fold stands in seven hand-backs, each a phase's or a unit added to a phase before round 1: phases 1, 6 and 8 of #1651, phase 1 of #1659, phases 2 and 3 of #1671 and phase 1 of #1786. No fix pass's hand-back names one, and those of #1479, #1650 and #1659 say the pass found none. The probe picks sentences by their words, so a naming in other words escapes it. No transcript of a crafter of #1751 is among the 28.

**G6. What the parts of a range file cost** (executed, 2026-12-02: `python3 test_tmp_sizes.py` ran the tree's `range_read.py` in the clone for each range a record quotes by both full hashes under an `agentory/` root, 19 ranges; a second run over the phases and the first fix pass of `1796189415-a-crafter-pays-for-the-files-it-reads` split each file into added lines, deleted lines, context with headers, and records). The files are today's command's, so a range read before #1728 prints fewer lines here than its account quotes.

- Over the 14 fix-pass files, 1,781,174 bytes: hunks 798,493, records the range changed 510,888, records it did not change 471,793. A record the range changed prints twice, once as hunks and once whole. The whole print of `routing.md` and the three frame files, the part H1's flag removes, is 871,814 of those bytes, which leaves 909,360 (executed: `python3 test_tmp_flag.py`).
- The run the issue measured, as the command prints its ranges today: phase 1 `3342a61ab..f6304e569`, 85,844 bytes, of which records 55,429; phase 2 `bc129b7b5..631b218a4`, 376,659 bytes: added 96,449, deleted 83,177, context and headers 137,182, records 59,641; phase 3 `153ca181a..17dca53a9`, 463,853 bytes: added 160,384, deleted 123,725, context and headers 111,433, records 68,101; phase 4 `ffc55db12..ab6747f5d`, 131,419 bytes, records 70,333; phase 5 `ca9529071..9a26e1bae`, 129,363 bytes, records 82,330; the fix pass of round 1 `3979fc097..8c4c639f1`, 203,533 bytes, records 92,752, of which the whole print of `routing.md` and the three frame files is 79,937, so the flag leaves 123,596. The issue's table gives the files the builders wrote, which a later commit of each phase makes a few thousand bytes apart from these.
- The two files past 370,000 bytes are the phases that moved the gate's units into modules: the largest paths of each are `tests/skills/test_broad_gate.py` and `skills/verify/scripts/broad_gate.py`, the files the units left.

**G7. Where the rule was not kept** (executed: `git grep -n -E "(agentic|seal|iadd) range"` over the records at HEAD and the probe's paragraphs at the tags; read: each paragraph). Builders said in `gaps.md` `## Not done` that they did not read the file to its last line in phases 2 to 7 of `1795798115-the-plugin-is-named-for-the-seal` and phase 2 of `1795830609-iadd-is-the-method-and-a-product-only-expresses-it`, at `v0.40.0`, files of 11,791 to 42,399 lines, each a rename across the tree. Each read the changed lines by `git diff -M -U0` or a word diff and said so. No phase record of `1796189415-a-crafter-pays-for-the-files-it-reads` holds an account of a builder's read, and neither its `gaps.md` nor its *Judgments of the run* says that phases 2 and 3 stopped short. That the two builders said so in their hand-backs, and that the orchestrator handed the read to round 1's proofer, is the issue's statement, which nobody can open on this machine: G5b found no transcript of that run's crafters here. The largest file an account says was read to its last line is 2,020 lines (round 1 of `1795849901-number-read-at-cut`), and no account stands between that size and 6,967 lines.

**G8. The places that state what the file prints** (executed: `git grep -n -e "agentic range" -e "range file" -e "read whole against HEAD"` over `agents`, `docs`, `skills`, `templates`, `CONTRIBUTING.md`, `README.md`, `tests/text` and `tests/behaviour`). Beside the two paragraphs and the section the table names: the command's docstring; `docs/running/what-a-script-gates.md` *The checks*; `tests/text/test_a_moved_rule_leaves_its_definition.py`, which pins facts of both paragraphs and the lead of the first; `agents/crafter.md` step 10 and `skills/implement/fix-pass.md`, which cite the lead; and `docs/layout/the-record-layout.md` and `skills/verify/SKILL.md`, which state only how a keep file prints and hold as they stand. `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` classes the command by the roots it walks, which this work does not change.

**G9. The checks that read the whole tree** (read: `agentory/config.json`, `CONTRIBUTING.md` *Running the checks*). `agentory/config.json` declares no `File length` key, so that check counts nothing here. `Document token ceiling` is 25,000 and `skills/implement/SKILL.md` is 35,494 bytes at the commit read, so the sentences item 3 adds do not reach it. The cases under `tests/text` and `tests/behaviour` read the rule documents whole, so each phase runs them.

## Scope

In:

1. **`skills/implement/scripts/range_read.py` takes `--fix-pass`** (H1). With the flag, the file prints `gaps.md` and `changelog.md` whole after the hunks and prints no whole text of `routing.md` or of a frame file. It names each of those four as not printed whole, in the file and on stdout. A hunk the range holds in any of the six still prints in the hunks part. Without the flag the file is what G1 states. The docstring states both prints. The module keeps its one subject, the print of a builder's read.
2. **The command names the size it wrote** (A3): on stdout, the bytes of the file, of its hunks part and of its records part.
3. **`skills/implement/SKILL.md`, the two paragraphs of the table above, rewritten in place.** The first says that a phase's file holds the six records whole and that a fix pass's file, written with `--fix-pass`, holds `gaps.md` and `changelog.md` whole and the hunks of the others; that the set a fix pass reads whole is its hunks and those two records; and that a frame or `routing.md` statement farther from a hunk than the bound is read by the round that follows the pass, citing `agents/proofer.md` *Order of work*. The lead keeps its words (D4). The second paragraph says that the account states the line the read reached beside the lines the command wrote, and for a read that stopped short, the lines of the file not read with what was read in their place.
4. **`skills/implement/fix-pass.md` *The narrow set, then the read of the range*** names the flag in the reading it asks for. It restates none of item 3.
5. **Tests.** `tests/skills/test_range_read.py` holds the cases of A1 to A5. `tests/text/test_a_moved_rule_leaves_its_definition.py` pins the facts item 3 and item 4 add, in the cases that read those paragraphs.
6. **`agentory/follow-up.md` *Schedulable items with nowhere else to go*.** The row #1751 sent loses its sentences on the share of the `agentic range` files, from "Beside that reading" to "to the same weighing", since this work is that weighing. One row is added, answered by the repository owner, for the issue's last *Done when* line, which no run inside this pull request can deliver. It asks three things of the first release after the one that carries #1787. First, the sizes its builders' accounts quote (A3): a phase's file against the phases of G6, and a fix pass's file against G6's fix-pass figures, where the 14 files fall from 1,781,174 bytes to 909,360 with the flag and the fix pass of round 1 of #1751 from 203,533 to 123,596, each before the lines that name the four records. Second, a share: of that release's `regression:` and `reopens:` findings whose range is read, classed as G3 classes them, how many name a frame file or `routing.md` farther than the bound from a hunk, set against 11 of 206 here and 9 of 183 in the other repository, 5 % in each. A share above 5 % of at least 20 classed findings sends `--fix-pass` to the weighing of `skills/core/SKILL.md` *The rule a mechanism is kept against*; with fewer than 20 classed findings the row names each such finding and the owner judges. Third, whether a phase that moves or renames units writes a file its builder does not read to the last line, against the two of G6, which sends to the same weighing the read of a move by both of its sides (D7).
7. **The work item's `changelog.md`**, with one `### Process changes` row whose *Why* cell cites G3 to G6 by this file's path and names what the change gives up, as D2 states it.

Decided, and nothing is built for it:

8. The count the first *Done when* line asks for is taken at the frame and stands in G3 to G5.
9. A phase's file prints as it does today (D1).

Out:

- **A read of a move or a rename by its changed lines alone**, and any size past which the command refuses, splits or narrows its print (D5 to D7). Item 6's row carries the question.
- **A script that holds the account.** #1624 weighed it; D8 says why it is not added here.
- **The orchestrator's handing of a builder's unfinished read to a proofer.** The paragraph of item 3 already says that what a builder did not finish is not the proofer's share, and no text of this work changes that sentence.
- **`agents/crafter.md`.** Step 10 cites the lead, which keeps its words.
- **The version move.** This work item carries none.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A fix pass's file | Given a work item whose range changes one frame file and leaves the other records unchanged, when `agentic range <item> --from <commit> --out <file> --fix-pass` runs, then the file holds the changed frame file's hunk with its paragraph, `gaps.md` and `changelog.md` whole, and no whole text of `routing.md` or of a frame file, and it names each of those four as not printed whole | a case of `tests/skills/test_range_read.py`, seen red against the command without the flag |
| A2. A phase's file | Given the same range, when the command runs without the flag, then the file holds the six records whole as G1 states | the cases that hold the records part today stay green unchanged |
| A3. The size on stdout | When the command writes a file, with or without the flag, then stdout names the bytes of the file, of its hunks part and of its records part, and the three agree with the file on disk | a case of `tests/skills/test_range_read.py` that reads the file's bytes |
| A4. A record HEAD does not hold | Given `gaps.md` or `changelog.md` absent at HEAD, when the command runs with the flag, then the file names it as absent, as it does today | a case of `tests/skills/test_range_read.py` |
| A5. A local root | Given a root under the common git directory, when the command runs with the flag, then `gaps.md` and `changelog.md` are read on disk and the other four are named as not printed whole | a case of `tests/skills/test_range_read.py` beside the local-root case |
| A6. An installed command older than the flag | Given a builder whose `agentic` on `PATH` is a release before this one, when it types the flag, then that command exits 2 on an argument it does not know and writes nothing, and the builder runs the tree's `bin/agentic`, as fix passes in this repository already do where the installed command lags | the proofer, reading the first fix pass's account after the merge; no case, since the older command is not in the tree |
| A7. The rule names both prints | `skills/implement/SKILL.md` and `skills/implement/fix-pass.md` state item 3's and item 4's facts, and `fix-pass.md` holds the flag as H1 spells it | the cases of item 5 in `tests/text/test_a_moved_rule_leaves_its_definition.py`, reading the two files in the tree |
| A8. The change names what it gives up | The `### Process changes` row of `changelog.md` names the catches D2 gives up and cites G3 to G5 | the proofer, reading the row against this file |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The command line of a fix pass's read is `agentic range <item> --from <commit> --out <file> --fix-pass`. The flag takes no value. Without it the command prints what it prints at `1983c1c80`. | phase 2, whose texts and text cases spell the flag; every builder that makes a fix pass |
| H2 | The bold lead of the rule in `skills/implement/SKILL.md` stays word for word: **Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD.** | `agents/crafter.md` step 10, `skills/implement/fix-pass.md` and `tests/text/test_a_moved_rule_leaves_its_definition.py`, which cite or pin it |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: `git diff` from the commit it is given to HEAD, HEAD's text of each changed text file, and the work item's records that state the present, at HEAD or on disk where the root is local
  to: `git diff` from the commit it is given to HEAD, HEAD's text of each changed text file, and the work item's records that state the present, at HEAD or on disk where the root is local: the six of them for a phase, and `gaps.md` and `changelog.md` alone where the builder passes `--fix-pass`

## Removes

The work adds a flag that prints less and a size on stdout, and no gate, check, hook or mark.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The whole print of `routing.md` and the three frame files in a fix pass's read | `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the sentence of the rule that lists the six records for every read | The round that follows the pass reads them whole (`agents/proofer.md` *Order of work* step 3). G4 and G5 hold no catch from that part of a fix pass's file since the command exists |
| The sentences of #1751's row on the share of the `agentic range` files | `agentory/follow-up.md` *Schedulable items with nowhere else to go* | This work is the weighing they ask for, and the row *Scope* item 6 adds carries what is left to measure |

Framed 2026-12-02 by framer, before the build.
