# Closing memo: 1798200843-the-settles-dry-run-prints-what-earlier-settles-removed

## Not verified

```aicd
unverified: 1
item: the whole suite, the repository-wide lint and the typecheck at the phase's HEAD
answerer: the broad run
state: closed
closure: ran `gh run watch 51788191312 --exit-status` at `1f5adcc0ca85e5ae3fe3093f658a3701d4ec2e0d`
```

```aicd
unverified: 2
item: the cases phase 1 adds or rewrites in tests/skills/test_settle.py and tests/skills/test_earlier_counts.py on Windows
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: ran `gh run watch 51788191312 --exit-status` at `1f5adcc0ca85e5ae3fe3093f658a3701d4ec2e0d`
```

```aicd
unverified: 3
item: the next settle after the release applies step 5's instruction on printing the earlier rows first (S11 of the design); a case holds the step's words, and no settling session has followed them
answerer: a later act, phase 2: the settling session takes it at that settle
state: closed
closure: settle, answered: this settle printed the earlier rows of skills/implement/decisions-after-the-frame.md with --earlier-rows before it rewrote that section
```

```aicd
unverified: 4
item: the case phase 2 adds in tests/text/test_settle_reads_before_it_removes.py on Windows
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: ran `gh run watch 51788191312 --exit-status` at `1f5adcc0ca85e5ae3fe3093f658a3701d4ec2e0d`
```

## Not done

nothing
