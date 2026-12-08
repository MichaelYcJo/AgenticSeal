# Implementation Plan: 1796702506-a-later-acts-row-goes-to-its-party

## Technical context

The tree as read at `23ece0501`.

`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, and the group of cases in `tests/text/test_the_rules_have_one_owner.py` that reads the later act's row in each party's text. What each other text says of the row stands in `frame/design.md` *Grounding*.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Step 2 says the row stays open naming the cell's act and party, and cites `skills/code-review/SKILL.md` *A promise is read four ways* for it | none found: the round's text already states it, and step 2 then points the orchestrator at the same party the round reads | chosen |
| Drop the clause on who the row stays open for, and keep "the orchestrator closes none of its row" | a spawn prompt drawn from step 2 names no party, and the crafter takes it from its own step 7; the orchestrator's text then says nothing of what its prompt must not contradict | rejected |
| Also rewrite `agents/inspector.md` step 4's words on the settling session | they state who decides every open row after the release, which holds; changing them widens a one-sentence fix past what #1879 asks | rejected |

The wording of the new sentence, and the name and place of the case within its group, are left to the build. The case reads step 2 for the words it pins.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2: step 2 names the cell's act and party for a later act's row | `bin/test tests/text/test_the_rules_have_one_owner.py -q`, with the new case shown red against step 2 at `23ece0501`; S2 by reading step 2 beside `skills/code-review/SKILL.md` *A promise is read four ways* | ecd8349b9 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1888, `feat/1888-pr-body-composes-the-quote-lines` | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, where #1888 moves where `pr.md` is written (read from the issue on 2026-12-08; its frame was not yet committed) | #1879 | this item is one sentence and routed straight to the pull request, so it is likelier to be cleared first, and #1888's rounds then read step 2 with this sentence in it |

The release's other items, #1880, #1883, #1884, #1885 and #1886, change no file this item changes (read from their issues on 2026-12-08).

## Operational impact

None: no migration, no variable and no dependency. The orchestrator's next spawn prompt for a later act's row names the cell's party.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | Which prefix the pull request's title takes: `fix:`. Step 2 named the settling session as the party a later act's row stays open for, against `skills/code-review/SKILL.md` *A promise is read four ways*, which the tree stated before the change; the work adds no command, no form and no refusal. | `changelog.md`; `git diff --stat 257b30d9c HEAD` changes `skills/implement/orchestration.md` and `tests/text/test_the_rules_have_one_owner.py` outside the records | `skills/commit-pr-convention/SKILL.md` *Commit messages*, the prefix table |
