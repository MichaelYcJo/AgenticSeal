# Implementation Plan: 1797857753-absence-pins-become-presences

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. Judge each of the fourteen as the issue's *Asked* gives | | chosen: the issue's judgment, one by one |
| A2. Drop all fourteen | a fact a replaced sentence carried goes unpinned where no presence holds it | rejected |
| Whether a replacing presence stands in the same case or another | | left to the build: the record names where each stands |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 3 | `bin/test tests/text tests/behaviour tests/evals -q`; S2's `agentic mutate` runs over each text a kept or added presence reads | 4c5e53035 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2082 | `tests/behaviour/test_the_inspector_inspects.py`, where #2082 re-points pins of the inspector's start | #2082 | #2082 is past its rounds; this branch merges it before its inspection and judges each assertion at the merged tree |
| #2081 | not yet framed | either | its issue names commands' output, not these cases |

## Operational impact

None: the cases only this repository's suite runs.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | Which prefix the pull request's title takes: `test:`. | The change touches test cases alone. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-21 | Which merge of the base did the run take before the inspection, and what did it owe? `c30e79854`, a merge of `origin/release/next` carrying #2082, #2086 and #2069, with one hunk resolved by hand, which owes a verifying round and owes the broad run as the `broad gate` check of the pull request's head. | `git show --remerge-diff c30e79854` printed one hunk of `tests/behaviour/test_the_inspector_inspects.py`: #2082 re-pointed assertion 10 of the fourteen to "start", and this branch had dropped it; the resolution keeps the drop, since the two presences above it in the same case pin the preflight before the start. `git grep` of each dropped wording's absence over `tests` printed nothing, and `bin/test tests/text tests/behaviour tests/evals -q` gave 2649 passed, 27 skipped at the merge (executed). | `skills/code-review/merge-of-the-base.md` |
