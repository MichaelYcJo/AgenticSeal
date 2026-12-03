# Review round 1: 1796274095-the-readings-leave-the-rolling-log

```iadd
target: c56dac6ab against release/next
```

The round read the branch against its merge base `303a6c096`, in a `git clone --no-local` at `c56dac6ab` under the round's scratch directory. It read the work item's records whole at the target: `routing.md`, the three frame files, `frame/keep-3.txt`, `gaps.md`, `changelog.md` and the three phase records. No earlier round exists, so no fact was carried from one.

## Findings

### 1. A reading's fenced block is read otherwise than GitHub reads it, so a tag can open a second fold and an unclosed fence swallows the rest of the note

```iadd
severity: must
kind: promise not shown
location: `.github/scripts/release_readings.py:188-205`, `.github/scripts/release_readings.py:27-31`, `tests/github/test_release_readings.py:282-287`
evidence: executed `bin/test tests/github/test_tmp_probe_readings.py -q -s -n0` and `bin/test tests/github/test_tmp_probe_fix.py -q -s -n0` in the clone (`## Probes`); read `.github/scripts/release_readings.py:188-205`, `lib/closing.py:112`; executed `git grep -n -F 'never closes' -- .github tests`
```

Why it matters: `frame/design.md` row S15 promises that a `<details>` or `</details>` tag in a reading outside a code span opens and closes no fold of the note. `as_text` skips escaping inside each match of `lib/closing.py#FENCE`. That pattern does not read a fenced block the way GitHub's renderer does, and the probe shows two failures.

- An opener the renderer does not read as a fence still stops the escaping. `FENCE` accepts an opener indented four spaces or more, and a backtick opener whose info string holds a backtick. GitHub reads the first as an indented code line and the second as a paragraph. A `<details>` line between such an opener and the next fence line stays raw. Rendered with `cmarkgfm`, the block holds two `<details>` and one `</details>`.
- A fence the reading leaves open runs past the reading. The build chose to escape everything below an unclosed fence (`as_text`'s docstring, `release_readings.py:192-195`), so the `<` becomes `&lt;`. The fence itself stays open, though, and the renderer runs it to the end of the note. Every later reading, the fold's `</details>` and H3's line naming the pull requests that could not be read all render as code inside the fold. The rendered block holds one `<details>` and no `</details>`.

Phase 2's record names this a gap it filled ("A fence that never closes is not read as one, so what follows it is escaped"). The record does not say the fence keeps running, and the case `test_a_fence_that_never_closes_is_escaped_whole` asserts only the `&lt;`. The authors are trusted, so this is no attack: a sentence of the `--says` file with a stray fence is enough.

The fix reads a fence as GitHub does. An opener is indented three spaces at most, and a backtick opener's info string holds no backtick. A close uses the same character, is at least as long, and is followed by spaces alone. A fence the reading leaves open is closed at the reading's end. The second probe ran this `as_text` over the three failing bodies, over S15's body, over a posted reading, a CRLF body and a tilde fence. Each rendered one fold, and the later reading and the unread line rendered outside any code. One cost stays: a fence indented four spaces inside a list item is a fence to the renderer and prose here, so a `<` inside it shows as `&lt;` in code. That opens nothing. The search `git grep -n -F 'never closes' -- .github tests` prints one statement of this module, `release_readings.py:193`, and the rest belong to other modules. The search is a sample. The fix also owes the module docstring's bullet at `release_readings.py:27-31` and the case at `tests/github/test_release_readings.py:282-287`, which asserts `&lt;details>` inside an unclosed fence and has to assert instead that the fence is closed and the next reading renders.

```python
# A fenced block's opener as GitHub reads one: indented three spaces at most,
# of three or more backticks whose info string holds none, or of three or
# more tildes.
OPENER = re.compile(r"^ {0,3}(`{3,}(?=[^`]*$)|~{3,})")


def closes(line, fence):
    """Whether LINE, its line ending removed, closes the block FENCE opened:
    the same character, at least as long, indented three spaces at most and
    followed by spaces alone."""
    found = re.fullmatch(r" {0,3}(`+|~+)[ \t]*", line)
    return (
        found is not None
        and found.group(1)[0] == fence[0]
        and len(found.group(1)) >= len(fence)
    )


def as_text(body):
    """BODY written as text: each `<` outside a code span and a fenced block
    is `&lt;`, the first line, the mark, left as it is.

    A fenced block is read as GitHub reads one (`OPENER`, `closes`). A fence
    the reading leaves open is closed at the reading's end, because GitHub
    runs an open fence to the end of the note, over the fold's close and
    every reading after this one."""
    first, newline, rest = body.partition("\n")
    lines, fence = [], None
    for line in rest.split("\n"):
        bare = line.rstrip("\r")
        if fence is not None:
            lines.append(line)
            if closes(bare, fence):
                fence = None
            continue
        opened = OPENER.match(bare)
        if opened:
            fence = opened.group(1)
            lines.append(line)
            continue
        lines.append(SPAN_OR_LT.sub(lambda m: m.group(1) or "&lt;", line))
    if fence is not None:
        lines.append(fence)
    return first + newline + "\n".join(lines)
```

Precondition: none. It reads a string and starts nothing. The import of `lib/closing.py` stays, since `SPAN_OR_LT` is built from `closing.SPAN`.

```iadd
verdict: fixed 1626a667f
answer: Fixed. I read the paste-ready `as_text` against `frame/design.md` S15 and H3 and the code and applied its `OPENER`, `closes` and the close of an open fence at the reading's end, but not as pasted: the prose between two fences is escaped as one paragraph and not line by line, since a code span pairs its backtick runs across the lines of one paragraph, and `closing` is no longer imported, since `SPAN_OR_LT` is no longer built from `closing.SPAN`; the docstring bullet and the case at `tests/github/test_release_readings.py` are rewritten to the closed fence. The class, by contract rule 12's second method: I took `as_text` apart into its readings of the renderer's constructs, which are the first line, a fence's opener, a fence's closer, a fence left open, a code span and a `<`, and rendered a probe of each with `cmarkgfm`; `git grep -n -w 'FENCE'` and `git grep -n 'closing.SPAN'` over `.github` and `lib` list `closing.FENCE` and `closing.SPAN` in this module alone, since `publish_release_note.py#SPAN` reads keywords and is no part of this fault. The probe found three more instances in the span part, an escaped backtick, runs of backticks of other lengths, and a pair that spans lines, and `SPAN_OR_LT` now reads a span as the renderer does: a run opens it, the next run of the same length in the paragraph closes it, a backslash escapes outside one. What the replaced lines handled, each kept and held: a fence of three backticks or tildes, `test_refuses_a_tag_outside_a_code_span_and_a_fence`; a closer of the same marker, `test_a_tilde_fence_holds_its_tags_and_a_shorter_closer_does_not_close_it`; a `<` in a code span left as it is, the same case and `test_a_tag_inside_a_span_across_lines_stays_as_it_is`; the first line left as it is, `test_accepts_the_first_line_as_it_is`; CRLF lines, `test_a_crlf_body_closes_its_fence`; dropped: a fence opener indented four spaces or more and one whose info string holds a backtick, which are the defect, and a closer longer than its opener, which the renderer accepts. Red: run against the module at `c56dac6ab`, the cases for an unclosed fence, a four-space opener, an info string with a backtick, a tilde closer, an escaped backtick, runs of other lengths and a pair across lines failed, each on the line that names its construct; the cases added after the mutation run, for the closer's marker and indent, a run's second backtick and the blank lines of a quote and of CRLF, were seen red as mutants of the unit, not against the old module, and the CRLF fence case is held by the mutant that stops removing `\r`. `agentic mutate` over the unit ran 19 mutants, 4 survived the first cases (the closer's marker, the closer's indent, a run read from its second backtick, and the blank line that parts a paragraph, a quote's and a CRLF's), each closed by a case added in `1626a667f` and red after it, 0 survive. Not reached: spans and fences inside a list item or a quote, named in `gaps.md` `## Not done`, and the search is a sample over an open domain of markup.
```

### 2. A note sized to GitHub's limit leaves no room for the mark, which rewrites the note's header after publication

```iadd
severity: should
kind: unforeseen defect
location: `.github/scripts/release_readings.py:255-259`, `.github/scripts/release_readings.py:32-37`, `tests/github/test_release_readings.py:394-406`
evidence: read `.github/scripts/release_readings.py:255-259`, `.github/scripts/release_mark.py:600-620`, `.github/scripts/publish_release_note.py:870-898`; executed `git grep -n 'BODY_LIMIT' -- .github tests` and `git grep -n -F '125,000' -- .github tests skills`
```

Why it matters: `place` reads the room for the readings as `BODY_LIMIT` less the note, so a note near the edge is published at up to 125,000 characters. The `mark` job of the same workflow then replaces the note's header with `marked_header` (`release_mark.py:609`). That header holds one badge `<img>` per result row and the mark's image, so it is longer than the header it replaces. A note that `place` filled to the edge is pushed past the limit by that edit, and the edit fails. The mark job reports a warning and leaves the note unmarked (`release_mark.py`'s docstring, *Any failure leaves the note as it was published*). `release_mark.py:615` and `:620` also pass the whole note in argv as `--notes`. Near this size, that argument would likely pass Linux's bound on one argument (128 KiB) where the note holds multibyte characters. This is not run. Before this change a note was 6,110 to 31,199 characters (`frame/design.md` G7), so neither path was reachable. S14 is the case the frame asked the build to answer, and the answer holds only until the mark runs.

The fix keeps the readings short of the limit by a margin for the mark. The margin below is not measured. The fix pass measures the longest `marked_header` the mark writes, with the image on and every result row, and sets the margin above it. `git grep -n 'BODY_LIMIT'` prints `release_readings.py:71`, `:259` and `tests/github/test_release_readings.py:401`, `:403`, `:409`. The case at `:394-406` asserts that a note fills `BODY_LIMIT` exactly, so it has to read the room the fix defines. The module docstring's bullet at `release_readings.py:32-37` states the limit and owes the margin too. The search is a sample.

```python
# GitHub's limit on the length of a release's body, in characters.
BODY_LIMIT = 125_000

# What `release_mark.py` adds when it replaces the note's header with
# `publish_release_note.py#marked_header` after publication: a badge per
# result row and the mark's image. The readings stop this far short of the
# limit, so the mark's edit of a note at the edge still fits.
MARK_ROOM = 10_000  # NOT MEASURED — the fix pass sets it above the longest marked header

...

def place(body, found):
    """BODY, the note without its readings, and the block after it: the
    readings block is the note's last block, and it leaves `MARK_ROOM` of
    the limit for the mark's header."""
    separator = "\n\n"
    room = BODY_LIMIT - MARK_ROOM - len(body) - len(separator)
    return body + separator + block(found, room)
```

In `.github/scripts/release_mark.py:615` and `:620`, the note goes through a file rather than argv, as `skills/verify/scripts/session_cost.py#write_comment` does for a comment: `gh release edit <tag> --repo <repo> --notes-file <path>`, with the file written in UTF-8 and removed after the call. Precondition: `gh` reads the file after the call starts, so the file is written and closed before the call and removed only after it returns.

```iadd
verdict: fixed d15c54bdc
answer: Fixed in part. `MARK_ROOM = 4_000` is set from the tree: I measured, from a script under my scratch, the longest `marked_header` less the `header` it replaces, with the image on, a 40-character commit, three branches of up to 65 characters, counts of three thousand and a repository name of 140 characters, at 1,967 characters, and `test_the_room_for_the_mark_is_more_than_its_header_adds` measures it again on the module's own code at 1,916 and asserts it is below the value, seen red with the value at 1,900; the value is about twice that, which leaves room for some thirteen more branches of the same length. `place` reads the room as the paste-ready fix writes it, the module docstring's bullet states the margin, and `test_refuses_the_whole_fold_for_a_note_near_the_limit` reads it, seen red with `place` ignoring `MARK_ROOM`. Not done, and I read the paste-ready `--notes-file` part against the code and left it out: it changes two files and the cases of two more that read `--notes` from argv, `publish_release_note.py` passes the note to `gh release create` in argv too, and with the margin an argument passes Linux's 131,072 bytes only where some 8,000 of its bytes are more than its characters; the row of `gaps.md` `## Not done` holds it for `agentory/follow-up.md`. The searches `git grep -n 'BODY_LIMIT' -- .github tests` and `git grep -n -F '125,000' -- .github tests skills` print the module's constant, its comment, `place`, three cases and the docstring's bullet, each stating the limit or reading the room.
```

### 3. `frame/plan.md` *Operational impact* lacks what the contribution guide asks of a pull request that changes a workflow

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796274095-the-readings-leave-the-rolling-log/frame/plan.md:62-68`
evidence: read `CONTRIBUTING.md:374-436`, `.github/PULL_REQUEST_TEMPLATE.md`, `agentory/threads/1796274095-the-readings-leave-the-rolling-log/frame/plan.md:62-68`; executed `git grep -n -i 'prompt budget\|failure direction' -- 'agentory/threads/*/frame/plan.md'`
```

Why it matters: the diff changes `.github/workflows/publish-release.yml` and removes a step of `.github/workflows/close-issues-on-release.yml`. The pull request template says anything under `.github/workflows/` carries the bar of `CONTRIBUTING.md` *What a change to a gate must carry*. That section says a work item's frame holds the failure direction, the prompt budget, the platforms not tested and what the change reads in *Operational impact*, and that `agentic pr-body` copies the section into the body. This *Operational impact* states the new destination, the new scope, the tracker acts and the version, and none of those four answers. The owner who reads the pull request body finds no failure direction for the gathering and no prompt budget. The removed roll failed the release job on zero or two open logs, so the change also allows more, and the body does not say so. The search for `prompt budget` and `failure direction` lists the plans of other work items that changed a workflow, `1796257577-a-printed-value-carries-no-workflow-command` and `1796268559-the-checks-clone-the-release-that-composed-the-records` among them. Each carries that block.

The fix appends this block to *Operational impact*, above its last bullet:

```markdown
What `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to a workflow:

- **Failure direction.** The release allows more. The roll failed the job that closes a release's issues where zero or two `flow-measurement` logs stood open, and it leaves with its step. The publish job blocks no more: a pull request whose comments cannot be read is named in a line of the note, and the job's exit is what it would be without the readings (`frame/design.md` S13). A missing reading costs one edit of a published note, and a failed job at the tag is a release that stops after `main` moved.
- **Prompt budget.** None in a run: the change puts no question to a person. The tracker acts of `frame/questions.md` Q1 are asked once, after the release carrying this work publishes its note.
- **Platforms not tested.** GitHub's runner for the publish workflow, which the build's machine lacks: `frame/questions.md` Q2 holds the first publish run. The Windows legs of the `tests` workflow run only in CI, and the orchestrator dispatches them on the branch.
- **What it reads.** The gathering reads a comment's first line, trailing whitespace removed, against `<!-- agentic-cost-reading -->` in that one spelling (`frame/design.md` H1), and the comment's `author_association`. A first line in another spelling is not gathered and not named. A comment that carries the mark from an author who is not the owner, a member or a collaborator is named in the job log with its pull request. Whether a comment is a run's reading is the orchestrator's, which posts it with `agentic cost --post`.
```

```iadd
verdict: fixed 9fa6caa1c
answer: Fixed by the orchestrator in `9fa6caa1c`, which appends the block to `frame/plan.md` *Operational impact*; this pass changes nothing for it.
```

### 4. The section's text cases pin the absence of the word "rolling", and another case still sends a cross-version reading to the rolling log

```iadd
severity: should
kind: unforeseen defect
location: `tests/text/test_a_segment_feeds_the_flow_log.py:157-177`, `tests/text/test_a_segment_feeds_the_flow_log.py:149-154`
evidence: read `docs/running/what-a-script-gates.md` *The checks*, the row of the cases under `tests/text/` and `tests/behaviour/` that read prose; executed `git grep -n -F 'rolling' -- tests/text/test_a_segment_feeds_the_flow_log.py`
```

Why it matters: `docs/running/what-a-script-gates.md` *The checks* states that a case pins a fact a reader acts on. A case goes that pins the absence of text a release removed where no rule of that text forbids it. The new case `test_the_section_sends_a_runs_reading_to_its_pull_request` asserts `"rolling" not in body` at `:175`. No rule of `skills/verify/orchestration.md` forbids the word. The case would fail on a later sentence that uses it for anything else, and once this release ships it pins the absence of a removed design. Its other three assertions pin facts the orchestrator acts on, and they stay.

The search for `rolling` in the file also prints the failure message of `test_the_section_names_the_durable_logs_label` at `:149-154`. It says that, without `flow-baseline`, a cross-version reading "has nowhere to go but the rolling log — which is deleted when the version ships". After this change no rolling log exists. A reading posted without `--label` goes on the work item's pull request, so the message sends the person who reads a failure to a log that is gone. The module docstring's lines 14-20 tell #136's history in the past tense and stay, as the phase records say. The search is a sample.

```python
def test_the_section_sends_a_runs_reading_to_its_pull_request():
    """#1546, *Scope* item 2. One destination for a run's reading, the work
    item's pull request in the order the command picks one, and the durable
    log by `--label` for a reading across versions. The section names the
    mark every body opens with, which the release note finds a reading by,
    and the refusal of `--post` with nowhere to go."""
    body = flattened(section(read(SKILL), SECTION_HEADING))
    for fact in (
        # The pull request a reading goes on, and the order it is picked in.
        "the newest open one of the branch its `routing.md` names, else the "
        "newest merged one, else the newest closed one",
        # The line H1 gives every posted body.
        "`<!-- agentic-cost-reading -->`",
        # The refusal of a post with no destination, exit 2.
        "`--post` with neither `--work-item` nor `--label`",
    ):
        assert fact in body, f"the section no longer says: {fact}"
```

and in `test_the_section_names_the_durable_logs_label`:

```python
    assert "flow-baseline" in body, (
        "the section never names `flow-baseline`, so a reading that only "
        "means something across versions goes on one work item's pull "
        "request, where no later version's reading meets it. #136 opened "
        "for such a reading, lost on 2026-09-04 with the log of one version"
    )
```

```iadd
verdict: fixed d9cde33c0
answer: Fixed. The pin on the absence of `rolling` and the docstring sentence that named it are removed from `test_the_section_sends_a_runs_reading_to_its_pull_request`, whose three other assertions stay, and the failure message of `test_the_section_names_the_durable_logs_label` is the paste-ready one. It is a deletion and a message, so no case was added and none shown red. `git grep -n -F 'rolling' -- tests/text/test_a_segment_feeds_the_flow_log.py` prints line 17 of the module docstring, which tells #136's history in the past tense and stands.
```

### 5. `Test_emit` holds a case of the reading's mark that the cases of `comment_body` and the label path already hold

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_session_cost.py:5154-5163`
evidence: read `tests/skills/test_session_cost.py:5154-5163`, `tests/skills/test_session_cost.py:6197-6216`, `tests/skills/test_session_cost.py:7491-7500`, `skills/verify/scripts/session_cost.py:2914-2923`, `skills/verify/scripts/session_cost.py:2933-2990`
```

Why it matters: `Test_emit.test_a_posted_body_opens_with_the_reading_mark_alone` posts a transcript's reading in two modes and asserts that the body opens with the mark and then the sentence. Both modes reach `post`, and `post` writes `comment_body(reading, says)` as its one body (`session_cost.py:2990`). `Test_module.test_the_body_opens_with_the_reading_mark_the_note_finds_it_by` pins `comment_body`'s whole output, the mark first. `Test_work_item.test_a_label_posts_to_its_issue_and_opens_with_the_mark` pins that `post` writes it on the labelled path. The `emit` case and its two modes cover no line that those two cases leave. A mutant that changes the mark or bypasses `comment_body` in `post` fails one of them first. The case was added by `6c632efd5`.

```python
# Delete `Test_emit.test_a_posted_body_opens_with_the_reading_mark_alone`
# (tests/skills/test_session_cost.py:5154-5163) whole. `posted_body` stays:
# the cases after it read it.
```

```iadd
verdict: fixed 1d8ab58c8
answer: Fixed. `Test_emit.test_a_posted_body_opens_with_the_reading_mark_alone` is deleted whole and `posted_body` stays, as the paste-ready fix says. I read the two cases the finding names: `test_the_body_opens_with_the_reading_mark_the_note_finds_it_by` pins `comment_body`'s whole output and `test_a_label_posts_to_its_issue_and_opens_with_the_mark` pins the labelled path of `post`. The closing read of the range, from `c56dac6ab` to `8acce4c1f`, as typed: `bin/agentic range agentory/threads/1796274095-the-readings-leave-the-rolling-log --fix-pass --from c56dac6ab --out <scratch>/range.txt` ran at `4d3c42b25` and printed `833 lines`, `bound: 40 lines, printed hunks cut at it: 1`; I read lines 1 to 833 in full, every hunk of `release_readings.py`, of the three test files and of `gaps.md` and `frame/plan.md`, the round record's added file and `changelog.md` whole, long prose lines to their end; the one cut hunk, in `tests/skills/test_session_cost.py`, was read to the bound with its changed lines, and `routing.md`, `frame/design.md` and `frame/questions.md` have no hunk in the range. The read corrected one over-long line of the module docstring and the arithmetic of a `gaps.md` row, in `8acce4c1f`, which I read whole with `git show HEAD`. It left standing the `frame/plan.md` block of `9fa6caa1c`, which the orchestrator wrote and which opens without a blank line after the bullet above it. The sample: `git grep -n -F 'never closes' -- .github tests`, which prints no line of `release_readings.py` and the other modules' own statements, `git grep -n 'BODY_LIMIT' -- .github tests`, `git grep -n -F '125,000' -- .github tests skills` and `git grep -n -F 'rolling' -- tests/text/test_a_segment_feeds_the_flow_log.py`. It did not reach `docs/`, the settle's, and it did not run the broad gate, the orchestrator's.
```

## Confirmations

What matched: `skills/verify/scripts/reading_pull.py:45-102` picks the highest-numbered `OPEN` pull request, else `MERGED`, else `CLOSED`, from one `gh pr list --head <branch> --state all --json number,state`, as H2 states. Read, and held by `tests/skills/test_reading_pull.py`, run in the narrow command. The listing also carries `--limit 200`. H2 names the listing without a limit, and `gh` would list 30. The round reads the flag as no difference from H2. It widens the page and changes no state or order H2 names, and no other party parses the call. Phase 1's record names it as the build's choice.

What matched: `skills/verify/scripts/session_cost.py` keeps H2's exits. Exit 0 covers no pull request and an unreadable or failed listing (`post_pull`, `:3029-3060`). Exit 1 covers unreadable comments (`work_item`, `:3553-3558`), a failed comment (`write_comment`) and an empty `--says`. Exit 2 covers `--post` with neither `--work-item` nor `--label`, refused in `main` before any lookup (`:3695-3702`). `--label` has no default. Without `--post`, `--work-item` prints the destination's line first (`:3617`). Read, and held by the cases of `tests/skills/test_session_cost.py` that name S2 to S8, run in the narrow command.

What matched: H1's line is `READING_MARK` (`session_cost.py:2823`), written first by `comment_body` and read by `release_readings.py#is_reading` as the first line with trailing whitespace removed. H3's summary, its line for no reading and its order by pull request number and then comment time match `release_readings.py:73-79`, `:184` and `fold`. `publish_release_note.py:1075` places the block after the note `release_body` composed, so the header `release_mark.py` replaces is untouched. Read.

What matched: S18 and S19, the two rows the frame gives the proofer to read. Two sessions posting one work item at once each read `posted_names` before either posts, so both post, and `gather` keeps both, since it dedupes nothing. The frame adds no guard, as S18 states. A publish run cut short after `gh release create` leaves the note as it is: `main` exits early on a tag that has a release, and the docstring at `publish_release_note.py:111-121` says a person adds the readings by one edit. Read.

What matched: the new subjects stand where *Scope* items 1 and 4 place them. The pull request's selection is in `skills/verify/scripts/reading_pull.py`, and `session_cost.py#destination` calls `select` and words the line, which is wiring. The gathering is in `.github/scripts/release_readings.py`, and `publish_release_note.py` makes one call into it. Read.

What matched: the removal is weighed both ways, as *The rule a mechanism is kept against* asks. G1's catches came from reading readings across releases. That read keeps a place: each release note's last fold, and each pull request's comment where the fold carries only links (H3's *Read by*, a person sweeping with `gh release view`). G2's catches were the container's own: #198's empty log is answered by the note's line for no reading, and #1479's double post by `posted_names` on the pull request. What the new place adds is weighed in `## Removes` *What this work adds in return*: one line grammar, one block of the note, one module and one scope. Findings 1 and 2 are the costs of the block that the round found. Read.

What matched: phase 3's search, as `frame/plan.md` *Phases* types it, exited 0 against `frame/keep-3.txt` in the clone. `bin/agentic rules --check` exited 0 and printed the two `check:` lines of G8 as excused by this work item's removal of the section at the settle. Executed.

What matched: phase 1's real path re-run read-only. `bin/agentic cost --work-item agentory/threads/1796274095-the-readings-leave-the-rolling-log`, from the branch's checkout, printed that the branch has no pull request on a line of its own, then the reading, and exited 0. Executed.

What matched: every place under `docs/` that states the rolling log, the roll, the `log:` shape or the tidying hazard is covered by an operation of `## Rule changes`. A search of `docs/` for those words printed lines of `docs/releasing/issues-and-milestones.md`, `docs/releasing/release-checklist.md` and `docs/running/measuring-a-run.md`, and each line stands in a passage that operations 1 to 12 take out or rewrite. The search is a sample. Executed.

The notices that `skills/code-review/scripts/chain_check.py --worktree` printed at `frame/design.md:144`, `:153` and `:160` are weighed as no finding. The pins at `tests/text/test_a_release_milestone_names_the_release.py:172-176` hold the heading's count of shapes and the sentence on which milestones no script reads. A reader acts on both, and G16 says the settle repoints them. Of the three notices at `:160`, the operation is a `remove`, and operation 9 writes the pinned sentence of `tests/behaviour/test_a_declared_label_reaches_the_tracker.py:33` back. The pin of `tests/behaviour/test_release_hygiene.py:377` holds its own message's citation of another file. The pin of `tests/evals/test_behaviour.py:41` matches three common words.

The phases' `seen red` and mutation claims were read as claims and not run again. Finding 1's probe shows one guard those claims do not reach: no case of `tests/github/test_release_readings.py` renders a reading whose fence the renderer reads otherwise than `lib/closing.py#FENCE`.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The `tests` workflow dispatched at `65a00558b`, with all three phases built, the Windows legs among them; run 47043895332 at `203a3ad18` covered phase 1's code alone | `gaps.md` rows on the Windows legs | the orchestrator |
| Whether GitHub's limit on a release body is 125,000 characters, and whether it counts characters as Python's `len` does | `.github/scripts/release_readings.py:71` | the person of `frame/questions.md` Q2 |
| The publish run on GitHub's runner that writes the first note with readings, with `pull-requests: read` the only scope that grants the comments read | `.github/workflows/publish-release.yml` | the person of `frame/questions.md` Q2 |
| Phase 2's driver run over `v0.49.0`, with `release_exists` replaced; the round did not run it again | `trail/phases/phase-2.md` | the orchestrator, at its runs on the real path |
| The broad gate | the branch | the orchestrator, after the fix pass and the rounds that follow it |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_reading_pull.py tests/github/test_release_readings.py tests/github/test_publish_release_note.py tests/skills/test_session_cost.py tests/text/test_a_segment_feeds_the_flow_log.py tests/behaviour/test_release_hygiene.py tests/behaviour/test_a_declared_label_reaches_the_tracker.py tests/behaviour/test_a_release_publishes_its_note.py -q` | exit 0, 514 passed |
| `bin/test tests/github/test_tmp_probe_readings.py -q -s -n0`: `block` over a reading whose fence opener is indented four spaces, one whose info string holds a backtick, and one whose fence never closes followed by a second reading and an unread pull request, each rendered with `cmarkgfm` | the indented and the info-string opener rendered two `<details>` and one `</details>`; the unclosed fence rendered one `<details>`, no `</details>`, and the second reading, the fold's close and the unread line inside one code block. A first run under `xdist` passed and printed nothing, so it was run once more with `-n0` |
| `bin/test tests/github/test_tmp_probe_fix.py -q -s -n0`: finding 1's `as_text` in place of the module's, over the three bodies above, S15's body, a posted reading, a CRLF body and a tilde fence, each followed by a second reading and an unread pull request | each rendered one `<details>` and one `</details>`, with the second reading and the unread line outside any code; S15's body escaped as the module escapes it now |
| `git grep --no-color --no-line-number -P 'roll_flow_measurement\|ROLLING_LABEL\|roll the flow-measurement issue\|_roller' -- . ':!agentory/threads/1796274095-the-readings-leave-the-rolling-log' \| LC_ALL=C sort \| diff - agentory/threads/1796274095-the-readings-leave-the-rolling-log/frame/keep-3.txt` | exit 0, no difference |
| `bin/agentic rules --check` | exit 0, `2 excused in 194 check lines of 69 rule files, and every other line holds.` |
| `bin/agentic cost --work-item agentory/threads/1796274095-the-readings-leave-the-rolling-log`, in the branch's checkout | exit 0; first line `feat/1546-the-readings-leave-the-rolling-log has no pull request, so nothing would be posted and nothing was left out` |
