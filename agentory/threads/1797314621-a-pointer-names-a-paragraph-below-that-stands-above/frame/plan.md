# Implementation Plan: 1797314621-a-pointer-names-a-paragraph-below-that-stands-above

## Technical context

The tree as read at `16eade50`.

- `templates/setup/config.md` *What the gate reads when a test fails*: the sentence of Scope item 1 and the paragraph it points to, both read in `frame/design.md` *Grounding*.
- No case reads the pointer's words: `grep -rn 'paragraph below\|recorded run' tests` printed no line of a case that reads this sentence (executed at `16eade50`).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Change "below" to "above" and keep "on a recorded run" | The pointer names the paragraph by a direction and a topic that the paragraph's opening words do not carry, so a reader still searches for which paragraph is meant, and a later edit that moves either paragraph makes the direction false again. | rejected |
| Name the paragraph by its opening words, **A run that failed only in files that fail at the base is recorded**, with "above" | none found: the words are the paragraph's own bold opening, the form the repository's texts cite a paragraph by. | chosen: the pointer reads one way and leads to one paragraph. |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The sentence about a second run in the config template points to the paragraph that stands above it, by that paragraph's opening words. Scope items 1 and 2. | the repository's `Fast checks` command from `agentory/config.json`; `uv run --no-project tests/run_tests.py -q tests/behaviour/test_docs_line_wrap.py tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`; for S1, the build reads `templates/setup/config.md` *What the gate reads when a test fails* at HEAD and quotes the pointer and the first line of the paragraph it names in `trail/phases/phase-1.md` | b0875abc |

## Overlap with the release

The release's other work item is #2000, branch `fix/2000-a-gaps-row-deferring-the-suite-reads-two-ways`, whose frame was not committed when this plan was written (2026-12-15); its issue names `agents/inspector.md` step 4, not `templates/setup/config.md`. None meets this work on the issue's scope.

## Operational impact

None. This pull request does not carry the release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | Which prefix the pull request's title takes: `docs:`. | The change corrects where one sentence of `templates/setup/config.md` points, and no behaviour, check or rule changes. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
