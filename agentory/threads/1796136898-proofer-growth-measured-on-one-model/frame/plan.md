# Implementation Plan: the proofer's growth over two releases, measured on one model

## Technical context

The tree as read at `9d40d9f46`.

`evals/scripts/noninferiority.py` *run_side* builds the eval's command (G2 of `frame/design.md`), and `tests/evals/test_noninferiority.py` *Test_run_side* replaces `call_eval` to read that command. The cases set their model in `case.yaml` (G1), and the eval's `--model` overrides it for every case (G3).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A `--model` option of `run` handed to the eval | none found: the option is the eval's own, sent only where given | chosen: the owner's model is kept with no change to the suite, so both sides and #1748's later sides run one suite |
| Edit every `case.yaml` to Sonnet 5.5 on a scratch commit and pass it as `--suite-rev` | the record names a suite commit no one else can open, and #1748 must rebuild the same scratch commit to compare against it | rejected |
| Change the cases' `model:` to Sonnet 5.5 in the tree | every later eval run of the repository moves to Sonnet, which the owner answered for this milestone's measurements only | rejected |
| Record the model in the side's JSON and refuse in `compare` a pair run on two models | adds a field another program reads, so the change stops being small, and each run's `modelUsage` already names its model | rejected for this work |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* item 1 | `uv run --no-project tests/run_tests.py tests/evals/test_noninferiority.py -q`; S1 and S2 by the cases of *Test_run_side* | 9ab722d10 |
| 2 | nothing | *Scope* items 2 and 3 | the two `run` sides and `compare` on the real path, taken by the orchestrator, each run's `modelUsage` read for the model; the comment on #1464 and the issue, by their links | <phase-2> |

## Overlap with the release

Milestone 138 also holds #1749 (the release table) and #1748 (the definitions' trim), neither branched at 2026-12-01. #1749 changes `.github/workflows/test.yml` and `.github/scripts/release_report.py`, which this work does not touch. #1748 reads this work's records and runs its sides with the option this work adds, so this work merges first.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1748 | #1748 reads `evals/` of this work item and runs `noninferiority.py run --model` | #1747 | the trim is judged against this comparison, as the milestone orders |

## Operational impact

None. No version moves here: this repository moves `plugin.json` in a release chore of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-01 | Which prefix the pull request's title takes: `feat:`. | The change gives `noninferiority.py run` an option a person running the suite now uses, which is something new to use; the measurement's records are the work item's own and decide no prefix. `perf:` came closest, the issue's prefix, but nothing in the change runs at less cost. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
