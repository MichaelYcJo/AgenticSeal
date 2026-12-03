# Review round 4: 1796274095-the-readings-leave-the-rolling-log

```iadd
target: ff11bdd99, fixes 846bc6730..ff11bdd99
```

This round verifies round 3's fix pass. It read the fix range `846bc6730..ff11bdd99` in a `git clone --no-local` at `ff11bdd99` under the round's scratch directory. The range holds no merge of the base (`git log --merges 846bc6730..ff11bdd99` printed nothing). The round reviewed only the code the range changed: `as_text` and the module docstring's bullet in `.github/scripts/release_readings.py`, and the changed and added cases of `Test_as_text` in `tests/github/test_release_readings.py`. The only record the range changed is `trail/rounds/round-3.md`, which gained its two close blocks. The round also read the work item's records whole at the target: `routing.md`, the three frame files, `frame/keep-3.txt`, `gaps.md`, `changelog.md`, the three phase records and the records of rounds 1 to 3.

Carried from earlier rounds and not re-established: phase 3's search against `frame/keep-3.txt`, phase 1's read-only real path and round 3's `bin/agentic rules --check`. The range touches no file those runs read and no frame file. Round 3's coordinates for `as_text`, `fold`, `is_reading` and `lib/blocks.py#gfm_lines` were opened again, and nothing round 3 concluded about them was taken over.

The orchestrator asked whether `as_text`, as it stands, still reads anything in its own way that GitHub reads otherwise, answered by enumeration. The answer is under `## Confirmations`. In short, `as_text` still reads two things otherwise than GitHub: which lines are blank, and the columns of a tab after the quote's `> `. Neither lets anything a reading holds reach past its quote. Each changes only how a line of whitespace or a tab-indented line draws, so neither is a finding.

## Findings

This round opens no finding.

## Confirmations

```iadd
confirms: round-3#1
```
What holds: `as_text` reads its lines with `gfm_lines(body, keepends=True)` (`.github/scripts/release_readings.py:217`), which ends a line at `\n`, `\r\n` or a lone `\r` and nowhere else (`lib/blocks.py:122`, `:389-395`). Each line after the mark is escaped and quoted within its own text, and its ending is written back after the quote (`:221-225`). The close claimed that the fix keeps the four kinds of input the replaced lines handled, and each is held: the mark's line as it is (`tests/github/test_release_readings.py:279`, `:286`), the escape with a backslash pair left (`:258`), a later line quoted and a blank line as `>` (`:258`, `:294`), and CRLF lines (`:282`, and the id `CRLF`). The close also claimed the fix was seen red, with 4 failed against the module at `e1430a247`. This round put that module back in the clone and ran the test file at the target: 5 failed. They are the four the close names and `test_accepts_an_empty_body_as_it_is`, which `f54dee4ce` added after that run, and which the old code fails by returning `>`. The close claimed that 2 of 9 mutants survived and that `f54dee4ce` closed both. Reading settles each: with the guard at `:218-219` removed, `as_text("")` raises on `lines[0]`, and with `text` in place of `text.strip()`, a line of two spaces is written `>` followed by three spaces. So `:299` and `:294` fail against each mutant. The class: 40,000 seeded bodies built from what each part of `as_text` reads, with the mark's line ended five ways, each rendered with `cmarkgfm` beside a second reading and an unread pull request. Every one drew one `<details>`, one `</details>`, the second reading's link and the unread line in a paragraph. Executed (`## Probes`).

```iadd
confirms: round-3#2
```
What holds: a body of the mark alone gives `gfm_lines` one line and no line after it, so `as_text` returns the mark (`.github/scripts/release_readings.py:225`). `fold` strips each body first (`:242`), so a body of the mark followed by blank lines takes the same path. `test_accepts_the_mark_alone_as_it_is` (`tests/github/test_release_readings.py:303`) holds the path, and it failed against the module at `e1430a247` in this round's run. Executed.

What matched: what `as_text` reads, taken apart into each operation it performs on the body (contract rule 12), and set beside how GitHub reads the same text:

- **What it is given.** `fold` passes `reading.body.strip()` (`:242`). A reading's body starts with the mark's `<`, so only its end changes. Python's whitespace there draws nothing, and the mark's line is the one `is_reading` read (`:126-127`).
- **The line split** (`:217`). It ends lines where CommonMark does, at LF, CR and CRLF. U+2028, U+2029, NEL, a form feed, a vertical tab and `\x1c` end no line for either. The probe placed each of them before a tag or a fence run, and each drew one fold. This read now matches GitHub's.
- **The mark's line, left as it is** (`:225`). `is_reading` gathers a body only where this line, with Python's trailing whitespace removed, is the mark. So whatever stands after the mark on it is whitespace and holds no `<`. The line opens an HTML comment block, which ends on the same line because the line holds `-->`. The probe's mark followed by `\x1c` and a lone CR before a fence drew one fold.
- **The ending taken off and written back** (`:222`, `:224`). A line from `gfm_lines` holds one ending at most, at its end. So `rstrip("\r\n")` takes off exactly that ending, and `line[len(bare):]` writes it back.
- **The escape** (`:97`, `:223`). It reads a backslash and the character after it as a pair, and writes every other `<` as `&lt;`. Where GitHub reads `\<` as an escape, the `<` draws as text. Where GitHub reads the backslash literally, in a code span or a code block, a `<` opens no tag either. So a `<` the escape leaves raw never opens a tag. The escape now runs within one line, so a backslash at a line's end pairs with no ending. The probe's `\\<`, an escaped backtick before `\<`, a code span of one backslash before `\<`, three backslashes before `<`, and a backslash ending a line before a tag on the next all drew one fold. This read matches GitHub's.
- **The quote's prefix, `> `** (`:224`). GitHub reads a quote's content after `>` and one space, and keeps the columns of the spaces that follow. A tab moves to the next column that is a multiple of four, counted from the start of the line. So a line of a reading indented by one tab has two columns of indent after `> `, where it had four. The probe drew a tab-indented code line as code on its own, and as a paragraph inside the quote. The words stay inside the quote, and only the code box is lost. H3 fixes the prefix as `> ` (`frame/design.md:117`). Keeping the columns of a tab would mean reading the line's leading whitespace as GitHub does, and that is the kind of Markdown reading the orchestrator chose to leave out after round 2 (`frame/plan.md:85`). The note's reader does nothing otherwise for it, so it is no finding.
- **The blank test** (`:224`). Python's `str.strip` treats more characters as space than GitHub does. GitHub's blank line holds only spaces and tabs. So a line holding only a no-break space, a form feed or a vertical tab is written `>`, where GitHub draws a paragraph of that character. The line still stands inside the quote and opens nothing. The probe wrote a no-break-space line between `a` and `b` as `>`, which parts them into two paragraphs, where the same lines on the pull request form one paragraph. That is read from CommonMark's blank line, and the probe rendered no comparison. The only difference is a character that draws as space, so this is no finding. Round 3 weighed the same read and came to the same answer.
- **The guard for an empty body** (`:218-219`). `fold` never passes an empty body, since every reading's body starts with the mark. Only `test_accepts_an_empty_body_as_it_is` reaches the guard. The case holds no fact the frame states, and it pins a branch the fix's `lines[0]` would otherwise raise on, so it is no finding.

Some constructs `as_text` does not read, and GitHub reads them across the whole note. Round 3 found that a footnote's text draws at the note's end. This round's probe found that a link reference definition in one reading resolves a reference in the next (`test_tmp_link_reference_reaches_the_next_reading`). Neither opens a fold or moves a link of the note's own, since `link` writes each link inline (`:228-229`). Only an owner, a member or a collaborator is gathered (`:181`). H3 chooses to read none of a reading's Markdown, so these follow from the handover and are no finding.

What matched: the new cases were read against their group. `agentic layout --pairs` names `test_a_lone_cr_ends_a_line_and_the_line_after_it_is_quoted` (`tests/github/test_release_readings.py:286`) and `test_a_line_of_spaces_is_a_quote_line_alone` (`:294`) as a pair with equal bodies once strings are normalised. Each is one assertion on `as_text`, and the strings are what each holds. The first holds the line split at a lone CR after the mark's line, and the second holds the blank test's branch for a line of spaces. Neither covers what the other does, so they are no duplicate. The id `a fence after a lone CR` (`:339`) holds the same split rendered, after a mark's line ended by LF, which no unit case holds. Read and executed.

What matched: the records a later step acts on hold against the target. H3 says that the mark stands as it is, that each later line is quoted with `> `, and that a blank line is `>` (`frame/design.md:117`). The code writes a blank line as `>` followed by the line's own ending, which is still the quote line H3 names. S15 (`:105`) and the Judgments row (`frame/plan.md:85`) state nothing the fix changed. The rows of `gaps.md` `## Not verified` and `changelog.md` name no behaviour of a line ending. Read.

What matched: `git grep` over the module for `split("\n")`, `splitlines`, `partition`, `.strip()` and `rstrip` printed five lines: `:127`, `:143`, `:222`, `:224` and `:242`. Each is weighed above, except `:143`, which strips `gh`'s error text. So the line split at `:217` is the module's only reading of lines, and `is_reading` shares it. Executed.

The six notices `skills/code-review/scripts/chain_check.py --worktree` printed at `frame/design.md:144`, `:153` and `:160` were weighed again, and none is a finding. The range changed no frame file, and the pins they name are the ones rounds 1 to 3 weighed. The run printed no notice for the `File length` key, which `agentory/config.json` does not hold.

The `tests` workflow run 47051606067 at `ff11bdd99` completed with every job a success, the four Windows legs among them (`gh run view 47051606067 --json status,conclusion,headSha,jobs`, executed). Ending the Windows rows of `gaps.md` `## Not verified` is the orchestrator's.

This round leaves nothing open. What comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub's comments API returns a lone CR in a body as it was posted. Finding out needs a posted comment, which contract rule 6 withholds from this round. The fix holds either way: a body without a lone CR takes the LF and CRLF paths the cases hold | `.github/scripts/release_readings.py:217` | the orchestrator, should it want the path's reach measured |
| Whether GitHub's renderer reads each probed body as `cmarkgfm` does. Every rendering this round made ran `cmarkgfm` with unsafe HTML on, as the module's cases do, and no rendering ran on github.com | `## Probes` | the person of `frame/questions.md` Q2, who reads the first note with readings |
| The publish run on GitHub's runner that writes the first note with readings | `.github/workflows/publish-release.yml` | the person of `frame/questions.md` Q2 |
| The broad gate, labelled unverified | the branch | the orchestrator, after this round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_release_readings.py tests/github/test_publish_release_note.py -q` | exit 0, 149 passed |
| `bin/test tests/github/test_release_readings.py -q -n0 -p no:randomly`, with `.github/scripts/release_readings.py` checked out at `e1430a247` and then restored | exit 1, 5 failed and 57 passed: the CRLF blank-line case, the lone-CR case, the empty-body case, the mark-alone case and the id `a fence after a lone CR` |
| `bin/test tests/github/test_tmp_probe_round4.py -q -s -n0 -p no:randomly`: 20 enumerated bodies, one rendering of a tab-indented line, one of a link reference definition across two readings, and a seeded fuzz of 40,000 bodies from 54 tokens | exit 0, 23 passed. Each enumerated body that `is_reading` gathers drew one fold, and U+2028 on the mark's line is not gathered. The tab-indented line drew as code on its own and as a paragraph inside the quote. The definition in reading 3 resolved the reference in reading 4. The fuzz rendered 40,000 readings, and none broke the fold |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, run with the tree's copy and with the installed 0.49.0 copy, after the record was written | exit 0 from each. Each printed the six `frame/design.md` notices weighed above, and the missing gate record and inspection file, and refused nothing of this record. Neither printed a round owed after round 3 |
