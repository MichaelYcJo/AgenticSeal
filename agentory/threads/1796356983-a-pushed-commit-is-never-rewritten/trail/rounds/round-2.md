# Review round 2: 1796356983-a-pushed-commit-is-never-rewritten

```iadd
target: 85597ec0e, fixes e5767b4cc..85597ec0e
```

The range is `e5767b4cc..85597ec0e`, and it holds no merge. It holds round 1's record (`cfd424306`), the framer's fold (`44d59bddf`), the fix pass (`26d931577`, `2cd2e64c6` and `14cca3bd9`) and the close blocks (`85597ec0e`). The round read every hunk of the range. That covers the three texts and the case the fix pass changed (`skills/implement/SKILL.md`, `skills/agent-contract/SKILL.md`, `agents/framer.md` and `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py`, whose hunk the fix pass's own range read left out). It also covers the fold of `frame/design.md`, `frame/plan.md` and `frame/questions.md`, and `changelog.md`, each read whole at `85597ec0e`. From round 1 the round carried coordinates only: the paragraph's lines, the orphan probe's commands and the chain check's three notices. The round re-ran the evidence that each close rests on. The chain check at `85597ec0e` prints the same three notices, now at `frame/design.md:100` since the fold added a line above it, naming `tests/text/test_the_rules_have_one_owner.py:104`, `:905` and `:2341`. The fold left the operation of `## Rule changes` and those three lines unchanged, so round 1's reading holds: each pins the citation in another file, and none is a finding.

The fix pass names two sentences of `trail/phases/phase-1.md` that HEAD no longer bears out: "No `chosen` row and no handover needed a change", and the count of 11 tests where the case now holds 13. Each states the phase as its Status commit `cc22f367d` held it. A phase record's account of the build is no record a later step acts on, so neither is a finding.

## Findings

None.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the second home now reads that a commit exists through `git show` or `git log`, and that the work item's branch holds it through `git merge-base --is-ancestor <commit> HEAD`, run in a checkout of that branch. It also says why the first two do not show that (`skills/implement/SKILL.md:114-118`). *Scope* item 3 (`frame/design.md:53`) and S6 carry the same command after the fold, and `changelog.md` states it. The close's class is the statements of the fact. `git grep -n -F 'which also shows whether' -- .` at `85597ec0e` prints only round 1's own record. A search for `branch holds it`, `holds the commit` and `is-ancestor` over `agents`, `skills`, `templates`, `docs` and `CONTRIBUTING.md` printed no other text that has `git show` or `git log` stand for the branch's ancestry. These searches are a sample by contract rule 12. The case pins the command and the clause on why. Executed: with `skills/implement/SKILL.md` checked out at `e5767b4cc`, `test_the_second_rules_first_home_has_a_command_read_each_kind_of_name` fails. The close says one mutant survived. By its account that mutant only reworded the line before the clause and was no mutant of the guard, and the round's own revert of the paragraph is red, so no mutant of the guard is handed on.

```iadd
confirms: round-1#2
```
What holds: contract rule 6 now reads "A commit you make on the work item's branch is a new commit and rewrites none of the branch" (`skills/agent-contract/SKILL.md:69-72`). The sentence whose subject is every commit, a probe's included, keeps only the `git -C` rule. A probe's commit in its scratch clone is outside the new clause, which agrees with S4 and H1's paragraph (`skills/implement/SKILL.md:337-339`). The paste-ready fix was this one sentence, and the finding named no other statement. Executed: with the contract checked out at `e5767b4cc`, `test_contract_rule_6_binds_a_commit_on_the_work_items_branch_alone` fails, and `test_each_text_where_a_commit_is_made_cites_the_first_home[contract rule 6]` still passes at HEAD.

```iadd
confirms: round-1#3
```
What holds: the fold chose *Scope* item 12 and row A20, and rejected A21 to A23 with failure scenarios that the round read as sound. A fold does not take `skills/implement/framing.md` step 2. The orchestrator orders merges by *Overlap with the release*. The fix pass built item 12 word for word: the paragraph of `agents/framer.md` opening **A question a command answers is answered by running it** ends with the sentence that a commit, a pull request or a workflow's run the frame names is read by command first, citing the second home (`agents/framer.md:180-185`). The second home now names `frame/plan.md` *Overlap with the release* among its records (`skills/implement/SKILL.md:127-128`). Every framer spawn reads `agents/framer.md`, a fold's included, so the framer is reached where it writes. Executed: with `agents/framer.md` checked out at `e5767b4cc`, `test_the_framer_reads_a_name_by_command_before_its_frame_names_it` fails, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` passes on the new citation. The close block's own `location:` line names `agents/framer.md:163`, the path the fix changed beside the finding's two.

What matched: the new cases are read against their group. `test_contract_rule_6_binds_a_commit_on_the_work_items_branch_alone` holds the clause and the absence of the old one, which the citation case of the same module does not hold. `test_the_framer_reads_a_name_by_command_before_its_frame_names_it` holds a citation in a file no other case of the module reads. Read.

What matched: the fix range's narrow commands pass at `85597ec0e`. `bin/test` over the case and the four text modules it meets ran with 221 passed. `bin/agentic rules --check`, `uvx ruff check` and `uvx ruff format --check` on the case each exited 0. Executed.

Nothing is left open by this round. What comes due is the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the whole suite, the repository-wide lint and the typecheck | the tree at `85597ec0e` | the orchestrator's broad run, before the inspector's spawn |
| Whether a framer at a live spawn reads a pull request by `gh pr view` before *Overlap with the release* names it. The case holds the citation, and no run put a framer at that step | `agents/framer.md:180-185` | the orchestrator, at the next framer spawn that names another item's pull request |

## Probes

| Command | Result |
|---|---|
| `git checkout e5767b4cc -- skills/agent-contract/SKILL.md skills/implement/SKILL.md agents/framer.md`, then `bin/test tests/behaviour/test_a_work_items_branch_is_never_rewritten.py -q -p no:xdist --tb=no`, then `git checkout HEAD -- skills agents`, in the round's clone | `3 failed, 10 passed`: the second home's command case, the contract rule 6 case and the framer's citation case; the clone clean after |
