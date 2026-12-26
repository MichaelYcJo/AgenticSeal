# Implementation Plan: the ruleset table names every required check (#2162)

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The table and the checklist name the three checks | A later change of the rulesets leaves them wrong again, since no case reads GitHub's settings | chosen: the issue asks for the three names in the table, and the paragraph under it already gives the command that reads the settings |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The table and the checklist name the three required checks, and a case holds both. *Scope* items 1 to 4; R1. | `bin/test tests/text/test_a_declaring_repository_takes_no_broad_run.py -q`; S1 against GitHub: `gh api repos/<owner>/<repo>/rulesets/<id>` for each ruleset | be049b9a1 |

## Overlap with the release

No other work item of the release was open on 2026-12-26.

## Operational impact

None: no migration, no new environment variable, no new dependency and no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-26 | Which prefix the pull request's title takes: `docs:`. | Two documents and the case that reads them change, and no behaviour does. | `skills/commit-pr-convention/SKILL.md` |
