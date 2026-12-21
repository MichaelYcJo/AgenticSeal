# Review round 1: 1797839224-config-shows-each-keys-choices

```aicd
target: eec84f341 against a35a89a90
```

This is the first round of the work item, so no fact was carried from an earlier round. The round worked in the branch worktree alone, as the prompt asked, and `<root>` in this record is that worktree's top. Each break below was an edit made through the `Edit` tool and restored after its run, and `git status --porcelain` printed nothing before the first break and after the last. The issue is #2073, read through `gh issue view 2073`. `agentory/parity.json` is not declared, so no parity review applies.

Two case texts claim more than they pin, and neither case holds a fact the frame states beyond what its assertion holds. The names `test_the_template_and_the_config_skill_carry_the_pact_row` and `test_the_template_and_the_config_skill_carry_the_pact_signers_key` (`tests/behaviour/test_a_signer_declares_its_pact.py:63`, `:76`) still name the config skill, and neither case reads it now. The docstring of `test_the_fast_checks_key_is_stated_where_a_builder_and_a_person_read_it` (`tests/text/test_the_settings_have_a_front_door.py:142`) still says "the skill's row names its default", and the case now reads the template's row.

## Findings

### 1. The policy paragraph says `/agentic:config` shows what each value does, and step 1 prints no such cell

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md:95`, `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md:100`, `docs/layout/one-root-by-lifetime.md:228-230`, `docs/layout/one-root-by-lifetime.ko.md:214-216`, `skills/config/SKILL.md:33-35`
evidence: executed `git grep -n -F -e 'what each value does' -e '값마다 하는 일' eec84f341 -- docs skills templates agentory/threads/1797839224-config-shows-each-keys-choices`; read `skills/config/SKILL.md:31-38`, `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md:51`, `:67`, `:81`
```

Why it matters: the `to` text of both operations of `frame/design.md` `## Rule changes` (`:95`, `:100`), which the build wrote into both editions of the policy paragraph (`docs/layout/one-root-by-lifetime.md:228-230`, `docs/layout/one-root-by-lifetime.ko.md:214-216`), says "The command shows each key with the values it takes, its default and what each value does". Step 1 of the skill (`skills/config/SKILL.md:33-35`) prints "the key, its current value in the file or that the file does not carry it, the values it takes, and its default", and no cell of what each value does. The frame states the same fact both ways: *Scope* item 5 (`frame/design.md:51`), scenario 1 (`:67`) and *User flow* (`:81`) give step 1 the key, the current value, the values and the default, as the build does. So the frame's two statements of what the command prints disagree, and the target contradicts the one in `## Rule changes`. The policy paragraph outranks the code, so a framer or a settle that reads it would take the command to print each value's effect, and would design or settle on an output the skill does not give. A session running `/agentic:config` reads the skill, so what a person sees follows the skill.

The search on `evidence:` printed the two `to` lines, the two policy lines, *Scope* item 1 (`frame/design.md:47`) and the `changelog.md` entry (`:3`). *Scope* item 1 and the changelog say a row of the table holds what each value does, which is true. The fix below therefore rewrites only the sentences that say the command shows it. The search is a sample under contract rules 12 and 19, since a statement of the fact in other words escapes it.

The other way to make the statements agree is to have step 1 print the `What each value does` cell as well. The issue's *Asked* 2 asks that a person see "the off and the on of every switch without opening the document". That way reaches *Scope* item 5, scenario 1, *User flow*, the case `test_step_one_prints_every_row_of_the_table_and_names_the_keys_no_row_names` and the headless run of Done when 1. Which way the frame takes is the orchestrator's choice (`skills/implement/decisions-after-the-frame.md`). The snippet below is the way that keeps the build as it stands.

```markdown
<!-- docs/layout/one-root-by-lifetime.md, the paragraph opening **A setting nobody can find is a setting nobody has.**, and the same words in the `to` of frame/design.md:95 -->
a template a person has no reason to open. The command shows each key with
its current value, the values it takes and its default, read from one table
at the head of `templates/setup/config.md`, which also says what each value
does and is the one home of the choices. Nothing of the table is copied into
a repository, since a copy written at setup says something false at the
plugin's next release, and a case fails where the table and the keys
`lib/config.py` answers differ.

<!-- docs/layout/one-root-by-lifetime.ko.md, the same paragraph, and the same words in the `to` of frame/design.md:100 -->
그 명령은 키마다 지금 값, 받는 값, 기본값을 `templates/setup/config.md` 맨 앞의
표 하나에서 읽어 보여 주며, 값마다 하는 일도 적는 그 표가 선택지를 적는 유일한
자리입니다.
```

```aicd
verdict: fixed b505c1185
answer: Took the paste-ready fix's way that keeps the build, read against step 1 of the skill, which prints the key, its current value, the values and the default. The policy paragraph of both editions and the two `to` texts of `## Rule changes` now say the command shows each key with its current value, the values it takes and its default, and that the table also says what each value does. The sentence was a rule written for the policy, with no count or universal, so it stands as pasted in its own words and rewrapped. Ran `git grep -n -F -e 'what each value does' -e '값마다 하는 일'` over docs, skills, templates and this work item's records after the last fix commit: it prints the template's header cell and rows, the new policy and `to` texts (which say the table says it), the frame's Scope item 1 and H1, the changelog entry and the test's header constant, each stating that a row of the table holds it, which is true; the Korean phrase prints once, in the rewritten ko sentence. The phase 1 and phase 2 records state no such sentence of the command. The search is a sample, and the part it did not reach is a sentence that says the command prints each value's effect in other words, which the read of the range found none of.
location: `docs/layout/one-root-by-lifetime.md`, `docs/layout/one-root-by-lifetime.ko.md`, `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md`
```

### 2. The moved value tables lost three facts: a non-`yes` release note mark is named, an absent mark says nothing, and the ceiling also counts the groups' documents

```aicd
severity: should
kind: promise not shown
location: `templates/setup/config.md:95`, `templates/setup/config.md:100`, `templates/setup/config.md:101`
evidence: executed `git show a35a89a90:templates/setup/config.md` (lines 684-685 and 725 read) and `git grep -n -F -e 'names the key and its value as not read' -e 'or of one of its groups' -e 'nothing is said' -e 'is named as not read' eec84f341 -- templates skills/config`; read `.github/scripts/release_mark.py:574-576`, `lib/config.py:325-327`, `skills/settle/scripts/fold_check.py:13-17`
```

Why it matters: *Scope* item 2 promises that the three value tables go and that "the rows of their keys state what they stated". At `a35a89a90`, the table of *The inspection mark* said of both marks that an absent or empty key gives "no mark, and nothing is said". It also said that any other value, "such as `Yes`, `on` or `true`", gives "no mark, and the command that writes the surface names the key and its value as not read". The table of *The fold's values* said that "A document of the policy root or of one of its groups" past the ceiling is reported. At the target:

- The `Release note inspection mark` row (`:101`) says "any other value attaches none" and no longer says the value is named. The release workflow does name it: `mark_on` returns the switch's note, and `release_mark.py:576` prints it on a `::warning::` line. That note is `lib/config.py:325-327` `SWITCH_NOT_YES`. The section's own sentence, "A key that will not read writes no mark and is named", covers a key written twice or holding no string, and not a value such as `Yes`.
- Neither mark's row says that an absent or empty key says nothing. Their `Default` cells read "no mark".
- The `Document token ceiling` row (`:95`) says "a document of the policy root past it is reported", and the section no longer names the groups. `agentic fold` reads the top level and each group (`skills/settle/scripts/fold_check.py:13-17`).

The search on `evidence:` printed only the `Pull request inspection mark` row (`:100`), so the template and the skill now state none of the three facts. A person who writes `"Release note inspection mark": "Yes"` reads that nothing happens and is not told the workflow warns. The phase 1 record names the one sentence put back for *Reference specs* and none for these. The search is a sample under contract rules 12 and 19.

```markdown
| `Document token ceiling` | a positive whole number of estimated tokens, written as a string | none: no length is checked | a document of the policy root or of one of its groups past it is reported as one to split | *The fold's values* |
| `Pull request inspection mark` | `yes`, written exactly so | no mark, and nothing is said | `yes` has `agentic pr-body` write the inspection mark into a cleared work item's pull request body; any other value, such as `Yes`, `on` or `true`, writes none and is named as not read | *The inspection mark* |
| `Release note inspection mark` | `yes`, written exactly so | no mark, and nothing is said | `yes` has this plugin's own release workflow attach the mark to the release note; any other value, such as `Yes`, `on` or `true`, attaches none and is named as not read | *The inspection mark* |
```

```aicd
verdict: fixed d3fbf56d6
answer: Put the three paste-ready rows back in `templates/setup/config.md`: the `Document token ceiling` row counts a policy root's groups, and each mark's row says an absent key says nothing and that a value such as `Yes`, `on` or `true` is named as not read. The case `test_the_rows_keep_what_the_value_tables_they_replaced_stated` of `tests/text/test_the_settings_have_a_front_door.py` holds each phrase of the three rows. Seen red with `agentic mutate` over the template, four mutants removing the `Pull request inspection mark` phrase, the `Release note inspection mark` phrase, the silence of an absent mark and the groups: `agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict`. The phase 1 record's sentence that it named the sentence put back for `Reference specs` and none for these stays as it reads, since it was true of its commit. The narrow set at HEAD: the 30 test files of phase 2 plus `tests/behaviour/test_docs_line_wrap.py` ran 2739 passed, 25 skipped, `bin/agentic rules --check` held all 235 check lines, and the `Fast checks` command passed in its four parts. `agentic range --from eec84f341` was read to its last line (161) at b505c1185, and the diff of its policy and template hunks was read whole.
location: `templates/setup/config.md`, `tests/text/test_the_settings_have_a_front_door.py`
```

## Confirmations

What matched: whether the change does what the issue asks, findings 1 and 2 aside, `read`. *Asked* 1: `templates/setup/config.md:81-104` is the first level-2 section, with one row for each key, and each row was read against its key's section at `:107-1041`. *Asked* 2: `skills/config/SKILL.md:31-48` has step 1 open that table and print every row with the file's current value. *Asked* 3: `skills/implement/bootstrap.md:209-213` makes the line the setup's last message, and `templates/setup/agentory-README.md:18` and `agentory/README.md:18` add it to the opening. *Asked* 4: the diff writes no `config.json` member and no table into the root's `README.md`. Done when 2: `lib/config.py:519-536` names the sixteen keys, and `tests/text/test_the_settings_have_a_front_door.py:195-206` compares them with the table. The breaks under `## Probes` show that a reader whose own key constant drifts from the names fails its module's cases with `UnnamedKey`, through `declared_value`, `member_values` and `config_value`. Done when 1 is a row of `## Not judged`.

What matched: whether what worked before still works, `read` and `executed`. Outside the suite `check_key` does nothing (`lib/config.py:203-211`), and `tests/lib/test_config.py:446-458` holds that with the variable unset. `baseline_commit` reads `parity.json` through `_string_value` (`lib/config.py:742`) and gets the result it had. `lib/file_length.py:179` and `lib/small_change.py:116` get the same list they built themselves. `skills/implement/scripts/agentic.py:1516` and `:2105` still find the `Mode` member directly to write it, and `Mode` is among the names.

What matched: whether the tests protect the change, with the seams the diff touches broken, `executed`. The seams listed from the diff are: each reader's key constant into `check_key`, through `member_values`, `declared_value`, `config_value` and `switch`; `tests/conftest.py:474-476` setting the variable that `check_key` reads; `baseline_commit` into `_string_value`; and step 1 of the skill into the template's section. Four breaks this round ran failed the cases on both sides (`## Probes`). The phase 1 record claims the breaks of `lib/small_change.py`, `lib/broad_gate_check.py` and `baseline_commit`, and the phase 2 record claims the sentence deletions of the skill, the bootstrap, the README and the two rows. These were read as claims. They agree with the breaks run here, which used the same mechanism.

## Nits

| What differs | Location |
|---|---|
| The pact row of `## Removes` says "each assertion reads the key's row in *Each key's choices*", and `tests/behaviour/test_a_signer_declares_its_pact.py:72` and `:86` assert only that a table cell holding the key stands anywhere in the template's text. The case of *Scope* item 4 holds the rows themselves | `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md` *Removes* |
| "No migration, no environment variable and no dependency" stands beside a check that reads `AGENTIC_SUITE_CHECKS_CONFIG_KEYS` (`lib/config.py:194`), which `tests/conftest.py:474-476` sets for the suite. No person or program outside the suite sets it, and the next paragraph says the check acts only in the suite | `agentory/threads/1797839224-config-shows-each-keys-choices/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Done when 1: a headless `claude -p` session runs `/agentic:config` in a scratch repository whose `config.json` holds two keys, and its output is read for every row of *Each key's choices* | `agentory/threads/1797839224-config-shows-each-keys-choices/gaps.md` *Not verified* | the orchestrator, on the real path before the preflight |
| `user-flow.md`, which `frame/design.md` *User flow* owes | `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md` *User flow* | the orchestrator, after the rounds |
| The full suite, the repository-wide lint and format, and the typecheck, labelled `unverified` in both phase records, which is honest | `agentory/threads/1797839224-config-shows-each-keys-choices/gaps.md` *Not verified* | the orchestrator's broad run: the `broad gate` check that the `Test runner` key names, on the pull request's head |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_settings_have_a_front_door.py tests/lib/test_config.py -q -p no:xdist` from `<root>`, after an edit meant to set the variable to `""` at `tests/conftest.py:476` that matched twice and was not made | 118 passed. The run was at the target's code and is no break |
| the same command with `tests/conftest.py:476` setting the variable to `""` | 1 failed, 117 passed: `test_a_read_of_a_key_the_code_does_not_name_raises_naming_it` |
| `bin/test tests/lib/test_rerun_wait.py -q -p no:xdist` with `lib/rerun_wait.py:34` reading `KEY = "Rerun Wait"` | 22 failed, 1 passed, each with `UnnamedKey` raised at `lib/config.py#check_key` for `Rerun Wait` |
| `bin/test tests/lib/test_file_length.py -q -p no:xdist` with `lib/file_length.py:67` reading `KEY = "File Length"` | 37 failed, 10 passed, each through `member_values` with `UnnamedKey` for `File Length` |
| `bin/test tests/skills/test_gate_key.py -q -p no:xdist` with `skills/verify/scripts/gate_key.py:32` reading `KEY = "Broad Gate"` | 36 failed, 33 passed, with `UnnamedKey` for `Broad Gate` |
| `bin/agentic layout --pairs` from `<root>` | 236 lines, none of which names a case the diff adds or changes |
