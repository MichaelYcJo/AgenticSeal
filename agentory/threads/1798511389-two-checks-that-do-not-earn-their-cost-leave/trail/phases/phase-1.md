# Phase 1: 1798511389-two-checks-that-do-not-earn-their-cost-leave

## What this phase found

**Gap of the frame, filled: H1's item counts and the census case.** A rebuilt module's new file assigns `test_census`, which the old files may lack, so the two counts H1 asks to be equal would differ for a pure move. `CONTRIBUTING.md` *The test layout* now says the census case is left out of both, as the removed move check left it out. A contributor who rebuilds a module reads it, and so does the reviewer of that change.

**Departure: the sentence on a failing case could not stay as it was.** `frame/design.md` H1 keeps what the section says of where a table's mutants sit. The sentence on a failing case in a file that declares no `TARGET` took the case from the move check's printed line and the definitions from the move check's reading of names. It now speaks of a changed case and of each definition the case reads that the change added or altered.

**Departure: R1's search prints two rewritten statements.** `frame/design.md` *Statements of a rewritten fact* and #2204's third *Done when* expect only the rows marked `stands`. The two statements of `CONTRIBUTING.md` *The test layout* marked `rewritten` still name the mutation table, as H1 requires, so the search prints them in their new words. Neither names the move check.

**The choice left to the build** (`frame/plan.md` *Alternatives considered*, the last row). The imports and constants that lost their last user left, those `ruff check` names and `CONFTEST_MODULE`, which it does not name. `Unreadable` lost its last user too and left. The docstring of `token_thirds` no longer says it is the one site in the module that converts a derived number, since no check holds that now.

**Scenarios.**

- S1: `bin/agentic layout --check tests` and `bin/agentic layout --pairs` were run in a clone at `8c10d7e6f` and at `0edf81826`, and `diff` of each pair of outputs printed nothing, the file counts included.
- S2: `bin/agentic layout --moved HEAD --from a --to b` printed the usage and `error: one of the arguments --check --pairs is required`, exit 2, and `git worktree list` showed the one worktree.
- S3: the two named cases are unchanged and passed. With the guard taken out the second is seen red:

```
agentic mutate skills/verify/scripts/session_cost.py --replace "means.append(round(mean) if math.isfinite(mean) else 0)" "means.append(round(mean))" --tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist -k 'test_a_sum_of_entered_values_does_not_end_the_report'" --out <scratch>/mutants-session_cost
1 failed, 269 deselected in 0.46s
```

- S4: read in `CONTRIBUTING.md` *The test layout*.

**The seams.** The removed cases also held the guard of each conversion, so the other guards were broken too: the `except OverflowError` of `count` (mutant 1, seen red by `test_a_nan_token_count_does_not_end_the_report`), the finiteness test and the `try` around the two ends of the context line taken out together (mutant 2), and the `except OverflowError` around the mean in `token_thirds` (mutant 3). Mutants 2 and 3 are seen red by `test_a_sum_of_entered_values_does_not_end_the_report`. Run at `0edf81826`:

```
agentic mutate skills/verify/scripts/session_cost.py --replace "finite = math.isfinite(value)
    except OverflowError:" "finite = math.isfinite(value)
    except ZeroDivisionError:" --replace "ends.append(round(end) if math.isfinite(end) else 0)
        except (OverflowError, ValueError):" "ends.append(round(end))
        except ZeroDivisionError:" --replace "mean = sum(part) / len(part)
        except OverflowError:" "mean = sum(part) / len(part)
        except ZeroDivisionError:" --tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist" --out <scratch>/mutants-guards
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (20.7s)
```

**The phase's suites.** `bin/test tests/skills/test_session_cost.py tests/skills/test_test_layout.py tests/skills/test_agentic.py tests/behaviour tests/text tests/test_censuses.py -q` at `0edf81826` gave 3424 passed, 32 skipped and 1 failed. The failure was `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for the work item's `gaps.md`. With `gaps.md` written, `bin/test tests/behaviour/test_chain_hooks_hardening.py -q` gave 27 passed.

**The account of the search.** The facts: the move check and its options, its functions and its cases, the analyser, its names and its cases, and the statements of R1 and R2.

```
git grep -n -e '--moved' -e 'move check' -e 'mutation table' -e '_moved_main' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E 'enumerated from the module|enumerates the sites|[Ee]very site in|A list of names goes|SITE_KINDS|GUARD_SHAPES|conversion to an int' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -e 'layout --moved' -e '--moved' -e 'move check' -e 'Test_moved' -e '_moved_main' -e '이동 검사' -e 'moved: count' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E 'layout\b.*(worktree|base)|worktree.*\blayout\b|agentic-layout-moved|test_layout\.py#' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E 'AST analyser|analyser|test_every_int_conversion|carries_a_guard|INT_PROTOCOL|unguarded (conversion|site)|converts? a (derived )?number|#classify\b' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'derived number|derived value|token_thirds|Unreadable\b.*layout|layout.*git worktree|--from <old|--to <new' -- . ':!agentory/threads' ':!docs/experiments'
```

- `tests/skills/test_gate_base.py`: `Test_moved_line` is of the gate's line on a moved base.
- `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py`: names a case that stays, and its reason still holds.
- `tests/skills/test_session_cost.py`: the module docstring names a file of an earlier phase as history, and its cases and docstrings on `token_thirds` describe behaviour that stands.
- `skills/verify/scripts/session_cost.py`: the other lines on `token_thirds` describe behaviour that stands.

Cases that drive another program: none in `tests/skills/test_session_cost.py` (cases and a docstring section removed) and `tests/skills/test_test_layout.py` (cases removed, and one parameter row of a case that calls `main` over a replaced git reading).
