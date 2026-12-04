# Implementation Plan: a body that lacks the whole drawn section is refused by the section's name

## Technical context

The tree as read at `478992229`.

`skills/code-review/scripts/pr_body.py#_check` refuses (G1 of `frame/design.md`); `pr_body.py#_path` composes the section's pairs (G2); `chain_check.py`'s body arm reaches `_check` through `compared` (G5). The cases are `tests/skills/test_pr_body.py`, S15 among them.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Collapse the section's span inside an `insert` run when the run holds the heading's pair `(PATH_HEADING, None)` | none found: the pair is the composition's own, so a body line that happens to read `## Path of the work item` cannot trigger it, and a run without the heading is named as today | chosen |
| Collapse every run of `DRAWN` lines into one phrase | a body that lacks one drawn line, or several in a row, would no longer be told which, which S2 keeps | rejected |
| Name the section from the body's lines, by matching the heading's words | a script would decide on words of a text, which `skills/core/SKILL.md` *The rule a mechanism is kept against* forbids, where the composition's own pair answers exactly | rejected |
| Cut a long refusal to a stated length | the cut hides the one fact, that the section is missing, as surely as the length does, and drops lines a short run would name | rejected |
| The phrase's exact words | none found: no program reads them (design *Data & interfaces*) | left to the build: no other person, program or later phase breaks on either wording, as long as it names the heading and that `agentic pr-body` writes the section |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2 | `uv run --no-project tests/run_tests.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py -q`; S1 by its case, shown red against `_check` as `478992229` holds it, recorded in the phase record; S2 by S15's `edited` case unchanged | 752b7649f |

## Overlap with the release

Milestone `release: 0.51.1` also holds #1842 (work item `1796386002-the-path-tells-questions-choices-and-work`, branch `fix/1842-agentic-path-draws-no-questions-choices-or-work`, routed and framing on 2026-12-04). #1842 rebuilds what `run_path.py#section` draws and may change `pr_body.py#_path`; this work changes `pr_body.py#_check`, which refuses a body against whatever `_path` composes. This work merges first: it is one function, and #1842's build then checks its rebuilt section through the refusal this work leaves.

## Operational impact

None. No version moves here, since this repository moves `plugin.json` in a release chore of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | The refusal hid its one fact, that the section is missing, inside thousands of characters, a defect the issue reports in a gate's output, and the change names the section once. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
