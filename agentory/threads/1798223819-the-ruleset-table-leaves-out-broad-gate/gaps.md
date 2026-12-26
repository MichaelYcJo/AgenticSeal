# Closing memo: 1798223819-the-ruleset-table-leaves-out-broad-gate

## Not verified

```aicd
unverified: 1
item: S1 against GitHub: each ruleset requires the three checks the table gives it
answerer: before the preflight: the orchestrator, as skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path* states
state: closed
closure: ran `sh -c 'for i in 23856929 23858898; do gh api "repos/{owner}/{repo}/rulesets/$i" --jq "[.rules[]|select(.type==\"required_status_checks\").parameters.required_status_checks[].context]|sort|join(\",\")"; done | sort -u | grep -qx "broad gate,lint,release"'` at `be049b9a1764713f1f8a6fef321d1c129841b287`: exit 0
```

```aicd
unverified: 2
item: the broad gate: the full suite, the repository-wide lint and the typecheck (contract rule 2)
answerer: the broad run
state: closed
closure: settle, answered: the `broad gate` check passed at the head of pull request #2175
```

```aicd
unverified: 3
item: the changed cases on Windows and ubuntu, run on this macOS machine alone
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: settle, answered: the ubuntu and Windows legs of pull request #2175 passed at its head
```

## Not done

Nothing.
