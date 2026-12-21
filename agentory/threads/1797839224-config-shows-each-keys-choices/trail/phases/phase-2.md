# Phase 2: 1797839224-config-shows-each-keys-choices

## What this phase found

The frame held at HEAD for every row this phase builds, and no statement of `routing.md` or of a frame line was contradicted. Departure from the frame: none.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*, each for the proofer to read against the tree:

- **The layout of step 1's output.** `skills/config/SKILL.md` step 1 has the session print every row of *Each key's choices* and leaves the layout to it, a table or a list. Where the file will not read, the step says to read the refusal in plain words and print each row with no current value.
- **Where the line stands, and its words.** In `skills/implement/bootstrap.md` the paragraph after step 3 now opens "The last message of the setup is one line: `/agentic:config` shows each key with its choices and changes it." In `templates/setup/agentory-README.md` and `agentory/README.md`, which `cmp` reads as one text, the line ends the opening's first paragraph, before the paragraph on where the root lives.
- **Each further place that pins the skill's key table or states the list of keys.** The census is `git grep -n -i -E "config skill's (key )?(table|row)|skill's (key )?table"` over the tree outside `agentory/threads`, which printed the two comments of `tests/behaviour/test_a_signer_declares_its_pact.py` that the build rewrote and nothing else, and `git grep -n -F "skills/config/SKILL.md"` over `tests`, whose other cases read sections of the skill that stay (*Before switching to shared*, the `Broad gate` refusal paragraph, the criterion's citation) and `Record language`, which step 1 still names. The search is a sample: a place that states the keys without naming the skill or its table is outside it.

Gap of the frame filled: `## Removes` moves the skill halves of the `Test runner` and `Fast checks` cases to the key's row in *Each key's choices*. The `Test runner` row, as phase 1 wrote it, held no writer, so the row gains "only a person writes a check's name, after confirming that the check runs the `Broad gate` command" (the words the skill's row held), and the case reads it there through a new helper `choices_row` of `tests/text/test_the_settings_have_a_front_door.py`. The `Fast checks` row already named its default.

Cases moved or narrowed as `## Removes` says: the two cases of `tests/behaviour/test_a_signer_declares_its_pact.py` read the pact keys' rows in the template's table and keep the template's bold lead; the two key cases of `tests/text/test_the_settings_have_a_front_door.py` read `choices_row`; `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py` is unchanged, since step 1 still spells `Record language`. Cases added, each in that file: the bootstrap's last-message sentence (scenario 8), step 1's sentences with the absence of a key table in the skill (scenarios 1 to 4), and the README's opening with the root's README equal to the template (scenario 9). Scenario 10 is `read`: no code writes the root's `README.md` after the setup, and step 1 opens the plugin's copy.

Seen red, each new or changed case with the sentence it pins deleted from the document, in one `agentic mutate` call over `skills/config/SKILL.md` and one call each over the others:

```
agentic mutate skills/config/SKILL.md --replace <5 pairs> --tests "bin/test tests/text/test_the_settings_have_a_front_door.py -x -q -p no:xdist -k step_one"
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (1.0s)
```

The five mutants removed the citation of *Each key's choices*, the sentence that names a member no row names, the sentence for a file that will not read, the sentence that prints every row, and the spelling of `Record language`. The three other calls, each over one file, ended on the failing case:

```
agentic mutate skills/implement/bootstrap.md --replace <the last-message sentence> "<its words without the lead>" --tests "... -k bootstrap"
FAILED tests/text/test_the_settings_have_a_front_door.py::test_the_bootstrap_names_the_way_back_to_its_own_questions
agentic mutate templates/setup/agentory-README.md --replace <the line> "" --tests "... -k readmes_opening"
FAILED tests/text/test_the_settings_have_a_front_door.py::test_the_readmes_opening_names_the_command_and_the_root_is_the_templates_text
agentic mutate templates/setup/config.md --replace "; only a person writes a check's name, after confirming that the check runs the `Broad gate` command |" " |" --tests "... -k test_runner"
FAILED tests/text/test_the_settings_have_a_front_door.py::test_the_test_runner_key_is_stated_with_its_default_its_writer_and_its_costs
agentic mutate templates/setup/config.md --replace "none: a builder runs nothing over the tree at its hand-back |" "none |" --tests "... -k fast_checks"
FAILED tests/text/test_the_settings_have_a_front_door.py::test_the_fast_checks_key_is_stated_where_a_builder_and_a_person_read_it
```

The README case's `cmp` half is not shown red apart: `agentory/README.md` is the template's text byte for byte at the closing commit.

No unit of code was added, so no mutation run over code, and the seams are documents. The phase touches no seam of `lib/config.py`.

Suites, each `executed` at `8ec72c097`:

```
xargs bin/test -q < <the 30 test files that name bootstrap.md, a README of the root, skills/config, templates/setup/config.md or the bootstrap, with tests/test_conftest.py and tests/test_censuses.py>
2738 passed, 25 skipped
bin/agentic rules --check
agentic rules: all 235 check lines in 83 rule files hold.
```

The set holds each file the *Verified by* cell names, `tests/text/test_the_settings_have_a_front_door.py`, `tests/behaviour/test_a_signer_declares_its_pact.py`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py` and `tests/behaviour/test_first_setup_asks_once.py`. The `Fast checks` command, run once over the tree after those runs, in its four parts: `uvx ruff check .` exit 0, `uvx ruff format --check .` exit 0, `bin/agentic layout --check tests` exit 0 and `bin/agentic rules --check` exit 0. The suite is `unverified` and the broad gate is the orchestrator's (contract rule 2).

Done when 1 is `unverified`: the headless `claude -p` run is the orchestrator's, and `gaps.md` holds its row.

`changelog.md` is written here, as the last phase, with the `### Process changes` row that the change to `skills/implement/bootstrap.md` asks for. The frame names no version move, so none is made. The change adds no `user-flow.md`: `frame/design.md` *User flow* owes it, and the orchestrator has it written once the rounds end.
