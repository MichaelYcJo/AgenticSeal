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
| 2026-12-22 | Whether an agent may run `agentic section` on a file outside its worktree, its clone and its scratch directory: yes. | Contract rule 23 keeps shell reads such as `sed` and `grep` inside the three and says running a program, the plugin's scripts among them, is no such read; the crafter's hand-back asked it, and rule 23 answers it with no change. | `skills/agent-contract/SKILL.md` rule 23 |
| 2026-12-22 | Whether `agentic section` waits for a person's approval where `sed -n` did not: it stands as every `agentic` subcommand an agent's steps already run does, such as `agentic mutate`, `agentic red` and `agentic range`. | Rounds 1 and 2 left it not judged; which commands wait is the user's permission settings, which no file of this change sets, and the change adds no new kind of command to what an agent runs. | `skills/agent-contract/SKILL.md` rule 23 |
| 2026-12-22 | Which prefix the pull request's title takes: `fix:`. | The command is the mechanism of the fix the issue names, a section read that stopped at a fenced heading line. | `skills/commit-pr-convention/SKILL.md` |
