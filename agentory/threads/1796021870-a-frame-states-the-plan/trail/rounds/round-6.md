# Review round 6: 1796021870-a-frame-states-the-plan

```iadd
target: ba8cd799a, fixes bf38cfe5f..ba8cd799a
```

This round reads the fix that the orchestrator's runs on the real path caused. Round 5 (`bf38cfe5f`) opened nothing and closed nothing, so no earlier finding is owed a `confirms:`, `regression:` or `reopens:` line. The range from `bf38cfe5f` to `ba8cd799a` holds these commits:
- `b91eeb6f1`, which closes three rows of `gaps.md` and row 1 of `frame/questions.md`, and adds the eval records under `evals/`;
- `75024aa83`, the framer's eighth fold (design F23, *Scope* items 43 and 44, *Phases* row 8);
- `ac7b474c4`, the row of *Judgments of the run* on the crafter run;
- phase 8: `ffbda8182`, `771c33f17` and `704a25b9f`, with its records in `a455fc74d`;
- `ba8cd799a`, the orchestrator's fold of item 43's third bullet.

The range holds no merge: `git log --merges --oneline bf38cfe5f..HEAD` printed nothing. `origin/release/next` reads `23aa4d68f` and is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0). Both were executed. The code the round reviewed is the diff of `agents/crafter.md`, `skills/implement/SKILL.md`, `skills/implement/fix-pass.md` and `tests/text/test_a_moved_rule_leaves_its_definition.py` over the range.

Carried from round 5, not established again: its reading of `skills/code-review/gate-to-pull-request.md` and `skills/verify/orchestration.md`, which the range does not touch. No verdict was carried. The records that state the present were read whole at `ba8cd799a`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `pr.md`. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English. `trail/phases/phase-8.md`, `trail/rounds/round-5.md` and `evals/framer-phase-2.md` were read as well.

The owner's test was applied to each sentence phase 8 wrote, read with the sentences around it, and to each record the range added. One record the range wrote no longer says what its writer meant once rendered, and that is finding 1. No sentence the range changed contradicts another or points its reader against another. No place design F23 marks `sends` still sends.

## Findings

### 1. Row 1 of `frame/questions.md` holds seven cells under a six-column header, so its `answered` status is dropped when the table renders

```iadd
severity: should
location: `agentory/threads/1796021870-a-frame-states-the-plan/frame/questions.md:29`
evidence: executed an `awk` count of the cells of every table row in the work item's step-3 records, `trail/phases/phase-8.md` and `evals/framer-phase-2.md` at `ba8cd799a`, which printed `frame/questions.md:29: 7 cells, header 6` and no other row; read `frame/questions.md:27-30`, `skills/code-review/scripts/pr_body.py` `_questions`, `gaps.md:9`
```

Why it matters: `b91eeb6f1` closed row 1 by writing `|| answered 2026-11-30 by the orchestrator's run of the eval harness ...` after the *Default until answered* cell. The row had ended `| |`, an empty *Status* cell. The new text leaves an empty cell between the two pipes and puts `answered ...` in a seventh cell. The header at `frame/questions.md:27` has six columns. By the GitHub Flavored Markdown table rule, a row's cells past the header's count are ignored. So the row renders with an empty *Status* cell, and the answer does not appear. The round read that rule from the GFM specification, *Tables (extension)*, and did not open the specification in this round. A probe that would have rendered the row was refused by the session's permission system, so the rendering itself is `unverified`. The cell count is `executed`.

`skills/code-review/scripts/pr_body.py` `_questions` copies every line of `frame/questions.md` into the pull request body as written. So the body shows row 1 as open, beside the `gaps.md` row at `gaps.md:9` that this same commit closed for the same run. The inspector and a reader of the pull request then see two records that disagree on whether the eval run was taken. The raw file holds the answer, so this is a record the range made wrong as it is read, not a wrong fact.

`frame/questions.md` is a frame file the builder does not write. Its rows the run adds are the orchestrator's (`skills/implement/SKILL.md` *3. The SDD file set*, the row of `frame/questions.md`). So the orchestrator owns the repair, in a commit of its own. The `awk` count printed no other row, so the snippet covers every place it found.

```markdown
| 1 | Do the cases under `evals/behaviour/framer/` pass against the refactored `agents/framer.md`? The tree cannot answer, since the definition they measure is phase 2's to write, and no probe can, since a run of the eval harness spawns agents and a subagent spawns none. | a measurement | They pass: nothing follows. One fails on a grader of design F10: the definition dropped a line that grader reads, and design *Data & interfaces* is the statement the build broke. One fails elsewhere: the refactor changed what a framer does in that case, and the orchestrator reads the case against design *Scope* item 9. | The build proceeds on design *Data & interfaces*, which keeps what the graders read | answered 2026-11-30 by the orchestrator's run of the eval harness at `23aa4d68f` and `bf38cfe5f`: they pass (`evals/framer-phase-2.md`) |
```

```iadd
verdict: fixed 29098ba83
answer: The orchestrator replaced the doubled bar before `answered` with one, as the paste-ready row gives it, so row 1 holds six cells under the six-column header and its Status cell reads the answer. An `awk` count of the cells of each row of `frame/questions.md` at `29098ba83` printed six for every row. The same commit also rewrites the close of the `gaps.md` row on *Grounding*, which this round's *Not judged* named: it now states each of the three conditions of the *Verified by* cell of `frame/plan.md` *Phases* row 3 and what the frame of #1704 at `bf38cfe5f` holds for each. The fix touched the work item's records alone, so the inspector reads it under the row *No fix that no round reads* of `skills/core/SKILL.md`.
location: `agentory/threads/1796021870-a-frame-states-the-plan/frame/questions.md`, `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md`
```

## Confirmations

What matched: design F23's marks, checked again at HEAD. `git grep -n -E 'orchestration\.md|gate-to-pull-request|routing-question|merge-order|multi-repository|bootstrap\.md|fold-and-reframe' HEAD -- agents/crafter.md skills/implement/fix-pass.md skills/implement/SKILL.md` printed these citations and no other (executed):
- `agents/crafter.md:74`;
- `skills/implement/SKILL.md:18-19`, `:110`, `:126`, `:294`, `:321`, `:325`, `:336`, `:364`, `:366`, `:379` and `:418`;
- `skills/implement/fix-pass.md:9`, `:113` and `:128`.

Each is a row of F23. The four places F23 marked `sends` now read as follows (read):
- The sentence under the title, at `skills/implement/SKILL.md:16-23`, bars both orchestrator's files. It now gives the reading of a citation and no longer sends.
- Step 7, at `agents/crafter.md:61-76`, has the crafter write the citation into the `Who must answer` cell, after the orchestrator's name, "for the orchestrator and for the inspector that reads the row". No clause attaches the section to the crafter's own write, so the crafter's act is whole in the sentence.
- The fix pass's sentence, at `skills/implement/fix-pass.md:107-118`, gives the same cell in its own words: the person a row of `frame/questions.md` names, or else the orchestrator "followed by the citation of" the order's section. The citation "tells the orchestrator that closes the row and the inspector that reads it where the run is taken", so the sentence reads the same for the crafter's pass and the orchestrator's.
- Step 1, at `agents/crafter.md:36-37`, no longer holds "the ladder".

Each place F23 marked `names` reads at HEAD as F23 describes it, and the range changed none of them.

What matched: the new sentence under the title, read against the five files that read the same rows (read). It names each file the crafter does not open, and it agrees with the opening of `skills/implement/orchestration.md:14-17`, which says the crafter never opens that file. It also agrees with the opening of `skills/code-review/orchestration.md:1-14`, which calls itself the orchestrator's and says nothing a crafter opens there. Step 7 and the fix pass's sentence give the row a form that `skills/implement/orchestration.md:67-76` matches: the builder writes the row, the orchestrator closes it, and a run whose platform the orchestrator's machine lacks too is a person's row. `agents/inspector.md:116-123` reads a closed row for what that section has the orchestrator name, and reads an open row naming a person as no `withheld` reason. The table row of `gaps.md` at `skills/implement/SKILL.md:364` names the orchestrator as the party that closes the row. No sentence of the five files has a crafter open either orchestrator's file. Every citation the new sentence covers states an act that the crafter does not take. The citation at `skills/implement/SKILL.md:110` names a paragraph on the framer's fold, which stands inside the orchestrator's order. The sentence calls it "an act of the orchestrator's". That reading still leaves the crafter nothing to open, so the round judged it no contradiction.

What matched: the open row of `gaps.md` at `gaps.md:10` still ends "as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states". There the clause attaches the section to the orchestrator's act of closing the row, not to a crafter's write, so it does not have the form item 43 removes (read).

What matched: the records the range added, at HEAD.
- `b91eeb6f1`'s closes of `gaps.md:8` and `:11` say what issue #1702's comment of 2026-11-30, 11:06, says of the #1704 frame at `bf38cfe5f`. That frame states no fact twice and holds no line number or function signature. Two test files and a constant are named where a test's pin is a scope edge. *Grounding* has four policy rows and eight findings, at 650 words against 1,385 (executed: `gh issue view 1702 --json comments`, read).
- The close of `gaps.md:9` matches `evals/framer-phase-2.md`. It says `Verdict: pass`, and every pass rule holds. No reach or shape grader passes fewer runs on the new side, and `shape-answers-by-probe` of `rule-framer-sharp-s` went from 1 of 2 to 2 of 2 (read).
- The record's *New preload* hashes match `agents/framer.md`, `skills/agent-contract/SKILL.md` and `skills/core/SKILL.md` at `bf38cfe5f` (executed: `git show bf38cfe5f:<path> | shasum -a 256`).
- The *Baseline suite* and *New suite* rows both name `bf38cfe5f`. That is the commit of the eval cases, which `evals/scripts/noninferiority.py` `suite_name` requires to be one, and not the plugin side each run used (read).
- The census `real_identifiers` of `tests/censuses.py` flagged nothing in the two JSON records or the Markdown record (executed).
- `bin/agentic unverified` reads this work item's `gaps.md` as 2 open and 3 closed, as phase 8's record says (executed).
- The row `ac7b474c4` added to *Judgments of the run* says what the same comment says of the crafter run: it labelled each promise `executed` only from its run on the real path, and it opened `skills/implement/orchestration.md` because step 7 cited it (read).

What matched: the eighth fold and phase 8's records against HEAD (read).
- *Scope* items 43 and 44, S15, the pointers from items 15, 22 and 26 to item 43, the opening of *Scope*, *Out*'s bullets on `agents/crafter.md`, `skills/implement/fix-pass.md` and the `names` places, and the last row of `## Removes` agree with each other and with the three files.
- Item 43's third bullet, as `ba8cd799a` folded it, says the fix pass's sentence "takes step 7's form in words of its own", which is what `skills/implement/fix-pass.md:107-118` does. `docs/layout/the-record-layout.md:187` holds the rule it cites: no two rule documents share a 15-word run outside two agent definitions.
- `frame/plan.md` *Phases* row 8 names `704a25b9f`, the last build commit, and the cases it names stand in `tests/text/test_a_moved_rule_leaves_its_definition.py`.
- *Technical context* names the eighth fold's commit and files, and *Overlap with the release* names its `git ls-remote`. The five rows of *Alternatives considered* on a citation of the orchestrator's file agree with item 43.
- The bullet `frame/questions.md:23` adds points at F23, item 43 and those rows.
- `pr.md`'s six quotes each stand in `frame/plan.md` or `frame/design.md` (executed: `grep -F` for each).
- `changelog.md:4` says `agents/crafter.md` "writes the row of each run it does not take" and that `skills/implement/fix-pass.md` has a fix pass "write the row of each it hands back `unverified`". Both still hold of the rewritten sentences.

`trail/phases/phase-8.md:9` says "Item 43's third bullet reads 'written as step 7's sentence is', which the orchestrator may fold to 'in step 7's form'". That states the frame at the commit the phase was built against, and `ba8cd799a` is the fold it proposes. A phase record is history of its build, so the round reads the sentence as true of that moment and opens no finding on it.

What matched: the three cases phase 8 added, read against the other cases of their file (read). `test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` and `test_the_fix_pass_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` hold the cell's column, the citation after the orchestrator's name, whom it serves, and the absence of the old clauses. `test_the_crafter_hands_a_run_it_does_not_take_to_the_orchestrator` and `test_a_fix_pass_takes_the_runs_its_fixes_reach_and_writes_the_row_of_each_it_does_not` already held the citation's presence, but neither holds those facts. `test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file` holds the sentence under the title, which no earlier case of the file reads. Each holds a fact *Scope* item 43 states. The red showings are phase 8's account in `trail/phases/phase-8.md:15-32`. This round read each guard's assertion against the mutation its row names and did not run them again.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, which this round did not run (contract rule 2). The suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator |
| Whether the #1704 frame at `bf38cfe5f` meets the other two conditions of `frame/plan.md` *Phases* row 3's *Verified by* cell: a case for each promise that a file states something, and an *Overlap with the release* row for each work item #1704's issue orders it against. The close at `gaps.md:11` names the *Grounding* condition alone, and the comment it rests on does not state the other two. The frame lives in a scratch clone this round cannot open | `gaps.md:11`, `frame/plan.md` *Phases* row 3 | the orchestrator |
| The scratch commits the records name, `fac5b933c` for the #1704 frame and `8d5dec33` to `adad1088` for the crafter run, and the plugin commit of each side of the eval run. The round read them only through issue #1702's comment | `gaps.md:8-11`, `frame/plan.md` *Judgments of the run*, `evals/framer-phase-2.md` | the orchestrator |
| How a crafter learns which rung of the ladder a work item stands on, which `skills/implement/SKILL.md:418` conditions the closing memo's `## Scope confirmation` on. F23 names it unreached, and the range did not make it worse beyond dropping "the ladder" from step 1, which F23 asked for | `skills/implement/SKILL.md:418`, `agents/crafter.md` step 4 | the orchestrator, should a later run weigh it |
| Whether `changelog.md` should name the reading phase 8 adds under the title of `skills/implement/SKILL.md`. No sentence of it contradicts that reading, so the round opens no finding | `changelog.md` | the orchestrator, then the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_question_says_who_can_answer_it.py -q`, in a `git clone --no-local` of the branch at `ba8cd799a` under `<scratchpad>/1796021870-a-frame-states-the-plan/round-6/clone` | exit 0, 148 passed, 1 warning about `skills/code-review/SKILL.md:262`, which this work does not touch |
| `bin/agentic rules --check`, in the same clone | exit 0; `git status --short` printed nothing after it |
| an `awk` count of the cells of each table row against its header, over `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-8.md` and `evals/framer-phase-2.md` at `ba8cd799a` | printed `frame/questions.md:29: 7 cells, header 6` and nothing else |
| a GFM render of `frame/questions.md:27-30` with `markdown-it-py` through `uvx`, in the round's scratch directory | not run: the session's permission system refused the command |
| `tests/censuses.py` `real_identifiers` over the three files under `evals/` | flagged nothing in any of them |
| `git show bf38cfe5f:<path> \| shasum -a 256` for the three preload files `evals/framer-phase-2.md` names | each matches the record |
| `gh issue view 1702 --json comments`, the comments of 2026-11-30 | two comments; the second, at 11:06, is the account the closes and the *Judgments* row cite |
| `git log --merges --oneline bf38cfe5f..HEAD`; `git merge-base --is-ancestor origin/release/next HEAD` | nothing printed; exit 0 |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, before this record was written | exit 0. It named round 5's `target:` as behind HEAD, since `ffbda818` touches `agents/crafter.md`, so a verifying round is owed. It also named the gate record and `inspection.md` as not yet in git, and printed no notice on a line of `frame/design.md` |
