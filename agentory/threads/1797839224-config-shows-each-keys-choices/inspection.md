# Inspection: 1797839224-config-shows-each-keys-choices

This is a re-run after the withheld block at `1956d090c`. It reads that block's reasons and the commits since it: `b09c6291e`, which commits that block, `3b791a90e`, the orchestrator's fix, and `6d81f5461`, which rewrites `changelog.md`. No commit since then touches `trail/rounds/`, and HEAD descends from `1956d090c`, so this run audits what came after, as *The inspection covers HEAD, and a re-run audits what came after* gives. The audits at `484b496f1` and `1956d090c` stand for everything those commits leave unchanged. `<root>` is the branch's worktree. `<head>` is this inspector's `git clone --no-local` of the worktree under its scratch directory, moved to `6d81f5461`, with a copy of the worktree's `.venv`. The base `origin/release/next` resolves to `89b1f425d`. `agentory/config.json` names the `broad gate` check in `Test runner`, so this run reads no `trail/gate.md`. The broad gate's evidence is that check passing on the pull request's head, which `agentic pr-wait` reads after this verdict.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new case `test_the_head_sends_an_absent_key_to_its_row_and_claims_no_one_effect` was seen red against the old sentence | `3b791a90e` and the orchestrator's prompt (1 failed with the old template) | in `<head>`: `bin/agentic mutate templates/setup/config.md --replace "<the head sentence at HEAD>" "<the sentence of 1956d090c, \"… a value or \`none\`, where \`none\` leaves the item's feature off …\">" --tests "bin/test tests/text/test_the_settings_have_a_front_door.py -x -q -p no:xdist -k claims_no_one_effect"` | holds, `executed`: red. The failing line asserts the sentence of HEAD in the head |
| The changed test files pass at HEAD | `3b791a90e` | `bin/test tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_a_signer_declares_its_pact.py tests/lib/test_config.py -q -p no:xdist` in `<head>` | `125 passed`, `executed`. The orchestrator's `bin/test tests/text tests/behaviour -q` and the full suite are answered by the `broad gate` check on the pull request's head; not re-run |
| A case the fix adds writes no path into the tree | step 3 | `git status --porcelain` in `<head>` before the first run and after the last | holds, `executed`: empty both times |
| The commits after the last round record, read as a fix no round read | `1956d090c` and `3b791a90e` against `skills/implement/orchestration.md` *A small change* | `python3 skills/code-review/scripts/chain_check.py --baseline 89b1f425d --root <root> --inspecting`, and `git -C <root> log --ignore-submodules=none --no-merges --name-only 1956d090c..HEAD ^89b1f425d` | holds, `executed`: exit 0, with no finding of `CONFIRMATION_OWED`. Outside the records the two commits change `templates/setup/config.md` alone. First judged clause: holds, `executed`. A case holds each changed sentence: the *Reference specs* case for the grammar paragraph, and the case above for the head sentence. Second judged clause: holds, `read`, since no format another program reads changes |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Reason 1 of the block at `1956d090c`: the head sentence said `none` "leaves the item's feature off", which the `Pact signers` row and `lib/config.py#signer_declaration` contradict | `templates/setup/config.md:14-18` at HEAD, read against each row whose default is `none` | settled, `read`. The sentence now reads "Every other item reads as the default its row in *Each key's choices* gives, a value or `none` with what the absent key then does". It claims no single effect for `none`, and each row's `none` cell says what the absent key does: `Fast checks`, `Document token ceiling`, `Pact`, `Pact signers` (the refusal at exit 2), `File length` and `Rerun wait`. The case above holds the sentence |
| Reason 2 of that block: `changelog.md:3` named *Reference specs* among the sections whose value tables went | `changelog.md:3` against `templates/setup/config.md` *Reference specs* `:640-642`, *The inspection mark* and *The fold's values* | settled, `read`. The sentence now names the tables of *The inspection mark* and *The fold's values* as gone, and says *Reference specs* keeps the key's grammar in its section. HEAD agrees, and so does `frame/plan.md`'s "takes two value tables out". The other sentences of `changelog.md` are unchanged since `1956d090c` and hold, as that audit read them |
| The other decisions and *Done when* items, read at `484b496f1` and `1956d090c` | the commits since then | stand, `read`: the commits since then change only the head sentence, one case and `changelog.md`. None touches the reading of Asked 1 to 4 or *Done when* 1 and 2 |

## Notes

No note.

```aicd
target: 484b496f1 against 89b1f425d
Verdict: withheld reason: (1) ground (a), the issue's Asked 1 "the sections keep the grammar and the reasons": the build of frame Scope item 2 (crafter, phase 1) took the `| Value | Means |` table out of `templates/setup/config.md` *Reference specs* (`:626-639`). That table was the value's grammar: directories separated by commas, each with or without a trailing `/`, and `none`. The grammar now stands only in the row at `:97`, while the tree still sends readers to the section for it: the table's own preface at `:84-85` ("the key's own section gives its grammar"), `skills/config/SKILL.md:155-158` ("for what each accepts"), and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:153-154` and `:162` ("so the grammar has one home"); (2) ground (c), `changelog.md:3` says each row names "the section that gives its grammar", which *Reference specs* at HEAD does not; (3) ground (b), `## Removes` rows 6 and 7 (crafter, phase 2): the texts of the cases they name still state the skill half they removed: the docstring at `tests/text/test_the_settings_have_a_front_door.py:142` ("the skill's row names its default"), its `:107-108` ("the key's row and edit item of the config skill say who writes it"), and the names `test_the_template_and_the_config_skill_carry_the_pact_row` and `test_the_template_and_the_config_skill_carry_the_pact_signers_key` (`tests/behaviour/test_a_signer_declares_its_pact.py:63`, `:75`), whose cases no longer read the skill
```

```aicd
target: 1956d090c against 89b1f425d
Verdict: withheld reason: (1) ground (b), a fix no round read, `1956d090c` (builder): it rewrote the head paragraph of `templates/setup/config.md` (`:15-17`) to "Every other item reads as the default its row in *Each key's choices* gives, a value or `none`, where `none` leaves the item's feature off". The `Pact signers` row (`:101`) gives "none: in the pact's repository `agentic pact` refuses the pact at exit 2", and the code refuses there: `lib/config.py#signer_declaration` returns `NO_SIGNER` for an absent or empty key (`:679`), and `agentic pact` exits 2 on it (`skills/verify/scripts/pact_check.py:107-108`). No case holds the rewritten sentence either, so the first judged clause of *A small change* fails for it and a verifying round reads the pass; (2) ground (c), `changelog.md:3` says "The three value tables that stood inside *Reference specs*, *The inspection mark* and *The fold's values* are gone, since their rows stand in the table", but HEAD's *Reference specs* keeps that block's values as the key's grammar (`templates/setup/config.md:640-642`). Reasons 1 to 3 of the block at `484b496f1` are settled at HEAD
```

```aicd
target: 6d81f5461 against 89b1f425d
Verdict: cleared
```
