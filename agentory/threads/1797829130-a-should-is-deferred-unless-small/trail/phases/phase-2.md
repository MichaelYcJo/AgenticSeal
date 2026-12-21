# Phase 2: 1797829130-a-should-is-deferred-unless-small

## What this phase found

The probe is recovered from the framer's copy of the blob `6f42a5cc3` and its case file from `3baf6c405`, which stood in the framer's scratch directory, so the blobs were not read again. Taken out: the join of judgments, `CLASSES` and the `judged` column. Added, as H1 states: `--since` and `--until`, the printed share of non-first rounds that are `should fix`, and the `regression:` lines in all and for each work item. The case file keeps the cases of S1 to S3, and S4 to S6 are written for the new interface.

The run on the real path, H1's command over this work item's worktree and Owlery's clone at the default window, exited 0 and printed 63 rounds over 31 work items here, 21 of 32 after a first (66 %), and 295 over 112 in Owlery, 93 of 184 (51 %), none unread: G7's figures. It counts 6 and 66 `regression:` lines of any severity, of which 5 and 52 are `should` findings, the 57 of #2068. The record states them.

A choice the frame left: the printed `regression:` count is over every severity, since H1 says "the findings that carry a `regression:` line"; the issue's 57 is the `should` subset, so the record gives both.

Narrow set: `bin/test tests/docs/test_2026_12_21_were_the_should_rounds_worth_their_cost_probe.py -q -p no:xdist` printed `20 passed`; `bin/test tests/text tests/behaviour -q` printed `2336 passed, 26 skipped`; `bin/agentic layout --check tests` printed `0 refused`. The `Fast checks` command exited 0.

Seen red, by `agentic mutate` over the probe, six mutants; five went red and a sixth, on a printed label that no fact depends on, was left alive. The mutant that took the first-round filter out of the share survived the first batch, and the case was then made to compute the count from `rounds.tsv`:

```
agentic mutate docs/experiments/2026-12-21-were-the-should-rounds-worth-their-cost/probe.py --replace 'after = [r for r in mine if r[3] != "first"]' 'after = mine' --tests "bin/test tests/docs/test_2026_12_21_were_the_should_rounds_worth_their_cost_probe.py -x -p no:xdist" --out <scratch>/m6
======================== 1 failed, 12 passed in 15.79s =========================
```

## What the repair of the withheld inspection found

The repair of the inspection at `cb83dd366`, which asks no close block, deleted the sentence naming a verifying round as the run's last from the paragraph opening **Where the signal is one mechanism**. It restated the rule in `docs/running/the-run.md`, in operation 2's `to` of `frame/design.md`, and in both READMEs, and added the bullet **A finding that shows the issue or the frame unmet** to the paragraph of the rule, judged against `agents/inspector.md`'s ground (a). `README.md` states it in other words than `docs/running/the-run.md`, because `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused a copy of 37 words. The case `test_a_should_is_deferred_unless_its_fix_is_small` pins the bullet and the three restated sentences by presence.

Seen red, by `agentic mutate` with four mutants of the bullet and the default's first sentence, then one each of `docs/running/the-run.md`, `README.md` and `README.ko.md`:

```
agentic mutate skills/code-review/orchestration.md --replace "is not deferred, since the inspector" "is deferred, since the inspector" --replace ... --tests "bin/test tests/text/test_review_axes.py -x -k should_is_deferred -p no:xdist" --out <scratch>/m7
agentic mutate: 4 mutants, 3 red, 1 SURVIVED, 0 with no verdict (0.9s)
```

The survivor changes the bullet's bold label, which no fact depends on. The three mutants of the restated sentence each ended `1 failed, 39 deselected`.
