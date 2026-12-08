# Review round 1: 1796686163-close-blocks-are-placed-by-code

```iadd
target: 24dd858f7 against e8a519ff1
```

This is the work item's first round, so no earlier record carries a coordinate or a close. The orchestrator's prompt and `trail/phases/phase-1.md` were read as claims. The narrow suite, the real-path runs of S1, S3, S12 and S13, and `agentic layout` were run again in a `git clone --no-local` at the target. The crafter's `agentic mutate` runs at `2f3e2f499` were not run again. For the guards of S3, S4, S5, S7 (the number two headings carry) and S8, the round read each case's assertions against the code with the guard taken out, and each case fails there.

## Findings

### 1. Under `crafter` routing, no text at the stop, a rung's home or the framer's route sends the orchestrator's close blocks through `agentic close`

```iadd
severity: should
kind: promise not shown
location: `skills/code-review/orchestration.md:57-65`, `skills/code-review/orchestration.md:240-244`, `skills/code-review/orchestration.md:249-252`, `skills/code-review/orchestration.md:384`, `tests/text/test_close_blocks_reach_the_record_through_the_command.py:79-90`
evidence: executed `git grep -n -E "appends (its|a) close block" -- skills/code-review/orchestration.md` at the target, which printed lines 242, 251 and 384, none naming `agentic close` or `skills/implement/fix-pass.md`; read `skills/code-review/orchestration.md:57-65`, `skills/code-review/orchestration.md:170`
```

Why it matters: S14 and *Scope* item 5 promise that `skills/code-review/orchestration.md` has every close block the orchestrator writes go through the command. The build put that sentence at `skills/code-review/orchestration.md:62-65`, inside the paragraph whose bold lead opens "Where `routing.md` answers `Implementation` with `the session`" (line 57). Every sentence of that paragraph reads as scoped to session routing. This work item's own `routing.md` answers `Implementation` with `crafter`, and so does the routing the orchestrator most often runs under. Under that routing the orchestrator still closes findings with no fix pass, and it does so from the section *Orchestrator: the run ends with a verifying round* (line 170). The paragraph on the stop (line 242), the paragraph on the rungs' homes (line 251) and the framer's route row (line 384) each say "appends its close block" or "appends a close block". The grep above shows that none of them names the command or `skills/implement/fix-pass.md`. So under `crafter` routing, the orchestrator at that step reads no text that sends it to *The close blocks, last*. `skills/core/SKILL.md` *A document is cut by who opens it and at which step* requires that text: the text a party works from at a step names the supporting file it opens there. The opening of `skills/implement/fix-pass.md`, which now names the orchestrator as a party, is read only by a party that is already in that file. The S14 case at `tests/text/test_close_blocks_reach_the_record_through_the_command.py:79-90` looks the sentence up by the session paragraph's opening, so it pins the sentence in the scoped place.

The fix moves the sentence into a paragraph of its own whose bold lead holds under every routing, and repoints the case. The three appends at lines 242, 251 and 384 then stand under that paragraph, which names them. The grep is a sample under contract rules 12 and 19: it finds only the verb `appends` beside `close block`.

```markdown
**Where `routing.md` answers `Implementation` with `the session`, the
orchestrator makes each fix pass itself, by
`skills/implement/fix-pass.md`.** The resume threshold and the fresh spawn
above do not apply. The orchestrator appends the close blocks of its own
pass, as `skills/implement/fix-pass.md` *The close blocks, last* states.

**Every close block the orchestrator writes reaches the record through
`agentic close`, whatever `routing.md` answers.** Those of its own fix
pass, and those of a finding it closes with no fix pass, at the stop, at
a rung's home and on the framer's route, go into a closes file that the
command places, as `skills/implement/fix-pass.md` *The close blocks,
last* gives it.
```

```python
def test_every_close_block_the_orchestrator_writes_goes_through_the_command():
    """S14: those of its own pass and those of a finding it closes with no fix
    pass, under every routing."""
    text = _orchestrator_paragraph(
        "**Every close block the orchestrator writes reaches the record through"
    )
    assert "whatever `routing.md` answers" in text
    assert "at the stop, at a rung's home and on the framer's route" in text
    assert "`skills/implement/fix-pass.md` *The close blocks, last*" in text
```

```iadd
verdict: fixed c97ffa3b7
answer: The sentence moved out of the paragraph limited to `Implementation` `the session` into a paragraph of its own, whose bold lead reads "Every close block the orchestrator writes reaches the record through `agentic close`, whatever `routing.md` answers" and names the stop, a rung's home and the framer's route, as the paste-ready fix has it; the S14 case now looks the paragraph up by that lead and pins "whatever `routing.md` answers" and the three places, red before the edit and green after. The grep of the finding, run again at HEAD, still prints `skills/code-review/orchestration.md` lines 60, 147, 245, 254 and 387; each stands because it states the verb for a party and a place, and the new paragraph beside the first governs them all. The sentence of `trail/phases/phase-1.md` that calls the added sentence part of the paragraph opening "Where `routing.md` answers `Implementation` with `the session`" is false of HEAD and stays as the record of that commit.
```

### 2. `agentic close` gives another error's reason for a finding with no finding block whenever the reader refused a line above it

```iadd
severity: should
kind: promise not shown
location: `skills/implement/scripts/close_blocks.py:115-121`, `tests/skills/test_close_blocks.py:366-379`
evidence: executed `python3 -I test_tmp_close_probe.py` in the round's clone, case "finding 2 bare, round block refused"; read `skills/implement/scripts/close_blocks.py:119`, `skills/code-review/scripts/chain_check.py:878`, `skills/code-review/scripts/chain_check.py:911`
```

Why it matters: S7 promises that the command refuses a finding the round reader cannot read "naming the number with the reader's reason". `_why_not_read` keeps an error as the finding's own only where `first < e[1] - 1 < stop` (`close_blocks.py:119`), and that bound is strict at the heading. The reader places a section's refusals of its heading at the heading's own line, `first + 1`, which is index `first`. These are `NO_FINDING_BLOCK` (`chain_check.py:911`) and `NO_NUMBER` or `SECOND_NUMBER` (`chain_check.py:878`). So a finding with no finding block never finds its own reason, and the function falls back to the record's first error. That fallback is right only while no other error stands above the heading. The probe changed the round block's line to `target: nonsense`, left finding 2 with no finding block, and closed finding 2. The command printed `agentic close: finding 2: ` followed by the `target:` line's refusal, which is a reason that belongs to another block. A writer who reads that refusal corrects the round block and runs the command again, and is then refused again for the finding itself. The S7 case at `tests/skills/test_close_blocks.py:271-279` passes only through the fallback, because its record holds no other error. `Test__why_not_read` (lines 366-379) places no error at the heading's line, so no case holds the bound.

```python
def _why_not_read(parsed, first, stop):
    """The reader's reason a finding whose section is the lines FIRST up to
    STOP is not returned: its first error that stands in the section, its
    heading's line among them, or the record's first, or UNREAD."""
    inside = [e for e in parsed.errors if first <= e[1] - 1 < stop]
    errors = inside or parsed.errors
    return errors[0][2] if errors else UNREAD
```

```python
    def test_accepts_an_error_at_the_headings_line_over_an_earlier_one(self):
        """The reader refuses a finding with no finding block at its
        heading's line, index FIRST, and that reason is the finding's own."""
        errors = (("r", 3, "outside"), ("r", 7, "at the heading"))
        assert CLOSE._why_not_read(self.Parsed(errors), 6, 10) == "at the heading"
```

```iadd
verdict: fixed c97ffa3b7
answer: `_why_not_read` keeps an error at the heading's own line now (`first <= e[1] - 1 < stop`). Two cases: `test_accepts_an_error_at_the_headings_line_over_an_earlier_one` for the function and `test_a_bare_finding_gets_its_own_reason_beside_another_refused_block` through `main`, a record whose round block is refused and whose finding 2 has no finding block; both were red before the edit, and `agentic mutate` of the bound back to `first <` is red. The paths into the function are each held: an error in the section (this pair), an error only outside it (`test_refuses_with_the_records_first_error_else_the_commands_sentence`, first assertion), and no error (the same case, second assertion).
```

### 3. H1, H2 and the new row of *The checks* say a closes file's prose is not read and every refusal names a number or a line, and the command refuses prose lines and names the file alone

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/design.md:187-188`, `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/design.md:213`, `skills/implement/scripts/close_blocks.py:13-14`, `skills/implement/scripts/close_blocks.py:26-37`
evidence: executed `python3 -I test_tmp_close_probe.py` in the round's clone, cases "closes prose opens an HTML comment", "closes prose is a placeholder" and "no block"; executed `git grep -n -F "is prose and is not read"` and `git grep -n -F "naming the finding's number or the closes file's line"` at the target; read `lib/fields.py:459-490`
```

Why it matters: H1 says of the closes file that "A line outside every block is prose and is not read." `close_blocks.py:131` reads the file through `lib/fields.py#read`. That function refuses two kinds of line outside every block, in every file it reads. The first is a line that opens with `<!--`, which it refuses with the sentence that "a record carries no HTML comment". The second is a fence line that the walk cannot place because a line above it opens an HTML block. The probe showed both. A first line `<!-- my closes -->` exited 1 at `closes.md:1`. A prose line `<the closes of round 1>` above a block exited 1 at both fence lines, saying no `iadd` block from there on is read. Refusing these lines is the right behaviour, because a block below either line would otherwise go unread with no word. The frame and the docstring state the opposite. H2 also says that each exit-1 refusal names "the finding's number or the closes file's line". The refusal of a file that holds no block names neither: the probe printed `` agentic close: `<tmp>/closes.md` holds no `closes:` block, so nothing was placed ``. The inspector withholds on a frame sentence about what the work does that HEAD contradicts (`agents/inspector.md` step 4). At the settle, the `to` row of `## Rule changes` (line 213) goes into `docs/running/what-a-script-gates.md` *The checks*. That row lists what the command refuses at exit 1, and the list lacks these line refusals.

The two greps printed `frame/design.md:187` and `frame/design.md:188`, and `close_blocks.py:27`. They also printed nothing else, and as searches on wording they are a sample. `close_blocks.py:13-14` states the H1 sentence too, so the fix reaches it. The frame lines are the framer's fold. The docstring lines are a fix pass's, after the fold.

```markdown
H1, the sentence "A line outside every block is prose and is not read." becomes:
A line outside every block is prose and decides nothing, except the two
lines `lib/fields.py#read` refuses outside a block in every file it reads:
a line opening with `<!--`, and a fence line the walk cannot place because
a line above it opens an HTML block, each refused at its line, since a
block below it would go unread.

H2, "Exit 1: a refusal, each refusal on its own stderr line naming the
finding's number or the closes file's line, and the record unchanged"
becomes:
Exit 1: a refusal, each refusal on its own stderr line naming the
finding's number, the closes file's line, or, for a file holding no
closes block, the closes file, and the record unchanged

H2 and the `to` of *The checks* row: "a block `lib/fields.py` refuses"
becomes "a block or a line `lib/fields.py` refuses", in both.
```

```python
# skills/implement/scripts/close_blocks.py, lines 13-14 of the docstring:
`lib/fields.py#CLOSES_BLOCK` spells them. A line outside every block is
prose and decides nothing, except a line `lib/fields.py#read` refuses
outside a block: one opening with `<!--`, and a fence line the walk cannot
place, since a block below either would go unread.
# and lines 26-29:
check reads it through, so a finding is open here exactly where the
check holds it open. The command refuses, each refusal on its own stderr
line naming the finding's number, the closes file's line, or the closes
file where it holds no block, and writes nothing:

  - a block or a line outside every block that the grammar refuses, at its
    line of the closes file with the reader's reason;
```

```iadd
verdict: fixed c97ffa3b7
answer: The frame statements were folded by 8394a0a07. The docstring of `close_blocks.py` now says a line outside every block decides nothing except a line `lib/fields.py#read` refuses, names the closes file where it holds no block, and lists a block or a line outside every block that the grammar refuses, as the finding's words have it. `changelog.md` line 3 weighed and changed: its refusals now name a line outside every block and a number two headings of the record carry. `git grep -n -F "prose and is not read"` at HEAD prints only this round record's own quotation; the docstring wording of the refusals list was read against H1 and H2 as folded, and no test pins the docstring.
location: `agentory/threads/1796686163-close-blocks-are-placed-by-code/changelog.md`
```

### 4. *Operational impact* says nobody tests Windows in this run, and the pull request's CI runs the whole suite on Windows

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/plan.md:93-95`
evidence: read `.github/workflows/test.yml:3-13`, `.github/workflows/test.yml:79-82`, `.github/workflows/test.yml:135-139`, `agentory/threads/1796686163-close-blocks-are-placed-by-code/gaps.md:8`
```

Why it matters: `frame/plan.md:93-95` reads "CI runs the suite on Linux. Windows, where `bin/agentic.cmd` starts the same script and the record is replaced whole, is tested by nobody in this run." `.github/workflows/test.yml` runs on `pull_request` (line 5). Its `pytest` job runs the whole suite on ubuntu and on Windows "on every run but a version move's own pull request into a release branch" (lines 79-82). Windows is split over four shards (lines 135-138). This work item's pull request is no version move, so its CI runs the Windows leg. `gaps.md:8` already gives that leg to the orchestrator, and that leg is where the one surviving mutant, the `newline=""` of the write, can turn red. `agentic pr-body` copies *Operational impact* into the pull request body. A reviewer of the body would read that no Windows run exists while one is gating the pull request. The inspector would also read a frame sentence that the tree contradicts.

```markdown
- Platforms not tested by the build: the build runs on macOS. The pull
  request's CI runs the suite on Linux and on Windows
  (`.github/workflows/test.yml`, the `pytest` job), and its Windows leg is
  the first run where a write could add a carriage return, so it is the
  run that holds the `newline=""` of the record's write;
  `gaps.md` `## Not verified` gives that leg to the orchestrator.
```

```iadd
verdict: fixed 8394a0a07
answer: The framer's fold 8394a0a07 rewrote the *Platforms* bullet of `frame/plan.md` *Operational impact* to say the pull request's CI runs the suite on Windows and that its Windows leg is given to the orchestrator in `gaps.md`; read in the range, and `gaps.md` row 2 agrees with it.
location: `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/plan.md`
```

### 5. The `gaps.md` row of S14's later act names the settling session, where the phase's *Verified by* cell gives the act to the orchestrator of that run

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796686163-close-blocks-are-placed-by-code/gaps.md:9`, `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/plan.md:44`
evidence: executed `git grep -n -F "the settling session, which reads the first fix pass"` and `git grep -n -F "the orchestrator of that run takes it"` at the target, which printed `gaps.md:9` and `frame/plan.md:44`
```

Why it matters: `skills/code-review/SKILL.md` *A promise is read four ways* covers a run that the *Verified by* cell gives to a later act. The round reads that the `## Not verified` row names the act and its party as the cell does, and a row whose party differs is a finding. The cell at `frame/plan.md:44` ends "the first fix pass of a run on the release that carries this work ...; the orchestrator of that run takes it". The row at `gaps.md:9` names the same act and gives it to "the settling session, which reads the first fix pass of a run on the release that carries this work". The two readers act differently. The settle decides every open row of `gaps.md` and then removes the work item's directory, while the cell has an orchestrator take the act in a later run. Each reader can take the act to be the other's, so neither takes it. The orchestrator's prompt for this round also says the act is left "for the settling session". So which party is meant is the orchestrator's choice. The row is the fix pass's to change, and the cell is the framer's fold. The snippet aligns the row with the cell, as the rule above asks. Where the orchestrator means the settle instead, the fold changes the cell's last clause, and the row stands.

```markdown
| S14's promise of what a fix pass does under the new text: the first fix pass of a run on the release that carries this work writes a closes file and runs `agentic close`; the act applies the promise first, since a crafter spawned in this run follows the installed release's `skills/implement/fix-pass.md` and types its `agentic`, which has no `close` | the orchestrator of that run, which reads its first fix pass, as `frame/plan.md` *Phases* gives the act |
```

```iadd
verdict: fixed c97ffa3b7
answer: The `gaps.md` row of S14's later act now names the orchestrator of that run, which reads its first fix pass, as the *Verified by* cell of `frame/plan.md` *Phases* gives the act. The cell is unchanged. The row stays open: the act is not taken.
```

### 6. `test_a_close_with_a_verdict_alone_is_placed` holds nothing the cases beside it do not

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_close_blocks.py:151-156`
evidence: read `tests/skills/test_close_blocks.py:151-156`, `tests/skills/test_close_blocks.py:158-188`, `tests/skills/test_close_blocks.py:338-355`; executed `bin/agentic layout --pairs tests/skills/test_close_blocks.py`, which printed 0 pairs
```

Why it matters: the case places a block holding a `verdict:` line alone, `deferred #12`, and asserts exit 0 and the reader's verdict. The S12 case (lines 338-355) places a block holding `verdict: rejected` alone and asserts exit 0 and the reader's verdicts. The S2 case (lines 158-188) places `verdict: rejected` alone and a `deferred` verdict, and asserts the reader's verdict for each. `_block_lines` takes whichever of the close block's keys a block holds, and no path differs by which verdict word that is. So no mutant of `close_blocks.py` turns this case red unless one of the other two also turns red. `agentic layout --pairs` reads no pair here, so no script names the duplicate. A case that covers nothing its group does not already cover is a `should` by `agents/proofer.md` *Each new test is read against its group*.

```python
# tests/skills/test_close_blocks.py: delete the case, lines 151-156.
```

```iadd
verdict: fixed c97ffa3b7
answer: The case is removed; `test_several_blocks_each_stand_in_their_own_section_in_one_write` and the S12 case hold the verdicts it placed. Account of the read of the range: `bin/agentic range agentory/threads/1796686163-close-blocks-are-placed-by-code --from 24dd858f7 --out <scratch>/fix-1/range.txt --fix-pass` at c97ffa3b7 printed `range: 24dd858f7..c97ffa3b7`, 716 lines, `bound: 40 lines, printed hunks cut at it: 3`. I read lines 382 to 457 (orchestration.md and close_blocks.py hunks) and 693 to 716 (gaps.md and changelog.md whole); the frame hunks (lines 11 to 153, the fold), the round record's own hunk (166 to 381) and the two test files' hunks (458 to 688) I did not read in the file, and I read the changes to those test files as I wrote them. The frame and routing.md were not printed whole by --fix-pass and no hunk states a frame fact HEAD contradicts. The narrow set `bin/test tests/lib tests/skills tests/text tests/behaviour -q` passed (5761 passed, 22 skipped) at c97ffa3b7, `uvx ruff check .` and `uvx ruff format --check .` clean, `agentic layout --check tests` 0 refused. No frame or routing.md statement is left for the orchestrator to fold.
```

## Confirmations

What matched: *Scope* item 1 puts placement in a module of its own, `skills/implement/scripts/close_blocks.py`. It loads `lib/sibling.py`, the check's round reader and `lib/fields.py`, and adds no logic of its own to `chain_check.py`. The `CLOSES_BLOCK` kind and `CLOSES_FILE` in `lib/fields.py:226-244` and `:331` are the grammar's own subject (*Scope* item 2). The `close` row of `skills/implement/scripts/agentic.py:182-186` is wiring (*Scope* item 3). Read.

What matched: H2's placement holds word for word. A block goes after the last line of its section that is not blank (`close_blocks.py:185`), with its lines in the close block's key order and no `closes:` line (`close_blocks.py:104-112`, held by `test_the_lines_are_the_close_blocks_in_the_close_blocks_order`). The record is replaced once and only where no refusal stands (`close_blocks.py:179-180`). Every refusal H2 lists stands at `close_blocks.py:136-177`, the two `### <n>.` headings of one number among them, which the fold at `24dd858f7` added to H2, S7, `## Rule changes` and the `rejected` row. The exit codes are 0, 1 and 2 as H2 gives them (`close_blocks.py:217-252`). Read.

What matched: the spans the command places by are the reader's spans. `chain_check.py#round_read` splits `lib/lines.py#readable`, whose lines index `gfm_lines(text)` one to one (`lib/lines.py:466-483`), and the command indexes `BLOCKS.gfm_lines(record_text, keepends=True)` (`close_blocks.py:139`). So a heading index from `parsed.spans` names the same raw line in both. Read.

What matched: on the real path, `bin/agentic --help` lists `close` (S13). The round took `round-1.md` of `agentory/threads/1796618525-the-path-list-holds-one-short-line-per-step/` at `v0.51.5` and removed finding 2's close block and the blank line above it. `bin/agentic close` over that copy and a closes file for finding 2 exited 0, and the result is byte for byte the release's record (`cmp` exit 0). That run holds S1 and S12. The same run again exited 1 saying that finding 2 is closed already, quoting its `verdict: fixed aa3a779bc` line, and `shasum -c` read `OK` (S3). Executed. This matches the crafter's account in `trail/phases/phase-1.md` of its runs at `2f3e2f499`.

What matched: *Removes* holds. The sentence "each line spelt as `lib/fields.py` reads it" is gone from `skills/implement/fix-pass.md` *The close blocks, last*, and `tests/text/test_close_blocks_reach_the_record_through_the_command.py:55` pins its absence. The chain check's refusals of a close block outside every finding and of a second close block stand. Read.

What matched: the narrow suite of phase 1's cell passed at the target (`1054 passed`). It covered the new test files, `tests/lib/test_fields.py`, `tests/skills/test_agentic.py`, `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` and the `tests/text/` cases G6 names, with `tests/skills/test_chain_check.py`. `agentic layout --check` over the three changed test files refused none and reported nothing for `close_blocks.py` or `lib/fields.py`. Executed. The broad gate stays `unverified`, and `gaps.md:7` labels it so and names the orchestrator, which is honest.

What matched: no `gaps.md` row left without the word `closed`, since the file is new in this range. `frame/questions.md` holds no open row. The two rows of *Judgments of the run* stand on what the tree holds at the target. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The record's read and write on Windows, the `newline=""` of each and `os.replace` over the record, which no run on macOS can tell apart from the platform | `skills/implement/scripts/close_blocks.py:98`, `skills/implement/scripts/close_blocks.py:199-214` | the orchestrator, through the pull request's Windows leg (`gaps.md:8`) |
| The broad gate: the full suite, the repository-wide lint and the typecheck | the tree at the target | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* orders it |
| S14's later act, the first fix pass to run `agentic close` | `agentory/threads/1796686163-close-blocks-are-placed-by-code/gaps.md:9` | the party finding 5 settles |

## Probes

| Command | Result |
|---|---|
| `python3 -I test_tmp_close_probe.py`, run once from the root of a `git clone --no-local` at `24dd858f7` | A record whose round block line is refused, with finding 2 holding no finding block, closing finding 2: exit 1, record unchanged, the reason printed is the `target:` line's refusal. With finding 2's error alone: exit 1 with `### 2. bare` and the no-finding-block reason. A closes file opening with `<!-- my closes -->`: exit 1 at `closes.md:1`, "a record carries no HTML comment". A closes file with the prose line `<the closes of round 1>` above its block: exit 1 at both fence lines, "the walk cannot place this fence line". A file of prose alone: exit 1, naming the file and no line |
| `bin/agentic --help`, then `bin/agentic close round-1.md closes.md` twice, in the round's scratch directory, over the `v0.51.5` record named under *Confirmations* | `close` listed; first run exit 0 and `placed 1 close block`, the result byte-equal to the release's record; second run exit 1, `finding 2: it is closed already`, checksum `OK` |
| `bin/test` over `tests/skills/test_close_blocks.py`, `tests/lib/test_fields.py`, `tests/skills/test_agentic.py`, `tests/text/test_close_blocks_reach_the_record_through_the_command.py`, `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, `tests/text/test_a_rule_reaches_the_copies_it_names.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_the_record_is_written_in_words.py` and `tests/skills/test_chain_check.py`, `-q` | exit 0, `1054 passed` |
| `bin/agentic layout --check` over the three changed test files, and `--pairs` over `tests/skills/test_close_blocks.py` | exit 0, 0 refused; 0 pairs |
