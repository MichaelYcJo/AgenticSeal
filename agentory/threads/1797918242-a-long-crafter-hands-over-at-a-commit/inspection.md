# Inspection: 1797918242-a-long-crafter-hands-over-at-a-commit

This run audits what came after the block naming 5077b8959: that block's reason, the owner's answer to its question, and the branch's own commits 947da8d5f, c2294aeb9, c41ec6efd, 0cc84afa1 and 8c6ec566b. It also reads the two merges of the base, d487a7b33 and 8a1ef936c. No commit since that block touches `trail/rounds/`. In the commands below, `<clone>` is the inspector's own clone at 8c6ec566b under its scratch directory, with the worktree's `.venv` copied in. `<scratch>` is that scratch directory, `<probe>` is `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py`, and `<cases>` is `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py`. `git -C <clone> status --porcelain` printed nothing before the first run and nothing after the last.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The earlier block's reason: with the calls-left condition removed, a case now fails | `trail/phases/phase-1.md` *The hand-back's two conditions, after the inspection*; the earlier block's `Verdict:` | `agentic mutate <probe> --replace ' and i + 1 < len(a["calls"])' '' --tests "<clone>/.venv/bin/python -m pytest <cases> -q -p no:xdist -p no:cacheprovider" --cwd <clone> --out <scratch>/mutants` | holds: red. Only `test_refuses_a_hand_back_at_the_last_call` fails, where the row should start `\| 250 \| 0 (0) \| [] \|` |
| With the still-above-the-threshold condition removed, a case fails | `trail/phases/phase-1.md` *The hand-back's two conditions, after the inspection* | the same batch with `--replace 'if due and eff > t * 1000 and' 'if due and'` | holds: red. Only `test_refuses_a_hand_back_once_the_context_fell_under_the_threshold` fails, on the F6 row at 250 |
| The probe's cases pass at HEAD | c2294aeb9, 0cc84afa1 | `<clone>/.venv/bin/python -m pytest <cases> -q -p no:xdist -p no:cacheprovider` | holds: 15 passed |
| The rename of `_run` to `_handover_probe` clears the layout check | 0cc84afa1 | `bin/agentic layout --check tests` in `<clone>` | holds: exit 0, 230 files read, 0 refused. With `<cases>` restored from c2294aeb9 in `<clone>`, the same check exits 1: `_run is defined byte-identically` in `<cases>` and `tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py` |
| No close is left for the inspector to confirm, and the merges of the base changed no path in their resolutions | `trail/rounds/round-2.md`, the merges d487a7b33 and 8a1ef936c | `python3 skills/code-review/scripts/chain_check.py --baseline 4f2479e40 --root <root> --inspecting`; `git -C <root> diff-tree --cc --name-only <merge>` for each merge | holds: the check exits 0, names no confirmation owed and reads the inspection as behind HEAD at c2294aeb9. Each `diff-tree --cc` prints the merge's id and no path |
| c2294aeb9 and 0cc84afa1, a fix no round read, hold under the two judged clauses of `skills/implement/orchestration.md` *A small change* | `git -C <root> log --no-merges --name-only 5077b8959..HEAD ^4f2479e40` | the two mutants above, and the layout check with and without the rename | holds: both commits touch only `<cases>` and the phase record. The added cases fail with the conditions they name taken out, and the layout check refuses `<cases>` with the rename undone. Neither commit alters a format another program reads |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Asked* 1 and 2, and *Done when* 2: the hook, the hand-back's list and the orchestrator's step | the owner's answer below the earlier block, "end at the measure"; `frame/questions.md` Q1 *Status*; the diff | holds: the owner answered that Done when 2 is not built. The diff builds none of the three, and the document and `changelog.md` say so |
| *Done when* 1, *Asked* 3, the threshold's measure and *Done when* 3 | the earlier run's rows; `git -C <root> diff 5077b8959..HEAD` over the document, `<probe>` and `changelog.md` | holds: no commit since the earlier block changes the document, `<probe>` or `changelog.md` |
| The sentences c2294aeb9 and 0cc84afa1 add, the docstrings of the two new cases and of `_handover_probe` | `<probe>`:156-186 at HEAD | holds: the last-call case gives its only commit at the crafter's last call. The fell-under case passes 250 k once and stays at 240 k with no compaction. `_handover_probe` runs the probe with its arguments |
| `changelog.md` against HEAD and the owner's answer | `changelog.md`, unchanged since 5077b8959 | holds: "no hook, hand-back list or orchestrator step was added" is what the owner answered |

No note.

```aicd
target: 5077b89597d953c6bc41c29e3ee4de75ac715752 against ac4fb2c6dc2b13fbf6e1301237b0081a417cf085
Verdict: withheld reason: the crafter's phase 1 mutation claim (trail/phases/phase-1.md, Mutation claim) that the mutant of "the hand-back with calls left" is red does not hold: with `and i + 1 < len(a["calls"])` removed from docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py:180, every case of tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py passes, so the Method's "No hand-back falls at a crafter's last call." has no case; and the question for the owner, which HEAD and the issue body cannot decide: is Done when 2 (the hook, the hand-back's list and the orchestrator's step) built anyway, though the measure finds the hand-back at 250,000 tokens saves 2.9 % of the crafters' context summed and costs 1.2 % more priced tokens, or does the work end at the measure?
```

Answered 2026-12-22 by the owner: end at the measure. Done when 2, the hook, the hand-back's list and the orchestrator's step, is not built, since at 250,000 tokens the hand-back saves 2.9 % of the crafters' context summed and costs 1.2 % more priced tokens.

```aicd
target: 8c6ec566b3c8d362010ef04c1b15665b3222d83f against 4f2479e4034f5a66fe485655f57ba5105def1fa6
Verdict: cleared
```
