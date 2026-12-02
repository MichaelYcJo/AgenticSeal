# Review round 1: 1796218692-the-closing-read-and-its-catches

```iadd
target: ace50d0cb against origin/release/next
```

The round reviewed the branch from `6183c7341`, the base, to `ace50d0cb`, in a `git clone --no-local` under the round's scratch directory. No earlier round stands, so no coordinate or verdict was carried from one. The framer's counts and sizes in `frame/design.md` G2 to G7 are dated measurements of 2026-12-02 and were carried as the frame's, not re-derived. The range holds no merge of the base. The repository declares no `agentory/parity.json` and no `File length` key in `agentory/config.json`, and the chain check printed no notice at a line of `frame/design.md`.

## Findings

### 1. The frame says only a round reads the records after a fix pass, and the rule names the inspector too

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796218692-the-closing-read-and-its-catches/frame/design.md:13`, `agentory/threads/1796218692-the-closing-read-and-its-catches/frame/design.md:70`, `agentory/threads/1796218692-the-closing-read-and-its-catches/frame/design.md:129`, `agentory/threads/1796218692-the-closing-read-and-its-catches/frame/plan.md:13`, `agentory/threads/1796218692-the-closing-read-and-its-catches/frame/plan.md:22`, `skills/implement/scripts/range_read.py:162-163`
evidence: read `skills/core/SKILL.md:108`, `skills/code-review/orchestration.md:170-178`, `agents/inspector.md:84`, `agents/inspector.md:131-135`, `agents/inspector.md:188-189`, `skills/implement/SKILL.md:336-340`, `agentory/threads/1796218692-the-closing-read-and-its-catches/trail/phases/phase-2.md:5`; executed `git grep -n -i -E "round (that follows|after the pass|after a fix pass)|round that follows|the round after|reads the six records" -- agentory/threads/1796218692-the-closing-read-and-its-catches skills/implement docs/running/what-a-script-gates.md agents tests/text/test_a_moved_rule_leaves_its_definition.py agentory/follow-up.md`
```

Why it matters: D2 is a `chosen` row, and its verdict rests on one premise: the round after a fix pass reads the six records whole. That premise does not hold for every pass. The row *No fix that no round reads* of `skills/core/SKILL.md` (`skills/core/SKILL.md:108`) gives two kinds of pass to the inspector, with no round after them. One kind touched only the work item's records. The other is small by count. `skills/code-review/orchestration.md:170-178` says no round follows such a pass. The inspector reads `frame/design.md`, `frame/plan.md`, `frame/questions.md` and `routing.md` at its step 2 (`agents/inspector.md:84`). At its step 4 it reads a frame sentence that HEAD contradicts as a `withheld` reason (`agents/inspector.md:131-135`), and it takes a small pass in place of a verifying round (`agents/inspector.md:188-189`).

Phase 2 claimed this gap and filled it in `trail/phases/phase-2.md:5`. `skills/implement/SKILL.md:336-340` now says a statement no hunk reaches is read by the round that follows the pass, or by the inspector where no round follows it, and it cites `agents/inspector.md` *Order of work*. The claim holds against the code: each coordinate phase 2 named states the round alone. Those coordinates are the *Grounding* row on `agents/proofer.md`, *Scope* item 3, the first row of `## Removes`, the assumption in *Technical context* and D2's verdict.

These are records a later step acts on. D2 is a `chosen` row, and *Scope* and `## Removes` are frame sections the inspector holds against HEAD. Acting on them as written, the inspector would find *Scope* item 3 and D2's verdict contradicted by `skills/implement/SKILL.md` and withhold. A later reader of D2 would also judge the decision without the second reader, the inspector, that it now rests on. The same sentence stands in a comment at `skills/implement/scripts/range_read.py:162-163`. A later editor of the module would read it as the whole account of who reads the four records after a pass.

The search printed these six places, and the fix below covers each one. It also printed the following lines, and none of them is owed:

- `changelog.md:3` and `skills/implement/SKILL.md:338` already name the inspector.
- `trail/phases/phase-2.md:5` is a phase record that no later step acts on.
- `skills/implement/fix-pass.md:76` and `skills/implement/orchestration.md:831` concern other reads.
- `docs/running/what-a-script-gates.md:113` names who judges a statement the file printed. That cell is older than this work, and this work changes no fact it states.

The search is a sample under contract rules 12 and 19: it misses a statement of the same fact in other words. This finding joins the fold the orchestrator holds for phase 2's departure. The frame lines are the framer's to rewrite, and the comment is the fix pass's.

```text
frame/design.md, Grounding, a row added after the row on agents/proofer.md:
| `agents/inspector.md` *Order of work* steps 2 and 4 (read) | The inspector reads `frame/design.md`, `frame/plan.md`, `frame/questions.md` and `routing.md` at step 2. At step 4 it reads a frame sentence HEAD contradicts as a `withheld` reason, and it reads a fix pass that the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives it, where no round follows the pass (D2). |

frame/design.md:13, the row on agents/proofer.md, its second sentence:
So a frame statement that a fix pass's read no longer prints is still read whole by the round that follows the pass, or by the inspector where no round follows it (D2).

frame/design.md:70, Scope item 3, the clause on the statement farther than the bound:
and that a frame or `routing.md` statement farther from a hunk than the bound is read by the round that follows the pass, citing `agents/proofer.md` *Order of work*, or by the inspector where no round follows it, citing `agents/inspector.md` *Order of work*.

frame/design.md:129, Removes row 1, its third cell, first sentence:
The round that follows the pass reads them whole (`agents/proofer.md` *Order of work* step 3), or the inspector where no round follows it (`agents/inspector.md` *Order of work* step 2).

frame/plan.md:13, Technical context, the first assumption:
The plan assumes that the six records are read whole after a fix pass whatever its file printed: by the round that follows it (the design's clause on `agents/proofer.md`), or by the inspector where no round follows it (the design's clause on `agents/inspector.md`),

frame/plan.md:22, D2's verdict, its opening clause:
chosen: the round after the pass reads the six records whole (`agents/proofer.md` *Order of work* step 3), or the inspector where no round follows the pass (`agents/inspector.md` *Order of work* step 2), so the statement is read once more before the pull request opens, at the price of a finding or a `withheld` reason where one stands.
```

```python
# skills/implement/scripts/range_read.py:162-163
# The records a fix pass's read prints whole: the two the builder writes. The
# round after the pass, or the inspector where no round follows it, reads every
# record of `RECORDS` whole.
FIX_PASS = (optin.GAPS, optin.CHANGELOG)
```

```iadd
verdict: fixed 1f6b7b249
answer: The frame part was folded by a fresh framer at `587e76200`: `frame/design.md` *Grounding* gained a row on the row *No fix that no round reads* and `agents/inspector.md` *Order of work* steps 2 and 4, and the finding's `frame/design.md:13`, `:70` and `:129` (now 13, 71 and 130) and `frame/plan.md:13` and `:22` name the inspector where no round follows the pass. `1f6b7b249` fixes the comment over `FIX_PASS` in `skills/implement/scripts/range_read.py` in the pass's own words, not the paste-ready ones: "The other records of `RECORDS` are read whole after the pass, by the round that follows it or, where no round follows it, by the inspector." The paste-ready comment had the inspector read every record of `RECORDS`, and `agents/inspector.md` *Order of work* step 2 reads `routing.md`, the three frame files and `changelog.md` but not `gaps.md`, so the comment names only the records `FIX_PASS` leaves out, `routing.md` and the three frame files, which step 2 reads and which `agents/proofer.md` step 3 reads with the other two. The evidence line's `git grep` was run again after `1f6b7b249`. It no longer prints `range_read.py`, since the new comment wraps "the round that" and "follows it" onto two lines; the comment was read at HEAD instead. It still prints `changelog.md:3` and `skills/implement/SKILL.md:338`, which name the inspector; `frame/design.md:13`, `:71`, `:130` and `frame/plan.md:13`, `:22`, as the fold rewrote them to name the inspector; `frame/plan.md:57`, the orchestrator's row of *Judgments of the run* for this fold; `trail/phases/phase-2.md:5`, a phase record no later step acts on; and `skills/implement/fix-pass.md:76`, `skills/implement/orchestration.md:831` and `docs/running/what-a-script-gates.md:113`, which the finding already gave as not owed. The comment changes no behaviour, so no case is written and no `agentic mutate` run is owed. Phase 1's narrow set, `bin/test -q tests/skills/test_range_read.py tests/skills/test_agentic.py tests/behaviour tests/text`, gave 1489 passed and 16 skipped at `1f6b7b249`. Phase 1's run on the real path, `bin/agentic range agentory/threads/1796218692-the-closing-read-and-its-catches --from 72a75c2ba --out <file>` with and without `--fix-pass`, exited 0 both times, and the flag's file printed `gaps.md` and `changelog.md` whole and no frame file whole. The pass's closing read is H1's run on the real path under the rule: `bin/agentic range agentory/threads/1796218692-the-closing-read-and-its-catches --from ace50d0cb --out <scratch>/range.txt --fix-pass` exited 0 and printed `bytes: 30995 in the file, 24985 in its hunks, 5800 in its records`, with the four `not printed whole:` lines on stdout. Of the 5800, 576 are the four lines that name `routing.md` and the frame files as not printed whole, so the records part is 5224 bytes before those lines, the count G6 uses. The read reached line 123 of 123 and corrected nothing.
```

## Confirmations

What matched: *Scope* item 1 and H1. `skills/implement/scripts/range_read.py:473-511` (`_records`) prints `FIX_PASS` whole with the flag and writes a `BY_HUNKS` line for each other record, in `RECORDS` order. `_read` reports the not-whole records on stdout through `NOT_WHOLE` (`skills/implement/scripts/range_read.py:570-573`). The hunks part does not depend on the flag. The flag takes no value (`skills/implement/scripts/range_read.py:601-606`). Executed: from the clone's top level, `bin/agentic range agentory/threads/1796218692-the-closing-read-and-its-catches --from 2ae7060ea --out <scratch>/fix.txt --fix-pass` exited 0. It named the four records as not printed whole on stdout and in the file, at lines 479 to 482, and printed `gaps.md` and `changelog.md` whole after them.

What matched: *Scope* item 2, H3 and D9. `main` counts the three parts `_read` returns, in UTF-8 bytes (`skills/implement/scripts/range_read.py:617`, `:628`). The records part opens at the first record's line, `BY_HUNKS` lines included. Executed: the run above printed `bytes: 62152 in the file, 56142 in its hunks, 5800 in its records`, and the same line without the flag printed `bytes: 106255 in the file, 56142 in its hunks, 49903 in its records`. A `python3` read of each file's bytes, cut at the second line end and at the first line that opens `==> <item>/routing.md: `, gave the same three numbers for each file.

What matched: A1 to A5. The four new cases of `tests/skills/test_range_read.py:731-856` hold the acceptance rows. No existing case of the file changed. The `ran` helper only gained a trailing `*more` argument (`tests/skills/test_range_read.py:86-92`), so A2's cases stand unchanged. Executed: `bin/test -q tests/skills/test_range_read.py tests/text/test_a_moved_rule_leaves_its_definition.py` gave 68 passed. The `seen red` claims of `trail/phases/phase-1.md:13` and `trail/phases/phase-2.md:18` were read and not re-run.

What matched: *Scope* items 3 and 4, H2 and A7. The bold lead at `skills/implement/SKILL.md:314-315` is unchanged word for word. The paragraph names both command lines, both prints, the set a fix pass reads whole, and the parties that read a statement no hunk reaches (`skills/implement/SKILL.md:316-339`). The account paragraph names the line the read reached and what a short read read in its place (`skills/implement/SKILL.md:376-379`). `skills/implement/fix-pass.md:207` names `--fix-pass` and restates none of item 3. The text cases pin each new fact (`tests/text/test_a_moved_rule_leaves_its_definition.py:293-301`, `:347-351`, `:464-465`).

What matched: *Scope* item 6. In `agentory/follow-up.md`, the sentences from "Beside that reading" to "to the same weighing" are gone from #1751's row. The row added for #1787 has the three parts item 6 asks for. Its figures match G3 and G6: 85,844 to 463,853 bytes; 55,429 to 82,330 bytes; 1,781,174 falling to 909,360; 203,533 falling to 123,596; 140 to 148 bytes; 11 of 206; 9 of 183. It states the 20-finding floor and names how the `BY_HUNKS` lines are treated in the comparison (read).

What matched: *Scope* item 7 and A8. The `### Process changes` row of `changelog.md:12` cites G3 to G6 by the design's path and names what D2 gives up, as 11 of the 206 classed findings, 7 of them under the rule. D2 also names one fix pass before the command that named six frame statements (G5). The row leaves that one out, and its sentence "no account and no judgment row since the command holds a catch" stays true. The omission changes nothing its reader does, so it is no finding (read).

What matched: L3 in `trail/phases/phase-2.md:7-16`. The help line of `range` in `skills/implement/scripts/agentic.py:178-183` names the fix-pass print. `tests/skills/test_agentic.py:3797-3810` pins it under contract rule 14. A `git grep -n -E "agentic range|range file|records whole|read whole against HEAD|records that state the present"` over `agents`, `docs`, `skills`, `templates`, `README.md`, `CONTRIBUTING.md`, `hooks` and `lib` printed no place that phase 2's list leaves out (executed; a sample).

What matched: `## Rule changes`. Each `from:` text stands once in `docs/running/what-a-script-gates.md:113` (executed: `grep -c -F`), and each `to:` matches what the command now reads and names. The diff edits no file of the policy root.

What matched: the records a later step acts on, other than finding 1. `routing.md`, *Phases* with both Status cells, *Overlap with the release*, *Operational impact*, *Judgments of the run*, `frame/questions.md`, and the rows of `gaps.md` `## Not verified` agree with the tree at `ace50d0cb`. *Operational impact* and `## Removes` were read against `CONTRIBUTING.md` *What a change to a gate must carry* and `.github/PULL_REQUEST_TEMPLATE.md`. The change touches no gate under `lib/` or `.github/workflows/`, so neither section owes the gate answers (read).

What matched: the suite's label. Each phase's row of `gaps.md` `## Not verified` labels the suite, the lint and the typecheck as unverified and names the orchestrator's broad run as the answer, so the label is honest (read).

This round leaves one finding open. Once its fold and its fix pass are done, the run on the real path of H1 comes due under `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*: the first fix pass types `--fix-pass` and quotes the `bytes:` line. The orchestrator's broad run and the inspector's spawn follow it.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the repository-wide lint and the typecheck at `ace50d0cb` | `agentory/threads/1796218692-the-closing-read-and-its-catches/gaps.md:7-8` | the orchestrator, by the `Broad gate` command of `agentory/config.json` |
| The run on the real path of H1 under the rule: the first fix pass writes its file with `--fix-pass` and quotes the `bytes:` line | `agentory/threads/1796218692-the-closing-read-and-its-catches/gaps.md:9` | the orchestrator, where the run reaches a fix pass |
| A6, an installed `agentic` older than the flag, exiting 2 on `--fix-pass` | `agentory/threads/1796218692-the-closing-read-and-its-catches/frame/design.md:98` | the proofer that reads the first fix pass's account after the merge, as A6's row gives it |

## Probes

| Command | Result |
|---|---|
| `bin/test -q tests/skills/test_range_read.py tests/text/test_a_moved_rule_leaves_its_definition.py` in the clone at `ace50d0cb` | exit 0, 68 passed |
| `bin/agentic range agentory/threads/1796218692-the-closing-read-and-its-catches --from 2ae7060ea --out <scratch>/fix.txt --fix-pass` in the clone | exit 0, 511 lines, `bytes: 62152 in the file, 56142 in its hunks, 5800 in its records`, four `not printed whole:` lines on stdout |
| the same line without `--fix-pass`, written to `<scratch>/phase.txt` | exit 0, 738 lines, `bytes: 106255 in the file, 56142 in its hunks, 49903 in its records`, no `not printed whole:` line |
| a `python3` read of both files' bytes, cut at the second line end and at the first `\n==> <item>/routing.md: ` | `fix 62152 56142 5800` and `phase 106255 56142 49903`, equal to the `bytes:` lines |
