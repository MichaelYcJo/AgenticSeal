# Implementation Plan: the closing read and its catches

## Technical context

The tree as read at `1983c1c80`.

- `skills/implement/scripts/range_read.py`, the command's one module, and `tests/skills/test_range_read.py`, its test file (`frame/design.md` G1).
- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraphs opening **Before the builder closes a phase or a fix pass** and **The account of that read**, and `skills/implement/fix-pass.md` *The narrow set, then the read of the range* (the design's table of clauses).
- `tests/text/test_a_moved_rule_leaves_its_definition.py`, which pins those paragraphs and the lead (G8).
- `docs/running/what-a-script-gates.md` *The checks*, changed through the design's `## Rule changes` and by no edit of this work.
- `agentory/follow-up.md` *Schedulable items with nowhere else to go*.

The plan assumes that a round reads the six records whole whatever the fix pass's file printed (the design's clause on `agents/proofer.md`), that the lead is cited by its words in the places H2 names (G8), and that no check of the tree bounds the files this work grows (G9).

## Alternatives considered

Rows D1 to D8 are decisions with the alternatives dropped beside them. Rows L1 to L3 are left to the build. The issue's three options for the records are D1 with D2 and D3; its three for a file past a size are D5 and D6, beside D7, which the count raised.

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. A phase's file keeps the six records whole. Replacing the structure: no record prints whole in any read, and a builder reads a record by the hunks its range holds | A phase's build makes a frame sentence false that no hunk of its range is near, and the file no longer prints it. The orchestrators' rows hold five such phases since the command (`frame/design.md` G5), and one more in the accounts (G4) | chosen: the premise that keeps the structure is that a phase's whole read of the frame makes catches, which G5 shows. The records are 55,429 to 82,330 bytes of the phase files of G6, the cost that stays |
| D2. A fix pass's file prints `gaps.md` and `changelog.md` whole and the other four records by their hunks alone, by a flag the builder passes (H1) | A fix makes a frame or `routing.md` sentence false farther than the bound from any hunk, and the pass's read does not print it. What the change gives up, by the count: 11 of the 206 classed findings named such a path, 7 of them with the rule in force, so the whole read did not prevent those 7 (G3); before the command, one fix pass named six frame statements (G5); since the command, no account and no judgment row holds a catch from that part of a fix pass's file, and one pass that skipped it missed two statements that the next round found (G4) | chosen: the round after the pass reads the six records whole (`agents/proofer.md` *Order of work* step 3), so the statement is read once more before the inspection, at the price of a finding where one stands. Of the 14 fix-pass files of G6 the four records are part of the 982,681 bytes of records in 1,781,174. `gaps.md` and `changelog.md` stay whole because the builder writes both, they are 14,762 of the 98,575 bytes of the six records of the run the issue measured, as `wc -c` reads them at `1983c1c80`, and 4 of the 15 record findings of G3 stood in them |
| D3. The records print whole only where the range changed them, in every read (the issue's first option) | In a phase the builder writes no frame line but a Status cell, so the range changes no frame file and the file prints none: the five phases of G5 and the statement of G4 are the catches given up. In a fix pass the range holds the fold, so the frame files print whole anyway and 471,793 of 1,781,174 bytes go (G6) | rejected: it removes the part that made catches and keeps most of the part that made none |
| D3b. The records print whole only in the read of a fresh crafter (the issue's second option, as written) | The command cannot read what a builder's context holds, so the builder would say whether it is fresh, and a fresh crafter that makes a fix pass would get the whole print for a pass | rejected in that form, and built as D2: the count splits by the act, a phase or a fix pass, which the builder knows and the rule already names |
| D3c. The records stay as they are in every read (the issue's third option) | Records are 46 % to 65 % of each file of the run the issue measured but the two moves (G6), read again at every pass | rejected: G4 and G5 hold no catch for the four records in a fix pass since the command |
| D4. The lead of the rule keeps its words (H2). Dropped: a lead that names both prints | A lead that changes breaks each place that cites it by its words: `agents/crafter.md` step 10, `skills/implement/fix-pass.md` and the cases of `tests/text/test_a_moved_rule_leaves_its_definition.py` (G8) | chosen: in a fix pass the builder still reads its range whole and the records it writes whole, so the lead holds, and the paragraph under it says which records a pass's file prints |
| D5. A file past a size is not split and not refused | Split: the builder reads each part, so no byte goes, and `Read` already pages a file. Refusal: nothing is written, the builder reads the range another way with no rule over that read, and no size is measured to refuse at, since accounts say files up to 2,020 lines were read whole and none stands between that and 6,967 lines (G7) | rejected, both |
| D6. No narrower bound for a large file | With no context at all, phase 2's file of G6 falls from 376,659 bytes to no less than 239,477 and phase 3's from 463,853 to no less than 352,420, both larger than any file an account says was read whole. The bound cuts context and neither side of a move | rejected |
| D7. A move or a rename is not read by its changed lines alone in this work | The files nobody read whole are moves and renames (G6, G7), and both sides of each print. The builders at `v0.40.0` read them by `git diff -M -U0` in the command's place | rejected for this work item: a sentence a move carries into another module can turn false by the move and holds no changed line, the record holds two runs of moves and one of renames, and no count says what such a read misses. *Scope* item 6's row sends the question to the owner with G6's figures |
| D8. What a builder that stops short owes is stated in the account's paragraph, and the command names its size (A3). Dropped: a line of a form in the phase record that a script reads at the pull request | Text bound the account three times in #1623's run and the claim recurred (#1624). A script's line would be a mark added at the step that failed | chosen: the size the account quotes makes a file's bytes a fact of the record, which the issue's last *Done when* line reads, and the account's sentence names the line reached. The mark is rejected under `agents/framer.md` *A mark is not the answer to a blocked step*: it would have caught nothing on the day it is added, and D2 removes most of what a fix pass reads |
| L1. The words of the line that names a record as not printed whole, in the file and on stdout, and the words and number of the stdout lines that give the three sizes | | left to the build: no other program reads either, the rule's text quotes neither, and an account quotes whatever the command printed |
| L2. Whether the flag's handling stands in the unit that reads the records or in one of its own, and the cases' names and fixtures | | left to the build: no reader outside the module and its test file breaks on either way |
| L3. Each further place outside the policy root that states what the range file prints and that G8's search did not print | | left to the build: the proofer stands on the list, and reads each place the build corrected or left in the phase record of phase 2, `trail/phases/phase-2.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2, and the cases of item 5 in `tests/skills/test_range_read.py`; H1; rows A1 to A5; what L1 and L2 leave | `bin/test -q tests/skills/test_range_read.py tests/skills/test_agentic.py tests/behaviour tests/text`. The run on the real path, with no stand-in: from the tree's top level, `bin/agentic range agentory/threads/1796218692-the-closing-read-and-its-catches --from <the commit the phase began at> --out <file>` and the same line with `--fix-pass`, each exit 0, the second file holding `gaps.md` and `changelog.md` or naming each as absent, and no whole frame file | |
| 2 | H1 | *Scope* items 3, 4, 6 and 7, and the cases of item 5 in `tests/text/test_a_moved_rule_leaves_its_definition.py`; H2 kept; rows A7 and A8; what L3 leaves. The second and third *Done when* lines: the row of item 7 names what the change gives up and cites the count, and the row of item 6 carries the first run after the change | `bin/test -q tests/text tests/behaviour tests/lib/test_gaps.py`, since the text and behaviour cases read `skills/implement/SKILL.md`, `skills/implement/fix-pass.md` and `agentory/follow-up.md` in the tree and no copy. The promise of the second *Done when* line is a sentence of `changelog.md`, which the proofer reads against G3 to G5. The first fix pass of this work item is the run on the real path of H1 under the rule: it types the flag, and its account quotes the sizes. It spawns an agent, so the orchestrator takes it where the run reaches a fix pass, and names it in `gaps.md` `## Not verified` where the run has none | |

## Overlap with the release

No open work item of the release meets this work. #1786 was merged into the release branch as #1794 before this branch was cut (`6183c7341`, read 2026-12-02); its row stands in the table of `agentory/follow-up.md` that *Scope* item 6 edits, in a row this work does not touch. #1792 concerns the `Test_records` cases of `tests/skills/test_chain_check.py` on the Windows leg and was neither branched nor framed on 2026-12-02, as the spawn states; it changes no file of *Scope*. This work item carries no version move.

## Operational impact

A builder in this repository whose installed `agentic` is older than the release that carries this work types the tree's `bin/agentic` for a fix pass's read, since the older command does not know `--fix-pass` (A6). No migration, environment variable or dependency is added.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
