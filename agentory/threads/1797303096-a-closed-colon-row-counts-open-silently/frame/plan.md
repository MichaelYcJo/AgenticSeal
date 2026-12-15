# Implementation Plan: 1797303096-a-closed-colon-row-counts-open-silently

## Technical context

The tree as read at `ead72190`.

- `lib/gaps.py`, the one reader of a closing memo's `## Not verified`. How it reads a row's first word, and that nothing it returns names a near miss, is `frame/design.md` G2.
- `skills/verify/scripts/unverified_check.py`, the `agentic unverified` command, which prints each open row a memo holds (G1).
- `skills/settle/scripts/settle.py`, which lists the open rows of released work items in its dry run and under `--apply` (G3).
- The plan assumes every program that reads the reader's result is in the tree and changes in this one phase: `frame/design.md` G7.
- `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*, the text a memo's writer reads for how a row closes.
- The test files `tests/lib/test_gaps.py`, `tests/skills/test_unverified_check.py` and `tests/skills/test_settle.py`, under the layout rule of `frame/design.md` G10.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Name a row whose first word, case ignored, is `closed` alone or `closed` followed by a character that is no letter, digit or underscore, and is not `closed` (`frame/design.md` H1). | A row whose own item opens with a word such as `closed-loop` is named though its writer meant no close. The row stays open, as it is at `ead72190`, and the reader of the line ignores it. | chosen: it names every spelling the issue reports and the capitalised ones #1167 met (`frame/design.md` G6, G8), with one pattern and no list of spellings, which `skills/core/SKILL.md` *The rule a mechanism is kept against* forbids. It takes the shape `lib/items.py` gives a line that opens like the no-change block (G5), so the plugin's two "opens like" readings agree. |
| Name a first word that opens with `closed` case-sensitively, `closedness` and `closed-loop` among them, as the issue's *Asked* item words it. | `Closed: <text>` and `CLOSED <text>` stay open with no line, the same silence the issue reports, and `closedness` is named though it is another word. | rejected: the capitalised word is a spelling #1167's cases already hold as an open row (`frame/design.md` G8), and a word that only begins with the letters is no misspelling of the closing word. |
| Name only a first word that is `closed` with punctuation glued after it, listing the punctuation. | A writer's spelling outside the list, such as an em dash or a semicolon, stays silent, and each new one asks for another entry. | rejected: a list of spellings is what `skills/core/SKILL.md` *The rule a mechanism is kept against* forbids a script to carry. |
| Read `closed:` and the other near spellings as closing the row. | A row whose writer wrote `closed:` above an item still open would read as closed, the dangerous direction, and every new spelling widens what closes. | rejected: the same clause forbids it, and #1167 decided the word is read exactly (`frame/design.md` G8). |
| Refuse the memo at the row's line, as the reader refuses a bare `closed`. | The memo becomes unreadable: `agentic unverified` exits 1 and prints none of its open rows, and `agentic settle` lists it as a record it cannot read. One near spelling blocks the whole record's count. | rejected: the issue asks for the row to stay open, and the core's clause has a script decide nothing on a line it names as not read. |
| The naming stands in `lib/gaps.py`, and each command that prints an open row asks it there (H1). | None found: both printing commands already load the module (G7). | chosen: `lib/gaps.py` answers for how a row of the section reads, the closing word among it, so the naming is no new subject and needs no module of its own. One reading for every reader is what the module's own docstring states of it. |
| Each command spells the naming itself. | The two commands can name different rows for one memo, and the settle can keep a directory the other command reports differently. | rejected: two readings of one form drift, which is why `lib/gaps.py` exists. |
| Keep `agentic settle` out, naming only in `agentic unverified` as the issue's *Done when* words it. | A settling session that closes a row as `closed:` at step 6 of `skills/settle/SKILL.md` sees `--apply` keep the directory with the same silence (`frame/design.md` G3). | rejected: the defect belongs to every listing of an open row that the reader feeds, contract rule 12, and the settle is the one other listing. |
| Print the named line as a GitHub annotation, or count named rows in the summary line. | The command's annotations today are its refusals, so a named row would read beside them as one; a third count would be a number of rows that are already counted open. | rejected: no workflow runs the command (`docs/checks/the-unverified-record.md`), so an annotation reaches nobody, and the line beneath its row says what a count would. |
| How the reader hands a named row to its callers: a value beside each open row, a separate call on the Item cell, or another return value. | None found: every caller is in the tree and changes in this phase (`frame/design.md` G7), and no program reads the commands' output. | left to the build: no other person, program or later phase breaks on either way. |
| Where H2's line stands among the settle dry run's lines for one row, before or after the lines naming the paths the row cites. | None found. | left to the build: a person reads the row's lines together, and no program reads them. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A row of a closing memo written `closed: <text>`, or with another near spelling of the closing word, is named by `agentic unverified` and `agentic settle` with the spelling that closes it, and still counts open. `frame/design.md` *Scope* items 1 to 5; H1 and H2. | `bin/test tests/lib/test_gaps.py tests/skills/test_unverified_check.py tests/skills/test_settle.py -q`; `bin/test tests/text tests/behaviour -q`, which holds the tree-wide files and `agentic rules --check` over the check line the `add` writes. The issue's *Done when* on the real path: `bin/agentic unverified <dir>`, `<dir>` being a scratch directory holding one `gaps.md` whose `## Not verified` holds a `closed: <text>` row, a `closed G4: <text>` row and a `closed <text>` row. The run prints H2's line beneath the `closed:` row's `open` line, counts it open and the other two closed, and exits 0. | 78183c2a |

## Overlap with the release

On 2026-12-15 each branch the spawn names for the release's other items stood at the base `ead72190`, holding no frame, and each item's issue was read with `gh issue view`. Two items meet where both change one file. The issues of #1986, #1985, #1983 and #1981 name scripts or gates whose rows stand in the table that this work's `## Rule changes` changes, and #1979's names the builder's texts, of which `skills/implement/SKILL.md` is one. Whether each changes those files is its frame's to state, so each row holds where that frame does.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1986 | `docs/running/what-a-script-gates.md` *The checks*, where its frame changes the `agentic pr-merge` row | #1987 | This work changes two other rows of the table, a few words each. The smaller diff is likelier to clear first, and the item that merges later merges the release branch and keeps both rows' text, as `skills/implement/SKILL.md` *Document layout* states for two items that write one section. |
| #1985 | The same section, where its frame changes the broad gate's row or the inspector's | #1987 | The same grounds as #1986's row. |
| #1983 | The same section, where its frame changes the broad gate's row or the inspector's | #1987 | The same grounds as #1986's row. |
| #1981 | The same section, where its frame changes the row of `agentic layout --check` or of the broad gate | #1987 | The same grounds as #1986's row. |
| #1979 | `skills/implement/SKILL.md`, where its frame changes the builder's reading of a phase's boundary set there | #1987 | This work adds one sentence to *4. The closing memo holds only what the diff cannot show*, a section the boundary set is not stated in, so the two edits stand apart and the later merge takes both. |

#1978, #1980 and #1982 name tests, measurement scripts and agents' reads outside every file this work changes, and none reads `lib/gaps.py` or what its commands print, so none meets this work.

## Operational impact

- **Failure direction**: neither. The change adds a line to two commands' reports and changes no exit code, no count and no directory the settle keeps. A wrong name costs its reader one line to ignore, and a missed name is the silence at `ead72190`.
- **Prompt budget**: the change asks a person nothing.
- **Platforms not tested**: none that the change can differ on. It reads text with Python's standard library and inspects no process, and CI's Linux and Windows legs run its cases.
- **What it reads**: the first word of the Item cell of a row in the one `## Not verified` table, as `frame/design.md` H1 states, and no other section or cell (S8). Whether a named row meant to close is the judgment of the orchestrator at the step of `skills/code-review/gate-to-pull-request.md` that runs `agentic unverified <item>`, of the inspector reading the rows at step 4 of `agents/inspector.md`, and of the settling session at the settle.
- No migration, environment variable, dependency or compatibility break.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against #1987 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back on 2026-12-15, committed with this row. The issue's *Done when* instance, a row written `closed: <text>`, is scenario S1 and phase 1's *Verified by* run on the real path; Asked 1's row staying open is *Scope* item 1 and S1; `## Removes` holds the no-change block, so the route's one review stands. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-15 | Which frame statement this corrects: `frame/design.md` *User scenarios & acceptance*, row S8, its *Verifiable how* cell, "A case of `tests/lib/test_gaps.py`". In its place: a case of `tests/skills/test_unverified_check.py`'s class for `main`, which runs `agentic unverified` over a memo holding a `closed: <text>` line under `## Not done` and a closed row whose second cell begins with `closed:`, and asserts that no named line is printed; the case fails where `main` names the second cell. | `round-1#2` showed the case at `tests/lib/test_gaps.py` cannot fail on S8, since the reader that would name another cell is the command, not `lib/gaps.py`; the round's paste-ready case stands in `test_unverified_check.py`. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-15 | Which prefix the pull request's title takes: `fix:`. A `## Not verified` row whose first word looks like `closed` and is not it was counted open with no line saying why; `agentic unverified` and `agentic settle` now name it beneath the row with the spelling that closes a row, and counts and exit codes stay as they were. | `git diff --stat ead72190 HEAD` outside the records: `lib/gaps.py`, `skills/verify/scripts/unverified_check.py`, `skills/settle/scripts/settle.py`, `skills/implement/SKILL.md`, two policy documents and three test files; a reading that left a person no line is repaired, and nothing a user relies on is removed. | `skills/commit-pr-convention/SKILL.md` *Commit messages* prefix table |
