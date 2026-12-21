# Review round 2: 1797839224-config-shows-each-keys-choices

```aicd
target: 53fdaa898, fixes eec84f341..53fdaa898
```

This is a verifying round. It reviewed the fix commits `d3fbf56d6` and `b505c1185` and the orchestrator's commit `53fdaa898`, which commits round 1's closes and rewrites round 1's two nits. The range holds no merge of the base. The round read round 1's record first and took from it only coordinates: the two findings' locations and the `evidence:` searches, which it ran again at the target. Each verdict here was reached again at `53fdaa898`. Round 1's breaks are not re-run, since the fix diff changes no code and none of round 1's findings rested on them. The round worked in a `git clone --no-local` of the worktree checked out at `53fdaa898`, under this round's scratch directory, and wrote only this record in the worktree.

The prompt asked the round to read the fixes against every sentence in the tree that says what `/agentic:config` shows and what the three rows state. The list was built with `git grep -n -i -E "agentic:config|the command (shows|prints)|step 1"` at the target, over the tree and over this work item's frame, `gaps.md`, `changelog.md` and `routing.md`. Every printed sentence was read. The search is a sample under contract rules 12 and 19, since a sentence that says the same thing without those words escapes it. These sentences agree with step 1 of the skill (`skills/config/SKILL.md:31-38`), which prints the key, its current value, the values it takes and its default:

- the policy paragraph in both editions;
- both `to` texts;
- *Scope* item 5, scenario 1 and *User flow* of `frame/design.md`;
- the phase 2 row of `frame/plan.md` *Phases*;
- `skills/implement/bootstrap.md:209-213`;
- the opening of the root's `README.md` and of its template;
- the command rows of `README.md` and `README.ko.md`.

The one sentence that reads otherwise stands in `changelog.md` and is a nit below. For the three rows, the round read each statement of the same facts outside the table. These are the section prose of *The inspection mark* (`templates/setup/config.md:691-728`) and of *The fold's values* (`:730-754`), the docstring of `release_mark.py#mark_on` (`.github/scripts/release_mark.py:441-453`) and `fold_check.py`'s module docstring (`skills/settle/scripts/fold_check.py:13-17`). Each agrees with the rows, except `frame/design.md` *Grounding* G11, a nit below.

`b505c1185` is named as a rewrap, but it leaves a 140-column line at `docs/layout/one-root-by-lifetime.md:234` and an 89-column line at `docs/layout/one-root-by-lifetime.ko.md:217`. No check covers `docs/layout/`, and the sentences read correctly, so this is no finding.

## Findings

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the policy paragraph now says the command shows "each key with its current value, the values it takes and its default", and that the table "also says what each value does". This stands at `docs/layout/one-root-by-lifetime.md:228-234` and in the Korean edition at `docs/layout/one-root-by-lifetime.ko.md:214-217`. Each edition is word for word the `to` text of its operation in `frame/design.md` `## Rule changes` (`:95`, `:100`). It is what step 1 of the skill prints (`skills/config/SKILL.md:33-35`), and what *Scope* item 5, scenario 1 and *User flow* state. The round ran `git grep -n -F -e 'what each value does' -e '값마다 하는 일' 53fdaa898 -- docs skills templates agentory/threads/1797839224-config-shows-each-keys-choices`, `executed`. Outside round 1's record, every sentence it printed says that a row of the table holds what each value does, which is true. No sentence it printed says the command prints the effect. The close replaced no mechanism, fixed no race, reports no surviving mutant and carries no `recurs:` line, so it owed none of the lists of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*.

```aicd
confirms: round-1#2
```
What holds: the rows at `templates/setup/config.md:95`, `:100` and `:101` state the three facts that the removed tables stated at `a35a89a90`:
- The `Document token ceiling` row counts "a document of the policy root or of one of its groups", as `skills/settle/scripts/fold_check.py:13-17` reads them.
- Each mark's `Default` cell is "no mark, and nothing is said". This matches `lib/config.py#switch` (`:331-348`), which returns no note for an absent or empty key.
- Each mark's row says that a value "such as `Yes`, `on` or `true`" is named as not read. `pr_body.py` and `release_mark.py:576` both print the note from `SWITCH_NOT_YES` (`lib/config.py:325-327`). A JSON `true` is no string, so it is named through `SWITCH_NOT_READ`, which also holds.

The new case `test_the_rows_keep_what_the_value_tables_they_replaced_stated` (`tests/text/test_the_settings_have_a_front_door.py:195-209`) holds each phrase through `choices_row`, `read`. Its claim of being seen red, four mutants each taking one phrase out, was read as a claim. Reading settles it: each assertion is a substring test on a phrase that only that row holds. It covers nothing the other cases of its file cover. The search round 1's `evidence:` gave, run again at `53fdaa898`, prints each of the three facts in its row. The close owed none of the lists *A fix covers the class, not the coordinate* names.

What matched: the fix diff touches no seam of code. It changes the template's rows, the two policy editions, two frame sections and one case, and the case reads the rows through `choices_row`, which the diff does not change, `read`.

## Nits

| What differs | Location |
|---|---|
| "The command prints every row beside the key's current value in the file" follows a sentence listing a row's four cells, what each value does among them. So it reads as printing each value's effect, which step 1 does not print (`skills/config/SKILL.md:33-35`). The command prints each row's key, values and default beside the current value | `agentory/threads/1797839224-config-shows-each-keys-choices/changelog.md:3` |
| G11 says *The fold's values* "counts `Document token ceiling` against documents of the policy root alone". The template stated the groups at `a35a89a90`, and the row now does too (`templates/setup/config.md:95`). The ceiling counts `docs/layout/one-root-by-lifetime.md` and its Korean edition, which this work grows. Each is about 19 and 23 kilobytes, far under the 25000-token ceiling this repository sets, so G11's conclusion that no check limits this work stays harmless | `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md:35` |
| "The one environment variable, the one `tests/conftest.py` sets for the suite" reads as if the suite's conftest set one variable. It also sets others, such as `GH_TOKEN` and `GIT_TEMPLATE_DIR` (G14). The sentence means the one variable this work adds | `agentory/threads/1797839224-config-shows-each-keys-choices/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Done when 1: a headless `claude -p` session runs `/agentic:config` in a scratch repository whose `config.json` holds two keys, and its output is read for every row of *Each key's choices* | `agentory/threads/1797839224-config-shows-each-keys-choices/gaps.md` *Not verified* | the orchestrator, on the real path before the preflight |
| `user-flow.md`, which `frame/design.md` *User flow* owes | `agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md` *User flow* | the orchestrator, after the rounds |
| The full suite, the repository-wide lint and format, and the typecheck. Both phase records label them `unverified`, which is honest. The fix pass's narrow set is its own claim | `agentory/threads/1797839224-config-shows-each-keys-choices/gaps.md` *Not verified* | the orchestrator's broad run: the `broad gate` check that the `Test runner` key names, on the pull request's head |

## Probes

| Command | Result |
|---|---|
| `git grep -n -i -E "agentic:config\|the command (shows\|prints)\|step 1"` at `53fdaa898`, over the tree and over this work item's records | the sentences the list above names, each read |
| `git grep -n -F -e 'what each value does' -e '값마다 하는 일' 53fdaa898 -- docs skills templates agentory/threads/1797839224-config-shows-each-keys-choices` | the template's header and rows, the two policy lines, the two `to` texts, *Scope* item 1, H1, `changelog.md:3`, the case's header constant and round 1's record |
| a display-width count over lines 205 to 240 of both policy editions, at `eec84f341` and at `53fdaa898` | `docs/layout/one-root-by-lifetime.md:234` at 140 columns and `docs/layout/one-root-by-lifetime.ko.md:217` at 89, both new at `53fdaa898` |
