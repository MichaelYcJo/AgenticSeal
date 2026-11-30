# Implementation Plan: 1796016328-stops-only-for-what-leaves-the-machine

## Technical context

The tree as read at `ce27e958e`.

The rule stands in `docs/running/the-run.md:33-58`, the paragraph whose lines 47-49 keep a blocking question where a default "would be costly to undo or would reach outside the repository". `hooks/ask-under-automation.py:177-181` keeps each pair `lib/routing.py#own_declarations` gives whose `automation` reads `yes`, and `:68` holds `LEAD`, the opening `_paragraph` (`:81-95`) finds before it prints the paragraph down to the next blank line. `_reason` (`:119-166`) names the row twice in the text a person and the orchestrator read. `lib/routing.py:95-111` holds the row's constants and the comment on them, and `parse` (`:240`, `:259-265`) returns its `automation` key; no other shipped module reads that key (design F4).

The axis is written by `templates/records/sdd-routing.md:9`, offered by `skills/implement/routing-question.md:100` (box 1), defaulted by `:123-126`, described in question 1 at `:58-59`, and chosen under `agentic` by `skills/implement/orchestration.md:501-504` and `:483-486`. `skills/implement/orchestration.md:323` and `:329-334` define it, `:348-362` and `docs/running/what-a-script-gates.md:107` describe the hook by it, and `docs/running/the-review-and-parity-arms.md:100-109` explains its placeholder. `skills/code-review/orchestration.md:289` and `:459-461` condition a spawn and a quote on it. `README.md:17`, `:135-141`, `:151-157` and `:354-360`, the same passages of `README.ko.md`, and `CONTRIBUTING.md:485-489` state it to a person. `skills/implement/SKILL.md:329-331` says a row `a person` answers blocks the build.

The cases that pin it are `tests/lib/test_routing.py` (`:56`, `:174`, `:207-212`, `:360-385`, `:399-414`, `:442`, `:454-469`, `:545-550`), `tests/behaviour/test_waiver_decided_at_start.py` (`:322-360`, `:400-420`, `:457-500`, `:503-525`), `tests/hooks/test_ask_under_automation.py`, the helper `tests/conftest.py:1405-1416`, and the fixture `tests/e2e/teammate/test_teammate_flow.py:59`. `evals/scripts/rule_cases.py:154-168` writes the row into every generated `scaffold.sh`.

Failure scenario of the chosen approach, six months on: a person who wants a run to come back and ask in the middle has no box for it, and takes `direct`, or stays at the keyboard and raises the point themselves, which *Scope* item 1 still takes up when it arrives. A run that meets an act it may not take reaches its pull request with that act undone, and the person does it after reading the row at the top of the body. A worktree left on the branch of a run that has ended refuses a question whatever its `routing.md` reads, until #1672's reading of an ended run lands, and the session passes it with the marker and a reason.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Remove the `Automation` axis: the row, box 1, the reader's key and the hook's filter (D1) | a person who wants mid-run questions loses the box; a user's in-flight `routing.md` reading `no` has its questions refused after the upgrade until each states a reason after the marker | chosen: the row's `no` half was written once in the 389 rows design F2 counted, and once no content decision stops a run, `yes` holds for every work item and records nothing |
| Keep the axis as #1675 asked: `agentic` always writes `yes`, and box 1 stays under `manual` as the person's opt-in to mid-run questions | the plugin's rule that no decision about the branch's content stops a run has an exception a box turns on, and the hook keeps reading a row whose `no` half was chosen once | rejected: #1681 states the rule for every run, and #1675's *Done when* is met by the removal (design, the rewritten *Done when*) |
| Keep the row in the declaration as a constant `yes` | every `routing.md` carries a row that never varies, and a reader six months on reads it as a choice somebody made | rejected: a row with one possible value records nothing |
| State the rewrite of `docs/running/the-run.md` *The run* in `## Rule changes` for the settle, as a work item whose subject is the code does | between this pull request and the settle after the release, the shipped hook prints the old paragraph with the exception #1681 removes, or finds no paragraph at a new `LEAD` and prints only the coordinate | rejected: design D2 |
| The hook stops printing the policy paragraph and carries its own statement of the rule | the rule then has two homes, the hook's string and the policy, and one is edited without the other | rejected: the hook exists to put the policy's paragraph in front of the orchestrator at the moment it asks (design F5) |
| Remove the hook, since no question is owed after the batch | the orchestrator asks at minute thirty anyway, as #1608's run did after reading the rule, and a run left overnight holds at that question | rejected: the premise that keeps the hook is that a rule read half an hour earlier was broken once on record (design F5), and nothing since shows the orchestrator keeps it unprompted |
| Remove the `No default:` exit, so the hook refuses every question on a work item's branch | a worktree left on an ended run's branch, the case #1672 owns, refuses every question with no way through but a branch switch, and a question the person asked for during the run cannot be put | rejected: a refusal with no exit that fires in a common case is an outage (`CONTRIBUTING.md` *What a change to a gate must carry*) |
| Rename the hook, its test module and the marker to the new meaning | every document, case and session habit that names them changes, and #1672 changes the same hook beside the renames | rejected: what the hook reads exactly does not change, and the reason after the marker carries the new meaning |
| A `PreToolUse` hook on `Bash` that refuses a push, a deployment or a destructive command | it reads a command's words, and a rule built on words refuses a command that means something else and passes one spelt otherwise | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* reports such a reading and never blocks on it; the orchestrator keeps the rule, and the act left for the person reaches the body through D4 |
| A new record or a section of `pr.md` for the acts left for the person | a second form of what a person has to answer, beside `frame/questions.md`, and a sentence of the orchestrator's own in `pr.md`, which holds quotes alone | rejected: the row of D4 reaches the body through the quote form `skills/code-review/orchestration.md` already gives a default |
| Route work whose done is a person's eye to `Destination` `stop before the pull request` in place of `Automation` `no` | the person who asked for a pull request gets a branch back, which *Under agentic* gives only where the issue or the person's words ask for it | rejected: D6 keeps the destination the person's, and moves the taste to their look at the pull request |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 6 | the S2 case red against the hook of `ce27e958e`, and green after; `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_routing.py tests/behaviour/test_chain_hooks_hardening.py -q`; `bin/test tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *What a contribution is asked for* names; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed | |
| 2 | design *Scope* items 7 to 14 | `python3 evals/scripts/rule_cases.py`, after which `git status --short -- evals` lists only the `scaffold.sh` files of *Scope* item 12; `bin/test tests/lib/test_routing.py tests/behaviour/test_waiver_decided_at_start.py tests/e2e/teammate/test_teammate_flow.py tests/evals/test_rule_cases.py tests/hooks/test_ask_under_automation.py -q`; `bin/test tests/text tests/behaviour -q`; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed; *Command P2* below prints nothing. The eval harness, `python3 evals/scripts/noninferiority.py run`, owns the scaffolds, and `evals/README.md` *The behaviour suite* says nothing in the tree makes an edit owe a run of it, so no run is asked here | |

*Command P2*, run from the repository's top level. `frame/keep-2.txt` holds the lines it keeps, of the two kinds design *Lines the phase 2 search keeps* gives.

```
git grep --no-color --no-line-number -P '\bAutomation\b|AUTOMATION|declare_automation|the run may stop to ask|without stopping to ask|would be costly to undo|물어도|되돌리기 비싼' -- . ':!agentory/threads/1796016328-stops-only-for-what-leaves-the-machine' | LC_ALL=C sort | diff - agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/keep-2.txt
```

## Overlap with the release

The spawn names two other work items of the release, #1672 and #1682. Neither had a branch or a pull request when read on 2026-11-30 (design F6), and the owner's decisions of 2026-11-30, folded into each issue's body, order this work item into the release branch first and both after it. Both meet this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1672 | `hooks/ask-under-automation.py#main` and `#_reason`, `lib/routing.py#own_declarations` and `#parse`, `tests/hooks/test_ask_under_automation.py`, `tests/lib/test_routing.py`, the declaration helper of `tests/conftest.py`, and the hook's descriptions of design *Scope* item 4 | #1681 | the owner's order; and this work removes the row filter beside which #1672's reading of an ended run would otherwise be written, so #1672 adds its fact once, to a condition that reads no row |
| #1682 | `docs/running/the-run.md` *The run*, the second paragraph of design *Scope* item 1, whose exception for the work item's own branch and pull request the delegated merge into the release branch meets; `skills/implement/routing-question.md` *Question 2, the boxes* and the paragraph opening **The ceiling**; `skills/implement/orchestration.md` *What the answer writes*; `templates/records/sdd-routing.md` | #1681 | the owner's order; and a record of the delegation in the routing, which #1682's frame settles, is written against the declaration and the question this work leaves rather than against an axis it removes |

What the two later framers build on, as this work leaves it:

- The hook refuses for every work item whose branch is checked out in the calling worktree, reads no row of its `routing.md`, and keeps `MARKER` and every path that prints nothing (design D3, *Scope* item 2).
- `lib/routing.py#parse` returns no `automation` key, and the row's constants are gone (*Scope* item 10).
- `docs/running/the-run.md` *The run* holds two paragraphs: the first, which the hook prints from its `LEAD`, on questions and defaults; the second on acts that leave the machine, acts that destroy what the run did not make, and secrets, whose one exception is the work item's own branch and pull request (*Scope* item 1).
- An act left for the person is a `frame/questions.md` row that `pr.md` quotes (design D4).
- Question 2 of the routing question holds three boxes, and the paragraph opening **The ceiling** states how many more it can hold (*Scope* item 7).

## Operational impact

No migration, environment variable or dependency. The release branch carries no version number, and a pull request into it does not touch `.claude-plugin/plugin.json` (`CONTRIBUTING.md` *Opening a pull request*), so this pull request carries no version move.

- A repository whose in-flight `routing.md` reads `Automation` `no`, or holds no such row, has each `AskUserQuestion` call on that work item's branch refused after the upgrade, until each question states after the marker why it goes to a person.
- Under `manual`, the routing question's second call shows three boxes.
- The trees of `evals/behaviour/crafter/`, `framer/`, `inspector/` and `proofer/` change, so a comparison of one of those agents across this change needs a baseline run at a commit that holds it (`evals/README.md`, the paragraph opening **Two sides compare only over one suite**).
- The hook refuses more, as design D3 states. Prompt budget: the change adds no question. It takes box 1 out of the batch under `manual`, and the mid-run question that `Automation` `no` allowed out of every run.
- Platforms: the hook's command in `hooks/hooks.json` does not change, and the build runs on macOS; Linux and Windows run in CI on the pull request.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
