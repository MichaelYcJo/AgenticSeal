# Implementation Plan: agentic red's refusal of HEAD's entry gives a reason it holds to, and a case holds the refusal of a name the file system gives no answer for (#1952)

## Technical context

The tree as read at `d288799e9`.

The work builds on `skills/verify/scripts/revert_check.py#planned` and `#_in_the_way` (`frame/design.md` G1, G2) and on `tests/skills/test_revert_check.py` *Test_planned* (G3).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The reason says the run writes over no entry of HEAD's, round 3's paste-ready text | none found: the run refuses before any write, so the clause holds in every world it refuses (G1) | chosen |
| The reason states what the put-back would do in each world | World (a)'s put-back writes HEAD's file back and world (d)'s removes what a link points at, so a per-world clause needs the reading of links and spellings the comment above the refusal says no list closes | rejected |
| The clause removed, the refusal saying only that the entry is HEAD's | The line no longer says why a person need not move anything, which H2 of #1948's design asks of it | rejected |
| The no-answer case built on a real unreadable directory, by `chmod 000` | `os.lstat` of an entry inside a directory without search permission raises `PermissionError` on POSIX alone, and a run as root reads it anyway; the case would skip on Windows and pass vacuously as root | rejected: the case patches `os.lstat` through the module's `os`, for the commit's name alone, as round 3's case does |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The refusal of HEAD's entry gives a reason it holds to, with its pin; a case holds the refusal of a name the file system gives no answer for. *Scope* items 1 to 3 | `bin/test tests/skills/test_revert_check.py -q -p no:xdist`; the pin seen red with `agentic red` against the old reason; the new case seen red with `agentic mutate` against the mutation of `frame/design.md` G2 | built `59f6a112b` |

## Overlap with the release

Read 2026-12-12: the release holds no other work item.

## Operational impact

1. A person or agent that meets the refusal of HEAD's entry in the way reads that the run writes over no entry of HEAD's, in place of a claim that the put-back would remove it. The refusal's condition, its exit code 2 and its `agentic red: refused` opening are unchanged.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-12 | What did the reading of the frame against #1952 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject | the session drew the frame itself, read against #1952's *What is wrong* and *Done when* and #1948's round 3 record | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-12 | Which prefix the pull request's title takes: `fix:`. | The refusal of HEAD's entry gave a reason the code does not hold to, a defect in a line a person reads; the new case adds a test of behaviour already there and changes none | `skills/commit-pr-convention/SKILL.md` |
