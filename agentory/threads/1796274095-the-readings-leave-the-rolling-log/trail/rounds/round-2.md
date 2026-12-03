# Review round 2: 1796274095-the-readings-leave-the-rolling-log

```iadd
target: 7ad55cccd, fixes c56dac6ab..7ad55cccd
```

This round verifies round 1's fix pass. It read the fix range `c56dac6ab..7ad55cccd` in a `git clone --no-local` at `7ad55cccd` under the round's scratch directory. The range holds no merge of the base. It also read the work item's records whole at the target: `routing.md`, the three frame files, `gaps.md`, `changelog.md`, the three phase records and `trail/rounds/round-1.md`. The round reviewed only the code the fix range changed: `.github/scripts/release_readings.py`, `tests/github/test_release_readings.py`, `tests/skills/test_session_cost.py` and `tests/text/test_a_segment_feeds_the_flow_log.py`. It also read the records the range changed, which are `frame/plan.md` *Operational impact* and `gaps.md`.

Carried from round 1 and not re-established: phase 3's search against `frame/keep-3.txt`, `bin/agentic rules --check` with G8's two lines excused, and phase 1's read-only real path. The fix range touches none of the files those runs read. Round 1's coordinates for `release_mark.py`, `publish_release_note.py#marked_header` and `session_cost.py#comment_body` were opened again, and nothing round 1 concluded about them was taken over.

## Findings

### 1. A reading's text still reads Markdown otherwise than GitHub: a tag under an open backtick opens a fold, and a fence in a list item swallows the rest of the note

```iadd
severity: must
kind: promise not shown
location: `.github/scripts/release_readings.py:96-121`, `.github/scripts/release_readings.py:226-260`, `.github/scripts/release_readings.py:27-34`, `tests/github/test_release_readings.py:257-373`, `agentory/threads/1796274095-the-readings-leave-the-rolling-log/gaps.md:21`
evidence: executed `bin/test tests/github/test_tmp_probe_round2.py -q -s -n0 -p no:randomly`, `bin/test tests/github/test_tmp_probe_round2_lists.py -q -s -n0` and `bin/test tests/github/test_tmp_probe_round2_fix.py -q -s -n0` in the clone (`## Probes`); read `.github/scripts/release_readings.py:96-121`, `.github/scripts/release_readings.py:226-260`, `lib/closing.py:117`; executed `git grep -n 'as_text\|SPAN_OR_LT\|OPENER\|closes(' -- .github tests`
regression: round-1#1
recurs: round-1#1
```

Why it matters: the unit is `as_text` and the three things it reads Markdown with, `OPENER`, `SPAN_OR_LT` and `closes`. The function is the one round 1's finding 1 named. Commits `d15c54bdc` and `1626a667f` rewrote all four. `frame/design.md` row S15 promises that a `<details>` or `</details>` tag outside a code span opens and closes no fold. H3 makes the readings block one fold, with the line for unread pull requests after it. Round 1 asked the fix to read a fence's opener and closer as GitHub does, and to close at the reading's end a fence the reading leaves open. The fix pass did that. It also made a code span pair its backticks across lines and applied the closer to every fence the module counts as open. The defect comes from those two extensions.

The close claims that the fix covers the class. It says the class was found by taking `as_text` apart into the constructs the renderer reads, and that each item the replaced lines handled is kept. It names spans and fences inside a list item or a quote as not reached. The `gaps.md` row at `:21` adds that "a fence opener inside a list item or a quote is not read as one, so what follows it is escaped". The probes show that two items the replaced code handled are dropped, and that the row's sentence does not hold for a list item:

- **A span across a line where GitHub starts a new block.** `SPAN_OR_LT` lets a span cross every line except a blank line or a line of `>` alone. GitHub ends a paragraph at more lines than those: a line that opens an HTML block (`<details>` and `</details>` among them), an ATX heading, a list item and a table. A code span never crosses a block's edge. So a backtick with no closer on its own line, followed by such a line, is read as a span by the module and as a literal backtick by GitHub. The `<` on the next line stays raw. The probe rendered five of these shapes: the `<details>` line, the `</details>` line, a heading, a list item and a table row. Each drew two `<details>` or two `</details>`. The replaced `lib/closing.py#SPAN` (`lib/closing.py:117`) paired backticks within one line, so at `c56dac6ab` each of these bodies was escaped. The case `test_a_tag_inside_a_span_across_lines_stays_as_it_is` (`tests/github/test_release_readings.py:371-373`) asserts that a `<details>` line under an open backtick stays raw. That is the first failing shape, so the case pins the defect.
- **A fence in a list item.** In `- ` followed by a fence opener on the item's line, an indented line and an indented closer, the module reads the item's own closer as an opener, since it is indented three spaces at most. It then appends a closer at the reading's end. GitHub has already closed the item's fence, so it reads the appended line as a new fence that runs to the end of the note. The probe drew no `</details>`, and the line for unread pull requests rendered inside code. This is round 1's second failure, the fence that runs past the reading, coming back through a code block in a list item, which is ordinary Markdown. In a second shape, a fence opened on an item's indented line and ended by an unindented `<details>` line, the module keeps the tag raw. GitHub ends the item and its fence at that line, so the tag opens a second fold. A fence in a quote rendered one fold in both probes.

The instances round 1 named still hold. The narrow run passed the cases for a four-space opener, a backtick in the info string and an unclosed fence. The close is not confirmed because the class is not covered (`skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class*).

Round 1 and this round both found `as_text` reading Markdown otherwise than GitHub. The domain of constructs is open (contract rule 12): nested lists, a list item's lazy line, the other HTML block types and footnotes each remain. `skills/core/SKILL.md` *The rule a mechanism is kept against* asks, when fixes chase one mechanism's edge cases, what the mechanism decides. Here `as_text` decides one thing: that nothing a reading holds reaches past its own place in the fold. The fix below decides that without reading Markdown at all. It writes every `<` that no backslash escapes as `&lt;`, so no tag opens anywhere. It also quotes every line after the mark. A block quote is a container, and GitHub closes every block opened inside it where the quote ends. `fold` writes a blank line after each reading, and that line ends the quote. The third probe ran this `as_text` in place of the module's over 21 bodies: round 1's three, the module's S15 body, a posted reading, a CRLF body, a tilde fence, an escaped `\<`, an unclosed comment, and this round's eleven shapes. Each rendered one `<details>`, one `</details>`, the second reading's link, and the line for unread pull requests in a paragraph.

What the replaced lines handle, and what the fix keeps:

- The first line, the mark, left as it is: kept.
- A `<` outside a code span and a fenced block written `&lt;`: kept.
- A backslash and the character it escapes left as they are: kept. `\<` draws a `<` as text.
- A fence the reading leaves open, closed at the reading's end: kept. The quote's end closes it, and no closer is appended, so no appended closer can open a fence.
- CRLF lines: kept. A blank CRLF line becomes `>`.
- A `<` inside a code span or a fenced block left raw: dropped. It shows as `&lt;` inside the code. This is the fix's cost. S15 and H3 state nothing about a tag inside code. A reading's body also draws as a quote under its link, which is still the body H3 names after the link.

The statements the fix reaches were listed with `git grep -n 'as_text\|SPAN_OR_LT\|OPENER\|closes(' -- .github tests`. It printed the module docstring's bullet (`release_readings.py:27-34`), `OPENER`, `SPAN_OR_LT`, `closes`, `fold`'s call and the cases of `Test_as_text`. The search is a sample. The bullet's comparison with `publish_release_note.py#kind_and_text` goes, because a title is one line and the comparison no longer holds. These cases assert a tag kept raw inside code, so each one is replaced: `test_refuses_a_tag_outside_a_code_span_and_a_fence`, `test_a_fence_that_never_closes_is_closed_at_the_readings_end`, `test_a_tilde_fence_holds_its_tags_and_a_shorter_closer_does_not_close_it`, `test_a_line_that_closes_nothing_leaves_the_fence_open`, `test_a_crlf_body_closes_its_fence` and `test_a_tag_inside_a_span_across_lines_stays_as_it_is`. `test_a_line_the_renderer_does_not_read_as_an_opener_opens_no_fence` and `test_a_backtick_the_renderer_reads_as_no_span_hides_no_tag` still pass under the fix, since each asserts `&lt;details>` in the text or no `<details>` in its rendering, and they stay. `test_accepts_the_first_line_as_it_is` and `test_an_unclosed_html_comment_hides_nothing_below_it` stay as they are. The `gaps.md` row at `:21` describes a limit this fix removes, so the fix pass ends it there. The `closing` import is already gone.

In `.github/scripts/release_readings.py`, in place of `OPENER`, `SPAN_OR_LT`, `closes` and `as_text`:

```python
# A backslash and the character it escapes, or a `<`.
LT = re.compile(r"\\.|<", re.S)


def as_text(body):
    """BODY written as text: each `<` that no backslash escapes is `&lt;`,
    and each line after the first is quoted; the first line, the mark, is
    left as it is.

    Nothing here reads a fence or a code span, since a reading of Markdown
    that differs from GitHub's lets a tag through or a fence run on. A `<`
    written `&lt;` opens no tag anywhere, and shows as `&lt;` inside code.
    The quote is a container: GitHub closes a fence or any other block the
    reading leaves open where the quote ends, at the blank line `fold`
    writes after the reading, so nothing the reading holds runs over the
    fold's close or the readings after it."""
    first, newline, rest = body.partition("\n")
    text = LT.sub(lambda m: "&lt;" if m[0] == "<" else m[0], rest)
    return first + newline + "\n".join(
        "> " + line if line.strip() else ">" for line in text.split("\n")
    )
```

The module docstring's bullet at `:27-34`:

```text
  - **A reading is written as text, inside a quote.** Each `<` that no
    backslash escapes becomes `&lt;`, inside code as well, so a tag a
    reading quotes opens or closes no fold of the note, and each line after
    the first is quoted, so GitHub closes a fence the reading leaves open
    where the quote ends. Nothing reads the reading's Markdown. The first
    line, the mark, is an HTML comment that draws nothing, and stays as it
    is.
```

In `tests/github/test_release_readings.py`, the six cases named above are replaced by these two:

```python
    def test_refuses_every_tag_no_backslash_escapes_and_quotes_each_line(self):
        """S15. A `<` becomes `&lt;` in prose, in a code span and in a fence,
        a backslash's `<` stays, and each line after the mark is quoted."""
        text = readings().as_text(
            f"{MARK}\nA <details> and `</details>`, \\<b>\n\n```\n<a>\n```"
        )
        assert text.splitlines() == [
            MARK,
            "> A &lt;details> and `&lt;/details>`, \\<b>",
            ">",
            "> ```",
            "> &lt;a>",
            "> ```",
        ], text

    @pytest.mark.parametrize(
        "prose",
        [
            pytest.param("```\n<details>\n", id="a fence that never closes"),
            pytest.param("    ```\n<details>\n```\n", id="indented four spaces"),
            pytest.param("```a`b\n<details>\n```\n", id="a backtick in the info string"),
            pytest.param("~~~~\n</details>\n~~~\n", id="a shorter tilde closer"),
            pytest.param("```\r\n<a>\r\n```\r\nout <b>\r\n", id="CRLF"),
            pytest.param("an escaped \\`<details>\\` tick", id="escaped backticks"),
            pytest.param("`a\nb` <details> `c`", id="a pair that spans lines"),
            pytest.param("`a\n<details>\nb`", id="an HTML block under an open backtick"),
            pytest.param("`a\n</details>\nb`", id="a closing tag under an open backtick"),
            pytest.param("`a\n# <details> b`", id="a heading under an open backtick"),
            pytest.param("`a\n- <details> b`", id="a list item under an open backtick"),
            pytest.param("`a | b\n--- | ---\n<details> | c`", id="a table under an open backtick"),
            pytest.param("- ```\n  x\n  ```", id="a fence in a list item"),
            pytest.param("- x\n  ```\n  y\n<details>", id="an item's fence ended by a tag"),
        ],
    )
    def test_nothing_a_reading_holds_reaches_past_it(self, prose):
        """S15 and H3, rendered: one fold, the next reading's link, and the
        line for unread pull requests outside any code."""
        mod = readings()
        found = mod.Gathered(
            [
                mod.Reading(3, "https://x/3", "2026-12-03T10:03:00Z", f"{MARK}\nsays\n\n{prose}"),
                mod.Reading(4, "https://x/4", "2026-12-03T10:04:00Z", READING),
            ],
            [5],
            False,
        )
        html = render(mod.block(found))
        assert html.count("<details>") == 1 and html.count("</details>") == 1, html
        assert '<a href="https://x/4">#4</a>' in html, html
        assert "<p>" + mod.UNREAD.format(named="#5") in html, html[-300:]
```

Precondition: none. It reads a string and starts nothing. The parametrised case is seen red against the module at `7ad55cccd` for the ids the probes printed failing. The first case is seen red with the quote removed, and again with the escape restricted to prose.

```iadd
verdict: fixed 54683aeab
answer: Applied the round's fix in its own reading, not as pasted: `as_text` now writes each `<` that no backslash escapes as `&lt;` and quotes each line after the mark (`.github/scripts/release_readings.py#as_text`, `LT`); `OPENER`, `SPAN_OR_LT`, `closes` and the fence loop are removed, and the docstring bullet, the comment above `MARK_ROOM` ("two branches", the case passes two) and the gaps.md `## Not done` row on spans, list items and quotes are rewritten or removed in the same commit. The round's six cases are replaced by `test_refuses_every_tag_no_backslash_escapes_and_quotes_each_line`, `test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone` and the parametrised `test_nothing_a_reading_holds_reaches_past_it` (17 bodies, the round's 14 and three the replaced cases held: runs of other lengths, a quote's blank line between, an ordered item's fence); `test_accepts_the_first_line_as_it_is` and `test_an_unclosed_html_comment_hides_nothing_below_it` stay. Two cases outside `Test_as_text` pinned the unquoted body and now pin the quoted one: `Test_block.test_accepts_readings_as_a_fold_counted_in_its_summary` and `tests/github/test_publish_release_note.py::Test_main::test_the_note_ends_with_the_readings_its_pull_requests_carry`. Replaced lines handled, each kept or dropped: the mark line left as it is, kept (`test_accepts_the_first_line_as_it_is`); a `<` in prose written `&lt;`, kept (the first case, `test_an_unclosed_html_comment_hides_nothing_below_it`); a backslash and its character left, kept (the first case's `\\<b>`); a fence the reading leaves open closed at its end, kept by the quote's end (`a fence that never closes` and the other fence ids of the parametrised case, rendered); CRLF lines, kept (`test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone`, id `CRLF`); a `<` inside a code span or a fence left raw, dropped, the round's named cost, since a tag kept raw inside code is what a renderer reads in more ways than the module could follow. Paths into the unit, each held by one case: first line only (`test_accepts_the_first_line_as_it_is`), body of blank or CRLF lines (`test_a_blank_line_of_a_crlf_body_is_a_quote_line_alone`), and every other body by the rule that no `<` stays unescaped outside a backslash pair and no line stays unquoted (the first case and the 17 rendered ids); out of the unit, one path, a string that holds the mark line and then only quoted lines, held by the same cases. Seen red: the parametrised ids a table, a closing tag, an HTML block, a heading, a list item, an item fence and an item fence ended by a tag, the first case, the CRLF case and the two block cases fail against the module at `7ad55cccd` (11 failed, 133 passed over `tests/github/test_release_readings.py` and `tests/github/test_publish_release_note.py`); the ids that already passed there (unclosed fence, four-space opener, info-string backtick, tilde closer, CRLF, escaped backticks, a pair across lines, runs of other lengths, a quote's blank line, an ordered item's fence) pass because the old code handled them and stay as the round's kept items. `agentic mutate` over `.github/scripts/release_readings.py` with nine mutants of `as_text` (backslash alternative removed, `<` always escaped, `<` never escaped, quote prefix without the blank-line branch, the quote removed, the line ending after the mark dropped, the first-line split on CRLF, a blank test on the empty string only, the first quoted line dropped), run against the two test files: `9 mutants, 9 red, 0 SURVIVED, 0 with no verdict`. The round's 21 bodies ran through the module's `as_text` with `cmarkgfm` in `bin/test` as a probe file (removed after): 21 passed, each one `<details>`, one `</details>`, the second reading's link, and the unread line in a paragraph. Narrow set: `bin/test tests/text tests/behaviour tests/github -q` exit 0, 1602 passed, 19 skipped; `uvx ruff check .github tests/github` and `uvx ruff format --check` over the changed files exit 0. `git grep -n 'as_text\\|SPAN_OR_LT\\|OPENER\\|closes(' -- .github tests` after the commit prints `as_text` in `release_readings.py`, its cases, and `OPENER`, `closes(` and `SPAN_OR_LT_RE` of other modules (`publish_release_note.py` reads a title, one line, with `lib/closing.py#SPAN`, and stays). No mutant survived. The closing read, `agentic range` from 7ad55cccd, is in the hand-back.
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: `place` leaves `MARK_ROOM` of `BODY_LIMIT` for the mark's header (`.github/scripts/release_readings.py:310-316`), and the constant is 4,000 (`:86`). `test_the_room_for_the_mark_is_more_than_its_header_adds` (`tests/github/test_release_readings.py:495`) calls `publish_release_note.py#marked_header` with the image on and counts of three thousand, and asserts that what the header adds is below the margin. `test_refuses_the_whole_fold_for_a_note_near_the_limit` reads the room the fix defines. Both passed in the narrow run, executed. The header's badge lines are fixed in number apart from the tagged commit's branches (`release_mark.py#results`), so the margin's slack is in branches, as the close says. One difference changes nothing the margin decides. The comment above `MARK_ROOM` says the measured header has three branches, and the case passes two. The `--notes-file` part was left to the `gaps.md` `## Not done` row, with the arithmetic of Linux's argument bound, read. That row names `agentory/follow-up.md` as the place, and the orchestrator files it as an issue instead. A `## Not done` row is no record a later step acts on, so the difference is no finding.

```iadd
confirms: round-1#3
```
What holds: `frame/plan.md:69-74` carries the failure direction, the prompt budget, the platforms not tested and what the gathering reads, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to a workflow. `7ad55cccd` parts the block from the list above it with a blank line. Read.

```iadd
confirms: round-1#4
```
What holds: the pin on the absence of `rolling` is gone, and the failure message of `test_the_section_names_the_durable_logs_label` sends a cross-version reading's failure to a work item's pull request (`tests/text/test_a_segment_feeds_the_flow_log.py:149-154`). `git grep -n -F 'rolling' -- tests/text/test_a_segment_feeds_the_flow_log.py` prints line 17 alone, the module docstring's history of #136. Executed, and the module passed in the narrow run.

```iadd
confirms: round-1#5
```
What holds: `Test_emit.test_a_posted_body_opens_with_the_reading_mark_alone` is deleted and `posted_body` stays. The two cases that hold the mark stand at `tests/skills/test_session_cost.py:6186` and `:7480`. Read, and the module passed in the narrow run.

What matched: the new case `test_the_room_for_the_mark_is_more_than_its_header_adds` holds a fact no other case of `Test_place` holds, the margin against the header the mark writes. Read against its group.

What matched: the `Test_as_text` cases the fix range added were read against their group. Finding 1 replaces six of them and keeps the other two.

The six notices `skills/code-review/scripts/chain_check.py --worktree` printed at `frame/design.md:144`, `:153` and `:160` were weighed again in this round, and none is a finding. The fix range changed none of those lines. The pins at `tests/text/test_a_release_milestone_names_the_release.py:172-176` hold the heading's count of shapes and which milestones no script reads. A reader acts on both, and G16 says the settle repoints them. Operation 9 writes back the sentence `tests/behaviour/test_a_declared_label_reaches_the_tracker.py:33` pins. The pin at `tests/behaviour/test_release_hygiene.py:377` holds its own message's citation of another file. The pin at `tests/evals/test_behaviour.py:41` matches three common words.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The `tests` workflow run 47048039606 at `7ad55cccd`, the Windows legs among them | the branch | the orchestrator, who reads it |
| Whether a reading's body drawn as a quote under its link changes what H3 states, should the fix pass apply finding 1's fix | `frame/design.md` H3 | the fix pass, which raises a frame gap where it judges that it does |
| The publish run on GitHub's runner that writes the first note with readings | `.github/workflows/publish-release.yml` | the person of `frame/questions.md` Q2 |
| The broad gate | the branch | the orchestrator, after the fix pass and the round that follows it |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_tmp_probe_round2.py -q -s -n0 -p no:randomly`: `block` over a reading whose body is each of eight shapes, followed by a second reading and an unread pull request, rendered with `cmarkgfm` | exit 0, 8 passed. A span across lines in one paragraph drew one `<details>` and one `</details>`. A `<details>` line, a heading, a list item and a table row under an open backtick each drew two `<details>`, and a `</details>` line drew two `</details>`. A fence opened on a list item's line and closed in the item drew no `</details>`, with the unread line inside code. An ordered item's fence followed by a `<details>` line drew two `<details>` |
| `bin/test tests/github/test_tmp_probe_round2_lists.py -q -s -n0`: the same over three more shapes | exit 0, 3 passed. An item's fence ended by a `<details>` line at column 0 drew two `<details>`. An item's fence closed in the item, then prose, drew no `</details>`. A fence in a quote drew one of each |
| `bin/test tests/github/test_tmp_probe_round2_fix.py -q -s -n0`: finding 1's `as_text` in place of the module's, over 21 bodies | exit 0, 21 passed. Each drew one `<details>`, one `</details>`, the second reading's link, and the unread line in a paragraph |
| `bin/test tests/github/test_release_readings.py tests/text/test_a_segment_feeds_the_flow_log.py tests/skills/test_session_cost.py -q` | exit 0, 372 passed |
