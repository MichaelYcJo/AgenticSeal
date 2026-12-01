# Review round 1: 1796088912-a-range-reads-the-change

```iadd
target: 9ed28303 against release/next
```

The round reviewed the branch against `release/next` at `3ea40baa`, its merge base. It worked in a `git clone --no-local` of the branch at `9ed28303`, under the round's scratch directory. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md` and `trail/phases/phase-1.md`. No `pr.<lang>.md` stands, and none is owed, because `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared.

The code holds the frame. `agentic range` cuts each hunk's paragraph and unit at `BOUND` lines from its own lines, names the bound on the file's second line and in the summary, and marks each cut hunk. The round found three defects, all in text. Finding 1 is a sentence of the builder's rule that still promises what the bound now cuts. Finding 3 is the method that left finding 2: the phase record holds no account of the builder's read of its range, and the sample search that read owed would have printed the test module's comment that finding 2 names.

## Findings

### 1. The builder's rule still says the range file holds a case's name and docstring, which the bound now cuts for a change deep in a long case

```iadd
severity: should
location: `skills/implement/SKILL.md:310-318`
evidence: executed `git grep -n -F -e "docstring and comments" -e "name, docstring" -- .` at `9ed28303`; read `skills/implement/SKILL.md:303-318`, `skills/implement/scripts/range_read.py:46-50`, `agentory/threads/1796088912-a-range-reads-the-change/frame/plan.md:19`, `agentory/threads/1796088912-a-range-reads-the-change/frame/design.md:37`
```

Why it matters: the builder reads this paragraph to learn what the range file gives it. The first sentence says the file holds "every hunk of the range with the paragraph and the unit around it, a case's name, docstring and comments among them". The next sentence but one says a hunk prints no line further than the bound. A builder reads the first sentence as a promise that the case's name is in the file. The frame says it is not: the `chosen` row of `frame/plan.md` *Alternatives considered* on a cap (line 19) names the failure, "a function longer than the bound prints without its first lines where the change stands far below them". The script's docstring (`range_read.py:46-50`) and the code (`range_read.py#_paragraphs`, `low, high = max(first, at - BOUND), min(last, end + BOUND)`) cut those lines too. So the paragraph states the old fact and then the new one, and the reader has to choose between them. That breaks the one-reading rule of `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다*. Design *Scope* item 3 asks for one statement: "the file holds each hunk with the paragraph and the unit around it no further than the bound the file's second line names".

The search in `evidence:` printed `skills/implement/SKILL.md:312` as the one statement of the fact in a shipped text. It also printed `skills/code-review/SKILL.md:253` and `skills/settle/scripts/rules.py:270`, which are about other facts, and two cells of this work item's `frame/plan.md`, which state the cut. The search is a sample, since a statement in other words escapes it. The snippet keeps the two phrases that `tests/text/test_a_moved_rule_leaves_its_definition.py#test_the_builders_read_of_a_hunk_stops_at_the_bound_the_file_names` reads, "the bound the file's second line names" and "says so on its header line".

```markdown
(contract rule 17). The builder reads that file to its last line. It holds
every hunk of the range with the paragraph and the unit around it, up to
the bound the file's second line names, so a case's name, docstring and
comments print where they stand within that bound of the hunk's own lines.
A hunk the bound cut says so on its header line. The file holds a keep
file's hunk alone at its own lines, and then each file of
`agentory/threads/<work-item-id>/` that states the present, whole: `routing.md`,
`frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and
`changelog.md`. A coordinate or a
```

```iadd
verdict: fixed 7c76f1f3
answer: The finding holds: the paragraph's first sentence promised a case's name, docstring and comments while a later sentence cut them at the bound, against design *Scope* item 3's one statement. The snippet was read against design *Scope* item 3, the `chosen` row of `frame/plan.md` *Alternatives considered* on a cap, `range_read.py#_paragraphs` and the case `tests/text/test_a_moved_rule_leaves_its_definition.py#test_the_builders_read_of_a_hunk_stops_at_the_bound_the_file_names`, and its substance holds; the pass wrote the fix in its own words so the bound and the lines it bounds stand in one sentence. The first sentence now says each hunk prints with its paragraph and unit up to the bound the file's second line names, and that a line of either, a case's name, docstring or comment among them, prints only where it stands within that bound of the hunk's own lines; "A hunk the bound cut says so on its header line." follows; a keep file's hunk prints alone at its own lines; and after the hunks the file holds the records whole. The later sentence that stated the bound a second time is gone. The case's four facts stand, and it passes. The evidence's search, `git grep -n -F -e "docstring and comments" -e "name, docstring" -- .`, run again at `df1c1bf7`, prints `skills/implement/SKILL.md:313`, the rewritten sentence, which states the bound; `skills/code-review/SKILL.md:253` and `skills/settle/scripts/rules.py:270`, which state other facts, as the finding says; and lines 18, 21 and 28 of this record, the finding itself. `git grep -n -i -e "hunk alone" -e "paragraph and the unit around" -e "name and docstring" -- . ':!agentory/threads'` printed `skills/implement/SKILL.md:311` alone. Both searches are a sample: a statement of the old fact in other words is not reached by them. The narrow set at `df1c1bf7`: `bin/test tests/skills/test_range_read.py tests/hooks/test_edit_leaves_copies.py tests/lib/test_gaps.py tests/skills/test_mutation_check.py tests/skills/test_pact_check.py tests/skills/test_passages.py tests/skills/test_pr_body.py tests/skills/test_test_layout.py tests/test_censuses.py -q`, 813 passed, and `bin/test tests/text tests/behaviour -q`, 942 passed and 11 skipped (executed).
```

### 2. The test module's comment says the command switches off git's joining of nearby hunks, which its `-W` print does not

```iadd
severity: should
location: `tests/skills/test_range_read.py:40-44`
evidence: executed `git grep -n -i -e 'nearby hunks' -e 'hunks joined' -- . ':!agentory/threads'` at `9ed28303`; read `skills/implement/scripts/range_read.py:94-103`, `skills/implement/scripts/range_read.py:430`
```

Why it matters: the comment over `HOSTILE` says of the joining of nearby hunks, among the other settings it lists, "The command switches each off". The code does not do that for one call: `range_read.py:430` runs `git diff -W` with no `--inter-hunk-context=0`. Commit `48379c6f` rewrote the script's docstring to say so (`range_read.py:94-103`), and `gaps.md` `## Not done` records the gap. The comment in the test module still states the old fact. Whoever next edits these cases is the reader. That reader meets two texts that disagree about which settings the command switches off. They may write the `diff.interHunkContext` case that `gaps.md` asks for on the wrong premise.

The search in `evidence:` printed two lines, `range_read.py:96` and `tests/skills/test_range_read.py:42`, and the first is the corrected docstring. The search is a sample, since a statement in other words escapes it.

```python
# A configuration that would put text into what `git diff` prints, or take a
# path out of it: an external diff and a textconv filter that each fail,
# colour on every command, nearby hunks joined, and every submodule ignored.
# The command switches each off, except the joining of nearby hunks in its
# `git diff -W` print, which the script's docstring states under "Edge
# cases". An oracle below asks git with the switches that bear on a text
# path's print.
```

```iadd
verdict: fixed 4d46d43f
answer: The finding holds: `range_read.py#_prose` runs `git diff -W` with no `--inter-hunk-context=0`, so the comment over `HOSTILE` stated a switch the command does not make. The `-W` call stays as design *Scope* item 10 leaves it, and the `gaps.md` `## Not done` paragraph keeps its place. The snippet was read against the code and the module, and the pass took it with one sentence more: the oracle's `PLAIN` passes `--inter-hunk-context=0`, so the oracle switches the joining off in its `-W` print where the command does not, which the snippet's last sentence left a reader to infer from the word "switches". The comment now says the command switches each setting off except the joining of nearby hunks in its `git diff -W` print, as the script's docstring states under "Edge cases", and that an oracle asks git with `PLAIN`, which switches that joining off in its `-W` print too. The evidence's search, `git grep -n -i -e 'nearby hunks' -e 'hunks joined' -- . ':!agentory/threads'`, run again at `df1c1bf7`, prints `skills/implement/scripts/range_read.py:96`, the corrected docstring, and `tests/skills/test_range_read.py:42` and `:43`, the list of settings and the corrected sentence; none states that the `-W` print switches the joining off. The sample the phase's read owed, `git grep -n -i -e 'inter-hunk' -e 'interHunkContext' -e 'joining of' -- . ':!agentory/threads'` at `df1c1bf7`, prints `range_read.py:96` and `:99`, the corrected bullet, `:422` and `:449`, the two `-U0` calls that pass the flag, and `tests/skills/test_range_read.py:43`, `:46`, `:51` and `:54`, the corrected comment, `HOSTILE`'s setting and `PLAIN`; none states the old fact. It is a sample: a statement in other words is not reached by it. `uvx ruff check` and `uvx ruff format --check` on the module: clean. The narrow set is the one finding 1's close block quotes (executed).
```

### 3. The phase record holds no account of the builder's read of its range, and the sample search that read owed was not taken

```iadd
severity: should
location: `agentory/threads/1796088912-a-range-reads-the-change/trail/phases/phase-1.md:3-49`
evidence: executed `grep -n -e 'agentic range' -e 'git grep' agentory/threads/1796088912-a-range-reads-the-change/trail/phases/phase-1.md agentory/threads/1796088912-a-range-reads-the-change/gaps.md` at `9ed28303`; read `skills/implement/SKILL.md:344-356`, `agentory/threads/1796088912-a-range-reads-the-change/gaps.md:11`
```

Why it matters: `skills/implement/SKILL.md` *The account of that read quotes its commands and describes no read in other words* (lines 344 to 356) asks for one account of the builder's read. It names the commit the read ran at. It quotes the `agentic range` line with the lines the command printed, and each `git grep` of the sample. The orchestrator writes it into `trail/phases/phase-N.md` `## What this phase found`. The search in `evidence:` printed two lines of the phase record. Line 47 is the frame's absence search from the *Verified by* cell. Line 49 is the run on the real path in a clone. Neither is the builder's read of its own range. No line quotes that read's command, its output or a `git grep` of the sample. `gaps.md:11` says "The read of this phase's range met that sentence", so the read ran, but the record holds it only in other words.

The missing sample is what left finding 2 standing. The read reworded the docstring's statement that git's joining of nearby hunks is switched off. The builder's rule then asks for a `git grep` on that statement's words, and finding 2's search prints the test module's comment as the one other statement. The account names no such search and no reason the comment stands. So the account's claim to a whole read is a claim this round could not verify, and the one place it reached is a statement the read missed.

The fix is an account and not a snippet, since only the crafter's hand-back holds the read's output. The orchestrator copies it from the hand-back into `## What this phase found` under its own bold lead: the commit, the `agentic range agentory/threads/1796088912-a-range-reads-the-change --from 3ea40baa --out <file>` line as typed with the lines it printed, and each `git grep` of the sample. Where the hand-back holds no sample search, the record says so. The fix pass for finding 2 then runs the search on the docstring's reworded statement and quotes it there.

```iadd
verdict: fixed df1c1bf7
answer: The finding holds: the phase record held no account of the builder's read of its range, and that read's sample ran no `git grep` on the words of the edge-case bullet it reworded. `skills/implement/SKILL.md` *The account of that read quotes its commands and describes no read in other words* gives the account's place in `trail/phases/phase-N.md` to the orchestrator for a phase; this pass wrote it there itself, since `agents/crafter.md` names the phase record among the crafter's writes and the spawn handed this finding to the pass, and the orchestrator reads it before it commits the round record. The record's `## What this phase found` now holds two paragraphs under their own bold leads, **The builder's read of its range** and **The sample of the read**, copied from the phase 1 hand-back: the commit the read ran at, `da443628`; the `agentic range` line with the three lines it printed; the three corrections with their commits; the commands that printed the corrections' hunks with their lines; the three `git grep` runs of the sample and each place they printed that stands, with why; and that the sample ran no search on the reworded bullet's words, so it did not reach the comment of finding 2. The proposal's `--from 3ea40baa` does not match the read: it ran `--from 950806e7`, HEAD as the phase began, as `skills/implement/SKILL.md` *Before the builder closes a phase or a fix pass, its range and the work item's records are read whole against HEAD* has it, and the record quotes that. Each command is quoted as typed except that `<scratch>` and `<worktree>` stand for the absolute paths, which hold the user's name and which the `real_identifiers` census of `tests/behaviour/test_every_tracked_file_meets_every_census.py` refuses in a tracked file; the record says so. The search on the reworded statement is quoted in finding 2's close block. The evidence's search, `grep -n -e 'agentic range' -e 'git grep' agentory/threads/1796088912-a-range-reads-the-change/trail/phases/phase-1.md agentory/threads/1796088912-a-range-reads-the-change/gaps.md`, run again at `df1c1bf7`, prints lines 47 and 49, as the finding names, and lines 51 and 53, the new paragraphs; `gaps.md` prints no line. The narrow set is the one finding 1's close block quotes, the census among it (executed). The pass's read of its range ran at `df1c1bf7`, HEAD after its last fix commit, with `<scratch>` standing for the crafter's scratch directory, an absolute path holding the user's name: `bin/agentic range agentory/threads/1796088912-a-range-reads-the-change --from 9ed28303 --out <scratch>/fix-1/range-fix-1.txt` printed `agentic range: 9ed28303a2a78ea251973037112b0322ab864761..df1c1bf7e8fdbf9905cbf5e08e299caa6f67739f`, `wrote: <scratch>/fix-1/range-fix-1.txt, 439 lines` and `bound: 40 lines, printed hunks cut at it: 0`. The file was read to its last line, and the read corrected no statement. It left standing two statements of `trail/phases/phase-1.md` that HEAD does not bear out, each missed by the read: at line 51 a count of four case docstrings over the line length, where `48379c6f` shows three, and at line 53 the sentence that what the sample printed stands, over a list that left out the lines in the range's files; `trail/rounds/round-2.md` findings 1 and 2 name them, and `c29140e5` corrects both. The searches the close blocks of findings 1 and 2 quote, and `git grep -n -i -e 'switch.* off' -e 'switched off' -- lib docs skills/implement agents` at `df1c1bf7`, which printed `range_read.py:96` and `:99` as the lines on git's options and the rest on other switches, are its sample; a statement of either fact in other words stands where they do not reach.
```

## Confirmations

What matched: the cut, read at `skills/implement/scripts/range_read.py#_paragraphs`, satisfies design *Scope* item 1. Each hunk's widening, to its paragraph and to the `-W` hunk that holds it, is cut at `BOUND` lines from its own lines (`_anchor`'s first and last line). Spans are joined after the cut. Every line a hunk adds, changes or deletes prints, since the span always holds the hunk's own lines. The mark compares each held hunk's uncut widening with the span's edges, so it holds where a hunk joined into the span reaches past it, as *Data & interfaces* H1 asks. Read, and probed for a hunk that deletes the first three lines of a 200-line paragraph and for a change to the last line of a 300-line function that ends the file (see `## Probes`).

What matched: the file's second line, the mark, the summary's line and both head lines stand once each, as the constants `BOUND_LINE`, `CUT`, `CUT_COUNT`, `PROSE_HEAD` and `WHOLE_HEAD`. The phase record's choices from the `left to the build` rows (`phase-1.md:7`) match the code. The summary's line stands third, after `WROTE`, as both the record and the module's docstring say (read). The help text writes the number from `BOUND`, and the help line in `skills/implement/scripts/agentic.py` holds no number (read).

What matched: the phase record's decisions on git's header line for a cut hunk, the rename of `_bound` to `_paragraph`, and the oracle `hunks` read unstripped each stand in the code as described (read at `range_read.py#_paragraphs`, `range_read.py#_paragraph`, `tests/skills/test_range_read.py#hunks`).

What matched: the run on the real path holds design A1. The round repeated it in its clone: one line of `tests/skills/test_session_cost.py` inside `Test_main`, line 3,008, was changed and committed. `bin/agentic range agentory/threads/1796088912-a-range-reads-the-change --from HEAD~1 --out <scratch>/real-path-range.txt` exited 0 and printed `bound: 40 lines, printed hunks cut at it: 1`. The file's second line is the `BOUND_LINE` the phase record quotes, and the path's part is 88 lines under `@@ -2968,81 +2968,81 @@ [cut at the bound]`, as the crafter claimed (executed).

What matched: the mutation table's coordinates hold where reading can check them. `range_read.py` is the same file at `fae68585` and `e2178b33` (executed, `git diff --quiet fae68585 e2178b33 -- skills/implement/scripts/range_read.py` exited 0). `e2178b33..fe3b8b97` changes docstrings and comments alone in `skills/` and `tests/` (executed, `git diff e2178b33 fe3b8b97 -- tests/ skills/`). `cuts += cut` stands twice in the file, which is why M11 was refused (read). The mutations themselves were not re-run.

What matched: the phase's absence search, `git grep --no-color --no-line-number -e 'paragraph or unit around it' -e 'each hunk widened to its paragraph at HEAD <==' -e 'each hunk with its paragraph at HEAD <==' -- . ':!agentory/threads/1796088912-a-range-reads-the-change'`, prints no line at the target. The round's search for `paragraph or unit` across the tree outside the threads printed only the rewritten lines of `skills/implement/SKILL.md:316` and `range_read.py`, each of which states the bound (executed).

What matched: `gaps.md` `## Not done` is accurate. Both `-U0` calls pass `--inter-hunk-context=0` (`range_read.py:422`, `:449`) and the `-W` call at `:430` does not (read). The rewritten docstring bullet says what the code does. Design *Scope* item 10 keeps the git options out of this work, and the spawn gives the row's home to the orchestrator, so the round opens no finding on the gap itself. The round's probe of the gap did not settle git's behaviour (see `## Probes`), so the crafter's executed claim that `-c diff.interHunkContext=20` joins the units stays the crafter's.

What matched: `docs/running/what-a-script-gates.md` *The checks* is not edited in the diff, and the `from:` of the design's `## Rule changes` block stands verbatim in the row of `agentic range` at `docs/running/what-a-script-gates.md:113` (executed, `grep -n -F`). No other work item's design on the branch names that section in its `## Rule changes` (executed, an `awk` over each `frame/design.md`'s `## Rule changes`). So *Record against another work item's frame* finds no overlap. `frame/plan.md` *Overlap with the release* holds #1703's and #1721's rows as read on 2026-12-01.

What matched: design F3's percentages follow from its counts. 971,267 less 159,792 is 811,475, and 491,747 less 159,792 is 331,955, a cut of 59%. 1,355,404 less 546,844 is 808,560, and 984,420 less 546,844 is 437,576, a cut of 46%. The 70% and 42% of the cited repository follow the same way (read, computed by the round).

What matched: each quote of `pr.md` stands in the file it names (executed, `grep -q -F` of each quote in its file). The changelog fragment's statements of the mark, the second line, the summary and the help texts match the code (read).

What matched: the new cases of `tests/skills/test_range_read.py` each hold one row of design *User scenarios & acceptance*, as `phase-1.md:19` maps them. Each was read against the tree's cases of `_paragraphs` and `main` in the same module: the A2 case stands beside the tree's `-W` case and adds the edge at the bound, the missing mark and the zero count. No new case covers only what its group already covers. The A8 case's second assertion, that the second line holds the number, pins the `{bound}` field of `BOUND_LINE`, which the equality before it does not.

What matched: the narrow modules pass at the target. `bin/test tests/skills/test_range_read.py tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist` in the clone gave 62 passed, and `tests/skills/test_range_read.py` collects 41 cases, as the phase record says (executed).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. The crafter labels the suite `unverified`, which is honest, since the phase record's tree-wide run failed one case and the full suite did not run | `gaps.md` `## Not verified` | the orchestrator, by `skills/agent-contract/SKILL.md` rule 2, after the rounds |
| Whether 40 lines is the bound that costs builders least | `frame/questions.md` Q1 | a measurement over later releases, as Q1 states |
| The mutation runs M1 to M17, which the round read and did not re-run | `trail/phases/phase-1.md:23-41` | the crafter's executed claim; the inspector where it weighs it |
| The issue's figures for the cited repository's #393 and #54 | design F12 | the issue's author, as F12 states |

## Probes

| Command | Result |
|---|---|
| `clone/.venv/bin/python -m pytest test_tmp_round1.py -q -s -p no:cacheprovider -p no:xdist --rootdir .`, in the round's scratch directory, three cases against the clone's `range_read.py` | One passed and two failed, on the probe's own split of the file, which took git's `diff --git` line as the hunk header. Each failed case printed what it needed before the assertion. A hunk that deletes the first three lines of a 200-line paragraph prints `@@ -1,44 +1,41 @@ [cut at the bound]`, the three deleted lines and HEAD's 41 lines from line 1, in 49 lines with git's four header lines. A change to the last line of a 300-line function that ends the file prints 47 lines: git's four header lines, a header, the deleted and the added line, and 40 lines of HEAD above the change. Both match `_paragraphs` as read. The passing case, `diff.interHunkContext=20` over three packed functions, did not isolate the setting: with no blank line, the paragraph alone already spans the file. It settles nothing about the `-W` join |
| `bin/agentic range agentory/threads/1796088912-a-range-reads-the-change --from HEAD~1 --out <scratch>/real-path-range.txt`, in the clone after a commit that changes line 3,008 of `tests/skills/test_session_cost.py` | exited 0; `bound: 40 lines, printed hunks cut at it: 1`; the path's part is 88 lines under `@@ -2968,81 +2968,81 @@ [cut at the bound]` |
| `bin/test tests/skills/test_range_read.py tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist`, in the clone at `9ed28303` | 62 passed |
