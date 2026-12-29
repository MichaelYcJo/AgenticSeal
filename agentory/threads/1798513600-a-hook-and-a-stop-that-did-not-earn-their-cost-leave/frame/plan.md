# Implementation Plan: a hook and a stop that did not earn their cost leave

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Both leave and nothing takes their place | A copy left by an `Edit`, or a new part a fix pass designed badly, reaches the next round with nothing naming it | chosen: the owner decided it on the reading posted on #2205 |
| The look leaves with the hook | `agentic replace` stops naming copies | dropped: #2208 keeps the command as it is |
| The look's cases move to the module and the command | None found | chosen: the hook's file is the only holder of what the look finds, so removing it alone would leave the command's look without cases |
| Two phases, the hook and then the wait | One more build spawn | chosen: the first is code and its cases, the second is rule text, and each is read against other files |
| The wording of the rewritten texts, and which file holds each moved case | | left to the build: no program matches the words beyond the pins the build changes with them. The phase record says where each case went, which the round reads |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The hook is gone, the look keeps its cases, and `agentic replace` does what it did. *Scope* items 1 to 3, R1, S1 to S3, and the hook's entry of item 7 | `bin/test tests/lib/test_stale_copies.py tests/skills/test_record_replace.py tests/hooks tests/behaviour tests/text tests/test_censuses.py -q`; the runs S2 and S3 name; the search of R1 at HEAD; the command of the `Fast checks` key | c677c0af9 |
| 2 | phase 1, which changes the same rule files | No text has a fix wait for a fold, and the answered rows are gone. *Scope* items 4 to 7, R2, S4, S5. It also takes out the sentence phase 1 added to `skills/implement/decisions-after-the-frame.md`, "It searches the work item's directory for the other statements", with its pin and its half of the row of `changelog.md`, as `## Rule changes` row 1 has it | `bin/test tests/behaviour tests/text tests/test_censuses.py -q`; the search of R2 at HEAD; a read of `agentory/follow-up.md`; the command of the `Fast checks` key | e2d98d2bf |

## Overlap with the release

Read on 2026-12-29: no other work item of the release is open. The settle of the released work items follows this one and may change `docs/running/`.

## Operational impact

No migration, variable, dependency, configuration key or version move.

- **What a user sees.** An update takes the hook away with nothing to do. No note follows an `Edit` of a record.
- **The failure direction.** Less is named, and nothing more is refused. A copy left by an `Edit` is for the writer's own search, the round and the inspector to find.
- **The prompt budget.** No question is added, and a fix pass that met the wait would have cost a framer's spawn, which it no longer does.
- **The platforms.** The suite runs on macOS here, and CI runs the other platforms.
- **What it removes.** `frame/design.md` `## Removes`. No mechanism is added.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-29 | Which prefix the pull request's title takes: `chore:`. | A hook and a rule that did not earn their cost leave. No behaviour is repaired and none is added | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-29 | Is the route raised against `## Removes`? Kept: it goes through the review chain from the start. | The rows remove existing tests and rules | `skills/implement/agentic-route.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it** |
