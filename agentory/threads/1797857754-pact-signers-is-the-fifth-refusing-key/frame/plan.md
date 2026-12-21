# Implementation Plan: 1797857754-pact-signers-is-the-fifth-refusing-key

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The lead counts five and names `Pact signers` in the pact's own repository | | chosen: the issue's *Done when* 1, one statement in the place a person reads first |
| A2. The lead keeps four and *Pact* calls its refusal no exception | a person reading the head expects `agentic pact` to run with the key absent | rejected |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2 | `bin/test tests/text tests/behaviour -q`, and the case of *Scope* item 2 seen red against the lead naming four | 94c440e9c |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2081 | nothing yet framed | either | #2081's frame is not written; `templates/setup/config.md` is not among the files its issue names |

## Operational impact

None: a sentence of a template a person reads.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | Which prefix the pull request's title takes: `fix:`. | A sentence that said the wrong count of exceptions is corrected; no behaviour changes. | `skills/commit-pr-convention/SKILL.md` |
