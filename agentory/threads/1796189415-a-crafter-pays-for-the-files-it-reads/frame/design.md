# Design: a crafter pays for the files it reads (#1751)

## Grounding

The tree as read at `d6cc96733`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **A document is cut by who opens it and at which step** | A party pays for every byte of each file it opens. *Scope* items 3 to 7 cut the gate's module and rule 3's row by that test |
| `agents/framer.md` *Rules*, the rule opening **A new subject lives in a module of its own** | Each subject the gate's module holds takes a module of its own, named in *Scope* item 3, and the alternative that keeps the one file is weighed in `frame/plan.md` *Alternatives considered* (D1) |
| `CONTRIBUTING.md` *The test layout* | Each shipped module has one test file, `tests/<area>/test_<stem>.py`, with one class per public top-level function. So the cases of a moved unit move with it in the same commit (*Scope* item 4), and the move check with its mutation table is what a rebuilt group's record carries (the phases' *Verified by* cells) |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | The work's subject is the code, so the rules it changes in the policy root stand in `## Rule changes`. D6 of `frame/plan.md` states the one sentence of the policy root the build edits in place, and why |
| `templates/setup/config.md` *File length* | The key's numbers and paths are the repository's, and an entry of `exceptions` is a person's to write. So the frame writes no value of the key (Q1 of `frame/questions.md`) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The work adds no gate, check, hook, CI step or mark. Each mechanism weighed and dropped is a row of `frame/plan.md` *Alternatives considered* |

- **G1** (executed, `wc -lc` at `d6cc96733`, 2026-12-02). `skills/verify/scripts/broad_gate.py` holds 2,588 lines and 126,666 bytes; `tests/skills/test_broad_gate.py` 3,055 lines and 136,993 bytes; `templates/setup/config.md` 699 lines and 50,723 bytes; `skills/verify/scripts/session_cost.py` 3,676 lines and 175,181 bytes; `tests/skills/test_session_cost.py` 7,348 lines and 331,511 bytes.
- **G2** (executed, `git ls-files '*.py' ':!agentory/threads' | xargs wc -l` at `d6cc96733`). Of 222 tracked Python files, 36 hold more than 1,000 lines and 10 more than 2,500. The shipped modules past 2,000 lines are `session_cost.py`, `chain_check.py`, `agentic.py`, `broad_gate.py` and `settle.py`. The gate's module is one member of a class, and D2 and Q1 answer for the rest of it.
- **G3** (executed, `git log --oneline --first-parent main --since=2026-11-15 -- <path>` at `d6cc96733`). Of the 21 first-parent commits of `main` since 2026-11-15, 5 changed `broad_gate.py`, 8 `chain_check.py`, 6 `pr_body.py`, 4 `settle.py` and 3 `session_cost.py`.
- **G4** (executed, the probe `test_tmp_units.py` under the framer's scratch directory, which parses `broad_gate.py` with `ast` and lists each name bound at module scope with the names it reads). The module's own section comments cut it into the subjects of *Scope* item 3. A subject reads names of an earlier subject, and no two subjects read each other, apart from the names of the head section that several read (`git`, `Refused`, `stamp_module`, `gitcmd_module`, the three words of a failing file, the names of the checks, and path constants). The units that write `trail/gate.md` read one helper of the report, `_left_out`, and the report reads none of theirs (probe `test_tmp_report.py`). H2 is this listing, placed.
- **G5** (read, `skills/verify/scripts/broad_gate.py`, the module docstring and the comment over `GATE_REL`). The gate loads every other module through `lib/sibling.py#load`, whose refusal for an absent module is one sentence and exit 2, and it resolves each path from its own file. Where the gated tree ships a gate that is not the running one, `main` hands that copy the argument vector. So a root that loads its parts through the same loader runs the tree's parts when the tree's root runs, and a copy that lacks a part is refused as the docstring's exit 2 already states (D3).
- **G6** (executed, `git grep -l -E 'broad_gate(\.py)?[#.][A-Za-z_]|from test_broad_gate import|broad_gate\.py"' d6cc96733 -- ':!agentory/threads'`). The search printed the files *Scope* item 5 names. It is a sample of the places that cite, load or import what the split moves, as contract rule 12 calls a search for a spelling.
- **G7** (read, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, the module docstring). A case reads each `path#name` citation of every tracked file outside the records, and the name has to be one the cited `.py` file binds. `docs/running/the-broad-gate.md` *What the gate runs* cites `skills/verify/scripts/broad_gate.py#resolve_base`. So the commit that moves that unit fails this tree-wide case unless the same commit re-points the citation (D6).
- **G8** (executed, in a `git clone --no-local` under the framer's scratch directory: `tests/skills/test_broad_gate.py` copied to a new name with its `TARGET` line alone changed, then `bin/agentic layout --moved HEAD --from tests/skills/test_broad_gate.py --to tests/skills/test_gate_probe.py`). The move check exited 1. Its last line read `agentic layout: moved: 160 old cases, 236 items against 236 at d6cc96733fd7, 158 failed`, and each failing case's line read `name TARGET: its definition differs from the base's`. So a split of a module cannot pass the move check with exit 0, because each case reads `TARGET` through the loader, and `CONTRIBUTING.md` *The test layout* asks the mutation table of a group whose move check exits 1 (D5).
- **G9** (read, `skills/verify/scripts/session_cost.py`). The `context` line prints two of the three means `token_thirds` returns, the first third's and the last third's, where the last is more than 1.5 times the first, and its words name neither a mean nor a third. `--json` carries the three means under `context_growth`. Executed: `git grep -n 'context_growth\|input tokens; later' -- ':!agentory/threads'` printed no line outside the module and its test file, so no other program and no document reads the line or the key.
- **G10** (read, `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, `skills/verify/agentic-mutate.md` and `bin/agentic mutate --help`, executed). `agentic mutate` takes `--replace OLD NEW` more than once and runs the baseline once for the batch, and `skills/verify/agentic-mutate.md` says so under **Several mutants of one file go in one call**. The rule a builder reads first, the bold lead **Mutation-test every unit that adds behaviour, one command each** of `skills/implement/SKILL.md`, asks one command for each unit and shows one pair. `agents/crafter.md` step 6 cites that lead by its text. Executed: `git grep -n -E 'Mutation-test every unit|one command each' d6cc96733 -- ':!agentory/threads'` printed those two files and no other.
- **G11** (executed, `awk` over `templates/setup/config.md` *The criterion for choosing a value* at `d6cc96733`). Rule 3 is one table row of 9,483 characters, and rules 1 and 2 are rows of 248 and 267. Executed: `git grep -n 'rule 3' -- ':!agentory/threads'` printed the row's citers: `skills/verify/orchestration.md` twice, `docs/running/the-broad-gate.md` once (as `*The criterion for choosing a value*, rule 3`, wrapped), a comment of `broad_gate.py`, and `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, whose case reads the row's text.
- **G12** (executed, `cat agentory/config.json` at `d6cc96733`). The repository sets no `File length` key. Its `Document token ceiling` is 25000.
- **G13** (executed, `grep -l` for the measured work item's directory name and for `1716` over the subagent transcripts and their `.meta.json` files under `~/.claude/projects/`). No transcript of a crafter that built phase 1 of #1716 was found on this machine. The share of that crafter's context that came from reading the two files is nobody's finding, and Q2 of `frame/questions.md` holds it.
- **G14** (read, the issue's table, measured by the issue's author on 2026-12-01). The crafter's first call held 44,101 tokens and its last 367,911, over 19.8 minutes, 143 tool calls and 99 assistant turns. These are the figures the reading of phase 4 is compared with.
- **G15** (read, `.github/scripts/release_mark.py`). It loads `skills/verify/scripts/broad_gate.py` through `lib/sibling.py` and reads `read_record` and `suite_counts` from it. It is another program that reads where those two units live (H2).
- **G16** (read, the checks that read the whole tree, as `CONTRIBUTING.md` *The test layout* and `agentory/config.json`'s `Broad gate` name them). `bin/agentic layout --check` refuses a test file that breaks the layout, and the cited-name case of G7 refuses a citation of a name its file does not bind. Both hold each phase's commit, so phases 2 and 3 each move a subject's units, its cases and its citations in one commit. No limit on a file's length binds (G12).

## Scope

In:

1. **The `context` line of `agentic cost` says what each number is.** `skills/verify/scripts/session_cost.py` and its test file change so that the results of rows A1 to A3 hold. The subject is the report the module already answers for, so no module is added.
2. **A builder's rule on `agentic mutate` batches the mutants of one file.** The rule of `skills/implement/SKILL.md` that G10 names is rewritten in place to say what H5 states, its example shows more than one `--replace` pair, and `agents/crafter.md` step 6 cites the rule by its new lead. `skills/verify/agentic-mutate.md` stays as it stands, since it already states the batch (row A4).
3. **Each subject of the gate's module takes a module of its own, and no behaviour changes.** The new modules stand beside the root in `skills/verify/scripts/`, each named in H1 with its subject, and each unit of `broad_gate.py` is placed by H2. `skills/verify/scripts/broad_gate.py` stays the root: the command `agentic gate` runs, which wires the parts and prints the run's forms. The module docstring is cut the same way: each paragraph that states one subject's behaviour moves to that subject's module, and the root keeps the order of the run, the usage and the exit codes. No sentence stands in two of them (rows A5 to A7).
4. **Each new module has its test file, and the cases move with their units.** The file is the one `CONTRIBUTING.md` *The test layout* names for the module. The cases of a moved unit move to it in the commit that moves the unit. `tests/skills/test_broad_gate.py` keeps the cases of the units the root keeps.
5. **Each place that cites, loads or imports a moved unit is re-pointed in the commit that moves it.** The places the search of G6 printed are: `.github/scripts/release_mark.py`, `.github/workflows/publish-release.yml`, `agents/inspector.md`, `docs/running/the-broad-gate.md` (the one citation D6 names), `evals/scripts/rule_cases.py`, `lib/fields.py`, `lib/file_length.py`, `lib/lines.py`, `lib/optin.py`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md`, `skills/code-review/scripts/chain_check.py`, `skills/implement/scripts/agentic.py`, `skills/settle/scripts/settle.py`, `skills/verify/orchestration.md`, `skills/verify/scripts/stamp.py`, `templates/setup/config.md`, `tests/censuses.py`, `tests/conftest.py`, `tests/test_censuses.py`, and the test files under `tests/behaviour/`, `tests/lib/`, `tests/skills/` and `tests/text/` that the same search printed. A place that names the root as a file, or a unit the root keeps, holds as it stands. `docs/checks/the-pull-request-check.md` holds a check line alone, which `## Rule changes` re-points.
6. **Rule 3 of the criterion is a row a reader can take in, and its account is a section.** In `templates/setup/config.md`, the row of rule 3 keeps the rule and a *Why* cell that gives the reason in a sentence or two and cites the new section. The sentences the cell held move, as paragraphs with their bold leads, to the section H4 names, directly below *The criterion for choosing a value*. No sentence changes what it says. Each citation of rule 3 that names what those sentences say, in `skills/verify/orchestration.md` and in the gate's comment, is re-pointed to the section, and the cases that read the row read the section (row A8).
7. **The reading after the change, and the row that keeps the comparison open.** The orchestrator takes the reading of phase 4's *Verified by* cell. Phase 4 also adds one row to `agentory/follow-up.md` *Schedulable items with nowhere else to go*, answered by the repository owner: whether the first crafter phase after this work's release that changes a function of a gate module, read with `agentic cost` on its transcript, holds less context at its last call than the 367,911 tokens #1751 measured, with the instruction that as much or more sends the split of *Scope* item 3 to the weighing of `skills/core/SKILL.md` *The rule a mechanism is kept against*.

Out:

- **A `File length` key for this repository.** Its numbers and paths are a person's (Q1). The work sets none.
- **A split of the other shipped modules past 2,000 lines** (G2). Each is a work item of its own size, and the reading of *Scope* item 7 says first whether a split buys what it costs.
- **A change to what the gate prints, refuses or writes.** *Scope* item 3 is a move.
- **`tests/skills/test_session_cost.py`'s size.** The work adds cases to it and splits nothing of it.
- **A gate change made so that a phase of this work can be measured.** D8 of `frame/plan.md` says why.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The line names its numbers | Given a transcript whose calls carry input counts and whose last third's mean is more than 1.5 times its first third's. When `agentic cost <transcript>` prints. Then the `context` line states the first call's context and the last call's context, each under the label H3 gives it, and states the two means under labels that say each is a mean over a third of the calls. No number of the line stands without its label | a case of `tests/skills/test_session_cost.py` over a transcript whose first call, first-third mean, last-third mean and last call are four different numbers, asserting each number beside its label |
| A2. A run that did not grow | Given a transcript with one counted call or more whose means do not pass the threshold, or with fewer than three counted calls. When the report prints. Then the first and the last call's context still print under H3's labels, and the report says nothing of later calls costing more. Given a transcript with no counted call, no `context` line prints | cases of the same file, one for each given |
| A3. The machine reading | Given `agentic cost --json <transcript>`. Then the object carries the first call's and the last call's context beside `context_growth`, which keeps its three means, so a reader of an older reading finds the key it read | a case of the same file |
| A4. The rule batches | Given the tree's `skills/implement/SKILL.md`. Then its rule on mutation runs says what H5 states, and `agents/crafter.md` step 6 cites that rule by a lead the file holds | the cited-section case of `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and a case that reads the two files in the tree |
| A5. The gate answers as it did | Given the tree after phases 2 and 3. When `agentic gate` runs in any of its forms. Then each line it prints, each exit code and each line it writes to `trail/gate.md` is what the tree at `d6cc96733` gave for the same input | the moved cases, and the move check with its mutation table (phases 2 and 3) |
| A6. A copy that lacks a part | Given a copy of the plugin in which one of H1's modules is absent. When the gate runs. Then it exits 2 with `lib/sibling.py`'s sentence naming the absent file, and nothing ran | a case over a copied plugin with one module removed |
| A7. An installed gate hands over to the tree's | Given the installed plugin's `agentic gate --preflight` run in this repository, whose tree ships the split gate. Then the installed copy hands the run to the tree's root, the tree's root loads the tree's parts, and stderr names the copy that ran as `tree`. Given the tree's root run directly, the same | the run on the real path of phase 3's *Verified by* cell |
| A8. Rule 3 reads in parts | Given the tree's `templates/setup/config.md`. Then the row of rule 3 holds the rule and cites the section of H4, that section holds each sentence the row's *Why* cell held at `d6cc96733`, and the citers of *Scope* item 6 name the section | cases that read the template and the citing files in the tree; the cited-section case |
| A9. Another program finds the units | Given `.github/scripts/release_mark.py` on the tree after phase 3. Then it reads `read_record` and `suite_counts` from the modules H2 places them in, and its cases pass | `tests/github/test_release_mark.py` |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The gate's modules, each a file of `skills/verify/scripts/`, with the subject each answers for: `gate_pieces.py`, how a gate module finds the plugin, loads its other modules and asks git, and the refusal every part raises; `gate_copy.py`, which copy of the gate runs and what the report says of it; `gate_base.py`, which commit the base is and which ref it came from; `gate_key.py`, reading the `Broad gate` key and refusing a value the gate would not run as written; `gate_check.py`, running one check and keeping its output; `gate_record.py`, loading the pytest recorder and reading the record a run left; `gate_compare.py`, the word each failing file reads, from the second run and the run at the base; `gate_file.py`, writing `trail/gate.md`; `gate_report.py`, the panel and the lines of the passing and failing forms; `broad_gate.py`, the root | phase 3, which adds modules beside phase 2's; each citing place of *Scope* item 5; a person who opens the directory |
| H2 | Where each unit of `broad_gate.py` at `d6cc96733` lives after the split, each under its own name. `gate_pieces.py`: `Refused`, `git`, `gitcmd_module`, `stamp_module`. `gate_copy.py`: `GATE_REL`, `CORE`, `shipped_gate`, `plugin_version`, `copy_origin`, `gate_copy`, `running_line`, `redirect_line`. `gate_base.py`: `REMOTE_BASE`, `REMOTE_LABEL`, `UPSTREAM_BASE`, `Base`, `moved_line`, `short_commit`, `names_a_branch`, `a_runner_could_hold`, `resolve_base`. `gate_key.py`: `KEY`, `agentory_home`, `broad_command`, `missing_row`, `wholly_substituted`, `CMD_EXE`, `CMD_CUT`, `CMD_SEPARATORS`, `CMD_WORD`, `cmd_exe_reads`, `cmd_cut`, `command_names`, `names_in_a_directory`, `listed`, `backslashed`, `in_root`, `not_read_line`, `not_as_written`. `gate_check.py`: `SUITE`, `CHAIN_NAME`, `MODE_NAME`, `QUOTED`, `Check`, `run`. `gate_record.py`: `RECORDER_DIR`, `RECORDER`, `RECORD_KEY_VARIABLE`, `RECORD_DIR_VARIABLE`, `RECORDS`, `BASE_RUN`, `AGAIN_RUN`, `record_key`, `records_dir`, `recording_env`, `RunRecord`, `record_path`, `RAN_TO_ITS_END`, `PASSED_EXITS`, `COLLECT_CATEGORY`, `read_record`. `gate_compare.py`: `NEW`, `ON_BASE`, `ONE_OF_TWO`, `FAILED_RE`, `failing_files`, `NOT_MEASURED`, `EARNS_THE_WORD`, `NO_RECORD_CAUSES`, `NO_RECORD_AT_HEAD`, `NO_RECORD`, `NOT_REACHED`, `UNPLACED_AT_BASE`, `UNENDED_AT_BASE`, `UNREAD_AT_BASE`, `NOT_CHECKED_OUT`, `base_word`, `words_of_two_runs`, `compare_at_base`. `gate_file.py`: `once_line`, `failed_line`, `_held_record`, `_write_record`, `write_failed_lines`, `write_gate_file`, `grew_value`, `LEFT_OUT`, `_left_out`. `gate_report.py`: `SUMMARY_ORDER`, `PLURALS`, `suite_counts`, `GREW_LINE`, `grown`, `grew_lines`, `rounds_rows`, `panel`, `failure_lines`, `COMPARED_AT_BASE`, `NAMED_BY_FAILED_LINES`, `BASE_NOT_CHECKED_OUT`, `AGAIN_LINE`, `ONCE_HEADING`, `once_rows`, `UNPLACED`, `UNENDED_HERE`, `NOT_PASSED_AT_EXIT_0`, `UNREAD_HERE`, `NO_RECORD_HERE`. `broad_gate.py` keeps `GATE_PASSED`, `GATE_FAILED`, `failed_form`, `report_lines`, `PREFLIGHT_PASSED`, `PREFLIGHT_FAILED`, `PREFLIGHT_TAIL`, `ROW_NOT_RUN`, `PREFLIGHT_RECORD`, `preflight_line`, `gate`, `INVOKED_AS_VAR`, `CELL_UNCOMMITTED`, `LINES_UNCOMMITTED`, `uncommitted_line`, `main`. The path constants and the `console` binding of the head section are left by a row of `frame/plan.md` *Alternatives considered* | each `path#name` citation of *Scope* item 5 and the case of G7 that holds it; `.github/scripts/release_mark.py` (G15); the test files that load a gate module; phase 3, which reads phase 2's modules |
| H3 | The labels of the `context` line: `first call` and `last call` for the two calls' context, and for the means the words `mean of the first third` and `mean of the last third`. Each call's context is the count `session_cost.py` already takes for a turn, the one `token_thirds` averages | the orchestrator that reads the line in phase 4's run, and each later reader of `agentic cost`; the cases of A1 and A2 |
| H4 | The heading of the section rule 3's account moves to: `### What the gate reads when a test fails`, in `templates/setup/config.md`, directly below *The criterion for choosing a value* | the citers of *Scope* item 6, the operation of `## Rule changes` that re-points the policy root's citation, and the cited-section case |
| H5 | The rule's lead in `skills/implement/SKILL.md`: `**Mutation-test every unit that adds behaviour, and batch the mutants of one file in one call.**` Under it: the mutants of one file whose cases one `--tests` command runs go in one `agentic mutate` call, one `--replace` pair each, with `-x` in `--tests`; a second call is for another file or for cases another command runs; and `skills/verify/agentic-mutate.md` holds the verdicts of a batch | `agents/crafter.md` step 6, which cites the lead; a builder at step 6 |

## Rule changes

- change
  file: docs/running/the-broad-gate.md
  section: One act, one owner, and the owner is the orchestrator
  from: first line. `templates/setup/config.md` *The criterion for choosing a
    value*, rule 3, names the acts after the run loop that can turn the
    command's exit into 0, and says how the gate reads a run with that stop.
    check: tests/skills/test_broad_gate.py
  to: first line. `templates/setup/config.md` *What the gate reads when a
    test fails* names the acts after the run loop that can turn the
    command's exit into 0, and says how the gate reads a run with that stop.
    check: tests/skills/test_broad_gate.py tests/skills/test_gate_record.py
- change
  file: docs/running/the-broad-gate.md
  section: One act, one owner, and the owner is the orchestrator
  from: a cleared work item.
    check: tests/skills/test_broad_gate.py
  to: a cleared work item.
    check: tests/skills/test_broad_gate.py tests/skills/test_gate_report.py
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: documents the key, and it is three rules rather than an example.
    check: tests/skills/test_broad_gate.py
  to: documents the key, and it is three rules rather than an example.
    check: tests/skills/test_gate_key.py
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: whose gate the branch did not change it says nothing a reader acts on.
    check: tests/skills/test_broad_gate.py
  to: whose gate the branch did not change it says nothing a reader acts on.
    check: tests/skills/test_gate_copy.py tests/skills/test_broad_gate.py
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: owner, `templates/setup/config.md` *Broad gate*.
    check: tests/skills/test_broad_gate.py
  to: owner, `templates/setup/config.md` *Broad gate*.
    check: tests/skills/test_gate_key.py
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: check: tests/skills/test_broad_gate.py tests/skills/test_chain_check.py
  to: check: tests/skills/test_gate_file.py tests/skills/test_chain_check.py

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The units of the gate's module that answer for another subject than the command | `skills/verify/scripts/broad_gate.py#resolve_base`, and in the same file each other unit H2 places outside `broad_gate.py` | the module H2 names for the unit, under the same name |
| The classes of the moved units | `tests/skills/test_broad_gate.py#Test_resolve_base`, and in the same file the class of each other unit H2 places outside `broad_gate.py` | the test file of the unit's module (*Scope* item 4) |
| The paragraphs of the module docstring that state one subject's behaviour | `skills/verify/scripts/broad_gate.py`, the module docstring | the docstring of that subject's module (*Scope* item 3) |
| The rule that asks one `agentic mutate` command for each unit, with its one-pair example | `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the lead **Mutation-test every unit that adds behaviour, one command each** | the rule H5 states, written in its place |
| The sentences of rule 3's *Why* cell | `templates/setup/config.md` *The criterion for choosing a value*, the row of rule 3 | the section H4 names |
| The `context` line's wording that states two numbers with no name | `skills/verify/scripts/session_cost.py`, the report's `context` line | the line of A1, written in its place; the cases that pin the old wording are rewritten to it |

The work adds no mechanism, so nothing is owed in return for one.

Framed 2026-12-02 by framer, before the build.
