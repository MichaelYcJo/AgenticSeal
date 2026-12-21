# Implementation Plan: 1797893127-a-fenced-heading-ends-no-section

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| the heading matched as the line's opening text, as the `sed` forms matched it | a heading asked by its words alone would need the level guessed | chosen: the `#` run of the argument gives the level, and an agent copies the heading line from the listing |
| where the script stands, `skills/implement/scripts/` or `skills/verify/scripts/` | none: `agentic.py#TOOLS` names the path and no reader reads the directory | left to the build: no other person, program or later phase breaks on either way |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A command prints a file's section or its headings past fenced lines, and the contract names it: *Scope* 1, 2 and 3; H1 | `bin/test tests/text tests/behaviour tests/skills -q`; *Done when* 1 by the command's cases on a file with a fenced `## ` line, seen red against the `sed -n` form, and the run of `agentic section` on that file on the real path | 36e60c411 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2090 (`1797893126-sentences-are-read-against-the-code`) | `skills/agent-contract/SKILL.md`, read 2026-12-22 as framing | #2095 | a one-rule change merges before a design that may add a step; a conflict is a hunk of the contract |
| #2076 (`1797893129-the-parity-set-goes`) | `docs/running/what-a-script-gates.md` *The checks* and the READMEs, where the parity set may stand, read 2026-12-22 as framing | #2095 | its rows are added beside `agentic range`'s, away from a parity row |
| #2038 (`1797893128-unverified-rows-are-blocks`) | none named | #2095 | the batch merges #2038 last |

## Operational impact

An installed repository meets a new subcommand, `agentic section`; nothing else changes.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
