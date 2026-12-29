# Design: two checks that do not earn their cost leave

The tree as read at `8c10d7e6f`.

## Scope

1. **The analyser of the session-cost tests leaves `tests/skills/test_session_cost.py`.** The units and the cases that go are the first two rows of `## Removes`. A unit, constant or import that a remaining case still uses stays, `HUGE_INT` and `TOP_FLOAT` among them.
2. **The docstring of `skills/verify/scripts/session_cost.py#token_thirds` states what holds after the removal**: why a sum of accepted counts is guarded there, and that a conversion added elsewhere needs its own guard, which no check finds. It names no enumeration.
3. **The rule of `docs/running/measuring-a-run.md` on two in-range values is rewritten**, as `## Rule changes` gives it.
4. **`agentic layout` loses `--moved`, `--from` and `--to`**, with each unit of `skills/verify/scripts/test_layout.py` that only the move check reaches, the part of the module's docstring on it, and the imports that lose their last user. `--check` and `--pairs` give what they gave.
5. **The cases of the move check leave `tests/skills/test_test_layout.py`**: the class `Test_moved`, the cases and parameter rows of `Test_main` that pass `--moved` or `--to`, and the constants, helpers and fixture only they use.
6. **`CONTRIBUTING.md` *The test layout* asks for no move check.** The first part of a rebuilt module's record says H1.
7. **Both rows leave `agentory/follow-up.md`**, the one on `agentic layout --moved` and the one on the analyser.
8. **`changelog.md` holds one `### Removed` entry for the command a user can type.** The analyser is a test of this repository, so its removal is one sentence of the same fragment.

Out: the other rows of `agentory/follow-up.md`, which #2205 and #2206 hold; and any new check in place of either one, since the owner decided on the removal with its loss stated in #2204.

### Cases left out

The frame leaves out no case the issue's words cover: what the removal loses is stated in #2204 *Decided* and in S3 and S4.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the other modes stay | Given this repository, when `agentic layout --check tests` or `agentic layout --pairs` runs, then it prints and exits as at `8c10d7e6f` | the cases of `Test_main`, `Test_check` and `Test_pairs` that stay; one run of each mode at the base and at HEAD, compared on every line but the counts of files the change altered |
| S2 a removed option is refused | Given a shell, when `agentic layout --moved HEAD --from a --to b` runs, then argparse prints its usage and exits 2, and nothing is checked out | one run at HEAD |
| S3 numbers out of range still end no report | Given a transcript with a NaN, an infinity, an integer with no float, or counts whose sum is one, when `agentic cost` reads it, then the report and `--json` exit 0 | `tests/skills/test_session_cost.py#test_a_nan_token_count_does_not_end_the_report` and `#test_a_sum_of_entered_values_does_not_end_the_report`, which stay unchanged. The guard at `token_thirds` taken out turns the second red, by one `agentic mutate` call |
| S4 a contributor moves tests | Given a group of modules rebuilt together whose cases were only moved, when the contributor writes the record, then the record carries H1's count and no mutation table | a read of `CONTRIBUTING.md` *The test layout* |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The first part of a rebuilt module's record: the mutation table of each module of a group, the modules rebuilt together, where one of them is written anew, or has a case added, cut, merged or changed beyond its place, its name or the class around it. For a group whose cases were only moved, in its place, the number of items pytest collects from the old files before and from the new files after, the census case left out of both, which are equal, with the command that printed each. An old file that keeps cases for a later group is counted both before and after. That a moved case is unchanged is the review's to read. Where a table's mutants sit, how they run and when the old files' column runs stays, but for the sentence on a case in a file with no `TARGET`: it speaks of a changed case and of the definitions the case reads that the change added or altered | the contributor who rebuilds a module, and the reviewer of that change |

## Rule changes

| Rule | Document |
|---|---|
| A value that the meter computes from accepted counts is guarded where it is converted or divided, and a case runs the report on such values; no check finds a conversion added without a guard | `docs/running/measuring-a-run.md`, *What a measurement must survive, and what it must not invent* |

## Statements of a rewritten fact

### R1 the move check

*Scope* items 4 to 7 change it.

```
git grep -n -e '--moved' -e 'move check' -e 'mutation table' -e '_moved_main' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `CONTRIBUTING.md`, *The test layout*, "cut only where the mutation table shows" | stands: a cut case still needs the table |
| `CONTRIBUTING.md`, *The test layout*, "each kind where the mutation table shows the sample kills" | stands: it is of a rewritten module |
| `CONTRIBUTING.md`, *The test layout*, "A rebuilt module's record carries its move check or its mutation table" | rewritten |
| `CONTRIBUTING.md`, *The test layout*, "the move check, `bin/agentic layout --moved <base>" | rewritten |
| `agentory/follow-up.md`, *Schedulable items with nowhere else to go*, "Whether `agentic layout --moved`" | removed, the fifth row of `## Removes` |
| `skills/verify/scripts/test_layout.py`, each line the search prints | removed, the third row of `## Removes` |
| `tests/skills/test_test_layout.py`, each line the search prints | removed, the fourth row of `## Removes` |
| `tests/skills/test_gate_pieces.py`, "so the cases here are the ones the mutation table of #1751's phase 2 asked" | stands: it is of a past work item's table |

### R2 how a conversion of a derived number is held

*Scope* items 1 to 3 and 7 change it.

```
git grep -n -E 'enumerated from the module|enumerates the sites|[Ee]very site in|A list of names goes|SITE_KINDS|GUARD_SHAPES|conversion to an int' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `docs/running/measuring-a-run.md`, *What a measurement must survive, and what it must not invent*, "Two in-range values can make one that is not" | rewritten |
| `skills/verify/scripts/session_cost.py`, the docstring of `token_thirds`, "The rule this site is one member of" and the paragraph after it | rewritten |
| `tests/skills/test_session_cost.py`, the module docstring from "The guard on a derived number:" to its end | removed, the first row of `## Removes` |
| `tests/skills/test_session_cost.py`, each other line the search prints | removed, the first and the second row of `## Removes` |
| `agentory/follow-up.md`, *Schedulable items with nowhere else to go*, "Whether the AST analyser" | removed, the fifth row of `## Removes` |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The analyser: its units, its constructed shapes and the part of the module docstring on it | `tests/skills/test_session_cost.py#SITE_KINDS` to `#GUARD_SHAPES` and `#PREAMBLE`, with `BENIGN`, `DERIVED` and `NON_FINITE` where no remaining case uses them | The owner decided it on 2026-12-29 in #2204. Review rounds found #175 before the analyser stood, and the one recorded refusal after it was of code that could not raise |
| The analyser's cases, `test_the_module_states_the_rule_and_the_two_shapes_it_misses` among them | `tests/skills/test_session_cost.py#Test_module`, each case that takes `module_text` or `namespace` or calls a unit of the row above | They hold the analyser or the sentence that names it. S3's cases hold the behaviour |
| The move check's units and its part of the docstring | `skills/verify/scripts/test_layout.py#moved`, `#_moved_main` and each unit only they reach | The owner decided it in #2204. H1 takes its place in `CONTRIBUTING.md` |
| The move check's cases and their world | `tests/skills/test_test_layout.py#Test_moved`, and the cases and rows of `#Test_main` that pass `--moved` or `--to` | They hold what the row above removes |
| Two rows that asked whether each check stays | `agentory/follow-up.md` *Schedulable items with nowhere else to go* | #2204 holds the answer |

Framed 2026-12-29 by the session, before the build.
