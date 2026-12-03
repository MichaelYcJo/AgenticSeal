# Implementation Plan: the routing paragraph names who decides the base

## Technical context

The tree as read at `8531f383c`.

`skills/implement/orchestration.md` *Orchestrator: how the work is routed* holds the paragraph (G1 of `frame/design.md`), and step 1 of *Orchestrator: the order inside a ticket* in the same file cites its opening words (G3).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The opening sentence names the orchestrator, the release branch the work item stands in as the issue's *Done when* asks, and the default branch where the repository keeps no release branch or a case below takes `main`, and says the person is not asked the base | none found: the sentence names the sources the paragraph's later sentences give, in their conditions, so the two do not disagree; the restatement of the default is the issue's ask | chosen |
| A text case pinning the sentence's words | a case reading wording re-encodes a judgment of meaning as a grammar rule, which `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest* forbids; the round reads the meaning | rejected |
| A line in `skills/implement/routing-question.md` saying the base is not asked | a second statement of one fact (`skills/core/SKILL.md` *The rule a mechanism is kept against*); the routing question already asks nothing of the base (G2) | rejected |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2 | `uv run --no-project tests/run_tests.py tests/text -q`; S2 by `git grep -n -F 'The orchestrator decides'` over `skills/implement/orchestration.md` | a81a8411d |

## Overlap with the release

Milestone `release: 0.50.3` also holds #1822 (`.github/workflows/test.yml`), #1804 (the two release-note publish scripts and their cases), #1816 (`evals/scripts/noninferiority.py`), #1730 (`agentic pr-body` or the chain check) and #1598, which rewrites inline section cuts of test modules after #1730 merges. None changes `skills/implement/orchestration.md`, so none meets this work, and it merges as it is cleared.

## Operational impact

None. No version moves here, since this repository moves `plugin.json` in a release chore of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | A sentence that names no actor let a session read the base as a question for the person, a defect in text an agent acts on, and the change corrects what the sentence tells it. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-04 | Whether the frame reached the build departing from the issue: yes, named by the inspection at `7c174b137`. | `frame/design.md` *Scope* item 1, as folded in `95a535ee0` for round-1#1, dropped the source of the base that the issue's *Done when* asks the first sentence to name, "from the release branch the work item stands in"; the fold now names it and adds the default branch for a repository that keeps no release branch, which answers round-1#1's first ground, and restates the default, which the `chosen` row now takes as the issue's ask. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
