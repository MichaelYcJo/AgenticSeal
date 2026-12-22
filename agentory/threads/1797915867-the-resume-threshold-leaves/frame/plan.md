# Implementation Plan: the resume threshold leaves

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Remove the threshold and the read before a resume, and keep the `context` column as a measurement | none the issue names: the column still feeds a run's cost reading, and #2114 measures its own threshold from the transcripts | chosen: the issue's *Asked* 1 and 2, by `skills/core/SKILL.md` *The rule a mechanism is kept against* |
| The wording of each rewritten sentence of *Scope* items 1 to 4 | none: no program parses these sentences, and the pins of *Scope* item 5 read the wording the build writes | left to the build: no other person, program or later phase breaks on either wording, since the pins are rewritten in the same phase |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The orchestrator resumes an agent for a fix pass, a verifying round or a later inspection with no context threshold and no read before it, and the cost document agrees: *Scope* 1 to 6 | `bin/test tests/text tests/skills -q`; *Done when* 1 by `git grep -n -E '806,241\|806 241\|cost --segments <the implementer' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'` printing no line at HEAD, and by the rewritten cases of `tests/text/test_a_later_round_resumes_its_agent.py` and `tests/text/test_the_rules_have_one_owner.py` reading `skills/code-review/orchestration.md` and `docs/running/measuring-a-run.md` in the tree, each seen red with its new sentence taken out | 5fa27de67 |

## Overlap with the release

Read 2026-12-22 from the milestone titled `release: 0.69.0` and each issue's body (`gh issue view`, `executed`); no other item is framed or committed at that date.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2120, three pairs of policy sentences agree | its first pair cites the first paragraph of `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* and the paragraph of `docs/running/measuring-a-run.md` *The unit is a segment, and a segment has its own transcript* that this work rewrites | #2117 | #2120's framer then reads the sentences as they stand after the removal, and rewrites one statement where it would otherwise rewrite two |
| #2114, a crafter past a context threshold hands over | it brings a crafter's context threshold within one phase, likely beside the section this work rewrites | #2117 | the removed threshold is gone before a new one is stated, so no reader meets two thresholds at once |
| #2118, the orchestrator in a run's cost reading | it adds the orchestrator's rows to `docs/running/measuring-a-run.md` | #2117 | the paragraph this work rewrites stands before #2118's framer reads the document |

## Operational impact

None: no migration, variable, dependency or compatibility break. The version moves in the release's own pull request, not in this one.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | Which prefix the pull request's title takes: `fix:`. | The orchestration text had the orchestrator gate each resume on a threshold and a read that `docs/running/measuring-a-run.md` said gates nothing; the change makes the two agree by removing the gate, a correction of existing behaviour rather than a new one. | `skills/commit-pr-convention/SKILL.md` |
