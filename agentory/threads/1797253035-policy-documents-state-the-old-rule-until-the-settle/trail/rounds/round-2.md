# Review round 2: 1797253035-policy-documents-state-the-old-rule-until-the-settle

```iadd
target: 6ad00f5f0, fixes ebdbc9432..6ad00f5f0
```

This round reads the fix range `git diff ebdbc9432..6ad00f5f0`. In it, `84d43e565` adds the orchestrator's correction row for D9 to `frame/plan.md`. `235777b3a`, `15d899c50` and `701839c21` change `agents/proofer.md`, `docs/checks/the-pull-request-check.md`, `skills/code-review/scripts/chain_check.py`, `skills/implement/SKILL.md`, `skills/settle/SKILL.md`, `skills/settle/rule-changes.md`, `skills/settle/scripts/rule_changes.py`, `skills/settle/scripts/rules.py` and three test files. `f4012a0f3` and `6ad00f5f0` change the work item's records alone. The range holds no merge of the base. Every run below was made in a `git clone --no-local` of the branch's worktree at `6ad00f5f0`, written `<scratch>/clone`, where `<scratch>` is the proofer's scratch directory of contract rule 17, outside the repository. `bin/test` built its own `.venv` there. The issue was read with `gh issue view 1970 --json body,comments`.

Carried from round 1 and not re-established: where the readers of the pending designs live, and that the orchestrator's comment on #1970 holds the reading of *Asked* 1. Re-established here: every verdict on the fix diff, the `evidence: executed` lines of round 1's four findings, run again at `6ad00f5f0`, and the probe of finding 2, written again for the path step 7 of `agents/proofer.md` runs (row 9 of `## Probes`).

The chain check over the clone at the target printed the pin notice round 1 weighed, and it gives no finding: `frame/design.md:170  a test pins text this operation takes out of docs/checks/the-pull-request-check.md: tests/skills/test_session_cost.py:6210 holds "has no pull request", and the to does not`. At `tests/skills/test_session_cost.py:6207-6214` the literal is a parameter of the session-cost command's own message for a branch with no pull request. That case does not read `docs/checks/the-pull-request-check.md`, so the literal pins neither a rule's wording nor a fact of that document.

The sentence of `trail/phases/phase-2.md` on row D12 is not written up again. It says the search found no place beyond *Scope* items 1 to 4, and finding 3's close names it as false of its own commit. A phase record is true of its commit and stays.

## Findings

### 1. The chain check's module docstring still says a section a `remove` takes out is named as not read wherever the working tree lacks it

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/chain_check.py:157-161`
evidence: read `skills/code-review/scripts/chain_check.py:154-163`, `skills/code-review/scripts/chain_check.py:1513-1535`; executed `git grep -n -i "working tree lacks\|lacks its document\|section the working tree" -- skills docs agents lib` in `<scratch>/clone`; executed `bin/test tests/skills/test_tmp_proofer2_1970.py -q -p no:xdist -s` in `<scratch>/clone` (row 9 of `## Probes`)
regression: round-1#2
```

Why it matters: the unit is the module docstring of `chain_check.py`, the account of each arm that a later builder of the check reads before changing an arm. Its list of what the pin reading could not read ends: "the section a `remove` with no `from` takes out where the working tree lacks its document or its heading". The correction row for D9 in `frame/plan.md` *Judgments of the run* has the notice read that section from the merge base where the build has already taken it out. The fix of `701839c21` did that in `_section_text`, and in the docstrings of `_section_text` and `pins_and_copies_in`, and left the module docstring as it stood. So the defect comes from the fix reaching the function docstrings and not the module's.

After the fix, a section the working tree lacks and the merge base holds is read, and its pins are named. The probe of row 9 shows it under `--worktree`. A builder who takes the docstring's list as the arm's behaviour expects a `not read` line where the check now names a pin, and writes a case or a change on that wrong account.

The search above printed `chain_check.py:161` alone outside the tests. `tests/skills/test_chain_check.py:2934-2936` says the same of a case that passes no merge base, which stays true. `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* already says where the section is read. A search on these words is a sample, and a statement in other words escapes it.

```text
skills/code-review/scripts/chain_check.py, module docstring, lines 157-161:
(`check_lines_in`), and for what the pin and copy reading could not read:
a listing git could not make, a test file under `tests/` it could not
open, decode or parse, a rule document it could not open or decode, and
the section a `remove` with no `from` takes out where neither the working
tree nor the merge base with the base branch holds its document and its
heading once. A design's operation that takes a
```

```iadd
verdict: fixed 3ff4b636b
answer: Applied the paste-ready fix to the module docstring of `skills/code-review/scripts/chain_check.py`: the list of what the pin and copy reading could not read now ends with the section a `remove` with no `from` takes out where neither the working tree nor the merge base holds its document and its heading once. The search run again after the fix, `git grep -n -i "working tree lacks\|lacks its document\|section the working tree" -- skills docs agents lib`, prints no line, and the case at `tests/skills/test_chain_check.py` that passes no merge base states its own account, which stays true. The search is a sample, since a statement in other words escapes it; the other statements of where a `remove` section is read are the docstrings of `_section_text` and `pins_and_copies_in` and `docs/checks/the-pull-request-check.md`, which the round-1 fix wrote. No assertion changed, so nothing is shown red; the docstring is no code.
```

### 2. The unit case added for round 1's finding 2 covers nothing the case through `main` does not already cover

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_chain_check.py:2725-2753`
evidence: executed `bin/agentic mutate skills/code-review/scripts/chain_check.py` with six mutants of the merge-base reading, run against `bin/test tests/skills/test_chain_check.py -q -k test_the_check_reads_the_merge_base_for_a_section_the_build_took_out` alone (row 5 of `## Probes`); executed `bin/agentic layout --pairs` (row 8); read `tests/skills/test_chain_check.py:2725-2787`
regression: round-1#2
```

Why it matters: the unit is `Test_pins_and_copies_in::test_names_a_pin_in_a_section_the_build_already_took_out`, which `701839c21` added beside `test_the_check_reads_the_merge_base_for_a_section_the_build_took_out`. The correction row for D9 states one fact, that the notice reads the section from the merge base once the build has taken it out. The fix pass wrote two cases for that fact, the first through `rule_changes_read` and the second through `main`, parametrized over the judged design and an edited one. The defect comes from keeping the first case after the second was added to cover `main`'s calls.

`agents/proofer.md` *Each new test is read against its group* makes a test that covers nothing its group does not already cover a `should` finding. Both cases plant the same world: the section at the fork, the build's removal after it, and the pin in `tests/test_pinning.py`. Each asserts the one pin notice at the operation's line and no `not read` line. The six mutants of row 5 drop the merge base at `rule_changes_of`, at `rule_changes_read` and at `pins_and_copies_in`, turn `if span is None and fork:` and `if span_before:` into `if False:`, and replace the `git show` with `None`. Run against the case through `main` alone, all six were red. So the first case fails on no break that the second does not already fail on. `agentic layout --pairs` names neither case, because the two bodies differ.

The fix pass removes the first case, or says in its close why it keeps it.

```text
tests/skills/test_chain_check.py: delete `test_names_a_pin_in_a_section_the_build_already_took_out`,
lines 2725-2753, whole. `test_the_check_reads_the_merge_base_for_a_section_the_build_took_out`
stays as it stands.
```

```iadd
verdict: fixed 3ff4b636b
answer: Removed `test_names_a_pin_in_a_section_the_build_already_took_out`, as the round says. `agentic mutate` over `chain_check.py` with the seven merge-base mutants of the round-1 close (`if span is None and fork:` and `if span_before:` as `if False:`, the `git show` as `None`, and `fork` dropped at `pins_and_copies_in`, `rule_changes_read`, `rule_changes_of` of the judged items and `rule_changes_of` of the edited designs), run against `test_the_check_reads_the_merge_base_for_a_section_the_build_took_out` alone, printed 7 mutants, 7 red, 0 SURVIVED. The changelog fragment of this work item now states the `remove` done-when, the second nit, and the correction row at `e1323dd30` holds the operation for the sentence of `docs/checks/the-pull-request-check.md`. I wrote the changelog sentence to the `skills/implement/SKILL.md` *Document layout* row, in `changelog.md`.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the excuse now reads `removes this section, by its build or, where no build wrote the remove, at the settle` at `skills/settle/scripts/rules.py:395-398`. The module docstring at `:42-50`, the `unresolved` docstring at `:370-375`, the `removed_by` docstring at `skills/settle/scripts/rule_changes.py:628-629` and `skills/settle/rule-changes.md:146-151` say the same. `skills/implement/SKILL.md:62` adds that the build is not finished while the section a `remove` takes out still stands. Finding 1's evidence was run again: `bin/test tests/skills/test_rules.py tests/text/test_settle_reads_before_it_removes.py -q` passed, its case asserting the new line at `tests/skills/test_rules.py:617-621`, and `git grep -n -F "removes this section"` outside the work item prints only `rules.py` and that case. The readers of pending designs, listed again with `git grep -n "\.pending(\|removed_by"`, are the ones the close names. The close leaves the `excuser` of `tests/behaviour/test_a_cited_section_stands_in_its_file.py` as it is, judged against row D6. That judgment holds, since D6 rejects a guard that fails on an unwritten operation and the issue leaves the choice open. Executed and read.

```iadd
confirms: round-1#2
```
What holds: `_section_text` at `skills/code-review/scripts/chain_check.py:1513-1535` reads the section from the working tree, and from the merge base where the working tree no longer holds it. `main` passes the merge base at both calls, `:2758` and `:2791`. Round 1's probe, written again for the `--worktree` path of step 7 (row 9 of `## Probes`), named the pin and printed no `not read` line. The five seam breaks of row 4, each dropping the merge base at one call, were all red. The fix keeps the working-tree reading first and adds a fallback, so it replaces no mechanism. It fixes no race, it left no mutant surviving, and round 1's finding holds no `recurs:` line, so no further list is owed. Findings 1 and 2 above stand on units this fix made. Executed.

```iadd
confirms: round-1#3
```
What holds: `agents/proofer.md:80-86` says a copy another file keeps once the operation is written is a finding. It also says a named pin of a fact is a finding, which the build repoints in its own pull request. `tests/text/test_settle_reads_before_it_removes.py:283-293` pins both. Finding 3's evidence was run again. `git grep -n -F "settle repoints"` prints the `from` of the operation at `frame/design.md:190`, the round 1 record and the case's absence assertion. `git grep -n -i -E "repoint|after the settle"` outside `agentory/threads`, `tests` and `docs/experiments` prints `agents/proofer.md:85` and `docs/checks/the-pull-request-check.md:227`, which state the build. It also prints three lines on the settle's removal of a directory, which name another act. Executed.

```iadd
confirms: round-1#4
```
What holds: step 4 of `skills/settle/SKILL.md:236-243` gives one instruction where the code has moved past the decision: `write what the code does`. The first clause covers only an operation no build wrote. `tests/text/test_settle_reads_before_it_removes.py:272-277` asserts the contrary clause is gone and the one instruction stands. Finding 4's evidence, `git grep -n -F "write what the code does" -- tests skills docs`, prints `skills/settle/SKILL.md:242` and that case. Row A6 of `frame/design.md` still holds, since it has the session write the section in both cases. Executed and read.

What matched: the fix diff keeps what #1970 asks, a build that writes its design's rule changes into the policy documents. `bin/agentic settle --released-at HEAD` in `<scratch>/clone` exited 0, and each of this design's 13 lines, `frame/design.md:152` to `:207`, ends `from not found, to found`. That is row A13 after the fix pass edited `docs/checks/the-pull-request-check.md`. Executed.

What matched: what worked before still works. Where no merge base reaches `_section_text`, as for unrelated histories or a caller that passes none, the reading is the one round 1 read, and `test_names_a_section_a_remove_cannot_read_as_not_read` still passes. `bin/test tests/skills/test_chain_check.py -q` ran 371 passed. The neighbouring modules of the texts the fix changed ran 343 passed (row 3). `bin/agentic rules --check` reports every check line holding and none excused. Executed.

What matched: the tests protect the seams the fix diff touches. The fix diff threads the merge base through `main`, `rule_changes_of`, `rule_changes_read`, `pins_and_copies_in` and `_section_text`, and removes, moves or narrows no case. Each of the five breaks of row 4 failed a case of `Test_pins_and_copies_in`. The new case through `main` drives `git`, a process the case starts and waits on, and nothing it does not own. Executed.

What matched: the suite's label is honest. `gaps.md` `## Not verified` names the orchestrator for the broad run and claims no suite passed. Read.

## Nits

| What differs | Location |
|---|---|
| The fix pass wrote a sentence into `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*: "The section a `remove` takes out is read from the working tree, and from the merge base with the base branch where the build has already taken it out there". No operation of `## Rule changes` states it, and the correction row for D9 does not name the edit of the policy root. The settle reads that section against the code and leaves it, so no reader acts wrongly | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/frame/design.md` *Rule changes* |
| The first bullet of *Changed* says the build is not finished while a `to` does not stand there. `skills/implement/SKILL.md:62` now also holds the build unfinished while the section a `remove` takes out still stands, and the third bullet does not name that addition | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/changelog.md` *Changed* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad run (the full suite, the repository-wide lint and the typecheck) at the tip; this round ran the narrow modules alone | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/gaps.md` `## Not verified` | the orchestrator |
| The rule's first application by a builder, which only a later work item's build under the release that carries this work takes | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/gaps.md` `## Not verified` | the builder of that work item, and its round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_rules.py tests/text/test_settle_reads_before_it_removes.py -q` in `<scratch>/clone` | exit 0, 86 passed |
| `bin/test tests/skills/test_chain_check.py -q` in `<scratch>/clone` | exit 0, 371 passed |
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_this_repository_passes_its_own_checks.py tests/text/test_the_rules_have_one_owner.py tests/skills/test_rule_changes.py -q` in `<scratch>/clone` | exit 0, 343 passed, 1 warning naming `skills/code-review/SKILL.md:499`, a file the fix diff does not change |
| `bin/agentic mutate skills/code-review/scripts/chain_check.py`, five mutants each dropping the merge base at one call (`main` twice, `rule_changes_of`, `rule_changes_read`, `pins_and_copies_in`), `--tests "bin/test tests/skills/test_chain_check.py -q -k Test_pins_and_copies_in"` | 5 mutants, 5 red, 0 survived |
| `bin/agentic mutate skills/code-review/scripts/chain_check.py`, six mutants (the merge base dropped at `rule_changes_of`, `rule_changes_read` and `pins_and_copies_in`; `if span is None and fork:` and `if span_before:` as `if False:`; the `git show` as `None`), `--tests "bin/test tests/skills/test_chain_check.py -q -k test_the_check_reads_the_merge_base_for_a_section_the_build_took_out"` | 6 mutants, 6 red, 0 survived |
| `bin/agentic settle --released-at HEAD` in `<scratch>/clone` | exit 0; the 13 lines of this design each end `from not found, to found` |
| `bin/agentic rules --check` in `<scratch>/clone` | exit 0; `all 210 check lines in 74 rule files hold`, no line excused |
| `bin/agentic layout --pairs` in `<scratch>/clone` | exit 0; no pair names a case the fix diff adds |
| `bin/test tests/skills/test_tmp_proofer2_1970.py -q -p no:xdist -s` in `<scratch>/clone`: the fixture `branch` of `tests/skills/test_chain_check.py`, with `docs/policy.md` holding `## A section` and `tests/test_pinning.py` holding `PINNING` committed on `main` and merged into `feature/x`, then `docs/policy.md` holding only `## Another` and a design whose one operation is `remove` of `docs/policy.md` section `A section`, both staged and not committed, run through `main` with `--worktree` | 1 passed: one line for the design, the pin notice at its line 7 naming `tests/test_pinning.py:3`, and no `not read` line |
| `uvx ruff check` and `uvx ruff format --check` on `skills/code-review/scripts/chain_check.py`, `skills/settle/scripts/rules.py`, `skills/settle/scripts/rule_changes.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_rules.py` and `tests/text/test_settle_reads_before_it_removes.py` in `<scratch>/clone` | exit 0 both: `All checks passed!`, `6 files already formatted` |
| `python3 skills/code-review/scripts/chain_check.py --baseline 99a5f12ed --root . --worktree` in `<scratch>/clone` | exit 0; four lines owing a verifying round for round 1's findings, one for the target behind HEAD, the gate and inspection lines, and the pin notice at `frame/design.md:170` weighed above |
