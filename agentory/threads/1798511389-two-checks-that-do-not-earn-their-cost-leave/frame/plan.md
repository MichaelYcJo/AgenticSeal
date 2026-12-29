# Implementation Plan: two checks that do not earn their cost leave

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Both checks are removed and no check takes their place | A new unguarded conversion, or a case changed while it moved, reaches the review with nothing naming it | chosen: the owner decided it on the reading posted on #2204 |
| The cases that run the report on numbers out of range stay as they are | None | chosen: they hold the behaviour #175 and #192 repaired, and S3 shows one of them able to fail |
| A group of modules rebuilt together whose cases were only moved is recorded by its item count, before and after | A case changed in the move keeps the count | chosen: the review reads the moved text. A mutation table for every pure move would cost more than the check it replaces |
| One phase | A finding on one check waits for the other | chosen: both removals are deletions with few statements outside their files |
| The wording of the rewritten texts, and which imports and constants lose their last user | | left to the build: no program matches the words, and the lint names an unused import |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The analyser of the session-cost tests and `agentic layout --moved` are gone, with their cases and every text that asks for them. *Scope* items 1 to 8, H1, R1, R2 | `bin/test tests/skills/test_session_cost.py tests/skills/test_test_layout.py tests/skills/test_agentic.py tests/behaviour tests/text tests/test_censuses.py -q` and the command of the `Fast checks` key. #2204, third *Done when*: the searches of R1 and R2 at HEAD print no statement but those that stand, and S1 to S3 are run; fourth: a read of `agentory/follow-up.md` | 0edf81826 |

## Overlap with the release

The run takes #2204 before #2205 and #2206. Read on 2026-12-29, neither has a branch or a frame. Both remove other rows of `agentory/follow-up.md`.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2205 and #2206 | `agentory/follow-up.md` *Schedulable items with nowhere else to go* | #2204 | It waits on no reading |

## Operational impact

No migration, variable, dependency, configuration key or version move.

- **A compatibility break.** `agentic layout --moved` no longer exists, and a script that calls it gets argparse's usage and exit 2. No text of the plugin tells a user's repository to run it; `CONTRIBUTING.md` of this repository did.
- **The failure direction.** Less is refused. A conversion with no guard ends a report with no output, on numbers no harness has been seen to write. A case changed in a move is the review's to find.
- **The prompt budget.** No question is added.
- **The platforms.** The suite runs on macOS here, and CI runs the other platforms.
- **What it removes.** `frame/design.md` `## Removes`. No mechanism is added.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-29 | Which prefix the pull request's title takes: `chore:`. | Two checks that did not earn their cost leave. No behaviour is repaired and none is added | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-29 | Is the route raised against `## Removes`? Kept: it goes through the review chain from the start. | The second and the fourth row remove existing tests | `skills/implement/agentic-route.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it** |
