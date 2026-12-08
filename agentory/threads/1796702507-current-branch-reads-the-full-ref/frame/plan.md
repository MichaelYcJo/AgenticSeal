# Implementation Plan: 1796702507-current-branch-reads-the-full-ref

## Technical context

The tree as read at `23ece0501`.

`lib/routing.py#current_branch` and `lib/routing.py#own_declarations`, whose reading *Scope* item 1 takes. The callers' cases: `tests/lib/test_routing.py#Test_current_branch`, `tests/skills/test_chain_check.py`, `tests/skills/test_checks_release.py` and `tests/skills/test_broad_gate.py` (`git grep -ln` on each caller's name, executed). The answers of git stand in `frame/design.md` *Grounding*.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Ask `git rev-parse --symbolic-full-name HEAD`, keep an answer under `BRANCH_REF` and strip it, as `own_declarations` does | none found: git prints the full ref whatever tag shares the name, and `HEAD` on a detached HEAD, which reads `""` (*Grounding*) | chosen |
| Strip a leading `heads/` from the `--abbrev-ref` answer | a branch whose own name starts with `heads/` loses that part | rejected |
| Ask `git symbolic-ref --short HEAD` | it exits non-zero on a detached HEAD, a second way of saying "no branch" beside the one `own_declarations` reads, so the two readings would differ again in how they fail | rejected |

Whether `current_branch` and `own_declarations` share one helper for the reading, and where each caller's case stands in its group, are left to the build. No other program reads either choice.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 3 | `bin/test tests/lib/test_routing.py tests/skills/test_chain_check.py tests/skills/test_checks_release.py tests/skills/test_broad_gate.py -q`, each new case shown red at `23ece0501`; S1 on the real path: `current_branch` called on a scratch repository's checkout with a tag that shares the branch's name | 50f4e29f1 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1884, `fix/1884-a-clean-base-merge-owes-no-round` | `skills/code-review/scripts/chain_check.py` and its tests, where this item adds a case for `declared_for_this_branch` (read from the issue on 2026-12-08; its frame was not yet committed) | #1886 | this item changes no line of `chain_check.py`, only adds a case, and is routed straight to the pull request, so it is likelier to be cleared first and its case merges without conflict |
| #1885, `fix/1885-a-failed-git-in-follows-is-not-read` | the same test files, where #1885 changes `chain_check.py#follows` | #1886 | the same grounds |

The release's other items, #1879, #1880, #1883 and #1888, change no file this item changes (read from their issues on 2026-12-08).

## Operational impact

None: no migration, no variable and no dependency. On a checkout where a tag shares the branch's name, the pull request's check, the release check and the broad gate's line read the branch's own name.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | Does the test helper `tests/conftest.py#declare_routing`, which reads the branch with `--abbrev-ref`, take a home in `agentory/follow-up.md`? No: it writes `heads/<name>` only where a case makes a same-named tag before it declares, which no case of the tree does, and a case that did would fail at once on its own declaration; the home would cost a row nobody acts on. | the crafter's hand-back of phase 1, its sample `git grep -n -e "abbrev-ref" -- . ':!agentory/threads'`; `frame/design.md` *Scope* Out | `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written* |
| 2026-12-08 | Which prefix the pull request's title takes: `fix:`. `current_branch` read `heads/<name>` where a tag shares the branch's name, so the pull request's check, the release check and the broad gate's line missed the branch the declaration names, a reading `own_declarations` already took correctly; the work adds no command, no form and no refusal. | `changelog.md`; `git diff --stat bad75d673 HEAD` changes `lib/routing.py` and four test files outside the records | `skills/commit-pr-convention/SKILL.md` *Commit messages*, the prefix table |
