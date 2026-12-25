# Phase 1: 1798223819-the-ruleset-table-leaves-out-broad-gate

## What this phase found

The frame holds. The new case reads the table by its header, since another table of `docs/releasing/branch-and-release.md` holds a row that opens with `main` too.

The case was seen red against both documents before the change, and red with the checklist's sentence alone put back:

```
bin/agentic red --from 38cd6d826 --tests "bin/test tests/text/test_a_declaring_repository_takes_no_broad_run.py -q -k name_each -p no:xdist" docs/releasing/branch-and-release.md docs/releasing/release-checklist.md
agentic red: red (exit 1 with the paths as 38cd6d826 holds them, exit 0 at HEAD be049b9a1; 0 of 2 paths did not stand at 38cd6d826, and 0 files of HEAD's were taken out; 0.6s)
bin/agentic mutate docs/releasing/release-checklist.md --replace 'The rulesets hold the `lint`, `broad gate` and `release`' 'The rulesets hold the `lint` and `release`' --tests "bin/test tests/text/test_a_declaring_repository_takes_no_broad_run.py -q -x -p no:xdist"
red: the cases failed against the mutation (exit 1)
```
