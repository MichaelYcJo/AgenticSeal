# Implementation Plan: 1796098500-a-range-switches-off-joining-in-every-read

## Technical context

The tree as read at `8560441a`, where `release/next` stands at `2c37fcda` and holds #1705's bound and #1703.

`range_read.py` takes the `-W` hunk that holds a change as that change's unit. Its two `-U0` calls pass `--inter-hunk-context=0` and its `-W` call does not, so `diff.interHunkContext` joins two changed units across an unchanged one into one `-W` hunk (#1726, seen by #1705's crafter on 2026-12-01). Since #1705 the cut at the bound keeps what this adds within 40 lines either side of each change. Failure scenario of the chosen approach, six months on: a later edit adds a fourth git call to the command and leaves the option off it; S1's case holds the `-W` print alone, and the docstring bullet names every print, so that call's reader is the next builder of the command.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Put `--inter-hunk-context=0` into `DIFF`, the options every diff call shares | the two `-U0` calls then carry it twice, and a change to `DIFF` for another reason moves it unseen; #1726 names the `-W` call | rejected |
| Pass the option on the `-W` call, as the `-U0` calls do | the failure scenario above | chosen (design G1) |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | design G1 | design *Scope* items 1 to 3 | the S1 case seen red at `8560441a` and green after; `bin/test tests/skills/test_range_read.py -q`; `bin/test tests/text tests/behaviour -q` | `f853810e` |

## Overlap with the release

#1721 with #1724 (`1796092202-a-fix-pass-covers-the-class`, branch `fix/1721-1724-a-fix-pass-fixes-the-coordinate-and-not-the-class`, in review on 2026-12-01) changes neither file this work changes, so git merges the two in either order.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| | | | |

## Operational impact

None: the command's output keeps its shape, and a repository that sets no `diff.interHunkContext` reads the same file. This work item carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-01 | Which prefix the pull request's title takes: `fix:` | the command says it switches off what a configuration would put into its prints, and its `-W` call left one such setting on; the change adds no command | `~/.claude/skills/commit-pr-convention/SKILL.md`, its prefix table |
