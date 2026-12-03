# Implementation Plan: the core's cap held at a plugin root real installs reach

## Technical context

The tree as read at `cfe0d3498`.

`lib/core.py#ROOT_ROOM` is read by `tests/lib/test_core.py#test_the_trees_core_stays_under_the_harness_cap`, which builds the hook's output for the tree's core at a root of that many characters and asserts it is under `lib/core.py#CAP` (G1, G2 of `frame/design.md`).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| `ROOT_ROOM` at 200 | none found: the tree's core passes with 352 characters to spare, and the longest known root has 59 characters above it | chosen |
| `ROOT_ROOM` at 141, the longest root known | a longer user name or profile directory on another machine passes the case and prints no core, the failure #1813 reports | rejected |
| `ROOT_ROOM` at 260, near the Windows path limit | leaves the core 292 characters, so a later part of #1772 that grows the core by a sentence or two fails for roots no install is known to reach | rejected |
| A case per known root | each root is a value the case would have to keep in step with installs it cannot read | rejected |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2 | `uv run --no-project tests/run_tests.py tests/lib/test_core.py -q`; S2 by the case shown red with a grown core || ee466fdac |

## Overlap with the release

Milestone 149 also holds #1814, which changes no source, and #1772's part on `skills/implement/`, which runs side by side with this item and may touch `skills/core/SKILL.md` only through a citation. Neither changes `lib/core.py` or `tests/lib/test_core.py`.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1772's later parts | a part that grows `skills/core/SKILL.md` meets this case at the new length | #1813 | the milestone orders this item first, so the case holds the core at that length before any later part can grow it |

## Operational impact

None. No version moves here: this repository moves `plugin.json` in a release chore of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | The case let a core through that printed nothing at a plugin root real installs reach, which is a defect in a check the issue reports, and the change corrects what the case refuses. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
