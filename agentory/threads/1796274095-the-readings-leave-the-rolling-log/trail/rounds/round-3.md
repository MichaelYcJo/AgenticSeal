# Review round 3: 1796274095-the-readings-leave-the-rolling-log

```iadd
target: 846bc6730, fixes 7ad55cccd..846bc6730
```

This round verifies round 2's fix pass. It read the fix range `7ad55cccd..846bc6730` in a `git clone --no-local` at `846bc6730` under the round's scratch directory. The range holds no merge of the base. It also read the work item's records whole at the target: `routing.md`, the three frame files, `frame/keep-3.txt`, `gaps.md`, `changelog.md`, the three phase records and `trail/rounds/round-1.md` and `round-2.md`. The round reviewed only the code the fix range changed: `.github/scripts/release_readings.py`, `tests/github/test_release_readings.py` and `tests/github/test_publish_release_note.py`. It also read the records the range changed: `gaps.md`, and the fold of `846bc6730` in `frame/design.md` S15 and H3 and in `frame/plan.md` *Judgments of the run*.

Carried from round 1 and not re-established: phase 3's search against `frame/keep-3.txt` and phase 1's read-only real path. The fix range touches no file those runs read. `bin/agentic rules --check` was run again, because the range changed `frame/design.md`. Round 2's coordinates for `as_text`, `fold` and the cases of `Test_as_text` were opened again, and nothing round 2 concluded about them was taken over.

## Findings

### 1. A reading whose lines end in a lone CR keeps a tag raw on the mark's line and lets a fence leave the quote, so the rest of the note draws as code

```iadd
severity: must
kind: handover mismatch
location: `.github/scripts/release_readings.py:202-220`, `.github/scripts/release_readings.py:27-33`, `tests/github/test_release_readings.py:257-337`
evidence: executed `bin/test tests/github/test_tmp_probe_round3.py -q -s -n0 -p no:randomly` and `bin/test tests/github/test_tmp_probe_round3_fix.py -q -s -n0 -p no:randomly` in the clone (`## Probes`); read `.github/scripts/release_readings.py:119-126`, `.github/scripts/release_readings.py:202-220`, `.github/scripts/release_readings.py:237`, `lib/blocks.py:122`, `lib/blocks.py:389-395`; executed `git grep -n -i 'line after\|each line\|lines after\|is quoted' -- .github/scripts/release_readings.py tests/github/test_release_readings.py tests/github/test_publish_release_note.py agentory/threads/1796274095-the-readings-leave-the-rolling-log/frame`
reopens: round-2#1
recurs: round-2#1
```

Why it matters: round 2's close does not hold, because `54683aeab` left one way for a reading to reach past its quote. The close claims that "no line stays unquoted". `as_text` finds the mark's line and the lines it quotes by `\n` alone (`release_readings.py:214`, `:219`). GitHub ends a line at `\n`, at `\r\n` and at a lone `\r`. So a GFM line that follows a lone `\r` stays unquoted, and on the mark's line it stays unescaped too. The unit is `as_text`, the function round 2's finding 1 named. H3, folded in `846bc6730`, states: "The body's first line, H1's mark, stands as it is. Each line after it is quoted with `> `", and nothing a reading holds reaches past its quote. S15 promises that a reading that leaves a fence open opens and closes no fold.

The module already reads lines otherwise in two places. `is_reading` reads the first line with `lib/blocks.py#gfm_lines` (`release_readings.py:125`), which splits at a lone `\r` (`lib/blocks.py:122`). So a body of `<mark>\rsays\r<details>` is gathered as a reading. `as_text` then takes that whole body as the mark's line, leaves its `<details>` raw, and appends `>`. The first probe rendered four such bodies with `cmarkgfm` in the block, followed by a second reading and an unread pull request:

- `<mark>\rsays\r<details>`: two `<details>`. The tag on the mark's line opens a second fold.
- `<mark>\nsays\r` followed by a fence opener, `\n` and `x`: the quote holds `says`, and the fence opener stands outside it. The fence runs to the end of the note. The block holds no `</details>`. The second reading's link and the line for unread pull requests draw inside code. This is round 1's second failure, the fence that runs past the reading.
- `<mark>\r` followed by a fence opener, `\r<details>`: no `</details>`, and the rest of the note is code.
- `<mark>\nsays\r</details>\r`: one fold. The `<` is escaped, and the line is read lazily into the quote's paragraph.

The class was listed by taking `as_text` apart into its parts (contract rule 12). The parts are the split of the mark's line from the rest, the escape of `<` over the rest, the split into the lines it quotes, the test for a blank line, and the case where no line follows. The escape does not depend on lines, so a lone `\r` leaves no `<` raw after the mark's line. The two splits are where the lines are read otherwise than GitHub reads them. The blank-line test uses Python's `str.strip`, which takes more characters as space than GFM does. Such a line becomes a blank quote line, which still stands inside the quote and opens nothing. The case where no line follows is finding 2. Whether GitHub's comments API returns a lone `\r` as it was posted was not run: the probe gave the module the string directly. A `--says` file with old Mac line endings, posted by `gh pr comment --body-file`, is one way such a body arises.

The fix reads the lines as GitHub does, with `gfm_lines`, which the module already loads. Each line keeps its own ending, and each line after the mark is escaped and quoted. A body of the mark alone has no line after it, so it is the mark (finding 2). The second probe ran this `as_text` in place of the module's. It ran over the first probe's six bodies and over one more body, a fence opener after a lone `\r`. It also ran over the 17 bodies of `test_nothing_a_reading_holds_reaches_past_it`, three of the four line cases of `Test_as_text`, and `Test_block.test_accepts_readings_as_a_fold_counted_in_its_summary`. Each rendered body drew one `<details>`, one `</details>`, the second reading's link, and the unread line in a paragraph. The fourth line case, `test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone`, failed only on its pinned form: the fix keeps a blank CRLF line's `\r` as `>\r`, where the case pins `>`. The snippet changes that case.

What the replaced lines handle, and what the fix keeps:

- The mark's line left as it is: kept, with its own line ending.
- A `<` that no backslash escapes written `&lt;`, and a backslash pair left: kept. The escape runs within each line. A backslash at a line's end escapes no `<`, so the result is the same.
- Each line after the mark quoted with `> `, and a blank line as `>`: kept. A line is now one that GFM ends, and a blank line keeps its line ending.
- A body of CRLF lines: kept. `\r\n` ends one line.

The search `git grep -n -i 'line after\|each line\|lines after\|is quoted'` over the module, its two test files and the frame printed the module docstring's bullet (`release_readings.py:29-30`), `as_text`'s docstring (`:204`), the docstring of `test_refuses_every_tag_no_backslash_escapes_and_quotes_each_line` (`tests/github/test_release_readings.py:260`), H3 and S15 (`frame/design.md:105`, `:117`) and the Judgments row of `frame/plan.md:85`. The frame's sentences say "line" without naming its end, and they hold once the module reads a line as GitHub does, so the fix changes no frame text. The two docstrings name the line ending. The search is a sample, since a statement in other words escapes it.

In `.github/scripts/release_readings.py`, in place of `as_text`:

```python
def as_text(body):
    """BODY written as text: each line after the first is quoted, and each
    `<` in it that no backslash escapes is `&lt;`; the first line, the mark,
    is left as it is, and a body of the mark alone is the mark.

    A line is one as GitHub reads it, ended by `\\n`, `\\r\\n` or a lone `\\r`
    (`gfm_lines`), and keeps its own ending. Nothing here reads a fence or a
    code span, since a reading of Markdown that differs from GitHub's lets a
    tag through or a fence run on. A `<` written `&lt;` opens no tag
    anywhere, and shows as `&lt;` inside code. The quote is a container:
    GitHub closes a fence or any other block the reading leaves open where
    the quote ends, at the blank line `fold` writes after the reading, so
    nothing the reading holds runs over the fold's close or the readings
    after it."""
    lines = gfm_lines(body, keepends=True)
    if not lines:
        return body
    quoted = []
    for line in lines[1:]:
        bare = line.rstrip("\r\n")
        text = LT.sub(lambda m: "&lt;" if m[0] == "<" else m[0], bare)
        quoted.append(("> " + text if text.strip() else ">") + line[len(bare) :])
    return lines[0] + "".join(quoted)
```

The module docstring's bullet at `:27-33`:

```text
  - **A reading is written as text, inside a quote.** Each line after the
    first, a line as GitHub ends one at `\n`, `\r\n` or a lone `\r`, is
    quoted, so GitHub closes a fence the reading leaves open where the
    quote ends, and each `<` in it that no backslash escapes becomes
    `&lt;`, inside code as well, so a tag a reading quotes opens or closes
    no fold of the note. Nothing reads the reading's Markdown. The first
    line, the mark, is an HTML comment that draws nothing, and stays as it
    is.
```

In `tests/github/test_release_readings.py`, `Test_as_text` gains a case, the parametrised case gains an id, and the CRLF case keeps a blank line's ending:

```python
    def test_a_lone_cr_ends_a_line_and_the_line_after_it_is_quoted(self):
        """H3. GitHub ends a line at a lone `\\r`, so the line after one is
        quoted and its `<` escaped, after the mark's line as after any
        other."""
        assert readings().as_text(f"{MARK}\r<details>\rx\r```") == (
            f"{MARK}\r> &lt;details>\r> x\r> ```"
        )

    def test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone(self):
        text = readings().as_text(f"{MARK}\r\na\r\n\r\nb")
        assert text.split("\n")[1:] == ["> a\r", ">\r", "> b"], text
```

and in the parameters of `test_nothing_a_reading_holds_reaches_past_it`:

```python
            pytest.param("x\r```\ny", id="a fence after a lone CR"),
```

Precondition: none. It reads a string and starts nothing. The new case and the new id are seen red against the module at `846bc6730`, which writes the mark's line as `<mark>\r<details>\rx\r```>` and leaves the fence outside the quote.

```iadd
verdict: fixed 88fa666a1
answer: Applied the round's fix as pasted after reading it against H3, S15 and the unit's callers: `as_text` reads its lines with `gfm_lines(body, keepends=True)` and keeps each line's ending, and the module docstring's bullet and `as_text`'s docstring name the line ending in the round's words (`.github/scripts/release_readings.py`). The frame says "line" without naming its end, so no frame text changes. The replaced lines handled four kinds of input, each kept: the mark's line as it is (`test_accepts_the_first_line_as_it_is`, `test_a_lone_cr_ends_a_line_and_the_line_after_it_is_quoted`), a `<` no backslash escapes written `&lt;` with a backslash pair left (`test_refuses_every_tag_no_backslash_escapes_and_quotes_each_line`), each later line quoted and a blank one as `>` (the same case and `test_a_line_of_spaces_is_a_quote_line_alone`), and CRLF lines (`test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone`, which now pins `>\r` as the round says, and id `CRLF`). Paths into the unit, by what the code tells apart: an empty body (`test_accepts_an_empty_body_as_it_is`), the mark alone (`test_accepts_the_mark_alone_as_it_is`), the mark and later lines ended by `\n`, `\r\n` or a lone `\r` (the cases above and id `a fence after a lone CR`), and a line of spaces (`test_a_line_of_spaces_is_a_quote_line_alone`); out of it one path, the mark's line followed by quoted lines, each with its own ending. Seen red against the module at `e1430a247`: `test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone`, `test_a_lone_cr_ends_a_line_and_the_line_after_it_is_quoted`, `test_accepts_the_mark_alone_as_it_is` and the id `a fence after a lone CR` failed (4 failed, 56 passed over `tests/github/test_release_readings.py`). `agentic mutate` over `as_text` with nine mutants (`gfm_lines` replaced by `splitlines`, `keepends` dropped, the empty-body guard removed, the first line quoted, the ending stripped on `\n` alone, the ending dropped from a quoted line, the blank test on `text` and not `text.strip()`, the quote prefix without its space, the lines joined with `\n`) ran against both test files: 2 SURVIVED, the empty-body guard and the blank test. The guard's mutant raises on an empty body, so `test_accepts_an_empty_body_as_it_is` was written; the blank test's mutant quotes a line of spaces as `> ` plus the spaces, so `test_a_line_of_spaces_is_a_quote_line_alone` was written; a rerun of those two mutants: 2 red, 0 SURVIVED (commit `f54dee4ce`). The round's seven bodies, the mark alone, the mark with blank lines and a fence after a lone CR, run through the fixed `as_text` with `cmarkgfm` from a script in the scratch: each drew one `<details>`, one `</details>`, the second reading's link and the unread line in a paragraph, and no `-->>`. The footnote the round weighed is no finding and was not touched. Narrow set: `bin/test tests/github/test_release_readings.py tests/github/test_publish_release_note.py -q` exit 0, 149 passed; `bin/test tests/text tests/behaviour tests/github -q` exit 0; `uvx ruff check` and `uvx ruff format --check` over the two changed files exit 0. The round's own `git grep` for the line wording prints the same places as before, which the fix leaves as they stand.
```

### 2. A reading of the mark alone draws a stray `>` after the mark

```iadd
severity: should
kind: handover mismatch
location: `.github/scripts/release_readings.py:214-220`, `tests/github/test_release_readings.py:279-280`
evidence: executed `bin/test tests/github/test_tmp_probe_round3.py -q -s -n0 -p no:randomly` and `bin/test tests/github/test_tmp_probe_round3_fix.py -q -s -n0 -p no:randomly` in the clone (`## Probes`); read `.github/scripts/release_readings.py:214-220`, `.github/scripts/release_readings.py:237`, `tests/github/test_release_readings.py:103-116`, `tests/github/test_release_readings.py:279-280`
regression: round-2#1
recurs: round-2#1
```

Why it matters: the unit is `as_text`, which `54683aeab` rewrote. H3 says the body's first line, H1's mark, "stands as it is", and that each line after it is quoted. The fix quotes the lines of `rest`, and `rest` is empty where the body is the mark alone. `"".split("\n")` is `[""]`, which becomes `>`. With no newline to part them, the mark becomes `<!-- agentic-cost-reading -->>`. `fold` strips each body before `as_text` (`release_readings.py:237`), so a body of the mark followed by blank lines takes this path too. `is_reading` gathers such a body: `Test_is_reading` holds `the mark alone` as a reading (`tests/github/test_release_readings.py:109`). The probe rendered the block: the line is an HTML block, written raw, and the note shows a `>` under the reading's link. The code before the fix returned the mark alone, so this is new.

The close names "first line only" as a path into the unit and says `test_accepts_the_first_line_as_it_is` holds it. That case calls `as_text(f"{MARK}\r\nbody\r\n")` (`:279-280`), so a line follows the mark, and the path of the mark alone is held by no case. `skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class* makes a path that no case holds a finding. The harm is one stray character on a reading no command posts, so it is a `should`.

Finding 1's snippet returns `lines[0]` where no line follows, which is the mark. The case it owes:

```python
    def test_accepts_the_mark_alone_as_it_is(self):
        """H3. A reading of the mark alone has no line after it to quote."""
        assert readings().as_text(MARK) == MARK
```

Precondition: none. It is seen red against the module at `846bc6730`, which returns `<!-- agentic-cost-reading -->>`.

```iadd
verdict: fixed 88fa666a1
answer: Fixed by finding 1's `as_text`, which returns `lines[0]` where no line follows the mark, and a body of the mark and blank lines reaches the same path after `fold` strips it (`.github/scripts/release_readings.py#as_text`). `test_accepts_the_mark_alone_as_it_is` holds the path and was seen red against the module at `e1430a247`, which returned `<!-- agentic-cost-reading -->>`. The class of the unit is listed in finding 1's `answer:`, with the case that holds each path. No mutant of the fix survived: the two that did were closed by two cases in `f54dee4ce`, named there. The closing read of the range after `846bc6730`, made with `agentic range --fix-pass --from 846bc6730 --out <scratch>/range.md agentory/threads/1796274095-the-readings-leave-the-rolling-log`, was read whole in the file it wrote: every hunk of `.github/scripts/release_readings.py` (the docstring bullet, `as_text` and its docstring) and of `tests/github/test_release_readings.py` (the changed CRLF case, the four new cases, the new id), the committed round record `round-3.md` to its last line including its long prose lines, and `gaps.md` and `changelog.md` whole at HEAD. The range holds no hunk of `routing.md`, `frame/design.md`, `frame/plan.md` or `frame/questions.md`. Against HEAD nothing contradicts: `gaps.md` names no row about the line split, and the changelog fragment names no behaviour of a lone CR, so neither changes. After the fix `git grep -n 'split("\\n")\|splitlines\|partition' -- .github/scripts/release_readings.py` prints nothing, and the one other line read in the module, `is_reading`'s `gfm_lines(body)`, is the reading the fix now shares.
```

## Confirmations

What matched: the fold of `846bc6730` states the body as the code writes it apart from findings 1 and 2. H3 states the mark as it is, `> ` and `>`, the escape inside code, and no further reading of Markdown. S15 covers a tag anywhere and names the two cases that hold it, which stand at `tests/github/test_release_readings.py:258-271` and `:286-336`. The Judgments row names the round, the commit and the source it judged against. Read.

What matched: the two cases outside `Test_as_text` that the close names now pin the quoted body. They are `Test_block.test_accepts_readings_as_a_fold_counted_in_its_summary` (`tests/github/test_release_readings.py:359-373`) and `tests/github/test_publish_release_note.py::Test_main::test_the_note_ends_with_the_readings_its_pull_requests_carry` (`:601-604`). Both passed in the narrow run, executed.

What matched: the cases the fix range added were read against their group. `test_refuses_every_tag_no_backslash_escapes_and_quotes_each_line` holds the line form of the escape and the quote. `test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone` holds the blank-line branch, which the rendered cases do not tell apart. The 17 ids of `test_nothing_a_reading_holds_reaches_past_it` share one path through the new `as_text`. Each is an S15 shape that broke an earlier version, and each holds S15 against any later `as_text`, so none is a duplicate. Read.

What matched: the fix range removes one row of `gaps.md`. The row stood under `## Not done`, not under `## Not verified`. It described the span and list item limit that the fix removed, and round 2 asked the fix pass to end it. The rule that a row ends by the word `closed` binds `## Not verified`. Read.

What matched: `bin/agentic rules --check` in the clone exited 0 and printed the two `check:` lines of G8 as excused, with the fold of `frame/design.md` in place. Executed.

The close's `seen red` count of 11 failures and its run of `agentic mutate`, 9 mutants with none surviving, were read as claims and not run again. Findings 1 and 2 show what that count did not reach: no mutant and no case split a line at a lone `\r` or gave `as_text` the mark alone.

The probe also rendered a footnote that a reading holds, with GFM's footnote extension on: its text draws at the end of the note, after the line for unread pull requests. That is a block reaching past the quote, which H3's sentence says none does. It opens no fold, and no reader of H3 acts otherwise on it, so it is no finding (`tests/github/test_tmp_probe_round3.py::test_tmp_footnote`).

The six notices `skills/code-review/scripts/chain_check.py --worktree` printed at `frame/design.md:144`, `:153` and `:160` were weighed again, and none is a finding. The fold of `846bc6730` changed S15 and H3 and none of those lines. The pins they name are those rounds 1 and 2 weighed: the heading's count of shapes and the milestones no script reads, which G16 says the settle repoints; the sentence operation 9 writes back; a message's citation of another file; and three common words.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The `tests` workflow run 47050147186 at `846bc6730`, the Windows legs among them | the branch | the orchestrator, who reads it |
| Whether GitHub's comments API returns a lone `\r` in a body as posted; the probe gave the module the string directly | finding 1 | the orchestrator, should it weigh finding 1's severity by it |
| The publish run on GitHub's runner that writes the first note with readings | `.github/workflows/publish-release.yml` | the person of `frame/questions.md` Q2 |
| The broad gate | the branch | the orchestrator, after the fix pass and the round that follows it |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_release_readings.py tests/github/test_publish_release_note.py -q` | exit 0, 144 passed |
| `bin/test tests/github/test_tmp_probe_round3.py -q -s -n0 -p no:randomly`: `as_text` and the rendered block, with a second reading and an unread pull request, over six bodies, and one body with a footnote rendered with GFM's footnote extension | exit 0, 7 passed. The mark alone and the mark with blank lines: `as_text` printed `<!-- agentic-cost-reading -->>`. A lone `\r` with a tag on the mark's line drew two `<details>`. A fence opener after a lone `\r`, on the mark's line or a later one, drew no `</details>`, with the second reading's link and the unread line inside code. A closing tag after a lone `\r` drew one fold. `is_reading` answered True for each body. The footnote's text drew after the unread line |
| `bin/test tests/github/test_tmp_probe_round3_fix.py -q -s -n0 -p no:randomly`: finding 1's `as_text` in place of the module's, over the seven bodies, the 17 ids of `test_nothing_a_reading_holds_reaches_past_it`, four line cases of `Test_as_text` and `Test_block.test_accepts_readings_as_a_fold_counted_in_its_summary` | exit 1, 28 passed and 1 failed. Each body drew one `<details>`, one `</details>`, the second reading's link and the unread line in a paragraph, and the mark alone printed as the mark. The failure is `test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone`, on `>\r` against its pinned `>`, which finding 1's snippet changes |
| `bin/agentic rules --check` | exit 0, `2 excused in 194 check lines of 69 rule files, and every other line holds.` |
