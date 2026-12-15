# Design: 1797303096-a-closed-colon-row-counts-open-silently

## Grounding

The tree as read at `ead72190`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script names as not read a line that looks like one of its form's and is not one, and decides nothing on it. No script carries a list of the spellings a label is written in. This fixes *Scope* items 1 to 3: the row is named and stays open, no count and no exit code changes for it, and no spelling other than `closed` closes a row (`frame/plan.md` *Alternatives considered*, the rows on the reading and on an error). |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A change to a gate states its failure direction, its prompt budget, the platforms not tested and what it reads. A gate names a line as not read only within the scope where it reads the form, and each edge of that scope carries a case. This fixes the acceptance rows S4 and S8 and `frame/plan.md` *Operational impact*. |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* | A row closes where its Item cell opens with the word `closed`, lower case, then the item. An unmarked row counts open. This work keeps both, and *Scope* item 4 adds what the two commands print for a row spelt otherwise. |
| `docs/checks/the-unverified-record.md` *The unverified record* and `docs/running/what-a-script-gates.md` *The checks* | The first states what `unverified_check.py` reads. The second's rows for `agentic unverified` and `agentic settle` list what each names as not read. Both gain the named row, by the operations of `## Rule changes`. |

- **G1, the symptom, `executed`.** `agentic unverified`, run from a `git clone --no-local` of the worktree at `ead72190` over one `gaps.md` holding the rows `closed: foo`, `closed G4: foo`, `closed foo`, `Closed bar` and `closed-loop control on Windows`, printed `3 open · 2 closed`. It printed the `closed: foo`, `Closed bar` and `closed-loop` rows each as an `open` line and printed nothing else about them. It exited 0. Command, from a scratch directory holding the memo: `python3 <clone>/skills/verify/scripts/unverified_check.py agentory/threads`, `<clone>` being the clone's path.
- **G2, what produces the symptom, `read`.** `lib/gaps.py` takes an Item cell's first word as its text up to the first whitespace, after its normalisation of invisible characters. It reads the row as closed only where that word is exactly `closed`. Every other first word puts the row among the open rows and adds nothing to the refusals, so no reader of the module has a line to print. The producer stands in the repository and is what the issue asks to change, so the frame changes it as the issue asks.
- **G3, the settle meets the same row, `executed` and `read`.** `lib/gaps.py`'s list of a work item's open rows, called from the same clone on the same memo, returned `closed: foo`, `Closed bar` and `closed-loop control on Windows` as open items with nothing beside them. `skills/settle/scripts/settle.py` prints each such item as `open in gaps.md: <item>`, under the dry run's open rows and under `--apply`'s line that keeps the directory. That line tells the settling session to close each row with `closed` and what closed it (`read`). A settling session that writes `closed:` is told nothing more.
- **G4, the row recurs, `executed`.** `git log -G '^\| closed: ' -- 'agentory/threads/*/gaps.md'` lists commit `8d8732fa` (#1896), which `main` and `release/next` hold. It added a `## Not verified` row opening `closed: the broad gate`. The issue reports a second one, G4 of #1938's `gaps.md` in milestone `release: 0.60.0`. This frame did not read that row: the settle commit `ead72190` removed #1938's directory, and the issue is its source.
- **G5, a precedent for "opens like", `read`.** `lib/items.py` reads a first line that opens like the no-change block as the word `nothing` in any case, ending at a word boundary, and has its reader name the line as one it did not read. The reading of *Scope* item 1 takes the same shape for the word `closed`.
- **G6, the chosen reading over spellings, `executed`.** A probe, `<scratch>/test_tmp_near_closed.py`, `<scratch>` being the framer's scratch directory, ran Python's `re` with `closed\b` matched at the word's start, case ignored, and excluded the word `closed` itself. It named `closed:`, `closed.`, `closed,`, `Closed`, `CLOSED:`, `closed-loop` and `closed` followed by an em dash. It named none of `closed`, `closedness`, `enclosed`, `closed_x` and a check-mark emoji followed by `closed`.
- **G7, every caller of the reader is in the tree, `executed`.** `git grep -n 'lib/gaps.py'` and a `git grep` for the module's functions list three programs that load it. `skills/verify/scripts/unverified_check.py` reads one memo through it. `skills/settle/scripts/settle.py` reads a work item's open rows and closed rows through it. `skills/code-review/scripts/pr_body.py` reads its heading constant alone. No program reads `agentic unverified`'s standard output: `git grep` for the command's name and script lists tests, documents and the `agentic` dispatcher. The plan's structural assumption that every reader of the reader's result changes in one phase stands on this.
- **G8, the existing cases stay true, `read`.** `tests/lib/test_gaps.py` `Test_parse_section` holds `closed.`, `closed:`, `Closed` and `CLOSED` rows as open with no refusal, which #1167 *Scope* item 9 decided. The named line is no refusal, so those assertions still hold and no case is removed, moved or narrowed.
- **G9, what the orchestrator already reads, `read`.** `skills/code-review/gate-to-pull-request.md` has the orchestrator run `agentic unverified <item>` before the preflight, read its exit code, and take each row the command prints as open whose answerer is the orchestrator. The named line reaches the orchestrator in that output, so that text needs no change.
- **G10, what a check of the tree holds the phase's commit to, `read`.** `CONTRIBUTING.md` *The test layout*: `bin/agentic layout --check` refuses a test file that lacks a `Test_<name>` class, with a `test_accepts_` and a `test_refuses_` case, for each public top-level function of its module, and each module's test file ends with its census case. `agentic rules --check` reads the check line the `## Rule changes` `add` writes. `agentory/config.json` declares no `File length` key, so no limit bounds the files the work grows.

## Scope

In:

1. **`lib/gaps.py` names a row whose first word looks like `closed` and is not it.** The reading is H1's. The row stays among the open rows, and the module's refusals, its open count and its closed count do not change for it. The module's docstring sentence on the silent direction states the named row. This serves S1 to S5, S7 and S8.
2. **`skills/verify/scripts/unverified_check.py` prints H2's line beneath the row's `open` line.** Its exit codes, its per-file count line and its summary line stay as they are. Its docstring states the named row where it states what the reader reads. This serves S1 to S5.
3. **`skills/settle/scripts/settle.py` prints H2's line beneath each such row's `open in gaps.md:` line**, in the dry run's open rows and in `--apply`'s listing of a kept directory. Which directory `--apply` keeps or removes does not change. The settling session closes rows by hand (G3), so the settle meets the same row as `agentic unverified` does. This serves S6.
4. **`skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* states the named row**: a row whose first word looks like the word `closed` and is not it counts open, and `agentic unverified` and `agentic settle` name it with the spelling that closes a row. The sentence stands beside the paragraph that opens "An unmarked row counts open". The memo's writer reads that section for how a row closes.
5. **The operations of `## Rule changes`**, which the build writes into the policy root.

Out:

- **Reading `closed:` or any other spelling as closed.** `skills/core/SKILL.md` *The rule a mechanism is kept against* forbids a list of spellings, and #1167 decided the word is read exactly (G8).
- **A first word with a character before `closed`**, such as `**closed**`, `` `closed` `` or an emoji before the word. The issue asks for a first word that opens with `closed`. Naming these would need a list of the characters that may stand before the word, which the same clause forbids. Such a row stays open and unnamed, as it is at `ead72190` (S4).
- **`skills/code-review/gate-to-pull-request.md` and `agents/inspector.md`.** The orchestrator meets the line in output it already reads (G9), and the inspector reads the rows themselves. Both files are #1985's and #1983's subject in this release.
- **The texts that tell a writer to close a row**, such as `skills/settle/SKILL.md` step 6 and `docs/checks/the-fold.md`. They state no spelling that this work changes. The named line gives the spelling at the row that missed it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a colon after the word | Given a `## Not verified` row whose Item cell reads `closed: <text>`, when `agentic unverified` reads the memo, then it prints the row's `open` line, prints H2's line beneath it naming `closed:`, counts the row open and exits 0. | A case of `tests/skills/test_unverified_check.py`'s class for `main`; the run on the real path of `frame/plan.md` *Phases*, phase 1. |
| S2 the spellings that close | Given rows reading `closed G4: <text>` and `closed <text>`, when the command reads the memo, then both count closed and no H2 line is printed for either. | A case of the same class. |
| S3 other first words that look like the word | Given rows whose first words are `closed.`, `Closed`, `CLOSED:` and `closed-loop`, when the reader reads the section, then each row is open and named. | Cases of `tests/lib/test_gaps.py` for the unit that names a row. |
| S4 first words the reading leaves alone | Given rows whose first words are `closedness`, `enclosed`, `**closed**`, a check-mark emoji followed by `closed`, and a word that does not hold `closed`, when the reader reads the section, then each row is open and none is named. | Cases of the same class. |
| S5 a memo the reader refuses | Given a memo whose section the reader refuses at a line, and which also holds a `closed: <text>` row, when `agentic unverified` reads it, then it prints the refusal and exits 1 as at `ead72190`, and prints no H2 line, since it prints no open row of a memo it cannot read. | A case of the class for `main`. |
| S6 the settle | Given a released work item whose `gaps.md` holds a `closed: <text>` row, when `agentic settle` runs its dry run and `--apply`, then each prints H2's line beneath the row's `open in gaps.md:` line, and `--apply` keeps the directory as it keeps one with any open row. | Cases of `tests/skills/test_settle.py`. |
| S7 a bare word | Given a row whose Item cell is `closed` alone, when the reader reads it, then it refuses the row as a bare `closed`, as at `ead72190`, and names nothing. | The existing case `test_refuses_a_bare_word` of `tests/lib/test_gaps.py`. |
| S8 the edge of the form | Given a `closed: <text>` line under `## Not done`, and a closed row whose second cell begins with `closed:`, when the reader reads the memo, then it names neither, since it reads the first word of a `## Not verified` Item cell alone. | A case of `tests/lib/test_gaps.py`. |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The reading that names a row.** A row of the one `## Not verified` table is named where the first word of its Item cell, taken as `lib/gaps.py` takes it for the closing word (its normalisation of invisible characters, then the text up to the first whitespace), is not `closed` and, case ignored, is `closed` alone or `closed` followed by a character that is no letter, digit or underscore. A named row stays an open row. The reading stands in `lib/gaps.py` alone, and each program that prints a named row asks it there. | `skills/verify/scripts/unverified_check.py` and `skills/settle/scripts/settle.py` |
| H2 | **The named line.** One line beneath the row's line in each listing a person reads: `agentic unverified`'s `open  <item>  —  <who>` line, and `agentic settle`'s `open in gaps.md: <item>` line. It names the row's first word as the row holds it, in a code span. It says the row is counted open. It gives the spelling that closes a row: the word `closed`, lower case, then a space, then the item. It is printed as a line of the report and changes no exit code. Its full wording is the build's, and a case pins it (contract rule 14). | The orchestrator at the step of `skills/code-review/gate-to-pull-request.md` that runs `agentic unverified <item>`; the settling session reading `agentic settle`; a person running either command |

## Rule changes

- add
  file: docs/checks/the-unverified-record.md
  section: The unverified record
  to: **A `## Not verified` row whose first word looks like `closed` and is
    not it is counted open, and the reader names it with the spelling that
    closes a row.** The first word is the Item cell's text up to its first
    whitespace. It looks like `closed` where, in any case, it is `closed`
    alone or `closed` followed by a character that is no letter, digit or
    underscore, as `closed:`, `closed.` and `Closed` are.
    `agentic unverified` prints the line beneath the row's `open` line, and
    `agentic settle` prints it beneath the row's `open in gaps.md:` line.
    Neither changes a count or an exit code for it. In milestone
    `release: 0.60.0` a row written `closed: <text>` stood open with no line
    saying why, and finding the cause took a read of `lib/gaps.py`. Whether
    the row meant to close is the judgment of whoever reads it.
    check: tests/lib/test_gaps.py tests/skills/test_unverified_check.py tests/skills/test_settle.py
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: fails on a section it cannot read, never on an open row; names a near heading and a near block
  to: fails on a section it cannot read, never on an open row; names a near heading, a near block, and an open row whose first word looks like `closed` and is not it
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a file in a work item's directory with the name of a record it reads, at another path, is named and removed with the directory
  to: a file in a work item's directory with the name of a record it reads, at another path, is named and removed with the directory; an open row whose first word looks like `closed` and is not it is named beneath the row and keeps its directory as every open row does

## Removes

- nothing
  why: The work adds a line to the report of a reader that already stands, and takes no gate, check, hook, rule or test out of the tree (G8). Nothing that stands names the row the line names: at `ead72190` the reader prints nothing for it (G1), and in #1938 the cause was found by a read of the reader's code, after the inspector had withheld on the row (the issue). The record the line answers is the two `closed:` rows of G4, so no mechanism can go in its place.

Framed 2026-12-15 by framer, before the build.
