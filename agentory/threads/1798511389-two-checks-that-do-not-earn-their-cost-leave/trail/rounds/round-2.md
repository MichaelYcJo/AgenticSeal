# Review round 2: 1798511389-two-checks-that-do-not-earn-their-cost-leave

```aicd
target: f37014fd1, fixes c2f6a884f..f37014fd1
```

The base is `8c10d7e6f`. Outside the work item's records, the range changes one bullet of `CONTRIBUTING.md` *The test layout*. Round 1's probes and breaks ran on code this range does not touch, so their results are carried and were not run again.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the bullet at `CONTRIBUTING.md:377` now answers both cases of the finding, read at the target against the same bullet at the base.

- **An old file split between modules, or one that keeps cases.** The count is one per group, from every old file the group's cases came from and every new file the group wrote. An old file that keeps cases for a later group is counted both before and after. So the two numbers are equal where nothing was lost: an old file of five items that sends three to one module and two to another gives five and five, and one that sends three and keeps two gives five and three plus two.
- **A case cut or added beside moved ones.** "added, cut, merged or changed" now stands beside "written anew", and each such group owes the table.

The finding's evidence search, run again at the target, printed H1, S4, the item-count row of `frame/plan.md` and `changelog.md`. All four now speak of a group and agree with the bullet. The other lines it printed quote this work item's history or state other facts. The search is a sample.

What matched: the change of `f37014fd1` does what #2204 asks and restores what the base asked. At the base, a group whose move check exited 1 owed the table for each of its modules, the ones whose own cases had only moved among them. The bullet as `62123abfd` left it asked such a module for a count over its group, and the case another module of the group gained or lost made that count unequal. The target asks for the table there. Every group now falls in one of two kinds, one that owes the table and one whose cases were only moved, and no group falls in both. This keeps the issue's "A module whose cases are rewritten carries its mutation table, as today". Each new file also gains `test_census`, which could be read as a case added, but the bullet leaves the census case out of the count for a group whose cases were only moved, so a pure move still has one reading.

What matched: what worked before still works. The range changes no code and no test. Test files that read `CONTRIBUTING.md` run in the dispatched CI run, a row of *Not judged*.

What matched: no test is owed for the bullet. It tells a contributor what to write into a record, no script reads it, and no output of the tree can contradict it, so a case would hold its words and no behaviour. The bullet it replaces had no case either. `CONTRIBUTING.md` was read by this round in its place, which answers the reason of the withheld verdict in `inspection.md`. The diff touches no seam, so no break was owed.

Cases that drive another program: none

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the target | the whole tree | the orchestrator, by the dispatched CI run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F -e 'item count' -e 'number of items' -e 'only moved' -e 'cases were' f37014fd1 -- CONTRIBUTING.md docs skills agents agentory/threads/1798511389-two-checks-that-do-not-earn-their-cost-leave` | the statements named under `round-1#1` above, each in the group's form, and lines of history or of other facts |
