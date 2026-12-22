### Added

- **The context at which handing a long crafter's phase to a fresh crafter pays is measured, and the handover is not built (#2114).** `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md` holds the figures, the method and what they do not establish, with `probe.py` in the directory of the same name. The threshold is 250,000 tokens of context. At it, a hand-back at the next commit would have saved 2.9 % of the context summed over eight crafters and cost 1.2 % more in priced tokens, so no hook, hand-back list or orchestrator step was added.
