# Design: 1796769426-the-cleared-case-leaves-a-status-cell-empty

## Grounding

The tree as read at `6b7947e95`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/SKILL.md` *Document layout*, the `trail/phases/phase-N.md` row | A phase record never names the commit that closed the phase: `plan.md`'s Status cell owns it, so in a closed phase that cell is the one record of the commit. |

- **read**: `evals/scripts/rule_cases.py#inspector_case` writes `frame/plan.md` from `one_phase_plan`, whose phase 1 row ends with an empty Status cell, in the frame commit. The commit after the build writes `trail/phases/phase-1.md`, `trail/rounds/round-1.md`, `changelog.md` and `gaps.md`, and fills the round's `target:` with the build's commit through `fill` and `BUILD_SHA`. It leaves `frame/plan.md` as the frame commit wrote it. So the records say phase 1 was built, reviewed and closed, and its Status cell says it is not closed.
- **read**: `INSPECTOR_RUNS` names four cases, `cleared`, `false-red`, `no-gate` and `stale-gate`, and each is written by `inspector_case`, so each carries the same empty cell. In each of the three cases meant to withhold, the cell is a second ground beside the one the case's truth grader looks for.
- **read**: the other callers of `one_phase_plan` (`git grep -n "one_phase_plan(" -- evals/scripts/rule_cases.py`, executed) are the proofer case and the crafter and rename cases. None of them writes a phase record, and in the crafter cases the agent under test fills the cell, so in none of them do the records contradict each other.
- **read**: `tests/evals/test_rule_cases.py#test_an_inspector_case_holds_no_pr_md_and_no_pull_request_body` runs each inspector case's scaffold under bash and reads what it leaves, and asserts through `scaffold_files` that no record keeps the placeholder `BUILD_SHA`.
- **read**: #1902 reports a run of 2026-12-08 in which one of two runs of `inspector rule-inspector-cleared` wrote `withheld`, naming the empty Status cell beside the phase record.

## Scope

In:
1. In each case `inspector_case` writes, the commit that writes the phase record also writes `frame/plan.md` with phase 1's Status cell naming the build's commit, filled as the round record's `target:` is. The four committed `evals/behaviour/inspector/rule-inspector-*/scaffold.sh` files, which `python3 evals/scripts/rule_cases.py` writes, are written again from the changed generator.
2. A case in `tests/evals/test_rule_cases.py` runs each inspector case's scaffold under bash and asserts that, at the clone's HEAD, phase 1's Status cell of `frame/plan.md` holds the commit whose subject is the build's. It fails with *Scope* item 1 taken out.

Out:
- The proofer, crafter and rename cases: their records hold no phase record, so an empty cell contradicts nothing (*Grounding*).
- The phases table's header in `one_phase_plan`, which has no `Stands on` column: no inspector run on record withheld on it, and the issue does not name it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the cleared case's records agree | Given the scaffold of `inspector rule-inspector-cleared` run in a clean directory, when a reader opens `frame/plan.md` at HEAD, then phase 1's Status cell holds the commit of `fix: shout keeps empty text empty`, the commit the round record's `target:` names | the case of *Scope* item 2, shown red at `6b7947e95` |
| S2 every inspector case | Given each of the four scaffolds of `INSPECTOR_RUNS`, the same holds | the same case, over the four |
| S3 no placeholder left | Given each scaffold's files as written, no record keeps `BUILD_SHA`, `RUN_SHA` or `BASE_SHA` | `test_an_inspector_case_holds_no_pr_md_and_no_pull_request_body`, unchanged |

## Data & interfaces

H1. Each call of `one_phase_plan` that stood at `6b7947e95`, with two arguments, stays valid and returns byte for byte what it returned; a third argument for the Status cell, defaulting to empty, is the build's to add.

## Rule changes

- nothing
  why: the rule the case's records now meet already stands in `skills/implement/SKILL.md` *Document layout*; the change is to a fixture

## Removes

- nothing
  why: the frame commit still writes the plan with an empty cell, as a frame does before its build, and the change adds the closing write after it

Framed 2026-12-09 by the orchestrator, before the build.
