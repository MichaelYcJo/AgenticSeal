### Fixed

- **Step 2 of the order no longer has a later act's row wait for the settling session (#1879).** Where a phase's *Verified by* cell gives a promise's run to a later act, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 said the row stays open for the settling session, while the cell and `skills/code-review/SKILL.md` *A promise is read four ways* name the act and the party the cell gives. A spawn prompt drawn from step 2 then wrote the settling session where the cell named another party, and a round found it twice in milestone 156. Step 2 now says the row stays open naming the act and the party the cell names, and a text case pins that sentence.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-08 | `skills/implement/orchestration.md` step 2: a later act's row stays open naming the cell's act and party, not the settling session | the orchestrator's spawn prompts followed step 2 and named a party the cell did not | https://github.com/MichaelYcJo/AgenticSeal/issues/1879 |
