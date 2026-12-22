# Closing memo: 1797893128-unverified-rows-are-blocks

## Not verified

```aicd
unverified: 1
item: the full suite, the repository-wide lint and the typecheck
answerer: the broad run
state: closed
closure: settle, answered: the `broad gate` check of #2100 at `860576419` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

```aicd
unverified: 2
item: the changed cases on the Windows and Linux legs, which the build's macOS machine lacks
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: settle, answered: the checks of #2100 at `860576419`, where the pytest leg on ubuntu-latest and the four windows-latest legs passed
```

## Not done

Nothing within the scope of either phase was left out. The released memos of the table's form stay as they are, by `frame/design.md` *Scope*, *Out* item 1.
