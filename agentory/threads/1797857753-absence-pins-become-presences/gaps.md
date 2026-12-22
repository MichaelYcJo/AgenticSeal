# Closing memo: 1797857753-absence-pins-become-presences

## Not verified

```aicd
unverified: 1
item: the whole suite, the repository-wide lint and the typecheck at the phase's last commit
answerer: the broad run: the check that runs the broad gate on the pull request's head, read by agentic pr-wait, which contract rule 2 leaves to the orchestrator
state: closed
closure: settle, answered: the `broad gate` check of #2092 at `806162fe1` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

## Not done

The other absence assertions of `tests/behaviour/test_the_inspector_inspects.py` and of the cases it sits among that #2066 did not add, among them `assert not reader.sections(lines, "## The parties")`, which stands beside a dropped line and pins a heading a release removed, were not judged: `frame/design.md` *Scope* item 3 limits the work to the fourteen, and a later issue takes them. They are listed by `grep -n 'not in \|assert not ' tests/behaviour/test_the_inspector_inspects.py`, a list of that file alone.

The fourteen were judged at the tree of this branch, and again at the tree after the merge of #2082 (`c30e79854`), by round 2.
