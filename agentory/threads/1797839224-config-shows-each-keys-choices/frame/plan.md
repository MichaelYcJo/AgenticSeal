# Implementation Plan: 1797839224-config-shows-each-keys-choices

## Technical context

The tree as read at `a35a89a90`.

- `templates/setup/config.md`, its prose under the title and the sections *Reference specs*, *The inspection mark* and *The fold's values* (`frame/design.md` *Grounding* G5).
- `lib/config.py`, `lib/file_length.py` and `lib/small_change.py`, and the readers that ask `lib/config.py` for a key (G1, G2, G3).
- `skills/config/SKILL.md` *Procedure* step 1 (G4).
- `skills/implement/bootstrap.md`, after step 3 (G9).
- `templates/setup/agentory-README.md` and `agentory/README.md` (G8, G9).
- `docs/layout/one-root-by-lifetime.md` and `docs/layout/one-root-by-lifetime.ko.md` *What the repository decides for itself, and how it is read* (G13).
- The cases of G6 and G7.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The session running `/agentic:config` opens the table and prints each row with the file's current value | A session can misprint a row, which the headless run of Done when 1 reads | chosen: the policy paragraph of `frame/design.md` *Grounding* has the routing layer hold no logic of its own, and printing a table beside a file's values decides nothing |
| A new `agentic` subcommand parses the table and prints it with the current values | The table's prose cells become a grammar a parser reads, so a row worded in a way the parser does not take stops the command, and a second reader of the file's values stands beside step 3's | rejected |
| Keep the skill's key table, and add a column of values to it | Each default stands in two files. A key added to the template with no row in the skill is shown by nobody, and only a hand-kept list held the two in step: the skill lacked `Reference specs` until #647 counted the table | rejected |
| Keep the value tables of *The inspection mark* and *The fold's values* beside the new table | Each of those keys' values stands twice in one file, and an edit to one block leaves the other false | rejected; the block of *Reference specs* stays, since it is that key's grammar, which the issue's *Asked* 1 keeps in the section (*Scope* item 2) |
| Take every sentence that names a default out of the sections | Those sentences give the grammar of an absent key, which the issue's *Asked* 1 leaves to the sections, and cases pin them (`tests/text/test_the_settings_have_a_front_door.py`'s *Test runner* and *Rerun wait* cases among them) | rejected |
| One row per key, with the columns of H1 | A key with many values packs them into one cell | chosen: the case reads one key per row, and a key whose value is a command, a list or an object has no list of values to give rows to |
| One row per value of each key | A key whose value has a shape has no rows to give, and the case would read a key across several rows | rejected |
| The table is the file's first level-2 section, after the prose under the title | A person opening the file reads that prose before the table | chosen: the prose states what holds for every key, an absent key and a refusal among it, and it keeps standing under no heading |
| The table stands directly under the title, before that prose | The paragraphs on absent keys and refusals would stand under the table's heading, which then holds rules that are no key's choices | rejected |
| `lib/config.py` names every key, and every read of a `config.json` key by its name passes a check there that raises for a key it does not name only where the suite's environment variable is set; the case compares those names with the table | A reader no case reaches, or one a case runs with an environment of its own, escapes the check (scenario 11) | chosen: every read passes `lib/config.py` (G1), so under the suite the check meets a key however the reader holds it, through a loop variable or a parameter among them, and in the commands a case starts that inherit the suite's environment (G14). Outside the suite nothing raises, and the case's list comes from the code and the table, not from a third list |
| The check raises in every run, a user's session among them | A released reader that asks for a key with no row, one the suite never reaches or one a later release adds, raises in a user's session. Where it runs under a hook or a check script, as `lib/small_change.py` does under `skills/code-review/scripts/chain_check.py`, the raise stops the run or the pull request's check, and no fault of the user's file caused it | rejected: proposal P1 of the orchestrator's reading of the frame named this case, and Done when 2 asks for a case that fails, which the suite's run gives |
| A fixture or a test double replaces the check in the suite, and the shipped readers carry no check | `lib/config.py` is loaded as separate module objects (`sibling.load`, `module("lib/config.py")`), and many cases run the commands as processes of their own, so a double set on one module object in the suite's process misses those reads | rejected |
| A case scans the code's calls into `lib/config.py` with Python's `ast` and reads each key argument | The readers load `lib/config.py` under five names (`config`, `CONFIG`, `repo_config`, `reader` and `module("lib/config.py")`) and through `sibling.load`. `skills/implement/scripts/agentic.py` defines a function of the same name as one of the reader's. Keys reach the reader through loop variables and parameters, as in `skills/code-review/scripts/pr_body.py` for the two language keys and in `skills/settle/scripts/fold_check.py` for its own. A scan matching calls by name misreads some of them and reads none of the others | rejected |
| Keep the hand-kept list of keys in `tests/text/test_the_settings_have_a_front_door.py` | A reader that adds a key with no row and no entry in the list passes every case, which is what Done when 2 asks a case to catch | rejected |
| The check reads the table at run time | Every command that reads a key would read the whole document, and stop where the document's table is malformed | rejected |
| The check answers with a refusal, as a key written twice does | A command prints a refusal to a person as a fault of their file, where the fault is the plugin's code | rejected |
| The case of Done when 2 stands in `tests/text/test_the_settings_have_a_front_door.py` | none found | chosen: the `check:` line of the policy paragraph this work changes names that file, and a case in another file would need that line changed, which no operation of `## Rule changes` states |
| The wording and the order of each row's cells | none | left to the build: the case reads the `Key` cells as a set, no program reads the other cells, and the proofer reads each row against its section |
| How `lib/config.py` holds the names, the check's exception and message, and the name of the environment variable | none | left to the build: no program catches the exception, the cases read only that it raises and names the key, and only `tests/conftest.py` and `lib/config.py` read the variable |
| Whether each reader's key constant is taken from `lib/config.py` or stays in its module | none | left to the build: the check holds the spelling either way |
| How the read of `agentory/parity.json` stays outside the check | none | left to the build: the read of `Baseline commit` keeps its result, which scenario 7's cases hold |
| The layout of step 1's output, a table or a list | none | left to the build: a person reads it and no program parses it |
| Where the line of *Scope* items 6 and 7 stands inside the setup's last message and the README's opening, and its words | none | left to the build: a person reads it, and the cases of scenarios 8 and 9 read the sentence the build writes |
| Each further place, outside the policy root, that pins the skill's key table or states the list of keys, beyond the cases of G6 | none | left to the build: the proofer reads each place the build finds and what it did there in `trail/phases/phase-2.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A table at the head of the config documentation that gives every key's values, default and effect, and a check that fails when the plugin's code reads a key the table does not name. *Scope* items 1 to 4; H1 | `bin/test <file> -q` for each test file the phase changes, `tests/lib/test_config.py`, `tests/lib/test_file_length.py`, `tests/lib/test_small_change.py` and `tests/text/test_the_settings_have_a_front_door.py` among them; `bin/agentic rules --check`, which reads the policy documents' `check:` lines. Done when 2: the case of *Scope* item 4, which reads `templates/setup/config.md` and `lib/config.py` in the tree, seen red with a row deleted and with a name added, and the case of the check seen red against the tree before the check | 23fb92f05 |
| 2 | H1 | `/agentic:config` prints every key with its current value, its choices and its default from that table, and the setup's last message and the records root's README name the command. *Scope* items 5 to 8 | `bin/test <file> -q` for each test file the phase changes, `tests/text/test_the_settings_have_a_front_door.py`, `tests/behaviour/test_a_signer_declares_its_pact.py`, `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py` and `tests/behaviour/test_first_setup_asks_once.py` among them. Done when 1: a headless `claude -p` session, with this work item's worktree as the plugin's directory, runs `/agentic:config` in a scratch repository whose `agentory/README.md` is the template and whose `agentory/config.json` holds two keys, and its output is read for every row of H1 with its values and default, `Test runner` among them, and for the two keys' current values. The orchestrator takes the run, since it starts a Claude session, which contract rule 6 withholds from every agent as a spawn | 8ec72c097 |

## Overlap with the release

Read on 2026-12-21: the issues of #2069, #2075, #2081, #2082 and #2071, and the frame of #2069 as committed on its branch (`frame/design.md` *Grounding* G12). #2075 and #2082 held no frame on that date.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2069 | `templates/setup/config.md`, where this work adds *Each key's choices* and takes two value tables out of their sections, and #2069 changes *Record language* and the text that states the rule-change operations; `templates/setup/agentory-README.md` and `agentory/README.md`, where this work adds a line to the opening and #2069 adds the principle and a line of *Layout*; and the form of `## Rule changes`, which #2069's H3 replaces | #2069 | The issue orders this work after #2067 and lets it run beside #2069, and #2069's plan orders #2069 first. The sections differ in `templates/setup/config.md`. In the README, #2069's frame names no place for the principle, so where both write the opening, this item merges the release branch and keeps both lines. Where this item's branch takes #2069's merge before its build, `## Rule changes` here is restated in H3's form as a decision after the frame (`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*), and the build writes the policy paragraph in its pull request under either form |

#2075 changes the frontmatter of three other skills, #2082 a step of `skills/implement/orchestration.md`, #2081 names no file, and #2071 changes cases #2066 added. None of them meets this work.

## Operational impact

No migration and no dependency. The environment variable the key check of `frame/design.md` *Scope* item 3 reads is one of those `tests/conftest.py` sets for the suite, and no person or deployer sets it. A root set up by an earlier release keeps its `README.md` and its `config.json` as they stand (scenario 10).

The check of *Scope* item 3 blocks more only inside the suite: there a reader that asks for a key the table does not name raises, and the suite fails before a release. Outside the suite it blocks nothing, so a user's session, a hook and a check script read each key as before this work (scenario 11). Allowing more there is the cheaper mistake: a reader that escapes the suite reads its key as it always did, where a raise would stop a hook or the pull request's check for a fault the user's file does not hold.

Prompt budget: none. The work asks no person anything.

Platforms: the check and the cases are Python the suite runs on each leg of CI. The run of Done when 1 is taken on the orchestrator's machine alone.

What the case reads: the table of the section H1 names, through a GFM table reader, and each row's `Key` cell as one code span. A row whose `Key` cell holds anything else fails the case, naming the row. Whether a row's other cells say what its section says is the proofer's to read.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | What did the reading of the frame against #2073 propose? 1 proposal: 0 agree, 1 agree with a change, 0 reject | the frame at `098581f9e` | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-21 | Which merge of the base did the run take before the inspection, and what did it owe? `dcc96854b`, a clean merge of `origin/release/next`, which owed no verifying round and owes the broad run as the `broad gate` check of the pull request's head. | `git diff --name-only dcc96854b^1 dcc96854b` printed `skills/commit-pr-convention/SKILL.md`, `skills/verify/SKILL.md`, `skills/writing-style/SKILL.md`, `tests/behaviour/test_chain_hooks_hardening.py` and the records of #2075's work item, which #2075's own inspection cleared; git resolved nothing, so no line of the merge is this branch's to review, and `agentory/config.json` names the `broad gate` check in `Test runner`. | `skills/code-review/merge-of-the-base.md` |
| 2026-12-21 | Which prefix the pull request's title takes: `feat:`. | The change adds what a person meets: `/agentic:config` prints each key's choices and default from one table, and the setup and the root's README name the command; no defect of an earlier release is fixed. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-21 | Did the frame reach the build departing from the issue? Yes: the inspection at `484b496f1` withheld on *Reference specs* losing its grammar. | `frame/design.md` *Scope* item 2 had the build remove the value table of *Reference specs*, which was that key's grammar, where #2073 *Asked* 1 keeps the grammar and the reasons in the sections; the item is rewritten in place to keep that block. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
