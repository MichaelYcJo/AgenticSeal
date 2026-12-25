# Review round 2: 1798200842-a-mutant-runs-on-after-its-first-red-case

```aicd
target: f49e55f993830d59b977316e279ca4e5caa01ea8, fixes 85f66626e..f49e55f99
```

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the docstring of `shell_operators` states the blank space rule at `skills/verify/scripts/mutation_check.py:321`, and the comment that held it is gone. The rule agrees with the `strip` call below it. Round 1's docstring search now prints the rule, and the `git grep` of its evidence prints, beside it, the comment in `tests/skills/test_mutation_check.py` that explains a parameter and an unrelated line of `session_cost.py`. H5 counts three added facts and names them, as the docstrings hold them. The new case fails with the rule taken out.

```aicd
confirms: round-1#2
```
What holds: `agents/inspector.md:109` gives the break made through the `Edit` tool "the same flag", which the sentences before it name as the runner's flag that stops at the first failing case. H4 says the same. The case that pins the phrase fails with the clause taken out.

What matched: the change does what the issue asks, now in the two cases round 1 excepted: a fact that left the command's file, and an inspector's break the command cannot write. The other cases of round 1 stand on text the fix diff does not touch. Read.

What matched: what worked before still works. The fix diff changes one docstring, one comment, one sentence of a definition and the cases, and no statement the script runs. Read.

What matched: the tests protect the change. The fix diff touches no seam. The two texts it writes were each taken out, and a case failed on each (`## Probes`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck: unverified | `gaps.md` row 1 | the orchestrator, from the CI run at the target |

## Probes

| Command | Result |
|---|---|
| round 1's docstring search over `skills/verify/scripts/mutation_*.py`, run again | prints the blank space rule in the docstring of `shell_operators` |
| `bin/agentic mutate skills/verify/scripts/mutation_check.py`, the rule taken out of the docstring, `--tests "bin/test tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py -x -q -k docstring -p no:xdist"` | red at `test_shell_operators_docstring_says_what_blank_space_at_the_ends_does` |
| `bin/agentic mutate agents/inspector.md`, "with the same flag" taken out, `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -k step_3 -p no:xdist"` | red at `test_step_3_reruns_the_claims_of_one_file_and_cases_in_one_call` |
