# Implementation Plan: 1796016328-stops-only-for-what-leaves-the-machine

## Technical context

The tree as read at `ce27e958e`.

The rule stands in `docs/running/the-run.md:33-58`, the paragraph whose lines 47-49 keep a blocking question where a default "would be costly to undo or would reach outside the repository". `hooks/ask-under-automation.py:177-181` keeps each pair `lib/routing.py#own_declarations` gives whose `automation` reads `yes`, and `:68` holds `LEAD`, the opening `_paragraph` (`:81-95`) finds before it prints the paragraph down to the next blank line. `_reason` (`:119-166`) names the row twice in the text a person and the orchestrator read. `lib/routing.py:95-111` holds the row's constants and the comment that says the hook reads a `yes` alone, and `parse` (`:207-213`, `:259-265`) returns `None` for an absent or unreadable row and keeps it apart from a chosen `no`. No other shipped module reads the row's value (design F4).

`skills/implement/routing-question.md:58` gives the orchestrator under `agentic` the choice of "whether the run may stop to ask you", `:59` states `complete`'s stop as "what only you can decide and would be costly to undo", `:100` is box 1, and `:123-126` say what each answer writes. `skills/implement/orchestration.md:329-334` has the orchestrator write `yes` or `no` under `agentic`, `:501-504` gives the grounds for `no`, `:483-486` writes `no` for a person's eye, and `:348-362` and `docs/running/what-a-script-gates.md:107` describe the hook by a `yes` row. `skills/code-review/orchestration.md:459-461` conditions the quote of a default on a `yes` row. `README.md:17`, `:135-141`, `:151-157` and `:354-360`, the same passages of `README.ko.md`, and `CONTRIBUTING.md:485-489` state the rule and the hook to a person. `skills/implement/SKILL.md:329-331` says a row `a person` answers blocks the build.

The hook's cases are in `tests/hooks/test_ask_under_automation.py`, whose `declared` writes a declaration through `tests/conftest.py#declare_automation` (`:1405-1416`), which always writes an `Automation` row. The routing question's text is pinned by `tests/behaviour/test_waiver_decided_at_start.py`.

Failure scenario of the chosen approach, six months on: an orchestrator under `agentic` meets an item whose done is a person's eye and has no `no` to write, so the taste goes to a default the person overturns at the pull request, and a second round trip follows where the person would have answered in the middle. A routing written by hand with no `Automation` row refuses every question on its branch, and the session passes each through the marker. A worktree left on the branch of a run that has ended refuses a question unless its row reads `no`, until #1672's reading of an ended run lands.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Keep the `Automation` axis as the person's own choice under `manual`, with `agentic` and `complete` writing `yes` for every item | a person who unchecks box 1 is asked during the run, and a run they leave overnight holds at that question | chosen with the orchestrator's P1 of 2026-11-30: #1675, which the owner folded into this work item, says "A person who wants a run that may stop to ask says so at the outset, under `manual`", and the batch is where a person's choice belongs (design D1) |
| Remove the `Automation` axis: the row, box 1, the reader's key and the hook's filter | a person who wants to be asked during the run has no box for it, and #1675's direction that such a person says so under `manual` is overturned by a frame rather than by the owner | rejected after the orchestrator's P1: the frame first chose it on F2's one `no` in 389 rows, but #1681's rule binds what a run does on its own, and a person's choice made in the batch is not the run deciding to ask; the box's cost is one box and one comparison |
| Keep the hook letting a call through for an absent or unreadable row, refusing a `yes` alone | a routing written without the row, by hand or before the row existed, lets the run ask at minute thirty although nobody chose a run that may stop | rejected: under the new rule a run stops only where a person chose it, and `no` is the one value that choice writes (design D3) |
| State the rewrite of `docs/running/the-run.md` *The run* in `## Rule changes` for the settle, as a work item whose subject is the code does | between this pull request and the settle after the release, the shipped hook prints the old paragraph with the exception #1681 removes, or finds no paragraph at a new `LEAD` and prints only the coordinate | rejected: design D2 |
| The hook stops printing the policy paragraph and carries its own statement of the rule | the rule then has two homes, the hook's string and the policy, and one is edited without the other | rejected: the hook exists to put the policy's paragraph in front of the orchestrator at the moment it asks (design F5) |
| Remove the hook, since no question is owed after the batch on a run that does not read `no` | the orchestrator asks at minute thirty anyway, as #1608's run did after reading the rule, and a run left overnight holds at that question | rejected: the premise that keeps the hook is that a rule read half an hour earlier was broken once on record (design F5), and nothing since shows the orchestrator keeps it unprompted |
| Remove the `No default:` exit, so the hook refuses every question on a work item's branch whose row does not read `no` | a worktree left on an ended run's branch, the case #1672 owns, refuses every question with no way through but a branch switch, and a question the person asked for during the run cannot be put | rejected: a refusal with no exit that fires in a common case is an outage (`CONTRIBUTING.md` *What a change to a gate must carry*) |
| Rename the hook, its test module and the marker to the new meaning | every document, case and session habit that names them changes, and #1672 changes the same hook beside the renames | rejected: what the hook reads exactly changes by one comparison, and the reason after the marker carries the new meaning |
| A `PreToolUse` hook on `Bash` that refuses a push, a deployment or a destructive command | it reads a command's words, and a rule built on words refuses a command that means something else and passes one spelt otherwise | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* reports such a reading and never blocks on it; the orchestrator keeps the rule, and the act left for the person reaches the body through D4 |
| A new record or a section of `pr.md` for the acts left for the person | a second form of what a person has to answer, beside `frame/questions.md`, and a sentence of the orchestrator's own in `pr.md`, which holds quotes alone | rejected: the row of D4 reaches the body through the quote form `skills/code-review/orchestration.md` already gives a default |
| Route work whose done is a person's eye to `Destination` `stop before the pull request` in place of `Automation` `no` | the person who asked for a pull request gets a branch back, which *Under agentic* gives only where the issue or the person's words ask for it | rejected: D6 keeps the destination the person's, moves the taste to their look at the pull request, and leaves a person who wants that look in the middle the box under `manual` |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 6 | the S2 case red against the hook of `ce27e958e`, and green after; `bin/test tests/hooks/test_ask_under_automation.py tests/lib/test_routing.py tests/behaviour/test_chain_hooks_hardening.py -q`; `bin/test tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *What a contribution is asked for* names; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed | `95caad4e` |
| 2 | design *Scope* items 7 to 11 | the S6 case red against the text of `ce27e958e`, and green after; `bin/test tests/behaviour/test_waiver_decided_at_start.py -q`; `bin/test tests/text tests/behaviour -q`; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed; *Command P2* below prints nothing | `e19b0eac` |

*Command P2*, run from the repository's top level. Its pattern holds the sentences of the old rule and of the `yes`-only hook that phases 1 and 2 rewrite, and `frame/keep-2.txt` holds the lines it keeps, of the one kind design *Lines the phase 2 search keeps* gives.

```
git grep --no-color --no-line-number -P 'would be costly to undo|되돌리기 비싼|whether the run may stop to ask you|사용자에게 물어도 되는지를|reads a .yes. alone|reads .Automation. .yes.|.Automation. .yes., it refuses|.Automation. .yes. 로 읽히면|Work items reading .Automation. .yes.' -- . ':!agentory/threads/1796016328-stops-only-for-what-leaves-the-machine' | LC_ALL=C sort | diff - agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/keep-2.txt
```

## Overlap with the release

The spawn names two other work items of the release, #1672 and #1682. Neither had a branch or a pull request when read on 2026-11-30 (design F6), and the owner's decisions of 2026-11-30, folded into each issue's body, order this work item into the release branch first and both after it. Both meet this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1672 | `hooks/ask-under-automation.py#main` and `#_reason`, the comments of `lib/routing.py` on the hook, `tests/hooks/test_ask_under_automation.py`, the declaration helper of `tests/conftest.py`, and the hook's descriptions of design *Scope* item 4 | #1681 | the owner's order; and this work sets the condition the hook refuses on, a row that does not read `no`, so #1672 adds its fact of an ended run once, to that condition |
| #1682 | `docs/running/the-run.md` *The run*, the second paragraph of design *Scope* item 1, whose exception for the work item's own branch and pull request the delegated merge into the release branch meets; `skills/implement/routing-question.md`, whose question 2 keeps four boxes, and *What each answer writes*; `skills/implement/orchestration.md` *What the answer writes* | #1681 | the owner's order; and a record of the delegation in the routing, which #1682's frame settles, is written against the routing question as this work leaves it |

What the two later framers build on, as this work leaves it:

- The hook refuses for a work item whose branch is checked out in the calling worktree and whose `Automation` row does not read `no`, an absent row among them, and keeps `MARKER` and every path that prints nothing (design D3, *Scope* item 2).
- `lib/routing.py#parse` and its constants keep their shape.
- `docs/running/the-run.md` *The run* holds two paragraphs: the first, which the hook prints from its `LEAD`, on questions and defaults; the second on acts that leave the machine, acts that destroy what the run did not make, and secrets, whose one exception is the work item's own branch and pull request (*Scope* item 1).
- An act left for the person is a `frame/questions.md` row that `pr.md` quotes (design D4).
- Under `agentic` and `complete` every routing reads `Automation` `yes`; `no` is written only by the person under `manual`. Question 2 keeps four boxes, so the paragraph opening **The ceiling** still holds it spent.

## Operational impact

No migration, environment variable or dependency. The release branch carries no version number, and a pull request into it does not touch `.claude-plugin/plugin.json` (`CONTRIBUTING.md` *Opening a pull request*), so this pull request carries no version move.

- A repository whose in-flight `routing.md` holds no `Automation` row, or an unreadable one, has each `AskUserQuestion` call on that work item's branch refused after the upgrade, until each question states after the marker why it goes to a person. A row reading `no` lets the call through as before.
- The hook refuses more, as design D3 states. Prompt budget: the change adds no question. It takes out the mid-run question that an orchestrator's `no` under `agentic` allowed; a person who unchecks box 1 under `manual` keeps the questions they chose.
- Platforms: the hook's command in `hooks/hooks.json` does not change, and the build runs on macOS; Linux and Windows run in CI on the pull request.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-30 | Where does a run whose `Destination` reads `stop before the pull request` leave its defaults and the acts it left for the person? On such a run, a default the run took and an act it left still reach the person through `pr.md`, which the orchestrator writes and commits on every destination, and through the hand-back that names the branch; the sentence of *The run*'s second paragraph that says the run "goes on to its pull request" says the run goes on to its destination | `gaps.md` *Not done*, phase 2's row; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 has the orchestrator write and commit `pr.md` once the last phase closes, with no condition on the destination, and the paragraph opening **What each combination of `Review` and `Destination` checks** has the orchestrator say in the hand-back that nothing ran at the end | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*; `docs/running/the-run.md` *The run* |
| 2026-11-30 | Which prefix the pull request's title takes: `feat:`. | The work adds a rule a run did not have, that an act leaving the machine is prepared and left for the person, and changes what the hook refuses; #1675's fix rides in the same rewrite of the Automation axis, so the title takes the larger change's prefix. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
