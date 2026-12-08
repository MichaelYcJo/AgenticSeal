# Design: 1796702507-current-branch-reads-the-full-ref

## Grounding

The tree as read at `23ece0501`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/orchestration.md` *A small change* | The change stays within one file outside its tests, `lib/routing.py`, and alters no format another program reads, which *Scope* holds it to. |

- **executed**: in a scratch repository with git 2.50.1, on a branch `feat/the-work` beside a tag `feat/the-work`: `git rev-parse --abbrev-ref HEAD` printed `heads/feat/the-work`, and `git rev-parse --symbolic-full-name HEAD` printed `refs/heads/feat/the-work`. On a detached HEAD, `--symbolic-full-name HEAD` printed `HEAD` and exited 0.
- **read**: `lib/routing.py#current_branch` reads the branch with `git rev-parse --abbrev-ref HEAD` and answers `""` on a detached HEAD and where git did not answer. `lib/routing.py#own_declarations` reads it with `--symbolic-full-name HEAD`, keeps only an answer under `lib/routing.py#BRANCH_REF` (`refs/heads/`), and strips that prefix.
- **read**: the callers of `current_branch` outside the tests, listed by `git grep -n "current_branch(" -- '*.py' ':!tests'` (executed): `skills/code-review/scripts/chain_check.py#declared_for_this_branch` and `skills/code-review/scripts/checks_release.py#named_release` compare the name with each declaration's `Branch` row where `GITHUB_HEAD_REF` is unset; `skills/verify/scripts/broad_gate.py` names the branch on the `BROAD GATE PASSED` and `BROAD GATE FAILED` lines. With a tag of the same name, the first two match no declaration, and the third names `heads/<name>`.
- **read**: `tests/lib/test_routing.py#Test_current_branch` holds a case for a branch checked out and one for a detached HEAD and a git that did not answer.

## Scope

In:
1. `lib/routing.py#current_branch` reads the branch as `own_declarations` does: the full ref of `HEAD`, kept only under `refs/heads/`, with that prefix stripped. A detached HEAD and a git that did not answer still read `""`.
2. A case of `Test_current_branch` checks out a branch beside a tag of the same name and asserts the branch's own name. It fails with *Scope* item 1 taken out.
3. One case for each caller of *Grounding*, each with a tag that shares the branch's name and `GITHUB_HEAD_REF` unset where the caller reads it: `declared_for_this_branch` matches the declaration naming the branch, `named_release` reads the branch's work item, and `agentic gate` names the branch itself on its line. Each fails with *Scope* item 1 taken out.

Out:
- `GITHUB_HEAD_REF`: in a workflow the callers read it first, and it carries the branch's name with no `heads/`.
- Any other reading of the branch in the tree that does not go through `current_branch`: the issue names this function and its callers.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a tag shares the branch's name | Given a branch `feat/the-work` checked out beside a tag `feat/the-work`, when `current_branch` reads it, then it answers `feat/the-work` | the case of *Scope* item 2, shown red at `23ece0501` |
| S2 the pull request's check matches its declaration | Given the same checkout and a committed `routing.md` whose `Branch` row reads `feat/the-work`, with `GITHUB_HEAD_REF` unset, when `declared_for_this_branch` reads it, then it returns that declaration | the case of *Scope* item 3 for `chain_check.py`, shown red at `23ece0501` |
| S3 the release check reads its work item | Given the same checkout and declaration, when `named_release` reads it, then it reads that work item's record and does not answer with the sentence for no declaration | the case of *Scope* item 3 for `checks_release.py`, shown red at `23ece0501` |
| S4 the broad gate names the branch | Given the same checkout, when `agentic gate` writes its `BROAD GATE PASSED` or `BROAD GATE FAILED` line, then the line names `feat/the-work` and not `heads/feat/the-work` | the case of *Scope* item 3 for `broad_gate.py`, shown red at `23ece0501` |
| S5 no branch | Given a detached HEAD, or a git that does not answer, when `current_branch` reads it, then it answers `""` as today | `Test_current_branch`'s existing case, unchanged |

## Data & interfaces

H1. `current_branch(cwd)` keeps its signature and its return: the checked-out branch's short name, or `""`. Its three callers read it unchanged.

## Rule changes

- nothing
  why: no document under `docs/` states how the branch checked out is read (`git grep -n -e "abbrev-ref" -e "current_branch" -- docs` prints nothing, executed); the reading lives in `lib/routing.py` alone

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The reading of `git rev-parse --abbrev-ref HEAD` | `lib/routing.py#current_branch` | replaced by *Scope* item 1 |

Framed 2026-12-08 by the orchestrator, before the build.
