# Inspection: 1798223819-the-ruleset-table-leaves-out-broad-gate

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new case fails with both documents as the base holds them | `trail/phases/phase-1.md:7` | in a clone at the audited commit: `bin/agentic red --from 38cd6d826 --tests "bin/test tests/text/test_a_declaring_repository_takes_no_broad_run.py -q -k name_each -p no:xdist" docs/releasing/branch-and-release.md docs/releasing/release-checklist.md` | holds: red, exit 1 at the base and exit 0 at HEAD; the failing line is the table's `main` row, which gave `lint`, `release` |
| The case fails with the checklist's old sentence alone put back | `trail/phases/phase-1.md:7` | in the same clone: `bin/agentic mutate docs/releasing/release-checklist.md` with the `--replace` pair and the `--tests` of the phase record | holds: red, exit 1; the failing line names the checklist's sentence |
| Each ruleset on GitHub requires the three checks | `gaps.md:10` | the `closure:` command of `gaps.md` item 1 | holds: exit 0; a read of each ruleset gives `lint`, `release`, `broad gate`, in the table's order |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Both rows of the table list the three checks | `docs/releasing/branch-and-release.md:302` and `docs/releasing/branch-and-release.md:303` | holds |
| Every other place that lists the required checks agrees with them | `docs/releasing/release-checklist.md:15`, rewritten by the diff; `docs/releasing/branch-and-release.md:310`, `CONTRIBUTING.md:175` and `.github/workflows/test.yml:394`, unchanged. Found by searches for `lint`, `ruleset`, `required checks` and joined wordings of the names, a sample | holds: the first two name the three checks, and the other two say only that the rulesets require `broad gate` |
| The release note, `changelog.md` | both documents at the base and at HEAD, and both rulesets on GitHub | holds |

## Notes

No note.

```aicd
target: 91150f7af569b8f31c983cd7f3f9251e80f655cd against 38cd6d8263920b464e34ca2dbb844cac8091100a
Verdict: cleared
```
