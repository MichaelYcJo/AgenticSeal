# Inspection: <work-item-id>

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| <what was claimed> | <`path:line` of the claim> | <the command re-run> | <holds, or does not hold: what came back> |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| <one of: the design, the build, the last round, the changelog, the orchestrator's part of the pull request body> | <what it says the work is> | <the parties and facts it agrees with> | <none, or what contradicts it> |

```iadd
target: <the commit audited, `<sha> against <base>`, each one word>
original: <only where `agents/inspector.md` step 5 owes it, the migration config's `Baseline commit`; otherwise delete this line>
confirms: <one line for each close `agents/inspector.md` step 4 confirmed, `round-<N>#<n>`; otherwise delete this line>
Verdict: <one of the three shapes `agents/inspector.md` step 5 names>
```
