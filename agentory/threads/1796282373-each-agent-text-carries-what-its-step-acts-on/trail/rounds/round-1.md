# Review round 1: 1796282373-each-agent-text-carries-what-its-step-acts-on

```iadd
target: 9ddb2125e against origin/release/next
```

The round reviews the branch against its base, `origin/release/next` at `0a2350132`, which is the merge base (executed, `git merge-base HEAD origin/release/next`). The range holds one merge of the base, `dab57ef4f`, which brought #1718. Its resolution changed nothing (executed, `git show --remerge-diff --ignore-submodules=none --format= --name-only dab57ef4f` printed no line), and the merge base is the merged commit, so #1718's text is outside the diff and the work item is held against the tree as merged. No earlier round exists, so nothing is carried from one. The facts the frame dates to a commit, such as G17's render of the installed core at a root of 146 characters and G5's counts, are claims about that commit, and the round carried them without re-deriving them. The round re-derived S1 and S11 at the target, and it read the diff of `agents/`, `skills/`, `templates/` and `tests/` and the work item's records whole.

## Findings

### 1. A diff that adds an excusing entry to the `File length` key's `exceptions` makes the check print no line, so the proofer never opens the rule that judges the entry

```iadd
severity: should
kind: unforeseen defect
location: `agents/proofer.md:63-66`, `skills/code-review/file-length.md:3-5`, `agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on/changelog.md:5`, `agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on/frame/design.md:71`, `tests/text/test_a_moved_rule_leaves_its_definition.py:925-940`
evidence: read `lib/file_length.py:353-363`, `templates/setup/config.md:751-753`, `agents/proofer.md:63-66`, `skills/code-review/file-length.md:3-5` and step 7 and *Rules* of `agents/proofer.md` at `0a2350132`; executed `git grep -n -F -e 'Where the run prints one' -e 'prints a line for the' -e 'where the check prints a line for the key' -- .`
```

Why it matters: the move of *Scope* item 4 makes one clause of a moved rule unreachable. Before the move, the rule **A refusal of the `File length` key is a `must` finding, and an exception nobody decided is a finding.** stood in `agents/proofer.md` *Rules*, which every proofer spawn preloads. So its third sentence held in every round: "An entry the diff adds to the key's `exceptions` is a finding unless a *Scope* item, a `chosen` row or an answered row of `frame/questions.md` names it, since the reason an entry holds is a person's to give." That sentence enforces `templates/setup/config.md:751`, **An entry of `exceptions` is a person's to write**. The rule now stands in `skills/code-review/file-length.md`. Step 7 opens that file only "Where the run prints one", meaning a line for the key (`agents/proofer.md:65`). The file's opening says the same and adds "and not otherwise" (`skills/code-review/file-length.md:3-5`).

The check prints no line for an entry that excuses a file. `lib/file_length.py:353-358` leaves out of the refusals every file that `key.exceptions` names, and `lib/file_length.py:361-363` gives an entry a notice only where its file is not past the `limit`. The `GREW` notice prints only for a file the change made longer. Take a diff that writes the key or lowers its `limit`, and adds an entry for a file that was already long. The run prints nothing for the key, the proofer does not open the file, and the entry goes unjudged, which is the case the moved sentence exists for. The claim of `trail/phases/phase-2.md` is "The two `File length` rules stand in `skills/code-review/file-length.md` word for word". The text holds that claim, so S2 holds as text. The rule's reach is what was lost, and the issue's test for a cut is "no lost rule". The other two moved parts hold. The merge round's condition is the moved rule's own (`skills/code-review/merge-round.md`), and step 3 of `agents/inspector.md` opens `skills/verify/one-run-of-two.md` under the condition the moved sentences read.

The search on the evidence line, a sample under contract rules 12 and 19, prints these statements of the condition. Step 7 (`agents/proofer.md:65`). The file's opening (`skills/code-review/file-length.md:4`). The changelog's bullet (`changelog.md:5`). *Scope* item 4 of `frame/design.md` (line 71), which states "where the run prints one" as the frame's decision, so the fix reaches it by a fold. The pins in `tests/text/test_a_moved_rule_leaves_its_definition.py:937` and `tests/text/test_review_axes.py:689`, and the comments and docstrings at `tests/text/test_a_moved_rule_leaves_its_definition.py:877` and `tests/text/test_review_axes.py:207` and `:680`. The phase records also state it, and no later step acts on them. The pins still match after the fix, so the fix adds an assertion for the second condition to the case that holds the first, and shows it red as contract rule 15 asks. The snippets below cover step 7, the file's opening, the changelog and the case. The fold owes *Scope* item 4, and the fix pass owes the three comments.

```markdown
agents/proofer.md, the last sentences of step 7:
   `git grep -F` on a notice's words. The lines that run prints for the
   `File length` key of `agentory/config.json` name the code and not your
   record. Where the run prints one, or where the diff changes that key,
   open `skills/code-review/file-length.md` and weigh it as that file
   states. Then return the record's path.

skills/code-review/file-length.md, its opening:
The proofer opens this file at step 7 of `agents/proofer.md` *Order of
work*, where the run of the pull request's check prints a line for the
`File length` key of `agentory/config.json` or the diff changes that key,
and not otherwise.
`templates/setup/config.md` *File length* says what the key holds.

changelog.md, line 5, its last sentence:
The two rules on the `File length` key move to `skills/code-review/file-length.md`, which step 7 opens where the check prints a line for the key or the diff changes the key.

frame/design.md, Scope item 4, by the fold:
... and says that the proofer opens that file where the run prints one or the diff changes the key.
```

```python
# tests/text/test_a_moved_rule_leaves_its_definition.py,
# test_the_proofer_names_each_file_it_opens_and_when, after the assertion on
# "Where the run prints one":
    assert "or where the diff changes that key" in step_7, (
        "step 7 does not open the file where the diff writes an entry the "
        "run prints no line for"
    )
```

```iadd
verdict: fixed 5048dd829
location: `tests/text/test_review_axes.py:207-209`, `tests/text/test_review_axes.py:677-694`
answer: Step 7 of `agents/proofer.md` ends "Where the run prints one, or where the diff the round reviews changes that key, open `skills/code-review/file-length.md` and judge as that file states.", and the opening of `skills/code-review/file-length.md` names both conditions. The words are those of `frame/design.md` *Scope* item 4 as the fold at `95a2b4ae4` set it ("the diff the round reviews"), which widens the paste-ready "or where the diff changes that key"; "weigh it" became "judge as" because "it" named the printed line and the second condition prints none. `changelog.md:5` names both conditions. The case `test_the_proofer_names_each_file_it_opens_and_when` gains three assertions, the second condition in step 7 and both conditions in the file's opening. It failed against the old step 7 at the step's assertion, and with step 7 alone changed at the opening's second condition (executed, `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k test_the_proofer_names_each_file_it_opens_and_when`, 1 failed each time), and passes at `5048dd829`. `bin/agentic mutate agents/proofer.md` with "or where the diff the round reviews" and "changes that key, open" changed, and `bin/agentic mutate skills/code-review/file-length.md` with "or where the diff the round" and "prints a line for the" changed, each with `--tests` over that case: 2 mutants, 2 red, 0 survived each, and `git status --short` printed nothing after (executed). The comments at `tests/text/test_a_moved_rule_leaves_its_definition.py:877` and `tests/text/test_review_axes.py:207` and the docstring at `tests/text/test_review_axes.py:680` name the second condition, which is why this block names `tests/text/test_review_axes.py`; its pin of "Where the run prints one" stays, and its docstring cites the module that holds the second condition. `frame/design.md` item 4 was the fold's. The evidence command, run again at `5048dd829`, prints: `agents/proofer.md:65`, `skills/code-review/file-length.md:4` and `changelog.md:5`, which now state both conditions; `frame/design.md:73` and `frame/plan.md:74`, the fold's item 4 and A32, which state both; the pins at `tests/text/test_a_moved_rule_leaves_its_definition.py:939` and `:950` and `tests/text/test_review_axes.py:693`, which hold the first condition beside the assertions on the second, and the comments at `tests/text/test_a_moved_rule_leaves_its_definition.py:877` and `:914` and `tests/text/test_review_axes.py:207`, which name both; this record, which quotes the old text; and `trail/phases/phase-2.md:10` and `:16`, phase 2's account of what it wrote and mutated. The quotation of step 7's ending at `trail/phases/phase-2.md:10`, "Where the run prints one, open `skills/code-review/file-length.md` and weigh it as that file states.", is no longer true of HEAD; it records what phase 2 chose at `9ca832531`, and no later step acts on it.
```

### 2. The changelog says every lead of a definition stands as spelt, but the framer's paragraph on a fold is gone, and two renumbered steps get no new number

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on/changelog.md:11`
evidence: read `agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on/changelog.md:11`, `agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on/frame/design.md:172`, `agents/framer.md:121-143` and *Order of work* and *Rules* of `agents/framer.md` at `0a2350132`; executed `git grep -n -F "Before you answer a decision to fold" -- . ':!agentory/threads'`, which prints only the `not in` guard at `tests/text/test_a_moved_rule_leaves_its_definition.py:1015`
```

Why it matters: the changelog becomes the release note. A reader outside this repository re-points their citations of the definitions by it, since the frame's map (`frame/design.md` H1) leaves with the work item at the settle. The bullet says: "Each rule of the contract keeps its number and heading, and each heading and lead of a definition stands as spelt except the contract's title and the tracer's rule above." At `0a2350132`, `agents/framer.md` *Rules* held the bold paragraph **Before you answer a decision to fold or a `regression:` routed to you, open `skills/implement/fold-and-reframe.md`.** (R3 of `## Removes`). It stands nowhere at the target, and step 3 of `agents/framer.md` now holds its fact. The bullet's opening sentence covers a moved part, and this paragraph did not move to a new file. A reader who trusts the exception list keeps a citation of a lead that is gone.

The bullet also says "the framer's definition keeps steps 1 to 5". Steps 8 and 10 of `agents/framer.md` *Order of work* were not moved to `skills/implement/framing.md`. They are now steps 4 and 5 of the same definition (`agents/framer.md:136-143`), and the bullet does not say so. A citation of step 8, the writing-style read, or step 10, the hand-back, now lands on no step, and the release note gives no number to re-point it to. The bullet is the one statement of this map the release carries. `frame/plan.md` *Operational impact* sends its reader to `frame/design.md` *Data & interfaces* and `## Removes`, which hold it until the settle.

```markdown
- **A reader that cites a moved part finds it at its new file.** Steps 3 to 7 and 9 of the framer's *Order of work* are steps 1 to 6 of `skills/implement/framing.md` *Order of work*, and the list of the framer's step 10 is its step 7. The framer's definition keeps steps 1 and 2, holds a new step 3 that sends each kind of spawn to its file, and holds its former step 8 as step 4 and the rest of its former step 10 as step 5. The framer's paragraph **Before you answer a decision to fold or a `regression:` routed to you, open `skills/implement/fold-and-reframe.md`.** is gone, and step 3 holds its fact. Each rule of the contract keeps its number and heading, and each other heading and lead of a definition stands as spelt, except the contract's title and the tracer's rule above.
```

```iadd
verdict: fixed 5048dd829
answer: `changelog.md:11` is the paste-ready bullet above, word for word, which matches H1 of `frame/design.md` as the fold at `95a2b4ae4` worded it and R3 of its `## Removes`. The evidence command, run again at `5048dd829`, prints one line, `tests/text/test_a_moved_rule_leaves_its_definition.py:1031`, the `not in` guard, which stands because it holds that the paragraph is gone; the command leaves out `agentory/threads`, where the bullet stands. The fix pass also rewrote F36 of `frame/design.md` *Scope* item 12, which no finding names: step 2 of `agents/framer.md` *Order of work* opens "Where your spawn asks you to draw the frame, write a skeleton `frame/design.md`", the words step 3 uses for the same spawn, under its number and in its place, with nothing added for a fold; `changelog.md:9` names it, and `gaps.md` *Not done* says the fix pass rewrote it. S1 at `5048dd829`: `git archive 25c8efa25 agents skills` extracted under the scratch directory, then `python3 .github/scripts/release_report.py --against 25c8efa25 --at <the extract> --root <a git clone --no-local at 5048dd829>` printed the `preload` rows crafter 31,483 to 31,475, framer 47,628 to 39,223, inspector 40,548 to 40,228, proofer 39,020 to 35,540 and tracer 26,669 to 26,435 (executed), each under its bytes at `25c8efa25`, and `changelog.md:10` quotes them. The S1 table of `trail/phases/phase-4.md`, framer 39,175 and proofer 35,486, is dated to `1f0bdf8f9` and stays true of that commit. `bin/test tests/text tests/behaviour -q` at `5048dd829` printed "1082 passed, 19 skipped, 1 warning", and `uvx ruff check` and `uvx ruff format --check` over the two changed test modules printed "All checks passed!" and "2 files already formatted" (executed). The broad gate stays `unverified`, the orchestrator's by `agentic gate` (contract rule 2), as the first row of `gaps.md` `## Not verified` says. The read of the range: `bin/agentic range agentory/threads/1796282373-each-agent-text-carries-what-its-step-acts-on --from 9ddb2125e --out <scratch>/range.txt --fix-pass` printed "agentic range: 9ddb2125e825748ed3bf52b7dc65c7f7e75e91f9..5048dd82987e57cc139ccdca067bbb4470de35a1", "wrote: <scratch>/range.txt, 682 lines", "bytes: 156235 in the file, 146506 in its hunks, 9519 in its records", "bound: 40 lines, printed hunks cut at it: 2", and four lines "not printed whole", for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`, "since --fix-pass prints it by its hunks" (executed). The file was read whole, lines 1 to 682; `routing.md` has no hunk in the range. The statements of the frame it printed and HEAD holds: `frame/design.md` *Scope* item 4's two conditions, item 10's case for each, the row F36, the sentence of H1 on the fix pass, H6 and the cell of S1 on a fix pass; `frame/plan.md` A32, A33, the paragraph under *Phases* that names the fix pass's suites, and the two bullets of *Operational impact* on the framer's renumbered steps and on what keeps its number. The records `gaps.md` and `changelog.md`, printed whole at HEAD, hold of HEAD.
```

## Confirmations

What matched: S1 at the target. `python3 .github/scripts/release_report.py --against 25c8efa25` over an extract of `agents` and `skills` at `25c8efa25`, run in the round's clone at `9ddb2125e`, printed these `preload` rows: crafter 31,483 to 31,475, framer 47,628 to 39,175, inspector 40,548 to 40,228, proofer 39,020 to 35,486, tracer 26,669 to 26,435 (executed). The caller's prompt claims each row is below its value at `25c8efa25`, and so does `trail/phases/phase-4.md`. Both claims match the run. The commit `9ddb2125e` changes only the work item's records after `1f0bdf8f9`.

What matched: S11. `lib/core.py#rendered`, called on the core of a `git clone --no-local` at `9ddb2125e` with that clone as the plugin root, at a root of 187 characters, returned 9,635 characters, under `lib/core.py#CAP`, and its first line opens `IADD core from` (executed). The hook's process was not started, as in the build's run.

What matched: S12 and S13, each row F1 to F35 of `frame/design.md` *Scope* item 12 read against the tree at the target (read). F1 to F4 hold in `skills/agent-contract/SKILL.md`: no em dash stands outside the cited heading (executed, `grep -n` over the seven texts and the four new files), and the contract uses `round` only for a review round (executed, `grep -n -w`). F5 to F9 hold in `agents/crafter.md`, and each write and each member of the hand-back the sentences held stands. F10 to F13 hold in `agents/tracer.md`: steps 3 and 6 hold the acts of the old lead, and **A guessed original proves nothing.** owns the return. F14 to F19 hold in `agents/proofer.md`, and the parser F14 names, `lib/blocks.py`, is the walk `lib/fields.py` reads a record with (`lib/fields.py:6`). F20 to F27 hold in `agents/inspector.md`, and the case that pins step 1's command passes. F28 and F30 to F32 hold in `skills/implement/framing.md` and `agents/framer.md`, and the values F30 names are the three of `skills/implement/SKILL.md` *3. The SDD file set*. F29 and F35 hold in `agents/framer.md`. F33 holds in `skills/core/SKILL.md`, and F34 in `skills/verify/one-run-of-two.md`. No act or condition a row's reading held is missing from the rewritten sentence or from the owner the row names.

What matched: H6 at the target. A script compared the headings, the bold leads and the step numbers of the seven texts and the four new files at `7f1d38c50` with those at the target, and found one difference, the contract's title, besides the tracer's lead, which the script does not split as a lead (executed). The rule numbers of the contract are unchanged.

What matched: the moves of phases 1 to 3 are whole. A word diff of the framer's parts at `dab57ef4f` against `skills/implement/framing.md` at `803dcc100` showed only the step numbers H1 re-points, the references written as a rule's file and lead, the opening sentence of step 7 and the heading `## Rules` (executed). `skills/code-review/merge-round.md`, `skills/code-review/file-length.md` and `skills/verify/one-run-of-two.md` were read beside the text the definitions lost at `0a2350132`. They differ by the one reference H2 allows and by the F34 rewrite. The claims of `trail/phases/phase-1.md` to `trail/phases/phase-3.md` match.

What matched: S3, S4, S7 and S14. Each step a moved part left names the file and the condition: step 3 of `agents/framer.md`, the verifying round's rule and step 7 of `agents/proofer.md`, and step 3 of `agents/inspector.md`. Finding 1 is the one condition that does not reach a whole rule. Each supporting file under `skills/` opens by naming who opens it, and each is named by a text its party works from (executed, a `git grep -l -F` of each path over `agents` and `skills`). A flowed search of the tracked files for a step number of `agents/framer.md` printed only citations of steps 1, 3 and 5, and each resolves (executed). The round also read the docs that cite steps 2 to 4 of `agents/inspector.md` and found them standing.

What matched: S5 and S6. The rule on a mark asks a `## Removes` row in return for a mechanism only where the repository's policy asks it. `skills/implement/fold-and-reframe.md` cites **A removal is named once, at the frame**. `agents/crafter.md` *Never* holds no bar on naming the suite's answerer (read).

What matched: the orchestrator's reading of the frame still reaches its rule. `skills/implement/orchestration.md:333` sends each reading to the framer that drew the frame in one message, and that framer opened `skills/implement/framing.md` at step 3 (read).

What matched: the three operations of `## Rule changes`. Each `from:` stands in its document as flowed text: `docs/running/the-agent-set.md:17-18` and `:80`, and `docs/layout/the-record-layout.md:52` (read). `bin/agentic rules --check` exits 0 (executed). The diff changes no file under `lib/`, `hooks/` or `.github/workflows/`, which is what *Operational impact* says of the contribution guide's list.

What matched: `gaps.md` `## Not verified`. The broad gate's row names the orchestrator, and the suite stands labelled as it is. The two S1 rows are closed in place with the word `closed`. No row left the memo (read, the diff of `gaps.md`).

What matched: the new and re-pointed cases. Each case in `tests/text/test_a_moved_rule_leaves_its_definition.py` holds a fact its group's other cases do not hold. The re-pointed cases read the file that holds the words. The changed modules and the modules that read every citation and every shared passage pass (executed, below).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over the whole tree: the full suite, the repository-wide lint and format check, and the typecheck. The round ran the narrow modules below, and the suite stays labelled `unverified` | the tree at `9ddb2125e` | the orchestrator, by `agentic gate` after the last round, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| Whether step 2 of `agents/framer.md` *Order of work* asks a fold to copy the design template over its committed `frame/design.md`. H1 keeps steps 1 and 2 as they stood, and the step asked the same of a fold before this work. Step 3 now branches by kind of spawn after step 2, and step 4 names a fold, so the order now reads as every spawn's | `agents/framer.md:125-128` | the orchestrator, which decides whether to send it to the framer's fold or to the part of #1772 that reads `skills/implement/` |

## Probes

| Command | Result |
|---|---|
| `bin/test` over the ten changed test modules, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py` and `tests/behaviour/test_docs_line_wrap.py`, in the round's clone at `9ddb2125e` | exit 0, 353 passed, 1 warning on `skills/code-review/SKILL.md:387`, a file this work does not change |
| `bin/test tests/text/test_a_cited_commit_outlives_the_squash.py tests/lib/test_core.py -q` | 40 passed |
| `python3 .github/scripts/release_report.py --against 25c8efa25 --at` the extract of `25c8efa25` `--root` the clone | the five `preload` rows quoted under `## Confirmations` |
| `lib/core.py#rendered` on a clone at `9ddb2125e` whose root is 187 characters | 9,635 characters, opening `IADD core from` |
| `bin/agentic rules --check` | exit 0, 2 excused lines in documents this work does not change |
| `git show --remerge-diff --ignore-submodules=none --format= --name-only dab57ef4f` | no line |
| `python3 skills/code-review/scripts/chain_check.py --baseline 0a2350132 --root` the branch worktree `--worktree`, before the record was written | exit 0; no notice at `frame/design.md` and no line for the `File length` key |
