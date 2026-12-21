# Phase 1: 1797839224-config-shows-each-keys-choices

## What this phase found

The frame held at HEAD for every row this phase builds. Each `chosen` row and handover was built as stated, and no statement of `routing.md` or of a frame line was contradicted.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*, each read by the proofer against the tree:

- **How `lib/config.py` holds the names.** A tuple `KEYS` of the sixteen keys of `templates/setup/config.md` *Each key's choices*, built from one constant per key. The module already held five (`MODE_KEY`, `REFERENCE_KEY`, `POLICY_KEY`, `PACT_KEY`, `SIGNERS_KEY`) and gains eleven. The exception is `UnnamedKey`, raised by `check_key` and naming the key. The variable is `AGENTIC_SUITE_CHECKS_CONFIG_KEYS`, named once as `CHECK_KEYS_VARIABLE`, read by `check_key` and set by `tests/conftest.py` after it loads `lib/config.py`. No program catches the exception, and the cases read only that it raises and names the key.
- **Whether each reader's key constant is taken from `lib/config.py`.** Each reader keeps its own constant (`KEY` in `lib/file_length.py`, `lib/small_change.py`, `lib/rerun_wait.py` and `lib/broad_gate_check.py`, and the others of `frame/design.md` *Grounding* G2). `check_key` holds the spelling. Seen red that it does, by breaking the spelling of four of them (below).
- **How the read of `agentory/parity.json` stays outside the check.** `config_value` is `check_key` then `_string_value`, and `baseline_commit` calls `_string_value` directly, so its result is what it was.
- **The wording and the order of each row's cells.** Read from the section each row cites. The `Section` cell of `Pact` and `Pact signers` holds `*Pact*`, and of `Document token ceiling` and `Policy root` holds `*The fold's values*`, which are the headings the sections have.
- **Reader of the file in the case.** `tests/text/test_the_settings_have_a_front_door.py` reads the table through `lib/tables.py#gfm_table` with the header of H1 and each `Key` cell through one code-span pattern.

Gaps of the frame filled, each read by the proofer:

- `lib/file_length.py` and `lib/small_change.py` needed a function of `lib/config.py` to pick their key's values through. It is `member_values(pairs, key)`: `check_key` and then the list of values of every member named `key` in file order, `[]` for no file. Each module's `declared` calls it in place of its own list comprehension.
- `declared_value` calls `check_key` before it reads the file, in addition to the call `config_value` makes. Without it a refused file returns its refusal before any key is looked at, and a reader that asks for an unnamed key escapes the check in a case that writes a bad file. The case holds it.
- The cases of G7 asked for `"A switch"` and `"Ledger frozen from"`. `tests/lib/test_config.py` now asks for `Pull request inspection mark` and `Rerun wait`, keys the table names.
- The section *Reference specs* lost the table whose last row said that an absent or empty key, and no records root at either place, read the default. The row of the table states the default, and one sentence put back in the section keeps "no records root at either place", which the row does not state.

Departure from the frame: none.

Census of the places that state the list of keys: `git grep -n -F` of `Fast checks`, `Rerun wait` and `Pact signers` over `tests`, `lib`, `skills` and `docs` prints the skill's table, the cases `## Removes` names and the template, and no place that lists keys and stands outside the frame. The search is a sample, since a list that spells the keys another way is outside it.

Seen red, the case "the table and the keys the code names differ in no name" of `tests/text/test_the_settings_have_a_front_door.py`, with a row deleted and with a name added to `KEYS`:

```
bin/agentic mutate templates/setup/config.md --replace "<the row of Rerun wait>" "" --tests "bin/test tests/text/test_the_settings_have_a_front_door.py -x -q -p no:xdist -k differ_in_no_name"
E       AssertionError: no row names ['Rerun wait']
bin/agentic mutate lib/config.py --replace "    TEST_RUNNER_KEY,\n)" "    TEST_RUNNER_KEY,\n    \"Extra key\",\n)" --tests "bin/test tests/text/test_the_settings_have_a_front_door.py -x -q -p no:xdist -k differ_in_no_name"
E       AssertionError: no row names ['Extra key']
```

Mutation claim over `lib/config.py`, one batch of eight mutants, run with `--tests "bin/test tests/text/test_the_settings_have_a_front_door.py tests/lib/test_config.py -x -q -p no:xdist"`. The mutants were: `check_key`'s condition made `False and …` (mutant 1) and made to act whatever the variable holds (2); `check_key` removed from `config_value` (3), from `member_values` (4) and from `declared_value` (5); `FAST_CHECKS_KEY` (6) and `TEST_RUNNER_KEY` (7) removed from `KEYS`; `baseline_commit` made to call `config_value` (8). Mutant 8 breaks the seam to `agentory/parity.json`.

```
agentic mutate lib/config.py --replace <8 pairs> --tests "bin/test tests/text/test_the_settings_have_a_front_door.py tests/lib/test_config.py -x -q -p no:xdist"
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (27.8s)
```

Seam claim: the reader modules that pass their key to `lib/config.py` were broken at the spelling of their own `KEY` constant, `File length` and `Small change` through `member_values`, `Rerun wait` and `Test runner` through `declared_value`. For each, one `agentic mutate` call replaced `KEY = "<key>"` with `KEY = "<key> x"` under `bin/test tests/lib/<its cases>.py -x -q -p no:xdist`. Each ended `red: the cases failed against the mutation`, the first of them with `UnnamedKey` raised at `lib/config.py#check_key` for `File length x`, which I read. The cases that failed stand as they were, and no case was added for a seam.

Cases shown red: "a key the code does not name reads as it did outside the suite" of `tests/lib/test_config.py` (scenario 11) by mutant 2, and "a read of a key the code does not name raises naming it" of `tests/text/test_the_settings_have_a_front_door.py` by mutants 1, 3, 4 and 5, each of which removes the guard the case names.

Suites, each `executed` at `23fb92f05`:

```
bin/test tests/text/test_the_settings_have_a_front_door.py tests/lib/test_config.py -q
115 passed
bin/test <the 41 test files that name config.md, lib/config.py, lib/file_length.py, lib/small_change.py, config_value, declared_value or config_pairs> tests/test_conftest.py tests/test_censuses.py -q
3469 passed, 25 skipped, 1 warning
bin/test <test files of the readers of a key: release_mark, broad_gate_check, broad_gate, chain_check, fold_check, gate_key, pact_check, pr_body, agentic, small_change> -q
1448 passed
bin/agentic rules --check
agentic rules: all 235 check lines in 83 rule files hold.
```

The `Fast checks` command, run once over the tree before the closing commit, in its four parts: `uvx ruff check .` exit 0, `uvx ruff format --check .` exit 0, `bin/agentic layout --check tests` exit 0 and `bin/agentic rules --check` exit 0. The suite is `unverified` and the broad gate is the orchestrator's (contract rule 2). `tests/conftest.py` is imported by every test file, so the second command above ran the files that name a changed path and not every file of the suite.
