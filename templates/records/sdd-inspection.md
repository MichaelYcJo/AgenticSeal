# Inspection: <work-item-id>

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| <what was claimed> | <`path:line` of the claim> | <the command re-run> | <holds, or does not hold: what came back> |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| <one decision or *Done when* item of the issue, by its number or its words> | <the diff's coordinate, or the fact of HEAD it was read against> | <holds, or does not hold: what the diff does instead> |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| <a record of the work item `agents/inspector.md` step 4 read, by its coordinate, whose sentence HEAD or the issue contradicts> | <the fact of HEAD or the issue, and the sentence it contradicts> |

Where the audit found no note, write the line `No note.` in place of the table.

```aicd
target: <the commit audited, `<sha> against <base>`, each one word>
original: <only where `agents/inspector.md` step 5 owes it, the migration config's `Baseline commit`; otherwise delete this line>
confirms: <one line for each close `agents/inspector.md` step 4 confirmed, `round-<N>#<n>`; otherwise delete this line>
Verdict: <one of the three shapes `agents/inspector.md` step 5 names>
```
