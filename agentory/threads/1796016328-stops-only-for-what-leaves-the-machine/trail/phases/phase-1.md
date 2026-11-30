# Phase 1: 1796016328-stops-only-for-what-leaves-the-machine

## What this phase found

**The frame holds against the tree at `10eccdf1f`.** `git diff --stat ce27e958e 10eccdf1f` touches the work item's four frame files alone, so each coordinate `frame/plan.md` *Technical context* gives at `ce27e958e` stands at the build's start. `hooks/ask-under-automation.py#main` kept the pairs whose `automation` reads `yes`, `tests/conftest.py#declare_automation` always wrote an `Automation` row, and every passage *Scope* items 1 to 6 name stood where the frame says. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**Seen red** (executed).

- S2's case, `Test_main.test_refuses_where_the_row_is_absent_or_unreadable`, is parametrised over an absent row and a row reading `maybe`, since design D3 names both. `git diff --quiet ce27e958e -- hooks lib` exited 0 before the hook changed, and both members then failed on `assert out, "the hook let the call through"`.
- The reason-text case, `test_refuses_a_question_under_automation_yes_with_the_rule`, pins two new sentences of `_reason`, as `skills/agent-contract/SKILL.md` rule 14 asks. `agentic mutate hooks/ask-under-automation.py --replace 'does not read `Automation` `no`. The rule, ' 'reads `Automation` `yes`. The rule, '` printed `red` on `assert refused_for in reason`. Deleting the clause ", such as that the person asked for it during the run, or that the run of the work item named above has ended" printed `red` on `assert states in reason`.

**Mutation runs** (executed, each with `--tests "bin/test tests/hooks/test_ask_under_automation.py ... -q -p no:xdist"` and the `-k` named).

- The filter back to `== routing.AUTOMATION_YES`, `-k absent_or_unreadable`: `red` on both S2 members.
- The filter as `!= "never"`, so a `no` refuses, `-k reads_no`: `red` on the S5 case's `no` member.
- `LEAD` back to its old text, `-k with_the_rule`: `red`, at the case's `paragraph()`, which finds no line opening with that `LEAD` in `docs/running/the-run.md`.
- `tests/conftest.py#declare_automation` writing a row for an absent answer, over `tests/hooks/test_ask_under_automation.py` and `tests/lib/test_routing.py`: `SURVIVED` at `4dea66ef7`. A row reading `None` is unreadable, and the hook refuses an unreadable row as it refuses an absent one, so the absent member collapsed into the other. Commit `95caad4ea` adds the case's assertion that the absent member's `routing.md` holds no `Automation` row, and the same run then printed `red` on that assertion.

**Decision: the citation in `skills/implement/orchestration.md` names the paragraph by the opening of its bold sentence, and the `complete` bullet of `README.md` is worded apart from question 1's row 2.** `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused the first draft twice. The citation repeated 17 words of the paragraph's bold sentence, and the bullet shared an 18-word run with `skills/implement/routing-question.md`. `docs/layout/the-record-layout.md`, which that test cites, asks for a link to the home in place of a copy. The citation now reads **After the batch asked before the first edit**. `README.ko.md`'s bullet follows the English one.

**Decision: the first paragraph of item 1 names box 1 by its coordinate.** It says that leaving box 1 of `skills/implement/routing-question.md` *Question 2, the boxes* unchecked is the person's choice, so the orchestrator that reads the paragraph in a refusal can open the box the paragraph means. Judged against `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다*.

**Decision: the S5 case keeps its other members.** The case that accepted a tree where no checked-out work item read `yes` is now `test_accepts_a_tree_where_the_checked_out_work_item_reads_no`. Its `yes` for a branch not checked out, its repository with no root and its directory outside git still let the call through, and design S4 and the hook's paths that print nothing rest on them.

**What the gate change carries** (`CONTRIBUTING.md` *What a change to a gate must carry*).

- Failure direction: the hook refuses more. An absent or unreadable row now refuses, where it let the call through at `ce27e958e`. The paths that print nothing for an unreadable payload, question list, git or root are unchanged.
- Prompt budget: the change adds no question.
- Platforms: the build ran on macOS alone. `hooks/hooks.json` is unchanged (`git diff 10eccdf1f -- hooks/hooks.json` printed nothing).
- What it reads: the same form, `hooks/ask-under-automation.py#MARKER` followed on its line by a reason, and the same `Automation` row; the comparison changes from `yes` to not `no`.
- What it removes: design *Removes*, the first, second, fourth and fifth rows, which this phase's commit `4dea66ef7` takes out. The third row is phase 2's.

**For phase 2.** *Command P2* at `95caad4ea` prints five lines with `<` and none with `>`: the two clauses "whether the run may stop to ask you" of `README.md`, their two Korean clauses in `README.ko.md`, and question 1's `agentic` row of `skills/implement/routing-question.md`. *Scope* items 7 and 10 own all five. Box 1's checked cell, at `skills/implement/routing-question.md` *Question 2, the boxes*, still says the run "stops only for what only you can decide". *Command P2*'s pattern does not hold that phrase, and *Scope* item 7 rewrites box 1's cells. `skills/implement/orchestration.md` *Under agentic* still lets the orchestrator write `no`, which *Scope* item 8 rewrites. Phase 1 added, changed and removed no line in `frame/keep-2.txt`.

**What the phase ran** (executed, at `95caad4ea`).

- `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_routing.py tests/behaviour/test_chain_hooks_hardening.py -q`: 113 passed, 1 failed.
- `bin/test tests/text tests/behaviour -q`: 892 passed, 10 skipped, 1 failed.
- The one failure in both is `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for this work item's `gaps.md`. The commit that holds this record writes it.
- `bin/test tests/skills/test_passages.py tests/test_censuses.py tests/test_conftest.py tests/lib/test_core.py -q`: 319 passed. These are the files outside the tree-wide set that a `git grep` over `tests/` for the changed paths' names showed opening one of them, so the list is a sample. In `tests/conftest.py` the phase changed `declare_automation` alone, and `git grep -n declare_automation -- tests` printed its callers in `tests/lib/test_routing.py` and `tests/hooks/test_ask_under_automation.py`, both of which ran.
- `bin/agentic rules --check` and `bin/agentic layout --pairs` exited 0, and the pairs listing names no pair in `tests/hooks/test_ask_under_automation.py`.
- `uvx ruff check` and `uvx ruff format --check` on `hooks/ask-under-automation.py`, `lib/routing.py`, `tests/conftest.py` and `tests/hooks/test_ask_under_automation.py` exited 0.
