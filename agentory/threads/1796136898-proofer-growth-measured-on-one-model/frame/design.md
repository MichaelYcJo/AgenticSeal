# Design: the proofer's growth over two releases, measured on one model

## Grounding

The tree as read at `9d40d9f46`.

| Policy clause | What it fixes for this work |
|---|---|
| `evals/README.md` *The behaviour suite — `behaviour/<agent>/`* | The suite is run through `noninferiority.py run`, never through `claude plugin eval` directly, and two sides compare only over one suite. So the model goes in as an option of `run`, and both sides take the suite at this branch's HEAD (*Scope* items 1 and 2) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A preload's growth is kept only where a measured run paid for it, which is the question the comparison answers for #1748 (*Scope* item 3) |

- **G1** (read, every `evals/behaviour/proofer/*/case.yaml`). Each case sets `model: "claude-opus-5-5"` under `execution:`.
- **G2** (read, `evals/scripts/noninferiority.py#run_side`). The command `run` builds for `claude plugin eval` holds no `--model`, and `run` takes no option that names one.
- **G3** (executed, `claude plugin eval --help`). The eval takes `--model <model>`, "Override model for all cases".
- **G4** (executed, `git tag -l v0.44.0 v0.45.0`). Both tags exist.

## Scope

In:

1. `noninferiority.py run --model <model>` hands `--model <model>` to `claude plugin eval`. Without the option `run` hands no model, and each case runs on the model its `case.yaml` sets, as today (S1, S2).
2. The proofer's cases run on two sides, the plugin tree at `v0.44.0` and at `v0.45.0`, each with the suite at this branch's HEAD, `--model claude-sonnet-5-5`, `--runs 2` and `--max-cost-usd 45`, the owner's answers in the issue body. Each side's JSON and the `compare` record stand under this work item's `evals/` (S3).
3. The comparison is posted to #1464 with the cases, the run counts and the model. Where spend rose and no grader improved, an issue names the sections of the proofer's preload the growth came from, for #1748 (S4).

Out:

- Recording the model in the side's JSON, or refusing in `compare` a pair run on two models. Each run's `modelUsage` already names the model it ran on, and no other program reads a new field yet (*Alternatives considered*).
- Trimming any definition, which is #1748's.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given `run --model M`, when it calls the eval, then the command holds `--model M` | `tests/evals/test_noninferiority.py` *Test_run_side* |
| S2 | Given `run` with no `--model`, when it calls the eval, then the command holds no `--model` | `tests/evals/test_noninferiority.py` *Test_run_side* |
| S3 | Given the two sides, when `compare` runs, then its record holds spend, tokens read and every grader of both sides over one suite | the record under `evals/`, and each run's `modelUsage` naming Sonnet 5.5 |
| S4 | Given the record, when the comparison is posted, then #1464 holds it with the cases, the run counts and the model, and an issue names the sections where spend rose with no grader gain | the comment's and the issue's links in `gaps.md` |

## Data & interfaces

No handover: the option is read by `run` alone, and the records are read by #1748's frame as committed files.

## Rule changes

- nothing
  why: the option adds a way to run the suite that no rule of the policy root states, and `evals/README.md` is not a policy document.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | the change adds an option and removes no copy, reader or rule |

Framed 2026-12-01 by the session, before the build.
