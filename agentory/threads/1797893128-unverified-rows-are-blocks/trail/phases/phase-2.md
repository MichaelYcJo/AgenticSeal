# Phase 2: 1797893128-unverified-rows-are-blocks

## What this phase found

### Gaps filled

The proofer reads each against the diff.

- The paragraph of `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* that gives the closing openings is renamed to **A closed row's `closure:` line names exactly what closed the item**, since it named a second cell. Its citations in `lib/closed_row.py`, `docs/running/the-broad-gate.md`, `skills/verify/SKILL.md`, `skills/implement/before-the-preflight.md`, `skills/code-review/gate-to-pull-request.md` and the two cases that pin the lead are renamed with it. Judged against `skills/agent-contract/SKILL.md` rule 19.
- `frame/design.md` *Scope* item 11 states the rewrite of table rows only, while A4 reads a memo holding `- nothing` alone as `no block`. The rewrite paragraph therefore also says that a memo with no row to rewrite takes the `unverified: none` block, and step 6 of `skills/settle/SKILL.md` names a memo that holds no block beside one of the old form.
- `skills/code-review/gate-to-pull-request.md` named an unspelt cell of a memo written before `agentic open-row`. Such a memo is of the old form and is rewritten first, so the sentence now names an `answerer:` value that holds no opening.
- The sentence that a closing goes out unproven where the cell leaves the original answerer in place is dropped, since a closed block keeps its `answerer:` line by H1.

### Choices from `left to the build` rows

- The further places outside the search of *Phases* row 2 that stated the table, its cells or the word `closed`, found by searches for those words and so a sample: `skills/verify/SKILL.md` *And something has to read the row afterwards*, `skills/code-review/SKILL.md` on what the diff removes from a memo, `skills/settle/SKILL.md` step 6 and its list of what the dry run shows, `lib/closed_row.py`, the help lines of `skills/implement/scripts/agentic.py`, `docs/running/what-a-script-gates.md` and `docs/layout/the-record-layout.md`. `agents/framer.md`, `skills/implement/framing.md`, `skills/implement/agentic-route.md` and `docs/running/the-agent-set.md` name the no-change block for `## Removes`, which keeps it, and are unchanged.
- `docs/running/what-a-script-gates.md` stays under the ceiling: `bin/agentic fold` printed `agentic fold: held 22 documents under docs/ to 25000 estimated tokens, 0 past it`.

### Runs

At `85758c615`: `bin/test tests/text tests/behaviour -q` printed `2470 passed, 27 skipped, 1 warning`, and the search of *Phases* row 2 printed nothing and exited 0 after `frame/keep-2.txt` took the two lines that hold the old form's head (`skills/implement/SKILL.md`, `docs/checks/the-unverified-record.md`). The `Fast checks` command exited 0. `bin/test tests/skills/test_agentic.py -q` and `bin/test tests/lib/test_closed_row.py -q` printed `397 passed` and `53 passed` at `7e430d515`, and no later commit touches what they read.

### Seen red and mutation claims

`a00f10483` is the commit before the phase. The changed and new cases were seen red against the texts as it holds them.

```text
bin/agentic red --from a00f10483 --tests 'bin/test tests/text/test_settle_reads_before_it_removes.py tests/text/test_the_memo_form_gives_the_closing_openings.py tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist' skills/implement/SKILL.md skills/settle/SKILL.md agents/crafter.md skills/implement/fix-pass.md lib/closed_row.py
agentic red: red (exit 1 with the paths as a00f10483 holds them, exit 0 at HEAD 7e430d515; 0 of 5 paths did not stand at a00f10483, and 0 files of HEAD's were taken out; 0.9s)
```

The seams broken are the three phrases of step 6 and the sentences of the rewrite paragraph that `tests/text/test_settle_reads_before_it_removes.py` pins, the closed row's example, its two sentences and its lead as `test_the_memo_form_gives_the_closing_openings.py` and `test_a_work_items_branch_is_never_rewritten.py` read them, the citation `lib/closed_row.py#SECTION`, the sentences of `agents/crafter.md` and `skills/implement/fix-pass.md` that `test_a_moved_rule_leaves_its_definition.py` reads, and the two help lines of `skills/implement/scripts/agentic.py`. The one mutant that survived, `the head and the table go` removed, is held by the phrase the case `test_the_memos_home_states_the_rewrite_step_6_cites` gained at `7e430d515`, red under that break (`red: the cases failed against the mutation (exit 1)`).

```text
bin/agentic mutate skills/settle/SKILL.md --replace '`state: closed` and a `closure:` line saying what closed it' '`closed` and what closed it' --replace 'in the paragraph opening **A memo of the old' 'in the paragraph on the old' --replace 'each fence like a block that the dry run names in a memo' 'each file' --tests 'bin/test tests/text/test_settle_reads_before_it_removes.py -q -x -p no:xdist -k step_6'
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.8s)

bin/agentic mutate skills/implement/SKILL.md --replace 'An open row takes its `item:`' 'An open row takes' --replace 'and its `answerer:` from the second. A' 'and its owner. A' --replace 'its `closure:` from the second cell' 'its end from there' --replace '`git log -p' '`git show -p' --replace 'the head and the table go' 'x' --replace 'The ids count from 1' 'The ids count from 0' --replace 'its `grounds:` from that reason' 'its own grounds' --tests 'bin/test tests/text/test_settle_reads_before_it_removes.py -q -x -p no:xdist -k home_states'
agentic mutate: 7 mutants, 6 red, 1 SURVIVED, 0 with no verdict (1.4s)

bin/agentic mutate skills/implement/SKILL.md --replace 'closure: ran `bin/test' 'closure: saw `bin/test' --replace 'reads the
`closure:` value of each closed row' 'reads the
cell of each closed row' --replace 'A closed row'"'"'s `closure:` value takes none' 'A closed row takes none' --replace '**A closed row'"'"'s `closure:` line names exactly' '**A closed line names exactly' --tests 'bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py tests/behaviour/test_a_work_items_branch_is_never_rewritten.py -q -x -p no:xdist'
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (0.9s)

bin/agentic mutate lib/closed_row.py --replace '"`skills/implement/SKILL.md` *A closed row'"'"'s `closure:` line names "' '"`skills/implement/SKILL.md` *A closed row names "' --tests 'bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py -q -x -p no:xdist'
red: the cases failed against the mutation (exit 1) (0.4s)

bin/agentic mutate agents/crafter.md --replace 'whose `answerer:` line names who' 'whose line names who' --replace 'and that line names the orchestrator and' 'and the orchestrator is named and' --tests 'bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -x -p no:xdist -k step_7_writes'
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)

bin/agentic mutate skills/implement/fix-pass.md --replace 'whose `answerer:` line names' 'whose line names' --tests 'bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -x -p no:xdist -k fix_pass_writes'
red: the cases failed against the mutation (exit 1) (0.4s)

bin/agentic mutate skills/implement/scripts/agentic.py --replace 'write one open row block into' 'write one row into' --replace 'close a row block of' 'close a row of' --tests 'bin/test tests/skills/test_agentic.py -q -x -p no:xdist -k "open_row_line or close_row_line"'
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.2s)
```
