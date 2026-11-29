# Design: 1795946399-hook-reads-its-own-worktree

## Grounding

The tree as read at `03c98e14`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-run.md` *The run*, the paragraph opening **On a run whose `routing.md` reads `Automation` `yes`** | the rule binds the run the session makes, the one whose `routing.md` it wrote, and no other session's run |
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 1 | the orchestrator makes the work item's branch with `git switch`, so the branch checked out where it works names its run, and a worktree only where another session works in the same clone |
| `skills/implement/routing-question.md` *Question 1, the mode* | question 1 is put on every new request, so a session starting one has a question with no default to take |
| `hooks/ask-under-automation.py`, its docstring's paragraph opening **It fails toward letting the call through** | a wrong allow costs one question that should have waited; a wrong deny under a hook that fires on every call is an outage |
| `lib/routing.py#open_declarations` | today a declaration is open where its branch is checked out in any worktree `git worktree list --porcelain` lists, "and not only CWD's" |

G1, the choice: a declaration is read for the call where its `Branch` row names the branch checked out in the worktree the payload's `cwd` stands in, and no other worktree's. A session whose calls are made from a worktree of its own then answers only for its own run, so parallel sessions started each in its own worktree, as `README.md` *What runs on your machine* advises, stop refusing each other. A session's shell starts in the session's directory at every call (`skills/implement/SKILL.md` *A commit names its repository in the command that makes it*). So where the call's `cwd` is that directory (`gaps.md`, the row on `cwd`), an orchestrator that makes a worktree under step 1 while another session works in the main checkout asks from the main checkout: it is refused for that session's `Automation` `yes` run, and not for its own. The cost is the tree `tests/lib/test_routing.py` `Test_open_declarations.test_accepts_a_linked_worktrees_declaration_once_in_shared_mode` pins at `03c98e14`: a session sitting in the main checkout on a branch no declaration names while it runs a work item in a linked worktree is no longer refused. That is a wrong allow, which the hook's docstring weighs as one question that should have waited, against the wrong deny observed on 2026-11-29, which met every session of the clone at its first question (#1690).

G2: the branch is read with one git command, `git rev-parse --show-toplevel --symbolic-full-name HEAD`, run in `cwd`. Its first line is the worktree's top directory, whose root `lib/optin.py#home_at` finds, and its second the full ref, read as a branch only where it opens with `refs/heads/`. A detached `HEAD` prints `HEAD`, and names no branch, so no declaration is read.

## Scope

In:

1. `lib/routing.py#open_declarations(cwd)` is replaced by `own_declarations(cwd)`: the declarations, as `declarations` gives them, under the root of the worktree `cwd` stands in, whose `Branch` row names the branch checked out there (G1, G2). `[]` where `cwd` is empty, git does not start or exits non-zero, `HEAD` is detached, or no root stands. The docstring and the comment above `AUTOMATION` say so, and `WORKTREE_LINE` and `BRANCH_LINE` go with the listing they read.
2. `hooks/ask-under-automation.py`: its docstring, `main`'s call, and the refusal's sentences in `_reason` say the work item is the one whose branch is checked out in the worktree the call was made from, and that checking out another branch there ends the refusal.
3. The statements of the scope: `skills/implement/orchestration.md` *What the answer writes*, the paragraph opening **While the `Automation` row reads `yes`**; `docs/running/what-a-script-gates.md` *The checks*, the hook's row; `README.md` and `README.ko.md`, the `PreToolUse` item; `CONTRIBUTING.md`, the hook's clause; `SECURITY.md` *What this project is, and where its risk actually sits*, the hooks item. Found with `git grep` on the words of the old scope (contract rule 19, a sample).
4. The cases: `Test_open_declarations` in `tests/lib/test_routing.py` becomes `Test_own_declarations`, the linked-worktree case turned to its refusal and a case for a detached `HEAD` and one for a `cwd` in a subdirectory added; `tests/hooks/test_ask_under_automation.py` gains S1 below and its reason's sentences follow item 2.
5. The work item's `changelog.md`, and the version move this item carries.

Out: which session wrote a declaration. The payload names a session, but no record ties a `routing.md` to one, and a reading of the transcript would be guessed from words (`skills/core/SKILL.md` *The rule a mechanism is kept against*).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a linked worktree on `feature/x` whose `routing.md` reads `Automation` `yes`, and a session whose `cwd` is the main checkout on `main`, when it calls `AskUserQuestion` with no `No default:`, then the hook prints nothing | a case of `tests/hooks/test_ask_under_automation.py`, seen red at `03c98e14` |
| S2 | Given the same tree, when the call's `cwd` is the linked worktree, then the hook refuses and names the work item and its branch | the existing refusal cases, run from the worktree that holds the item |
| S3 | Given a detached `HEAD`, or a `cwd` in a subdirectory of the worktree, then the reader answers `[]`, and the declaration on the checked-out branch, respectively | `Test_own_declarations` cases |

## Data & interfaces

`own_declarations(cwd: str) -> list[tuple[str, dict]]` in `lib/routing.py`, in place of `open_declarations(cwd)`, with the same pair shape. `hooks/ask-under-automation.py#main` is its one caller at `03c98e14`.

## Rule changes

- nothing
  why: the scope is stated in the hook, its reader and the skill and documents that describe the hook; the rule of `docs/running/the-run.md` *The run* is unchanged

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| reading every worktree's declarations | `lib/routing.py#open_declarations` | `lib/routing.py#own_declarations`, reading the calling worktree's (G1) |
| `WORKTREE_LINE`, `BRANCH_LINE` | `lib/routing.py` | nothing reads a worktree listing once item 1 lands |
| reading each work item once across worktrees' copies, and its case | `hooks/ask-under-automation.py#main`; `tests/hooks/test_ask_under_automation.py` `test_refuses_naming_a_work_item_once_whatever_worktrees_hold_copies` | one worktree's root holds one copy of each work item, so no copy is read twice |

Framed 2026-11-29 by the session, before the build.
