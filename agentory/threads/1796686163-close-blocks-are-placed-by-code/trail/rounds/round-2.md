# Review round 2: 1796686163-close-blocks-are-placed-by-code

```iadd
target: db0f01751, fixes 24dd858f7..db0f01751
```

This is a verifying round. The range holds round 1's record (`6785f782c`), the framer's fold of `round-1#3` and `round-1#4` (`8394a0a07`), the fix pass (`c97ffa3b7`) and the commit of round 1's close blocks (`db0f01751`). The round read the code inside the fix diff, and opened outside it only the texts the closes name and the places that state the same facts. The orchestrator's prompt, the commit messages and each close's `answer:` were read as claims.

Carried from round 1 and not run again: the real-path runs of S1, S3, S12 and S13 at `24dd858f7`. No code those runs pass through changed in the range except `_why_not_read`, which a placement does not reach. Also carried: where the round reader and `lib/fields.py#read` live, and that the command's spans are the reader's spans. Re-derived here: the narrow suite at the target, each new case red against its guard removed, the docstring's and the frame's statements against the command's behaviour, and every verdict below.

## Findings

### 1. The docstring of `agentic close` names two of the three kinds of line outside a block that the command refuses, and leaves out a fence that never closes

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/scripts/close_blocks.py:13-16`
evidence: executed `git grep -n -F "the walk cannot" -- skills lib agentory/threads/1796686163-close-blocks-are-placed-by-code` at the target; executed `bin/agentic close round-1.md closes.md` in the round's scratch directory, the record as `git show 6785f782c:` gives this work item's `trail/rounds/round-1.md` and a closes file holding a `closes: 4` block with `verdict: rejected` followed by a `text` fence that never closes, which exited 1 at `closes.md:6` with "a fence opened here never closes, so every line after it is hidden from the reader", and `shasum -c` read `OK`; read `lib/fields.py:26-31`, `skills/implement/scripts/close_blocks.py:134-136`, `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/design.md:206`
reopens: round-1#3
```

Why it matters: the close of `round-1#3` does not hold for the docstring. The fix replaced the docstring's "A line outside every block is prose and is not read." with a sentence that lists its exceptions after a colon: "except a line `lib/fields.py#read` refuses outside a block: one opening with `<!--`, and a fence line the walk cannot place". The colon makes the list read as complete. `lib/fields.py:26-31` lists three refusals outside every block, and the first of them is a fence that never closes. The command passes every one of them through (`close_blocks.py:134-136`). The run above shows it: a `text` fence below the only block exits 1 at the fence's line, and the record is unchanged. So the docstring still says that a kind of prose line decides nothing when the command refuses it, which is the defect `round-1#3` named, now for one kind of line. The docstring's reason, "since a block below either would go unread", also does not fit this case. A fence that never closes is refused wherever it stands, below the last block included. H1 as folded (`frame/design.md:206`) names all three kinds, so the close's `answer:` claim that the docstring "was read against H1 and H2 as folded" does not hold for this sentence. Round 1's own paste-ready text listed the same two kinds, so the defect came from the round's snippet, and the fix pass applied it as given. No case reads the docstring. Its readers are whoever next edits the command, and the inspector reading the code against H1.

The fix cites the one list rather than copying it, so the docstring cannot fall out of step with `lib/fields.py` again. `git grep -n -F "the walk cannot" -- skills lib agentory/threads/1796686163-close-blocks-are-placed-by-code` at the target prints `close_blocks.py:15`, the sources in `lib/fields.py:29` and `lib/fields.py:344`, `lib/lines.py:40` and `lib/tables.py:103`, round 1's own quotations, and unrelated comments of `skills/verify/scripts/session_cost.py`. Of these, only `close_blocks.py:15` states which lines a closes file has refused. H1 (`frame/design.md:206`) states the same fact in other words, names all three kinds and holds. That search is a sample under contract rules 12 and 19, since it finds only this wording.

```python
# skills/implement/scripts/close_blocks.py, lines 13-16 of the docstring:
`lib/fields.py#CLOSES_BLOCK` spells them. A line outside every block is
prose and decides nothing, except a line that `lib/fields.py#read` refuses
outside every block in every file it reads, as the `refused` entry of
`lib/fields.py`'s docstring lists them; each is refused at its line.
```

```iadd
verdict: fixed 6fe8ffb02
answer: The docstring of `close_blocks.py` no longer copies a list. It says a line outside every block decides nothing except a line that `lib/fields.py#read` refuses outside every block in every file it reads, as the `refused` entry of that module's docstring lists them, with a line opening with `<!--` as one example, each refused at its line; the kinds stay in the one place that states them. Every other sentence of my files that states those kinds, read by the same rule: `git grep -n -E "<!--|never closes|HTML block|fence line"` over `close_blocks.py`, this work item's `changelog.md` and `gaps.md`, `tests/skills/test_close_blocks.py` and `skills/implement/fix-pass.md` printed only the docstring line fixed here, so `changelog.md` (which says "a line outside every block") stands; the list is a sample on those spellings. Round 1's paste-ready text listed the same two kinds and I applied it as given, which round 2 names. No case reads the docstring. Account of the read of the range: `bin/agentic range agentory/threads/1796686163-close-blocks-are-placed-by-code --from 5915228e5e47ace36a498a1a72e845a5d475b6b9 --out <scratch>/fix-2/range.txt --fix-pass` at 6fe8ffb02 printed `range: 5915228e5..6fe8ffb02`, 53 lines, `bound: 40 lines, printed hunks cut at it: 0`; I read all 53 lines, the one hunk of `close_blocks.py`, and `gaps.md` and `changelog.md` whole, with the frame files and `routing.md` named as not printed whole and no hunk in them. The narrow set `bin/test tests/skills/test_close_blocks.py tests/skills/test_agentic.py tests/lib/test_fields.py tests/text tests/behaviour -q` passed (1698 passed, 21 skipped), `uvx ruff check` and `ruff format` clean. No frame statement is left to fold.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `skills/code-review/orchestration.md:63-68` is now a paragraph of its own. Its bold lead reads "Every close block the orchestrator writes reaches the record through `agentic close`, whatever `routing.md` answers." It names the stop, a rung's home and the framer's route, and cites `skills/implement/fix-pass.md` *The close blocks, last*. The paragraph limited to `Implementation` `the session` (lines 57-61) no longer holds the sentence. The three appends the finding named now stand at lines 245, 254 and 387, and the grep of the finding still prints them with line 147. Line 147 is the crafter's pass, and the other three are the orchestrator's close of a finding with no fix pass, which the new paragraph governs under every routing. `skills/implement/fix-pass.md:3-5` names the orchestrator as a party that opens *The close blocks, last*. The S14 case (`tests/text/test_close_blocks_reach_the_record_through_the_command.py:79-87`) looks the paragraph up by its new lead and pins "whatever `routing.md` answers", the three places and the citation. Against `orchestration.md` as `6785f782c` holds it, the case fails at the lookup, because no paragraph opens with that lead. The fix replaced no mechanism and is no race, so no list of *A fix covers the class* was owed beyond the places the grep named. The sentence of `trail/phases/phase-1.md` that places the orchestrator's sentence in the session paragraph is false of HEAD. It is that phase's account at its own commit, and the close's `answer:` names it, as `skills/implement/fix-pass.md` *The close blocks, last* asks. Executed and read.

```iadd
confirms: round-1#2
```
What holds: `_why_not_read` keeps an error at the heading's own line (`skills/implement/scripts/close_blocks.py:122`, `first <= e[1] - 1 < stop`). With the bound put back to `first <`, both new cases fail on their assertions. `test_accepts_an_error_at_the_headings_line_over_an_earlier_one` (`tests/skills/test_close_blocks.py:381`) returns `'outside'`. `test_a_bare_finding_gets_its_own_reason_beside_another_refused_block` (line 274) prints the `target: nonsense` refusal for finding 2. The second case's `replace` of `target: 1a2b3c4 against main` hits the line that `HEAD` in the file holds, so the round block is refused, and the case is not green through the fallback. The paths into the function the `answer:` lists stand: an error at the heading, an error only outside the section, and no error (line 387). A duplicated heading number, which the reader also refuses at a heading's line, is refused before the function is called (`close_blocks.py:166-169`). The bound is not a mechanism replaced and not a race. Executed and read.

```iadd
confirms: round-1#4
```
What holds: the *Platforms* bullet of `frame/plan.md:93-99` now says the pull request's CI runs the whole suite on Linux and on Windows. `.github/workflows/test.yml` runs its `pytest` job on ubuntu and four Windows shards on every run but a version move's own pull request into a release branch, and this work item moves no version. The bullet gives the Windows leg to the orchestrator through `gaps.md` `## Not verified`, and `gaps.md:8` names that party. Read.

```iadd
confirms: round-1#5
```
What holds: `gaps.md:9` now names "the orchestrator of that run, which reads its first fix pass, as `frame/plan.md` *Phases* gives the act". The *Verified by* cell of `frame/plan.md:44` ends "the orchestrator of that run takes it". The row and the cell name one act and one party, and the row stays open, since the act comes after the release. The row was reworded in place, and no row left `gaps.md` without the word `closed`. Read.

```iadd
confirms: round-1#6
```
What holds: `test_a_close_with_a_verdict_alone_is_placed` is gone. The S2 case (`tests/skills/test_close_blocks.py:151-182`) places `verdict: rejected` alone and a `deferred` verdict, and asserts the reader's verdict for each, so nothing the removed case held is left uncovered. `bin/agentic layout --pairs` over the file prints 0 pairs. Executed and read.

What matched: the fold `8394a0a07` holds against the code. H1 (`frame/design.md:206`) says a line outside every block decides nothing except a line `lib/fields.py#read` refuses, and names the three kinds. H2 (line 207) refuses such a line and names the closes file where it holds no block. The `to` of the *The checks* row (line 232) lists "a block, or a line outside every block, that `lib/fields.py`'s reader refuses". Each agrees with `close_blocks.py:134-140` and with the run above. G9 records the framer's probe at `6785f782c`. The two rows the fold added to *Judgments of the run* stand on the round record and the tree. The sentence the fourth row sends to an issue stands at `skills/implement/orchestration.md:65-66`. Read.

What matched: `changelog.md:3` now lists a line outside every block that the grammar refuses and a number two headings of the record carry, which the code refuses at `close_blocks.py:134-136` and `:166-169`. Read.

What matched: the narrow suite over the files the range changed and the cases G6 names passed at the target, `1055 passed`. That is round 1's 1054, less the removed case, with the two new ones. `ruff check` and `ruff format --check` over the three changed Python files are clean. `agentic layout --check` over the two changed test files refused none. Executed. The fix pass's own count, 5761 passed over `tests/lib tests/skills tests/text tests/behaviour`, was not run again. The broad gate stays `unverified`, `gaps.md:7` labels it so and names the orchestrator, and that label is honest.

Two statements outside the fix diff list the command's refusals without a line outside every block. They are `skills/implement/fix-pass.md` *The close blocks, last* (lines 246-248) and the `--help` description at `close_blocks.py:223-226`. Neither is a finding: each lists what the command refuses as an account, the command names every refusal it makes at its line, and the writer's next act, to correct the closes file and run again, is the same.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck | the tree at `db0f01751` | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* orders it |
| The record's read and write on Windows, the `newline=""` of each and `os.replace` over the record | `skills/implement/scripts/close_blocks.py:98-104`, `skills/implement/scripts/close_blocks.py:202-217` | the orchestrator, through the pull request's Windows leg (`gaps.md:8`) |
| S14's later act, the first fix pass to run `agentic close` | `agentory/threads/1796686163-close-blocks-are-placed-by-code/gaps.md:9` | the orchestrator of the run on the release that carries this work |
| Whether the issue that the fourth row of *Judgments of the run* sends the sentence of `skills/implement/orchestration.md:65-66` to has been opened; no command of this round reads the issue tracker | `agentory/threads/1796686163-close-blocks-are-placed-by-code/frame/plan.md:114` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test` over `tests/skills/test_close_blocks.py`, `tests/text/test_close_blocks_reach_the_record_through_the_command.py`, `tests/skills/test_chain_check.py`, `tests/lib/test_fields.py`, `tests/skills/test_agentic.py`, `tests/text/test_a_rule_reaches_the_copies_it_names.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_the_record_is_written_in_words.py` and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, `-q`, in a `git clone --no-local` at `db0f01751` | exit 0, `1055 passed` |
| The bound of `close_blocks.py:122` edited back to `first <`, and `skills/code-review/orchestration.md` replaced by its text at `6785f782c`, then `bin/test tests/skills/test_close_blocks.py tests/text/test_close_blocks_reach_the_record_through_the_command.py -q -p no:xdist`; both files restored with `git checkout` | exit 1, `3 failed, 35 passed`: the two new cases of `round-1#2` on their assertions, and the S14 case at its paragraph lookup |
| `bin/agentic close round-1.md closes.md` in the round's scratch directory, the record from `6785f782c` and a closes file whose block is followed by a `text` fence that never closes | exit 1 at `closes.md:6`, "a fence opened here never closes"; `shasum -c` `OK` |
| `bin/agentic layout --pairs tests/skills/test_close_blocks.py`; `bin/agentic layout --check` over the two changed test files; `uvx ruff check` and `uvx ruff format --check` over the three changed Python files | 0 pairs; 0 refused; clean |
