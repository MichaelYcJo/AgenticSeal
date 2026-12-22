#!/usr/bin/env python3
"""agentic pr-body: a pull request body, the work item's first part, its
`pr.<lang>.md` where the two language keys differ and its `pr.md`, and then
the part its other records hold, copied from them.

  agentic pr-body <item> --body <file>           write the body
  agentic pr-body <item> --body <file> --check   say whether it is still theirs
  agentic pr-body <item> --records               say whether the records compose

**`--records` writes nothing and reads no `pr.<lang>.md` or inspection mark
for the body, and reads `pr.md` and each other file of the work item for this
machine's paths and for nothing else.** It composes the part below the line
`HEADING` holds from the records, as the write form does, and checks the two
language keys, so the orchestrator learns before it spawns the inspector,
which reads no body, whether a record would make the body refuse. It exits 0
where nothing is refused, 1 with one `refused:` line for each cause in the
write form's spelling, and 2 where `--body` or `--check` stands beside it. It measures the body against
`LIMIT` with no first part and no `--base`: a body it passed can still be
refused for its length at the write, which a shorter `pr.md` repairs.

Either mode takes `--base <base>`, the base the pull request merges into,
as a revision git resolves in the work item's checkout, such as
`origin/<branch>`. The inspection mark is then read against that base, as
the pull request's check reads it, so a merge of a base that moved after the
inspection keeps the mark where the merge brought only the base's commits.
A base git cannot resolve writes no mark and is named. Without it the mark
is read against the base the inspection's own `target:` line names.

A body written by hand restates the records, and a sentence of it can restate
one wrongly. This
writes the part of the body below the line `HEADING` holds from the records
themselves: the quotes' section, the changelog fragment, the section `REMOVES` of
`frame/design.md` and the section `OPERATIONAL` of `frame/plan.md`, the plan's
`## Phases` section and the phase records' paths, each round record's `aicd`
blocks and its findings' headings, the broad run's `aicd` blocks,
`gaps.md`'s `## Not verified` and `## Not done` sections, and every line of
`frame/questions.md` but its title, each heading among them one level down. It
copies lines and composes none but fixed ones, the screenshots' links and the
path's drawing: no count, no summary, no rewording. Each section opens with a line of
`FIXED` naming its source, and a record that is not there is named by its
own line of `FIXED`. So is a table of `frame/questions.md` that holds no
row, in the table's place, and a `frame/questions.md` that holds no table
line, after its copy, each as `lib/questions.py` reads the file, the one
reader `agentic path` draws the questions by.

**A line that names this machine's path is refused** by `--records` and the
write form, at the line, whichever file under the work item's directory holds
it: `inspection.md`, `pr.md`, each `pr.<lang>.md`, `routing.md` and a keep
file among them, and not only the records the body copies. The paths are two,
the home directory as `os.path.expanduser("~")` gives it and the path of each
worktree of the repository as git lists them, each read exactly by
`lib/machine_paths.py`, which states the reading. The refusal says which of
the two the line names and prints neither path, and the write form writes no
body file. `--check` and the pull request's check, which read the body by
`compared`, read no machine path: their runner is not the machine that wrote
the records. A home directory that is no absolute path or is the filesystem's
root, and a worktree listing git does not give, are named on the line opening
`agentic pr-body:` as not read, and change no exit code. A file that is not
UTF-8 text is not read, and a path of the temporary directory or of another
login's home directory is named by nothing.

**A row of `frame/questions.md` is refused**, whether or not the work item
holds a round record, at the row's line: where it holds no `Summary` cell or
an empty one, and where its `Status` other than `open` holds no `**` span
that is the name of an option of its `Options & what each implies` cell, each
fact as `lib/questions.py#facts` reads it, a row that lacks both named for
each. A table that reader refuses refuses no row: a note on the line opening
`agentic pr-body:` names the file and the reader's sentence.

**The quotes' section** is the one part no record holds as lines and the
command composes from rows: the `Judgment` and `Grounds` cells of the row of
`frame/plan.md` *Judgments of the run* that says why the title takes its
prefix, and the `Question` cell and then the `Default until answered` or
`Status` cell of each row of `frame/questions.md` a person answers, each in
one line `- "<cell>" (<coordinate>)`. `lib/body_quotes.py` states which
rows and which refusals: a plan with no prefix row or a second one, an empty
quoted cell, and a cell GitHub would misread are refused at the row's line.
A row whose `Who can answer` cell is none of the form's values, and a
questions' table whose header lacks a cell the quotes read, are named on
the line opening `agentic pr-body:` and decide nothing. The section opens
with `QUOTED` and a line of `FROM_QUOTED`, stands after the inspection mark
and before the changelog's section, and is never folded. `--check` composes
it as the write form does, and a body line of it that differs is refused
naming the body's line and the row of the record it quotes.

The two frame sections are copied for every work item, each whole: every
line under its heading in its file, up to the next heading of level 2 or
higher or the file's end, with the heading itself left out and blank lines
at either end dropped. A heading below level 2 inside it is copied as it
stands, and where `REMOVES` is the last section of `frame/design.md` the
frame's mark and each `Reframed` line under it are lines of the section. A
file that holds the heading twice is refused at the second heading's line,
and a file that is not there, or that holds no such heading, is named by a
line of `FIXED` in the section's place. A heading spelt another way is
such a file: nothing is decided on it. The command reads no routing row
and judges of no work item whether it changes a gate.

The screenshots' links are the one section no record holds. Where git
carries files under the work item's `screenshots/` at HEAD, a section
`SHOTS_HEADING` opens, after the frame sections and before the fold, with
one line for each file, written by `lib/screenshots.py#links` from git's
listing and history in the work item's own checkout, as that module states.
It is outside the fold and never folded, so every image shows and every
link stands in the body. A work item with no such file has no section.
Where a `screenshots/` stands in the work item's directory on disk and git
cannot list HEAD there, the sentence `lib/screenshots.py#NOT_LISTED` joins
the inspection mark's on the line opening `agentic pr-body:`, and no exit
code changes. `--check` composes the section as the write form does, and a
body line of it that differs is refused naming the file by its path from
the repository's top.

The path's drawing is the other section no record holds. Where the work item
holds a round record, a section `PATH_HEADING` opens after the screenshots'
section and before the fold, with the line `PATH_FROM` and a `<details>` of
its own: `PATH_SUMMARY` followed by a blank line, the Mermaid flowchart
`run_path.py#section` draws, a blank line, the list under it, and
`</details>`. The flowchart is drawn in lanes (#1872): one `flowchart LR`
block that declares a `subgraph` for each lane holding a node, of the
person and the orchestrator, the parties that build and the parties that
check, each step's node in the lane of its kind, then the edges and the classes of the decisions, as
`run_path.py`'s docstring states, so a line of it differs from a body of an
earlier release and `--check` names that line. It holds the steps `agentic
path` draws that have ended but the runs of the gate and the inspections, in
the order and with the numbers `agentic path` gives them, each node its label
alone, among them
each question, judgment and change of the frame at the step the work item's
history places it, an open question too, and neither the step in progress
nor the rows `agentic path` lists at no step, with an answer that leads to a
step outside the section ending at `end`. The list holds the same steps,
each opening with its label and holding, as a nested item, the one short line
`agentic path` takes into it from its record: a question's summary and the
option its `Status` names, a round's count of findings by severity, a fix's
findings under each close's word and a change of the frame's headings
(#1873). It is drawn without reading `trail/gate.md` or `inspection.md`, so
a commit that changes only those, whatever commit either names, a merge of
the base and GitHub's merge of the branch into the base leave it as it
was. A line of the flowchart is `DRAWN`, read by none of the refusals of a
copied line, since a question's number and an edge's label stand in it as
entity codes. A line of the list
is a `Listed` naming the record its text is copied from, and is refused
there, by its path, where that text opens a fence or holds what
`CLOSER.misread` reads, as a copied line is refused (`_listed_causes`); a
`frame changed` step's lines meet none of those refusals, since
`lib/frame_parts.py` writes them through the same test. A work item with no
round record has no section, and its body is the one a release without the
section composes. The section folds last, after every other section a fold
shortens, to its heading and one `FOLDED` line naming `trail/rounds/`: a
reader reads the run by it on the page, and the sections `## Questions` and
`## Review rounds` hold the rows and the findings whole. A round record
`chain_check.py#round_read` refuses is refused here before the drawing is
read, as it is without the section. `--check` composes the section
as the write form does, and a body line of it that differs is refused naming
the body's line and the drawing's.

**The flow's section** (#1872) is the other section the builder's drawing
gives. Where `USER_FLOW` stands in the work item's directory and holds a line
after its title, a section `FLOW_HEADING` opens after the path's section, or
in its place where the body holds none, and before the fold, with the line
`FLOW_FROM` and every line of the file after its first, each copied whole
with the source `(USER_FLOW, line)`, blank lines at either end dropped. It is
outside every fold and never folded, as the screenshots' section is. Each of
its lines meets the refusals of any copied line, at its line of the file: a
fence no line closes, an issue-closing keyword outside a fence, a line equal
to `HEADING`, a `details` tag, and a path of this machine. A work item with no
such file has no such section and no line about its absence. The command
reads no `## User flow` of the frame and judges of no work item whether it
owes the drawing: the orchestrator does, at its step that obtains it
(`skills/code-review/orchestration.md` *Orchestrator: the rounds end with a
verifying round*). `--check` and `--records` compose the
section as the write form does.

One fixed line depends on a record's verdict: the inspection mark, `MARK`,
the plugin's icon at the default branch of the plugin's repository, stands
between `HEADING` and the changelog's section where `agentory/config.json`'s
`Pull request inspection mark` key reads `yes` and the work item's `inspection.md`
reads `cleared` at HEAD, as `inspection_mark` reads them. Its address is built
from the plugin's manifest, which is read and never written, and names no
version, so two releases of the plugin compose one line. It carries
no record text, and `--check` composes it the same way, so a body composed
while the work item was not cleared differs from one composed after its
verdict on this line alone. The key and HEAD are read in the work item's own checkout, and in
the working directory's where the item sits under the common git directory.
A value other than `yes`, an inspection that checkout cannot read, and
a manifest the address cannot be built from are named on one line opening
`agentic pr-body:` and change no exit code.

Where `agentory/config.json` names a check in `Test runner`
(`lib/broad_gate_check.py`), the section `BROAD` holds one fixed line
(`CHECK_SAYS`) naming that check as the broad gate's evidence on the pull
request's head, and no block and no line of `trail/gate.md` stands in the
body, whatever that file holds: the section of the files the newest run
failed in (`AT_BASE`) and the release note below are left out with it. A key
that will not read is a `refused:` line at `agentory/config.json`, since a
key read as absent would copy a record the repository no longer writes.

Where the last run block of `trail/gate.md` names a release in its
`plugin:` line (`lib/fields.py#PLUGIN`) and the plugin whose manifest this
command reads names another, the write form prints one line opening
`agentic pr-body:` on stderr, after the body is written, that names both
releases (`RELEASE_DIFFERS`). The pull request's check runs from the
release the record names and composes the body again there, so a body this
copy composes can differ from what that release composes, and the failure
shows as lines that differ with nothing pointing at the cause. The line
changes neither the body nor the exit code, and `--check`, a record with no
such line and equal releases print none.

The body opens with the orchestrator's part, its files written as their
bytes stand, and `HEADING` follows it on its own line. The part is
composed from `agentory/config.json`'s `Commit and pull request language` and
`Record language` keys, read as the mark key is and compared with case
folded. Where they name different languages, the part is the work item's
one file matching `pr.*.md` beside `pr.md`, its renderings in the commit
language, then `pr.md`; where they name one language, it is `pr.md`, then
any such file in name order. The file's middle part names its
language for a person and is read by nothing here. The orchestrator commits
the files once `inspection.md` reading `cleared` is committed
(`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*), and a body file's earlier text is replaced whole. Both forms refuse
at `config.json` where either key is absent, empty or refused, at the work
item's directory where the keys differ and it holds no such file or more than
one, at a file's line where it equals `HEADING`, and at `pr.md` where it is
not there.

Each line of `pr.md` in the quote form is read against the record it
quotes, and `pr.<lang>.md` is not read for quotes. The form is the one
spelling `skills/code-review/pr-first-part.md` *Orchestrator: the pull
request body's first part* gives: the line opens with `- "`, the
quote runs to the line's last `" (` before a backtick, so a `"` inside it
is itself, a backticked path under the work item's directory follows, then
any text, and the line ends with `)`. Both forms refuse at `pr.md`'s line
where the path names no file of the work item's directory, one outside it
among them, and where the file's text, with each run of whitespace made
one space, does not hold the quote read the same way. A line that holds
`" (` before a backtick outside the form is named, on the line opening
`agentic pr-body:`, as a line not read, and decides nothing.

Below the line `HEADING` holds, the quotes' section, then the changelog
fragment and then, where the newest run block of the gate record holds an
`on-base:` or an `on-base-by-hand:` line, the section `AT_BASE`, which copies
those lines and says what named the files each holds (`_at_base`), stand
first, whole and outside any fold, so the pull request's
reader meets them before the fold, the two frame sections and the screenshots' section follow
it outside the fold, the path's section after them, and the rest of the copy
stands in one `<details>` fold,
whose `<summary>` names the copy and is followed by a blank line so the
Markdown inside renders, and nothing inside it is folded again; the path's
section holds a `<details>` of its own, outside that fold. The squash
commit keeps the fold's tags as text. A copied line equal to `HEADING` is
refused at the record's line, and so is a copied line holding a `details`
tag, `<details` or `</details` in any case followed by whitespace, `/`, `>`
or the line's end, outside a fence, an HTML comment and a code span, and a
copied line where `lib/closing.py#keywords_in` reads a closing
keyword: the `Closes` line is the orchestrator's, written in `pr.md`.
The comment is read on the copied line alone, as
`lib/closing.py#HIDDEN` reads it: one that closes on the line
hides what it holds, and a `<!--` with no `-->` after it on the line is
text where other text stands before it. A copied line that begins with
such a `<!--`, after nothing but spaces, tabs and block markers, is refused
at its line whatever follows it, since GitHub hides the lines after it, the
fold's end among them. A copied line that opens a fence no line of its
record closes is refused at its line too, since GitHub shows every line
after it as code, the fold's end among them.

Where the whole body, the first part, `HEADING` and the part below it,
would pass `LIMIT`, GitHub's limit, counted in UTF-16 code units, the
sections after the changelog's fold one at a time, the longest first and
the path's section last, until the body fits, the two frame sections among
them. A folded section keeps its heading, and a line of `FIXED`, `FOLDED`,
stands in place of its text for each record `SECTIONS` names for it, a
directory named once. The quotes' section, the changelog's section and the
screenshots' never fold, nor does the section `AT_BASE`.
The body is measured with room for the inspection mark's line whether or not the
mark is written, so a run while the work item is cleared folds what a run
after its inspection lapsed folds. Both forms name the folded sections on one line opening
`agentic pr-body:`, and both refuse on the work item's directory where the
body passes `LIMIT` with every section folded that a fold shortens,
naming the length of the first part's files, of the quotes' section, of the
changelog and of the screenshots' section. Every
copied line is refused or passed before any fold, so a line's refusal
does not hang on the length of the other records.

Round records are read through `chain_check.py#round_read`, which places the
blocks `lib/fields.py` reads by the record's headings, and
`trail/gate.md` through `lib/fields.py`, the one reader of a record's
`aicd` blocks; a record either refuses is refused here with its sentence.
The other records' headings are read through `lib/lines.py`'s `readable`
and `sections`, so a heading inside a fence is no heading, and every
record's lines through `lib/blocks.py#gfm_lines`. No record is parsed any
other way.

Limits, stated here and not guarded:

- In local mode the records sit under the git directory, so a reader of the
  pull request cannot open the paths the generated part names. The copied
  text still stands in the body.
- A body edited on GitHub after the pull request opens is read by the pull
  request's check, `chain_check.py#body`, through `compared`, where the
  workflow runs on `edited`. In local mode nothing is committed for that
  check to read, so nothing reads such a body.
- The `details` tag reading reads characters, not GitHub's rendering. A tag
  GitHub renders as text is refused too where it is spelt as a tag outside a
  code span and a comment: in a table cell, after a backslash, in an indented
  code block. A tag between two backticks that GitHub does not read as a
  code span, such as an escaped backtick, is read as inside a span and
  passes.
- The opener reading reads one line, not GitHub's blocks. Where CommonMark's
  block rules make GitHub show the lines after an opener the reading treats
  as a line start, such as one in an indented code block, the line is
  refused too. Behind a list marker or a quote marker GitHub hides them, as
  the refusal assumes.
- A quote is read as a substring of the file its path names, so one that
  stands in the file under a heading or row other than the one its
  coordinate names passes; what follows the path is not read, and that
  reading stays the orchestrator's, who writes the quote from the record.
  Each line is read, inside a
  fence too, and a quote with no words stands in any file.
- Exit 2's line names `<item>` as it was given, or the module that would not
  load by its installed path. The normal flow gives neither: the orchestrator
  runs it on a work item's directory that exists, from an installed plugin.

Exit: 0 written, or under `--check` the part above the heading is the lines
of the files the keys ask for, in their order, and the part below it what
the records and git's listing of the screenshots give; 1 refused and nothing
written, each cause on a line that opens with `refused:` naming the body file by its name, or a record, the
work item's directory or `config.json` by its path under the `agentory/`
root, and the line, a file of the work item's directory that names a path of
this machine among the records; 2 the
arguments are unusable,
`<item>` is not a directory, or a module this loads will not load.
"""

import argparse
import difflib
import fnmatch
import html
import json
import os
import posixpath
import re
import sys

if __name__ == "__main__":
    # Before the readers load below: a refusal printed at import must not
    # meet a console's code page, and neither must a record in another
    # language.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")

# `lib/sibling.py` loads every other module this command reads. Where it is
# absent, the refusal is its own sentence about itself, spelt here because
# the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

# Loaded once, here: `chain_check.py` with the block reader, the shared
# markdown reader and the line split it loads at its import, `lib/gaps.py`,
# whose `HEADING` is the closing memo's section,
# `lib/routing.py`, whose `round_number` is the one ordering rule of
# round records and whose `optin` names a work item's files,
# `lib/config.py`, the one reader of an `agentory/config.json` key,
# `lib/broad_gate_check.py`, the one reader of the `Test runner` key,
# `lib/closing.py`, whose `misread` is the one reader of a closing
# keyword, a `details` tag and a comment that hides the lines after it on
# a copied line, `lib/questions.py`, the one reader of which lines of
# `frame/questions.md` are table lines and which of its tables hold no row,
# `lib/body_quotes.py`, which reads the rows the quotes' section quotes,
# `lib/screenshots.py`, whose `links` writes the screenshots' links, and
# `lib/machine_paths.py`, which says which paths are this machine's and which
# lines of a record name one. An
# absent file is `lib/sibling.py#load`'s sentence and exit 2. As a command,
# a module that raises while it loads ends the run at exit 2; imported, the
# error is raised to the importer.
try:
    CHAIN = sibling.load("skills/code-review/scripts/chain_check.py")
    GAPS = sibling.load("lib/gaps.py")
    ROUTING = sibling.load("lib/routing.py")
    CONFIG = sibling.load("lib/config.py")
    BROAD_CHECK = sibling.load("lib/broad_gate_check.py")
    CLOSER = sibling.load("lib/closing.py")
    QUESTIONS_READER = sibling.load("lib/questions.py")
    BODY_QUOTES = sibling.load("lib/body_quotes.py")
    SHOTS = sibling.load("lib/screenshots.py")
    MACHINE = sibling.load("lib/machine_paths.py")
    RUN_PATH = sibling.load("skills/code-review/scripts/run_path.py")
except (OSError, SyntaxError, ImportError, ValueError) as _exc:
    if __name__ != "__main__":
        raise
    print(
        f"agentic pr-body: a reader of the records would not load ({_exc})",
        file=sys.stderr,
    )
    raise SystemExit(2) from None
READER = CHAIN.SHARED_READER
BLOCKS = CHAIN.BLOCKS
OPTIN = ROUTING.optin

# The line that ends the orchestrator's part, `first_part`'s files, and
# opens the generated one.
HEADING = "## From the records"
# The longest pull request body GitHub keeps. The number is GitHub's, not
# this repository's: `gh pr create` and `gh api -X PATCH` with a longer body
# are refused with `Body is too long (maximum is 65536 characters)`. A body
# is measured against it by `_units`, in UTF-16 code units, which counts a
# character outside the Basic Multilingual Plane as two and is never less
# than the code-point count GitHub is reported to use, so a body within it
# fits under either count. Raising it does not make a longer body reach a
# pull request; it moves the refusal back to `gh pr create`, after the inspection.
LIMIT = 65536
# The fold the generated part's sections after the changelog's, the two
# frame sections' and the screenshots' stand in, opened under the last of
# those and ended on the part's last line.
FOLD = "<details>"
FOLD_END = "</details>"
# The record headings the generator reads, beside `gaps.md`'s
# `## Not verified`, which is `lib/gaps.py#HEADING`.
PHASES = "## Phases"
# The sections of the frame the body copies above the fold: the heading each
# of the plugin's templates gives them, `templates/records/sdd-design.md` and
# `templates/records/sdd-plan.md`.
REMOVES = "## Removes"
OPERATIONAL = "## Operational impact"
NOT_VERIFIED = GAPS.HEADING
NOT_DONE = "## Not done"

# A work item's records, by their path under its directory.
CHANGELOG = OPTIN.CHANGELOG
PLAN = OPTIN.PLAN
DESIGN = OPTIN.DESIGN
PHASE_DIR = OPTIN.PHASES
ROUND_DIR = OPTIN.ROUNDS
GATE = OPTIN.GATE
GAPS = OPTIN.GAPS
QUESTIONS = OPTIN.QUESTIONS
# The drawing of the flow a work item's result gives a user, which the
# builder writes after the last round where the frame owes it (#1872).
USER_FLOW = "user-flow.md"
# The orchestrator's own file of the body's first part, which `read_own`
# reads and no section copies.
OWN_PART = OPTIN.PR
NO_OWN_PART = (
    "is not there; the orchestrator writes it once `inspection.md` reads `cleared`"
)
# A quote of `pr.md`, in the one spelling `skills/code-review/pr-first-part.md`
# *Orchestrator: the pull request body's first part* gives it: a
# line opening with `QUOTE_OPEN`, the quote, `QUOTE_MARK`, the path under the
# work item's directory and its closing backtick, any text, and `)` at the
# line's end. The quote runs to the line's last `QUOTE_MARK`, so a `"` inside
# it is itself; a line holding `QUOTE_MARK` outside the form is named as not
# read (`UNREAD_QUOTES`).
QUOTE_OPEN = '- "'
QUOTE_MARK = '" (`'
NO_SOURCE = "names `{path}`, which is not a file of the work item's directory"
NOT_HELD = (
    "quotes words `{path}` does not hold, with runs of whitespace collapsed; "
    "the orchestrator rewrites the quote from the record as it stands"
)
# A line that names a path of this machine, as `_leaks` refuses it; the path
# itself is never printed, since a `refused:` line can be copied into a record.
NAMES_A_PATH = (
    "names {what}; rewrite the line with a placeholder such as `<root>`, or "
    "with a path from the repository's root"
)
UNREAD_QUOTES = (
    f"not read as a quote: {{lines}} of `{OWN_PART}`, which {{hold}} "
    f"`{QUOTE_MARK[:-1]}` before a backtick outside the form "
    f"`{QUOTE_OPEN}<quote>{QUOTE_MARK}<path>` <coordinate>)`"
)

# The two keys `first_part` composes the first part from, read through
# `lib/config.py#declared_value` as `MARK_KEY` is, and the translated file
# beside `pr.md` the keys ask for where they name different languages: a
# file matching `TRANSLATED`, whose middle part nothing reads.
COMMIT_KEY = "Commit and pull request language"
RECORD_KEY = "Record language"
TRANSLATED = OPTIN.PR_TRANSLATED
# The root's `config.json` by its path from a work item's directory, which
# stands at `<root>/threads/<id>`: where a cause about a key stands.
ROOT_CONFIG = "../../" + CONFIG.CONFIG
NO_KEY = (
    "names no language in a `{key}` key; `templates/setup/config.md` *{key}* "
    "says what the key governs, and the orchestrator asks for it before the "
    "first edit"
)
NO_TRANSLATION = (
    f"`{COMMIT_KEY}` reads `{{commit}}` and `{RECORD_KEY}` reads `{{record}}`, "
    f"and no `pr.<lang>.md` stands beside `{OWN_PART}`; the orchestrator writes "
    "it once `inspection.md` reads `cleared`"
)
TRANSLATIONS = (
    f"holds {{count}} files matching `{TRANSLATED}`, {{names}}, and one body has "
    "one translation"
)
# The phase records' names, in the shape of `routing.py#ROUND_RE`.
PHASE_RE = re.compile(r"phase-(\d+)\.md")

# Every fixed line the generated part can hold, beside the inspection mark,
# `MARK`. `{name}` is the work item's directory name, `{path}` a record's
# path under it, and `{home}` the root's name, `lib/optin.py#HOME`.
SUMMARY = (
    f"<summary>Copied from the records in {{home}}/{OPTIN.WORK_ITEMS}/{{name}}/ "
    "by agentic pr-body.</summary>"
)
# The quotes' section, which stands between the inspection mark and the
# changelog's section, outside every fold and never folded (`_quoted`).
QUOTED = "## Quoted from the records"
FROM_QUOTED = (
    f"From `{PLAN}`, the row that says why the title takes its prefix, and "
    f"`{QUESTIONS}`, the rows a person answers."
)
CHANGED = "## What changed"
REMOVED = "## What the work removes"
BUILT = "## How it was built"
REVIEWED = "## Review rounds"
BROAD = "## Broad gate"
AT_BASE = "## Failing at the base"
FROM_AT_BASE = (
    "From the newest run block of `{path}`, whose lines name test files the run "
    "failed in."
)
AT_BASE_SAYS = (
    "The `on-base:` line names files the record of the gate's own run at the "
    "base holds failing; the `on-base-by-hand:` line names files the "
    "orchestrator named after its own run at the base."
)
ASKED = "## Questions"
FROM = "From `{path}`."
FROM_PHASES = "From `{path}`, its *" + PHASES.lstrip("# ") + "* section."
FROM_REMOVES = "From `{path}`, its *" + REMOVES.lstrip("# ") + "* section."
FROM_OPERATIONAL = "From `{path}`, its *" + OPERATIONAL.lstrip("# ") + "* section."
PHASE_LIST = "The phase records:"
PHASE_ITEM = "- `{path}`"
ROUND_HEADING = "### `{path}`"
ABSENT = "`{path}` is not in this work item."
NO_PHASE = f"`{PHASE_DIR}/` holds no phase record."
NO_ROUND = f"`{ROUND_DIR}/` holds no round record."
NO_PLAN_PHASES = f"`{PLAN}` has no `{PHASES}` section."
NO_REMOVES = f"`{DESIGN}` has no `{REMOVES}` section."
NO_OPERATIONAL = f"`{PLAN}` has no `{OPERATIONAL}` section."
NO_GATE_BLOCK = f"`{GATE}` holds no run block."
# The one line of `BROAD` where `Test runner` names a check: the
# check is the broad gate's evidence, and no record of the run is copied.
CHECK_SAYS = (
    "The broad gate's evidence is the check `{check}` on the pull request's "
    "head, which `agentic pr-wait` reads; this work item copies no run of "
    "the gate."
)
NO_NOT_VERIFIED = f"`{GAPS}` has no `{NOT_VERIFIED}` section."
NO_NOT_DONE = f"`{GAPS}` has no `{NOT_DONE}` section."
NO_QUESTION_TABLE = f"`{QUESTIONS}` holds no table line."
NO_QUESTION_ROW = f"`{QUESTIONS}` holds a table with no row under its header."
# A row of the questions' table that `lib/questions.py#facts` finds lacking
# a fact, and the table its reader refuses.
NO_SUMMARY = (
    "row {number} holds no summary; write its `Summary` cell, one phrase on "
    "one line, and add the cell after `#` where the header holds none"
)
NO_OPTION = (
    "the `Status` of row {number} names no option of its `Options & what "
    "each implies` cell; write the chosen option's name in bold, as that "
    "cell spells it"
)
QUESTIONS_REFUSED = "`{path}` is not read for its rows: {why}"
# The section of the screenshots' links, which stands after `OPERATIONAL`,
# above the fold, and is never folded (`_shots`). The links under it are
# `lib/screenshots.py#links`'.
SHOTS_HEADING = "## Screenshots"
SHOTS_FROM = f"From the files git carries under `{SHOTS.DIR}/` at HEAD."
# The section of the work item's path, which stands after the screenshots'
# section and before the fold, in a `<details>` block of its own (`_path`).
# Where the work item holds a round record it holds the Mermaid flowchart
# `run_path.py#section` draws and the list under it, and a work item with no
# round record has no such section. The section's lines are composed by
# `run_path.py`: a line of the flowchart, whose only copied text is written
# as entity codes, has the source `DRAWN`, and a line of the list, which
# holds a record's text as Markdown, a `Listed` naming that record. `_source`
# names both as a line `agentic path` draws.
PATH_HEADING = "## Path of the work item"
# The section of the flow the merged work gives a user, which stands after the
# path's section and before the fold, outside every fold: where
# `USER_FLOW` stands in the work item's directory it holds the heading, the
# line `FLOW_FROM` and every line of the file after its title, each copied
# whole with its source `(USER_FLOW, line)`, so each meets the refusals of a
# copied line. A work item with no such file has no such section.
FLOW_HEADING = "## User flow"
FLOW_FROM = (
    f"Drawn by the builder from the code at HEAD after the last round, and read "
    f"by the inspector against the tree and the issue: every line of "
    f"`{USER_FLOW}` after its title."
)
PATH_FROM = (
    "Drawn by `agentic path` from the work item's records and git's history of "
    f"its `{OPTIN.QUESTIONS}`, `{OPTIN.PLAN}`, `{OPTIN.DESIGN}` and "
    f"`{OPTIN.GROUNDING}`: the steps "
    "that have ended, each with the number `agentic path` gives it, each "
    "question, judgment and change of the frame at the step the history places "
    "it, and none of the gate, the inspections or the step in progress, with "
    "one short line for each step listed under the flowchart."
)
PATH_SUMMARY = (
    "<summary>The path the work item took, as a flowchart, and what each step "
    "did.</summary>"
)


class _Drawn:
    """The source of a line of the flowchart: no record holds it, and
    `run_path.py` composes it from the records and git."""


DRAWN = _Drawn()


class Listed:
    """The source of a line of the list under the flowchart: `run_path.py`
    composes it, and its text is copied from the record at REL, its path
    from the work item's directory, which a refusal of the line names."""

    def __init__(self, rel):
        self.rel = rel


class Quoted:
    """The source of a line of the quotes' section: `lib/body_quotes.py`
    composes it from the row at line LINE of the record at REL, its path
    from the work item's directory."""

    def __init__(self, rel, line):
        self.rel = rel
        self.line = line


# Where the path's section stands among `_folded`'s sections: after the
# screenshots' links, which no section is folded into, and before the fold.
# `_folded` folds the section of this place after every other section.
AFTER_SHOTS = "after the screenshots"
# The line a folded section holds under its heading for each record
# `SECTIONS` names for it, in place of what it copies.
FOLDED = (
    f"Not copied here, so the body stays within GitHub's {LIMIT:,} characters: "
    "`{path}` holds what this section copies."
)
# What `agentic pr-body` says where it folded a section, after `agentic pr-body: `,
# and `compared`'s note beside `inspection_mark`'s sentence.
FOLD_NOTE = (
    f"folded {{headings}} so the body stays within GitHub's {LIMIT:,} "
    "characters; each folded section names the record that holds it"
)
# The refusal on the work item's directory where folding every section that
# a fold shortens leaves the body, measured with the inspection mark's room
# (`_room`), past `LIMIT`. The length it gives is that measure, so the line
# says the room is in it.
TOO_LONG = (
    "the body, counted with room for the inspection mark's line whether or not it "
    "is written, would be {length:,} characters with every section after "
    f"`{CHANGED}` folded that a fold shortens, past GitHub's {LIMIT:,}; "
    "{files}, so {which} is shortened before `agentic pr-body` runs again"
)

# What `agentic pr-body` says on stderr where the last run block of
# `trail/gate.md` names a plugin release other than the one whose manifest
# this command reads (`release_note`).
RELEASE_DIFFERS = (
    f"`{GATE}` names the plugin release {{named}} in its last run block and "
    "this copy of the plugin is {own}, so the body is composed by a release "
    "other than the one that wrote the record; run `agentic gate --record` "
    "again from this copy and the record names {own}"
)

# The inspection mark, one fixed line between `HEADING`'s blank line and
# `FOLD`, written where `agentory/config.json`'s `MARK_KEY` turns it on
# (`lib/config.py#switch`) and the work item is cleared at HEAD
# (`inspection_mark`). Its address is built from the plugin's manifest, which
# stands three levels above HERE, at the plugin's root, and which this reads
# and never writes.
MARK_KEY = "Pull request inspection mark"
MANIFEST = os.path.join(HERE, "..", "..", "..", ".claude-plugin", "plugin.json")
MANIFEST_NAME = ".claude-plugin/plugin.json"
MARK_FIELDS = ("repository", "icon")
MARK = '<img src="{src}" alt="{alt}" width="{width}">'
MARK_ALT = "Cleared"
MARK_WIDTH = 128
# What `inspection_mark` says where the mark is not written and nothing else
# names why, and the words that close the switch's sentence on `MARK_KEY`;
# printed after `agentic pr-body: `.
NO_MARK = "the body carries no inspection mark"
BASE_UNSEEN = (
    "the inspection names the base `{base}`, which this repository cannot "
    f"resolve, so whether it has lapsed is not read and {NO_MARK}"
)
# The same, where the base is the one `--base` gave rather than the
# inspection's own.
BASE_GIVEN_UNSEEN = (
    "`--base {base}` names a base this repository cannot resolve, so whether "
    f"the inspection has lapsed is not read and {NO_MARK}"
)
# The same, where a git command of the reading of the commits after the
# cleared one exited non-zero: `{said}` is git's line.
NOT_READ = f"whether the inspection has lapsed is not read ({{said}}), so {NO_MARK}"
NOT_IN_HISTORY = (
    "the inspection is cleared at `{commit}`, which HEAD in {root} does not "
    f"hold, so whether it has lapsed is not read and {NO_MARK}"
)
NO_MANIFEST = (
    f"`{MANIFEST_NAME}` is not read ({{why}}), so the mark's address is not "
    f"built and {NO_MARK}"
)
NO_FIELD = (
    f"`{MANIFEST_NAME}` has no `{{field}}`, so the mark's address is not built "
    f"and {NO_MARK}"
)

FIXED = (
    PATH_HEADING,
    PATH_FROM,
    FLOW_HEADING,
    FLOW_FROM,
    PATH_SUMMARY,
    HEADING,
    FOLD,
    SUMMARY,
    FOLD_END,
    QUOTED,
    FROM_QUOTED,
    CHANGED,
    REMOVED,
    OPERATIONAL,
    BUILT,
    REVIEWED,
    BROAD,
    AT_BASE,
    FROM_AT_BASE,
    AT_BASE_SAYS,
    NOT_VERIFIED,
    NOT_DONE,
    ASKED,
    FROM,
    FROM_PHASES,
    FROM_REMOVES,
    FROM_OPERATIONAL,
    PHASE_LIST,
    PHASE_ITEM,
    ROUND_HEADING,
    ABSENT,
    NO_PHASE,
    NO_ROUND,
    NO_PLAN_PHASES,
    NO_REMOVES,
    NO_OPERATIONAL,
    NO_GATE_BLOCK,
    NO_NOT_VERIFIED,
    NO_NOT_DONE,
    NO_QUESTION_TABLE,
    NO_QUESTION_ROW,
    FOLDED,
    SHOTS_HEADING,
    SHOTS_FROM,
)


class Refused(ValueError):
    """What the generator will not copy or write, as `causes`: one
    `(where, line, why)` each, `where` a record's path under the work item,
    `ROOT_CONFIG` for the root's `config.json`, `""` for the work item's
    directory or None for the body file, and `line`
    1-based, or 0 where the cause is the whole file."""

    def __init__(self, causes):
        self.causes = list(causes)
        super().__init__("; ".join(why for _where, _line, why in self.causes))


def _phase_number(name):
    """The N in `phase-N.md`, or None when the name is not one."""
    found = PHASE_RE.fullmatch(os.path.basename(name))
    return int(found.group(1)) if found else None


def _numbered(texts, where, number):
    """`[(N, path)]` for the records of TEXTS directly in WHERE that NUMBER
    reads a number from, lowest first."""
    found = []
    for rel in texts:
        head, _, name = rel.rpartition("/")
        if head == where and number(name) is not None:
            found.append((number(name), rel))
    return sorted(found)


def _read_into(texts, item, rel):
    """TEXTS with the record at REL under ITEM, where it is a file."""
    path = os.path.join(item, *rel.split("/"))
    if not os.path.isfile(path):
        return
    try:
        with open(path, encoding="utf-8") as handle:
            texts[rel] = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise Refused([(rel, 0, f"cannot be read as UTF-8 text ({exc})")]) from None


def read_item(item):
    """`{path: text}` for the records `compose` copies from, by their path
    under the work item's directory ITEM, each read as UTF-8 with universal
    newlines. A record that is not there is not in the mapping. Refused
    where ITEM is not a directory or a record is not UTF-8 text."""
    if not os.path.isdir(item):
        raise Refused([("", 0, "is not a directory")])
    texts = {}
    for rel in (CHANGELOG, DESIGN, PLAN, GATE, GAPS, QUESTIONS, USER_FLOW):
        _read_into(texts, item, rel)
    for where, number in (
        (PHASE_DIR, _phase_number),
        (ROUND_DIR, ROUTING.round_number),
    ):
        directory = os.path.join(item, *where.split("/"))
        if os.path.isdir(directory):
            for name in sorted(os.listdir(directory)):
                if number(name) is not None:
                    _read_into(texts, item, f"{where}/{name}")
    return texts


def read_own(item, name=OWN_PART):
    """The text of NAME, `pr.md` where none is given, in the work item's
    directory ITEM, a file of the body's first part, as its bytes stand,
    with a line end after its last line where it has none, so what follows
    it stands on its own line. Refused at NAME where it is not there or not
    UTF-8 text, and at its line where a line equals `HEADING`, since the
    body would split there."""
    path = os.path.join(item, name)
    if not os.path.isfile(path):
        raise Refused([(name, 0, NO_OWN_PART)])
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise Refused([(name, 0, f"cannot be read as UTF-8 text ({exc})")]) from None
    for i, line in enumerate(BLOCKS.gfm_lines(text)):
        if line == HEADING:
            raise Refused(
                [
                    (
                        name,
                        i + 1,
                        f"reads `{HEADING}`, the line the body's two parts split at",
                    )
                ]
            )
    if text and not text.endswith(("\n", "\r")):
        text += "\n"
    return text


def _collapsed(text):
    """TEXT with each run of whitespace made one space and its ends trimmed."""
    return " ".join(text.split())


def quote_lines(text):
    """`(quotes, unread)` of TEXT, a `pr.md`: QUOTES, `(line, quote, path)`
    for each line in the form `QUOTE_OPEN` opens, 1-based; UNREAD, the
    numbers of the lines that hold `QUOTE_MARK` outside it."""
    quotes, unread = [], []
    for i, line in enumerate(BLOCKS.gfm_lines(text)):
        at = line.rfind(QUOTE_MARK)
        if at < 0:
            continue
        # Where the path's closing backtick is missing, REST is empty.
        path, _tick, rest = line[at + len(QUOTE_MARK) :].partition("`")
        if (
            line.startswith(QUOTE_OPEN)
            and at >= len(QUOTE_OPEN)
            and path
            and rest.endswith(")")
        ):
            quotes.append((i + 1, line[len(QUOTE_OPEN) : at], path))
        else:
            unread.append(i + 1)
    return quotes, unread


def _unstood(item, quotes):
    """`Refused`'s causes at `pr.md`'s line for each of QUOTES, `quote_lines`'s,
    whose path names no file of the work item's directory ITEM, or whose
    file's text, collapsed, does not hold the quote, collapsed."""
    causes, held = [], {}
    for line, quote, path in quotes:
        rel = posixpath.normpath(path)
        source = os.path.join(item, *rel.split("/"))
        if posixpath.isabs(rel) or rel.startswith("../") or not os.path.isfile(source):
            causes.append((OWN_PART, line, NO_SOURCE.format(path=path)))
            continue
        if rel not in held:
            try:
                with open(source, encoding="utf-8") as handle:
                    held[rel] = (_collapsed(handle.read()), None)
            except (OSError, UnicodeDecodeError) as exc:
                held[rel] = (None, exc)
        text, exc = held[rel]
        if exc is not None:
            why = f"names `{path}`, which cannot be read as UTF-8 text ({exc})"
            causes.append((OWN_PART, line, why))
        elif _collapsed(quote) not in text:
            causes.append((OWN_PART, line, NOT_HELD.format(path=path)))
    return causes


def _languages(root):
    """`(values, causes)` for the two language keys of the root's
    `config.json` in the repository at ROOT, through
    `lib/config.py#declared_value`: VALUES the commit language and the record
    language, and CAUSES, one `(ROOT_CONFIG, 0, why)` per key that is absent,
    empty or refused, a file no key can be read from among them, each once."""
    home = OPTIN.home_at(root)
    values, causes = [], []
    for key in (COMMIT_KEY, RECORD_KEY):
        value, refused = CONFIG.declared_value(home, key)
        if refused is not None:
            # A file that will not read is named once, by the path `_place`
            # gives, not by this machine's.
            path = CONFIG.config_path(home) + " "
            cause = (
                ROOT_CONFIG,
                0,
                refused[len(path) :] if refused.startswith(path) else refused,
            )
        elif not value:
            cause = (ROOT_CONFIG, 0, NO_KEY.format(key=key))
        else:
            values.append(value)
            continue
        if cause not in causes:
            causes.append(cause)
    return values, causes


def declared_check(root):
    """`(check, causes)` for the `Test runner` key of the root's
    `config.json` in the repository at ROOT, through
    `lib/broad_gate_check.py`: the check's name, None where none is
    declared, and CAUSES, one `(ROOT_CONFIG, 0, why)` where the key or the
    file will not read, a file's own sentence without this machine's path."""
    home = OPTIN.home_at(root)
    check, refused = BROAD_CHECK.declared(home)
    if refused is None:
        return check, []
    path = CONFIG.config_path(home) + " "
    return None, [
        (ROOT_CONFIG, 0, refused[len(path) :] if refused.startswith(path) else refused)
    ]


def first_part(item, root):
    """`[(name, text)]`, the files of the body's part above `HEADING` for the
    work item's directory ITEM in the repository at ROOT, in their order,
    each as `read_own` reads it.

    The two language keys are read from the root's `config.json` through
    `lib/config.py#declared_value`, in the same checkout `inspection_mark` reads,
    and compared with case folded. Where they name different languages,
    the work item's one file matching `TRANSLATED` comes first, then
    `pr.md`; where they name one language, `pr.md` comes first, then each
    such file in name order. Refused at the root's `config.json`, one cause
    per key, where a key is absent, empty or refused, a file no key can be
    read from among them; at `pr.md`'s line for each quote `_unstood`
    refuses; and on the work item's directory where the keys differ and it
    holds no such file, or more than one."""
    values, causes = _languages(root)
    if causes:
        raise Refused(causes)
    own = read_own(item)
    causes = _unstood(item, quote_lines(own)[0])
    if causes:
        raise Refused(causes)
    found = sorted(
        name
        for name in os.listdir(item)
        if fnmatch.fnmatchcase(name, TRANSLATED)
        and os.path.isfile(os.path.join(item, name))
    )
    commit, record = values
    if commit.casefold() == record.casefold():
        return [(OWN_PART, own)] + [(name, read_own(item, name)) for name in found]
    if not found:
        raise Refused([("", 0, NO_TRANSLATION.format(commit=commit, record=record))])
    if len(found) > 1:
        names = ", ".join(f"`{name}`" for name in found[:-1]) + f" and `{found[-1]}`"
        raise Refused([("", 0, TRANSLATIONS.format(count=len(found), names=names))])
    return [(found[0], read_own(item, found[0])), (OWN_PART, own)]


def _names(parts):
    """The files of PARTS, `first_part`'s, in order, for a line a person reads."""
    return " then ".join(f"`{name}`" for name, _text in parts)


def cleared_at_head(item, root, base=None):
    """`(cleared, note)`: whether `inspection.md` in the work item's directory
    ITEM is cleared at HEAD of the repository at ROOT, the way
    `chain_check.py#inspection` asks it. `inspection_mark` reads it for the
    mark, and `hooks/ask-under-automation.py` reads it to drop a work item
    whose run has ended. Its blocks are read through
    `lib/fields.py` with no refusal, the newest reads `cleared`, and
    `chain_check.py#follows_inspection`, the unit the inspection arm asks,
    finds the commit its `target:` names to be HEAD or followed only by the
    closing records, with each merge after it changing only those in its
    resolution; a merge whose resolution changed another path, or cannot be
    read, leaves the work item not cleared. The base `follows` reads
    against is BASE where it is given, the base the pull request's check
    runs against and its inspection arm reads, so a commit the base gained
    after the inspection, which GitHub's merge of the branch reaches, is not
    read as following the inspection; and otherwise the base the same
    `target:` line names, which is right at the branch head, where no later
    base commit is reachable. NOTE names what ROOT cannot read the inspection
    against: a base it cannot resolve, so whether the inspection has lapsed
    cannot be read against it, named by `BASE_GIVEN_UNSEEN` where BASE gave it
    and by `BASE_UNSEEN` where the inspection did; a cleared commit its HEAD
    does not hold, as in a checkout other than the work item's
    (`NOT_IN_HISTORY`); and a git command of the reading of the commits after
    the cleared one that exited non-zero, with git's line (`NOT_READ`). The
    work item is not cleared in each. Every other way of not being cleared is
    the inspector's and the pull request check's to name."""
    try:
        with open(os.path.join(item, OPTIN.INSPECTION), encoding="utf-8") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError):
        return False, None
    found = CHAIN.FIELDS.read(text, CHAIN.FIELDS.INSPECTION)
    if found.refusals or not found.blocks:
        return False, None
    newest = found.blocks[-1]
    if CHAIN.FIELDS.verdict_word(newest) != CHAIN.FIELDS.CLEARED:
        return False, None
    target = newest.fields[CHAIN.FIELDS.TARGET].match
    unseen = BASE_GIVEN_UNSEEN if base else BASE_UNSEEN
    base = base or target["base"]
    if (
        CHAIN.git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
        is None
    ):
        return False, unseen.format(base=base)
    name = os.path.basename(os.path.normpath(os.path.abspath(item)))
    rel = f"{OPTIN.HOME}/{OPTIN.WORK_ITEMS}/{name}"
    behind = CHAIN.follows_inspection(root, target["commit"], base, rel)
    if behind is not None and behind[0] in ("unseen", "off"):
        return False, NOT_IN_HISTORY.format(commit=target["commit"], root=root)
    if behind is not None and behind[0] == CHAIN.FAILED:
        return False, NOT_READ.format(said=behind[2])
    return behind is None, None


def _mark_line(manifest):
    """`(line, note)`: the mark built from the plugin's manifest at MANIFEST,
    its `repository`, `/raw/HEAD/` and its `icon` with a leading `./`
    dropped, escaped; or None and the sentence naming what the manifest
    lacks. The address names no version: the installed plugin writes the
    body and the pull request check's copy composes it again, and the two
    can be different releases, so the line reads nothing they differ in.
    GitHub resolves `HEAD` to the repository's default branch."""
    try:
        with open(manifest, encoding="utf-8") as handle:
            fields = json.load(handle)
    except OSError as exc:
        return None, NO_MANIFEST.format(why=exc.strerror or exc)
    except ValueError as exc:
        return None, NO_MANIFEST.format(why=exc)
    if not isinstance(fields, dict):
        fields = {}
    for field in MARK_FIELDS:
        if not isinstance(fields.get(field), str) or not fields[field]:
            return None, NO_FIELD.format(field=field)
    icon = fields["icon"]
    if icon.startswith("./"):
        icon = icon[2:]
    src = f"{fields['repository']}/raw/HEAD/{icon}"
    return MARK.format(
        src=html.escape(src), alt=html.escape(MARK_ALT), width=MARK_WIDTH
    ), None


def release_note(texts, manifest=None):
    """The sentence `RELEASE_DIFFERS` says where the last run block of the
    gate record in TEXTS, `read_item`'s, names a release in its `plugin:`
    line and the manifest at MANIFEST or the plugin's own names another
    version; None where the record is absent or refused (the section's own
    refusal says that), its last block holds no such line, the manifest
    cannot be read or names no version, or the two are equal."""
    if GATE not in texts:
        return None
    found = CHAIN.FIELDS.read(texts[GATE], CHAIN.FIELDS.GATE)
    if found.refusals or not found.blocks:
        return None
    named = found.blocks[-1].fields.get(CHAIN.FIELDS.PLUGIN)
    try:
        with open(manifest or MANIFEST, encoding="utf-8") as handle:
            own = json.load(handle).get("version")
    except (OSError, ValueError, AttributeError):
        return None
    if named is None or not isinstance(own, str) or own == named.value:
        return None
    return RELEASE_DIFFERS.format(named=named.value, own=own)


def inspection_mark(item, root, manifest=None, base=None):
    """`(line, note)` for the work item's directory ITEM in the repository
    at ROOT: the mark `_unfolded` writes under `HEADING`, or None, and the
    one sentence `agentic pr-body` prints about it, or None.

    The mark is written where `MARK_KEY` in the root's `config.json` turns
    it on, as `lib/config.py#switch` reads it, and the work item is cleared
    at HEAD against BASE where it is given, and otherwise against the
    inspection's own base (`cleared_at_head`). An absent
    or empty key, and a work item not cleared at HEAD, write no mark and say
    nothing. Any other value, a refused key, a base that does not resolve,
    a cleared commit HEAD does not hold, a git command of the reading of the
    commits after it that exited non-zero, and a manifest the address cannot be
    built from, at MANIFEST or the
    plugin's own, write no mark and are named. Nothing here refuses: the
    mark is a picture, and no key of it stops the body."""
    on, note = CONFIG.switch(OPTIN.home_at(root), MARK_KEY, NO_MARK)
    if not on:
        return None, note
    cleared, note = cleared_at_head(item, root, base)
    if not cleared:
        return None, note
    return _mark_line(manifest or MANIFEST)


def _leads(item, root, manifest=None, base=None):
    """`(mark, links, note)` for the work item's directory ITEM in the
    repository at ROOT: `inspection_mark`'s mark, `lib/screenshots.py#links`'s
    `[(path, line)]`, and the one sentence `agentic pr-body` prints about
    them, the two sentences joined by `; `, or None. Nothing here refuses."""
    mark, note = inspection_mark(item, root, manifest, base)
    links, why = SHOTS.links(item, root)
    return mark, links, "; ".join(said for said in (note, why) if said) or None


def _copied(rel, raw, first, stop):
    """The lines RAW holds from FIRST to STOP, each with its source `(REL,
    line)`, with blank lines at either end dropped."""
    return _trimmed([(raw[i], (rel, i + 1)) for i in range(first, stop)])


def _trimmed(picked):
    """PICKED, `[(line, source)]`, with blank lines at either end dropped."""
    while picked and not picked[0][0].strip():
        picked.pop(0)
    while picked and not picked[-1][0].strip():
        picked.pop()
    return picked


def _fixed(line):
    """One block of one fixed line, which no record is the source of."""
    return [(line, None)]


def _section(rel, text, heading):
    """`(the raw lines, first, stop)` for the one HEADING section of TEXT,
    its heading left out, or None where TEXT has none. Refused at the second
    where it has two, since copying one would leave the other out."""
    seen = READER.readable(text)
    starts = READER.sections(seen, heading)
    if not starts:
        return None
    if len(starts) > 1:
        raise Refused(
            [(rel, starts[1] + 1, f"a second `{heading}` section; the body copies one")]
        )
    return (
        BLOCKS.gfm_lines(text),
        starts[0] + 1,
        CHAIN.section_end(seen, starts[0]),
    )


def _changed(texts):
    if CHANGELOG not in texts:
        return [_fixed(CHANGED), _fixed(ABSENT.format(path=CHANGELOG))]
    raw = BLOCKS.gfm_lines(texts[CHANGELOG])
    return [
        _fixed(CHANGED),
        _fixed(FROM.format(path=CHANGELOG)),
        _copied(CHANGELOG, raw, 0, len(raw)),
    ]


def _quoted(texts):
    """The quotes' section: `QUOTED`, `FROM_QUOTED` and each line
    `lib/body_quotes.py#quotes` gives for the plan and the questions' file
    in TEXTS, the source of each a `Quoted`."""
    found, _causes, _notes = BODY_QUOTES.quotes(texts.get(PLAN), texts.get(QUESTIONS))
    return [
        _fixed(QUOTED),
        _fixed(FROM_QUOTED),
        [(quote.text, Quoted(quote.rel, quote.line)) for quote in found],
    ]


def _frame_section(texts, rel, heading, title, source, missing):
    """The section of the frame file REL that the body copies above the fold:
    TITLE, the body's heading for it, `source`, the fixed line naming REL and
    HEADING, and every line under HEADING in REL, its heading left out and
    blank lines at either end dropped. A file that is not there is named by
    `ABSENT`, and one with no HEADING by MISSING, in the section's place."""
    if rel not in texts:
        return [_fixed(title), _fixed(ABSENT.format(path=rel))]
    found = _section(rel, texts[rel], heading)
    if found is None:
        return [_fixed(title), _fixed(missing)]
    return [_fixed(title), _fixed(source.format(path=rel)), _copied(rel, *found)]


def _removes(texts):
    return _frame_section(texts, DESIGN, REMOVES, REMOVED, FROM_REMOVES, NO_REMOVES)


def _operational(texts):
    return _frame_section(
        texts, PLAN, OPERATIONAL, OPERATIONAL, FROM_OPERATIONAL, NO_OPERATIONAL
    )


def _built(texts):
    # A plan that is not there is refused at `frame/plan.md` by
    # `BODY_QUOTES.quotes` once the sections are built, so no body holds a
    # line about it here, and it reads as a plan with no `PHASES` section.
    blocks = [_fixed(BUILT)]
    found = _section(PLAN, texts.get(PLAN, ""), PHASES)
    if found is None:
        blocks.append(_fixed(NO_PLAN_PHASES))
    else:
        blocks.append(_fixed(FROM_PHASES.format(path=PLAN)))
        blocks.append(_copied(PLAN, *found))
    phases = _numbered(texts, PHASE_DIR, _phase_number)
    if not phases:
        blocks.append(_fixed(NO_PHASE))
    else:
        blocks.append(_fixed(PHASE_LIST))
        blocks.append([(PHASE_ITEM.format(path=rel), None) for _n, rel in phases])
    return blocks


def _round(rel, number, text):
    """The blocks of one round record, read through `chain_check.py`, in the
    record's order: each `aicd` block outside every finding, the prose under
    `## Findings` before its first finding, and each finding's heading one
    level down followed by its finding block and its close block, each
    block copied whole."""
    parsed = CHAIN.round_read(text, rel)
    if parsed.errors:
        raise Refused(parsed.errors)
    raw = BLOCKS.gfm_lines(text)

    def whole(block):
        return _copied(rel, raw, block.line - 1, block.end)

    placed = [(block.line - 1, [whole(block)]) for block in parsed.outside]
    if parsed.section is not None:
        start, end = parsed.section
        stop = parsed.spans[0][0] if parsed.spans else end
        placed.append((start + 1, [_copied(rel, raw, start + 1, stop)]))
    for k, (first, _stop) in enumerate(parsed.spans):
        heading = [("#" + raw[first].lstrip(" "), (rel, first + 1))]
        placed.append((first, [heading, *(whole(b) for b in parsed.inside[k])]))
    blocks = [_fixed(ROUND_HEADING.format(path=rel))]
    for _at, copied in sorted(placed, key=lambda pair: pair[0]):
        blocks += copied
    return blocks


def _rounds(texts):
    blocks = [_fixed(REVIEWED)]
    rounds = _numbered(texts, ROUND_DIR, ROUTING.round_number)
    if not rounds:
        blocks.append(_fixed(NO_ROUND))
    for number, rel in rounds:
        blocks += _round(rel, number, texts[rel])
    return blocks


def _gate(texts):
    """The broad run's blocks, each copied whole through
    `lib/fields.py`, the reader the pull request's check reads them
    through; a record it refuses is refused with its sentence."""
    if GATE not in texts:
        return [_fixed(BROAD), _fixed(ABSENT.format(path=GATE))]
    found = CHAIN.FIELDS.read(texts[GATE], CHAIN.FIELDS.GATE)
    if found.refusals:
        raise Refused([(GATE, line, why) for line, why in found.refusals])
    if not found.blocks:
        return [_fixed(BROAD), _fixed(NO_GATE_BLOCK)]
    raw = BLOCKS.gfm_lines(texts[GATE])
    return [
        _fixed(BROAD),
        _fixed(FROM.format(path=GATE)),
        *(_copied(GATE, raw, run.line - 1, run.end) for run in found.blocks),
    ]


def _at_base(texts):
    """The section naming the files the newest run block of the gate record
    names as failing at the base's code: `AT_BASE`, `FROM_AT_BASE`,
    `AT_BASE_SAYS` and the block's `on-base:` and `on-base-by-hand:` lines,
    each copied from the record. Empty where the record is absent or refused
    (`_gate` says so), holds no run block, or its newest block holds neither
    line."""
    if GATE not in texts:
        return []
    fields = CHAIN.FIELDS
    found = fields.read(texts[GATE], fields.GATE)
    if found.refusals or not found.blocks:
        return []
    last = found.blocks[-1].fields
    named = [
        last[key] for key in (fields.ON_BASE, fields.ON_BASE_BY_HAND) if key in last
    ]
    if not named:
        return []
    raw = BLOCKS.gfm_lines(texts[GATE])
    return [
        _fixed(AT_BASE),
        _fixed(FROM_AT_BASE.format(path=GATE)),
        _fixed(AT_BASE_SAYS),
        *(_copied(GATE, raw, field.line - 1, field.line) for field in named),
    ]


def _gaps(texts, heading, missing):
    if GAPS not in texts:
        return [_fixed(heading), _fixed(ABSENT.format(path=GAPS))]
    found = _section(GAPS, texts[GAPS], heading)
    if found is None:
        return [_fixed(heading), _fixed(missing)]
    return [_fixed(heading), _fixed(FROM.format(path=GAPS)), _copied(GAPS, *found)]


def _questions(texts):
    """The section of `frame/questions.md`: `ASKED`, `FROM`, and every line
    of the file but its title, the first line `readable` gives that is a
    level 1 heading, with blank lines at either end dropped. A heading
    among them is moved one level down, as `_round` moves a finding's, so
    it nests under `ASKED`. A table that holds no row, its header and its
    delimiter row, is replaced by `NO_QUESTION_ROW`, and `NO_QUESTION_TABLE`
    follows the copy where the file holds no table line, each as
    `lib/questions.py` reads it, the reader `agentic path` draws the
    questions by."""
    if QUESTIONS not in texts:
        return [_fixed(ASKED), _fixed(ABSENT.format(path=QUESTIONS))]
    seen = READER.readable(texts[QUESTIONS])
    raw = BLOCKS.gfm_lines(texts[QUESTIONS])
    title = next(
        (i for i, line in enumerate(seen) if READER.heading_level(line) == 1), None
    )
    rowless = QUESTIONS_READER.rowless(texts[QUESTIONS])
    picked = []
    for i, line in enumerate(raw):
        if i == title or i - 1 in rowless:
            continue
        if i in rowless:
            picked.append((NO_QUESTION_ROW, None))
        elif READER.heading_level(seen[i]) is not None:
            picked.append(("#" + line.lstrip(" "), (QUESTIONS, i + 1)))
        else:
            picked.append((line, (QUESTIONS, i + 1)))
    blocks = [_fixed(ASKED), _fixed(FROM.format(path=QUESTIONS)), _trimmed(picked)]
    if not QUESTIONS_READER.table_lines(texts[QUESTIONS]):
        blocks.append(_fixed(NO_QUESTION_TABLE))
    return blocks


def _claims(rel, line, issues):
    """`(rel, line, why)` for each of ISSUES, the numbers a closing keyword
    on the copied line LINE of REL claims, as `CLOSER.misread` reads them
    over the record's `readable` line, so a fenced line, a comment and a
    code span claim nothing."""
    return [
        (
            rel,
            line,
            f"a closing keyword before #{number} would close that issue when "
            f"this pull request ships; the `Closes` line is the orchestrator's "
            f"alone, above `{HEADING}`, so write #{number} here in a code span",
        )
        for number in issues
    ]


def _laid(blocks):
    """The lines of each of BLOCKS that holds one, each block followed by a
    blank line; a block a record left empty adds nothing."""
    return [pair for block in blocks if block for pair in (*block, ("", None))]


# The sections after the changelog's, in body order: the builder of each,
# whose first block is its heading, the records a fold names in its place,
# by their path under the work item, and whether the section stands above
# the fold, before the line `FOLD`, or inside it. A directory is named once,
# as the directory, so a folded section's length does not grow with the
# records it holds. A section built without a row here is never folded.
SECTIONS = (
    (_removes, (DESIGN,), True),
    (_operational, (PLAN,), True),
    (_built, (PLAN, PHASE_DIR + "/"), False),
    (_rounds, (ROUND_DIR + "/",), False),
    (_gate, (GATE,), False),
    (lambda texts: _gaps(texts, NOT_VERIFIED, NO_NOT_VERIFIED), (GAPS,), False),
    (lambda texts: _gaps(texts, NOT_DONE, NO_NOT_DONE), (GAPS,), False),
    (_questions, (QUESTIONS,), False),
)


def _shots(links):
    """The lines of the screenshots' section for LINKS, `lib/screenshots.py#links`'s
    `[(path, line)]`: `SHOTS_HEADING`, `SHOTS_FROM` and each link, laid out as
    `_laid` lays a section, the file's path from the repository's top the
    source of its link. Empty where LINKS is, so a work item with no
    screenshot has no section."""
    if not links:
        return []
    return _laid(
        [
            _fixed(SHOTS_HEADING),
            _fixed(SHOTS_FROM),
            [(line, path) for path, line in links],
        ]
    )


def _path(drawing):
    """The blocks of the path's section for DRAWING, `run_path.py#section`'s
    `(line, record)` pairs: `PATH_HEADING`, `PATH_FROM`, and a `<details>`
    block of its own holding the flowchart and the list under it, its
    `<summary>` followed by a blank line so the Markdown inside renders. A
    line with no record is `DRAWN`, and a line of the list a `Listed` of its
    record. Empty where DRAWING is."""
    if not drawing:
        return []
    return [
        _fixed(PATH_HEADING),
        _fixed(PATH_FROM),
        [
            (FOLD, None),
            (PATH_SUMMARY, None),
            ("", None),
            *((line, DRAWN if rel is None else Listed(rel)) for line, rel in drawing),
            ("", None),
            (FOLD_END, None),
        ],
    ]


def _flow(texts):
    """The blocks of the flow's section for TEXTS, `read_item`'s mapping:
    `FLOW_HEADING`, `FLOW_FROM` and every line of `USER_FLOW` after its first,
    each with the source `(USER_FLOW, line)`, blank lines at either end
    dropped. Empty where the work item holds no such file or the file holds
    nothing after its title."""
    if USER_FLOW not in texts:
        return []
    raw = BLOCKS.gfm_lines(texts[USER_FLOW])
    lines = _copied(USER_FLOW, raw, 1, len(raw))
    if not lines:
        return []
    return [_fixed(FLOW_HEADING), _fixed(FLOW_FROM), lines]


def _listed_causes(said, rel):
    """`(rel, 0, why)` for each thing a reader of GitHub's page would read
    in the text of SAID, a line of the list under the path's flowchart,
    after its list marker, whose text is copied from the record at REL: the
    comment, the `details` tag and the closing keywords `CLOSER.misread`
    reads, and a fence `BLOCKS.fence_opener` reads, the test by which
    `lib/frame_parts.py` keeps each line of a change of the frame out of
    reach of it."""
    text = said.lstrip(" ")[2:]
    read = CLOSER.misread(text)
    where = f"gives a line of the list under the flowchart of `{PATH_HEADING}`"
    causes = []
    if BLOCKS.fence_opener(text):
        causes.append(
            f"{where} that opens a fence, and GitHub shows every line after it as "
            f"code, the fold's end `{FOLD_END}` among them; write it in a code span"
        )
    if read.comment:
        causes.append(
            f"{where} that begins with a `<!--` that no `-->` closes on the line, "
            f"and GitHub hides the lines that follow it, the fold's end "
            f"`{FOLD_END}` among them; write the `<!--` in a code span"
        )
    if read.tag:
        causes.append(
            f"{where} that holds `{read.tag}`, a `details` tag GitHub would read "
            f"as the end of the section's block or a second one; write it in a "
            f"code span"
        )
    causes += [
        f"{where} that holds a closing keyword before #{number}, which would "
        f"close that issue when this pull request ships; write #{number} there "
        f"in a code span"
        for number in read.issues
    ]
    return [(rel, 0, why) for why in causes]


def _units(text):
    """TEXT's length as `LIMIT` is held to it: its UTF-16 code units, two
    for a character outside the Basic Multilingual Plane and one for every
    other."""
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


def _length(pairs):
    """The units the lines of PAIRS take in the body, each line's end
    among them."""
    return sum(_units(line) + 1 for line, _source in pairs)


def _listed(phrases):
    """PHRASES in one phrase: `a`, `a and b`, or `a, b and c`."""
    phrases = list(phrases)
    if len(phrases) < 2:
        return "".join(phrases)
    return ", ".join(phrases[:-1]) + " and " + phrases[-1]


def _unfolded(name, texts, mark=None, home=OPTIN.HOME, drawing=(), check=None):
    """`(top, sections, opener)` for the generated part below `HEADING`, that
    line left out, before any section is folded. TOP is `[(line, source)]`: a
    blank line, the line MARK and a blank line where it is given, the quotes'
    section (`_quoted`) followed by a blank line, and the changelog's section
    followed by a blank line, outside any fold so the reader meets them
    before the fold. OPENER is `FOLD`, the summary naming the
    copy under HOME, the root's name, `lib/optin.py#HOME`, and a blank line.
    CHECK is the check `Test runner` names, None for `local`: the
    broad gate's section is then `CHECK_SAYS` and never folded, and the
    section of the files the newest run failed in is left out.
    SECTIONS holds one `(heading, whole, folded, outside)` per row of
    `SECTIONS`, in body order, and a last one for the path's section where
    DRAWING, `run_path.py#section`'s `(line, record)` pairs, is given:
    WHOLE its lines each
    block followed by a blank line, FOLDED its heading and one `FOLDED` line
    per record its row names, laid out the same way, and OUTSIDE whether it
    stands between TOP and OPENER, above the fold, or `AFTER_SHOTS`, which
    the path's does. `source` is `(path, line)` for a copied line, `DRAWN`
    for a line of the flowchart, a `Listed` for a line of the list under it
    and None for a fixed one.

    Refused at the record's line, over every section whether or not a fold
    later removes it, so a line passes or not whatever the other records'
    length: where a copied line is equal to `HEADING`, which would stand in
    the copy as a second boundary line, or opens a fence that no line of
    its record closes, as `READER.fence_spans` reads the record, since
    GitHub would show every line after it as code and the fold's end among
    them, or begins with a `<!--` that no
    `-->` closes on the line, as `CLOSER.COMMENT`'s second arm matches it at
    the line's start, since GitHub would hide the lines after it and the
    fold's end among them, or holds a `CLOSER.TAG` outside a fence, a
    comment and a code span, which would fold a part again or, inside the
    fold, end it early, or holds a closing keyword outside a fence, a
    comment and a code span, since GitHub and the release's closer would
    close the issue it names. The comment, the tag and the keyword are read
    on one line by `CLOSER.misread`, the test `lib/frame_parts.py` reads
    too, so a change of the frame holds no text this refuses.

    Refused too at the record a line of the path's list copies its text
    from, named by its path alone, where that text, after the line's list
    marker, opens a fence as `BLOCKS.fence_opener` reads it, or holds what
    `CLOSER.misread` reads (`_listed_causes`): the list holds a record's text
    as Markdown, where a `</details>` would end the section's block and a
    closing keyword would close an issue."""
    sections = []
    for build, paths, outside in SECTIONS:
        if check and build is _gate:
            blocks = [_fixed(BROAD), _fixed(CHECK_SAYS.format(check=check))]
            sections.append((BROAD, _laid(blocks), _laid(blocks), outside))
            continue
        blocks = build(texts)
        folded = [blocks[0], *(_fixed(FOLDED.format(path=path)) for path in paths)]
        sections.append((blocks[0][0][0], _laid(blocks), _laid(folded), outside))
    if drawing:
        blocks = _path(drawing)
        folded = [blocks[0], _fixed(FOLDED.format(path=ROUND_DIR + "/"))]
        sections.append((PATH_HEADING, _laid(blocks), _laid(folded), AFTER_SHOTS))
    if blocks := _flow(texts):
        # Never folded: its folded form is the section itself.
        sections.append((FLOW_HEADING, _laid(blocks), _laid(blocks), AFTER_SHOTS))
    top = [("", None)]
    if mark:
        top += [(mark, None), ("", None)]
    at_base = [] if check else _at_base(texts)
    top += _laid(_quoted(texts)) + _laid(_changed(texts)) + _laid(at_base)
    opener = [(FOLD, None), (SUMMARY.format(home=home, name=name), None), ("", None)]
    copied = top + [
        pair for _heading, whole, _folded, _out in sections for pair in whole
    ]
    seen = {rel: READER.readable(text) for rel, text in texts.items()}
    # The opener of each fence no line of the record closes. `fence_spans`
    # reads `gfm_lines(text)`, the split every copied line's source counts
    # from, so `line - 1` indexes it, and it is the walk `blank_fences`
    # reads, so a line refused here is one `readable` blanked to the end.
    unclosed = {
        rel: {
            first
            for first, last in READER.fence_spans(BLOCKS.gfm_lines(text))
            if last is None
        }
        for rel, text in texts.items()
    }
    causes = []
    for said, (rel, line) in (p for p in copied if isinstance(p[1], tuple)):
        read = CLOSER.misread(seen[rel][line - 1])
        if said == HEADING:
            causes.append(
                (
                    rel,
                    line,
                    f"reads `{HEADING}`, the line the body's two parts split at",
                )
            )
        elif line - 1 in unclosed[rel]:
            causes.append(
                (
                    rel,
                    line,
                    "opens a fence that no line of the record closes, and GitHub "
                    "shows every line after it as code, the fold's end "
                    f"`{FOLD_END}` among them; close the fence",
                )
            )
        elif read.comment:
            causes.append(
                (
                    rel,
                    line,
                    "begins with a `<!--` that no `-->` closes on the line, and "
                    "GitHub hides the lines that follow such a line, the "
                    f"copy's other lines and the fold's end `{FOLD_END}` among "
                    "them; write the `<!--` in a code span",
                )
            )
        elif read.tag:
            causes.append(
                (
                    rel,
                    line,
                    f"holds `{read.tag}`, a `details` tag GitHub would read "
                    f"as a second fold or as the end of the copy's one "
                    f"`{FOLD}`; write it in a code span",
                )
            )
        causes += _claims(rel, line, read.issues)
    for said, source in copied:
        if isinstance(source, Listed):
            causes += _listed_causes(said, source.rel)
    causes += _question_causes(texts)
    causes += BODY_QUOTES.quotes(texts.get(PLAN), texts.get(QUESTIONS))[1]
    if causes:
        raise Refused(causes)
    return top, sections, opener


def _question_causes(texts):
    """`(QUESTIONS, line, why)` for each row of `frame/questions.md` that
    `lib/questions.py#facts` finds without a summary, and for each whose
    `Status` other than `open` names no option, a row that lacks both named
    for each. Nothing where the file is not there or its reader refuses the
    table (`_questions_note` names that)."""
    if QUESTIONS not in texts:
        return []
    found, _why = QUESTIONS_READER.facts(texts[QUESTIONS])
    causes = []
    for fact in found:
        if QUESTIONS_READER.LACKS_SUMMARY in fact.lacks:
            causes.append((QUESTIONS, fact.line, NO_SUMMARY.format(number=fact.number)))
        if QUESTIONS_READER.LACKS_OPTION in fact.lacks:
            causes.append((QUESTIONS, fact.line, NO_OPTION.format(number=fact.number)))
    return causes


def _questions_note(texts):
    """The sentence `QUESTIONS_REFUSED` where `lib/questions.py` refuses the
    table of `frame/questions.md` in TEXTS, else None."""
    if not texts or QUESTIONS not in texts:
        return None
    _found, why = QUESTIONS_READER.facts(texts[QUESTIONS])
    if why is None:
        return None
    return QUESTIONS_REFUSED.format(path=QUESTIONS, why=why)


def _room(mark, manifest=None):
    """The units the inspection mark's line and the blank line under it would take
    where MARK, the mark `inspection_mark` gave, is not given: the line
    `_mark_line` builds from MANIFEST or the plugin's own, `MANIFEST`. Zero
    where MARK is given, since it stands in the body then, and where the
    line cannot be built. The fold measures the body with this room, so
    the run before the inspection and the run after it fold the same sections."""
    if mark:
        return 0
    line, _note = _mark_line(manifest or MANIFEST)
    return _units(line) + 2 if line else 0


def _folded(top, sections, opener, parts=(), texts=None, room=0, links=()):
    """`(below, headings)`: `_unfolded`'s TOP, SECTIONS and OPENER laid out
    as the part below `HEADING`, each section whole or folded, the sections
    above the fold between TOP and OPENER, the screenshots' section of LINKS
    (`_shots`) after them, the path's section where SECTIONS holds one after
    that and before OPENER, and `FOLD_END`; and the
    headings of the folded sections, in body order.

    The body is measured as `main` writes it, PARTS, `first_part`'s files,
    then `HEADING` and its line end, then the part, the screenshots' section
    among it, with ROOM added, by `_units`. Where it passes `LIMIT`, the
    sections fold one at a time, the longest first and, between two of one
    length, the earlier, and the path's section, whose place is
    `AFTER_SHOTS`, after every other, until the body fits; a section whose
    folded form is not shorter than its copy is not folded, and the
    screenshots' section is never folded. Refused on the work item's
    directory where the body still passes `LIMIT`, naming its length with
    ROOM counted, each file of PARTS and the changelog of TEXTS with theirs,
    and the screenshots' section with its."""
    shots = _shots(links)
    whole = [_length(lines) for _heading, lines, _folded, _out in sections]
    short = [_length(lines) for _heading, _whole, lines, _out in sections]
    length = (
        sum(_units(text) for _name, text in parts)
        + _units(HEADING)
        + 1
        + _length(top)
        + _length(opener)
        + _length(shots)
        + sum(whole)
        + _units(FOLD_END)
        + 1
        + room
    )
    chosen = set()
    last = [sections[i][3] == AFTER_SHOTS for i in range(len(sections))]
    for i in sorted(range(len(sections)), key=lambda i: (last[i], -whole[i], i)):
        if length <= LIMIT:
            break
        if short[i] < whole[i]:
            chosen.add(i)
            length -= whole[i] - short[i]
    if length > LIMIT:
        held = [f"`{name}` holds {_units(text):,}" for name, text in parts]
        if texts:
            held.append(f"`{QUOTED}` holds {_length(_laid(_quoted(texts))):,}")
        if texts and CHANGELOG in texts:
            held.append(f"`{CHANGELOG}` holds {_units(texts[CHANGELOG]):,}")
        if shots:
            held.append(f"`{SHOTS_HEADING}` holds {_length(shots):,}")
        if texts and _flow(texts):
            held.append(f"`{FLOW_HEADING}` holds {_length(_laid(_flow(texts))):,}")
        which = "one of them" if len(held) > 1 else "it"
        why = TOO_LONG.format(length=length, files=_listed(held), which=which)
        raise Refused([("", 0, why)])
    below = list(top)
    for outside in (True, False):
        for i, (_heading, lines, folded, above) in enumerate(sections):
            if above is outside:
                below += folded if i in chosen else lines
        if outside:
            below += shots
            for i, (_heading, lines, folded, above) in enumerate(sections):
                if above == AFTER_SHOTS:
                    below += folded if i in chosen else lines
            below += opener
    below.append((FOLD_END, None))
    return below, [sections[i][0] for i in sorted(chosen)]


def _noted(note, headings, parts=(), texts=None):
    """NOTE, `_leads`' sentence, `FOLD_NOTE` naming HEADINGS where any
    section was folded, and `UNREAD_QUOTES` naming the lines of `pr.md`
    among PARTS, `first_part`'s files, that `quote_lines` did not read,
    joined by `; `; None where none stands. TEXTS, `read_item`'s mapping,
    adds `_questions_note`'s sentence after NOTE."""
    fold = unread = None
    if headings:
        fold = FOLD_NOTE.format(headings=_listed(f"`{h}`" for h in headings))
    lines = quote_lines(dict(parts).get(OWN_PART, ""))[1]
    if lines:
        unread = UNREAD_QUOTES.format(
            lines=("line " if len(lines) == 1 else "lines ")
            + _listed(str(n) for n in lines),
            hold="holds" if len(lines) == 1 else "hold",
        )
    asked = _questions_note(texts)
    quoted = (
        "; ".join(BODY_QUOTES.quotes(texts.get(PLAN), texts.get(QUESTIONS))[2])
        if texts
        else None
    )
    return (
        "; ".join(said for said in (note, asked, quoted, unread, fold) if said) or None
    )


def _joined(below):
    return "\n".join(line for line, _source in below) + "\n"


def compose(
    name, texts, mark=None, home=OPTIN.HOME, parts=(), links=(), drawing=(), check=None
):
    """The generated part of the body for the work item called NAME, from
    `read_item`'s mapping TEXTS: `HEADING`, then the part `_folded` lays
    out, the inspection mark MARK first where `inspection_mark` gave one, the
    screenshots' section of LINKS, `lib/screenshots.py#links`'s `[(path,
    line)]`, after the sections above the fold, the path's section of
    DRAWING, `run_path.py#section`'s pairs, after them, the summary naming
    the copy under HOME, the fold's end the last. PARTS are the
    files of the body's first part, as `first_part` gives them, which the
    caller writes in front of the text: the fold measures the body they
    and the text make, and the plugin's own `MANIFEST` gives the mark's
    room."""
    top, sections, opener = _unfolded(name, texts, mark, home, drawing, check)
    below, _headings = _folded(top, sections, opener, parts, texts, _room(mark), links)
    return HEADING + "\n" + _joined(below)


def split(body):
    """`(own, generated)`: the text of BODY before its first line equal to
    `HEADING`, the orchestrator's part, and the text after that line, each
    as its bytes stood. Refused where no line equals it, a body 0.25.0 wrote
    among them, and the refusal names the repair."""
    lines = BLOCKS.gfm_lines(body, keepends=True)
    for i, line in enumerate(lines):
        if line.rstrip("\r\n") == HEADING:
            return "".join(lines[:i]), "".join(lines[i + 1 :])
    raise Refused(
        [
            (
                None,
                0,
                f"no line reads `{HEADING}`, so the body is not one this command "
                "wrote: run `agentic pr-body <item> --body <file>`, which writes it "
                "whole, and check it again",
            )
        ]
    )


def _body(path):
    """The body file's text as its bytes stand, or None where it is absent."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read()
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as exc:
        raise Refused([(None, 0, f"cannot be read as UTF-8 text ({exc})")]) from None


def _source(pair):
    """The words naming where PAIR, `(line, source)`, comes from: a fixed
    line, the link of a file when SOURCE is its path from the repository's
    top, as git gives it, or a record's line."""
    line, source = pair
    if source is None:
        return f"`{line}`, a fixed line"
    if source is DRAWN or isinstance(source, Listed):
        return f"`{line}`, a line `agentic path` draws from the records"
    if isinstance(source, Quoted):
        return f"`{line}`, quoted from the row at `{source.rel}:{source.line}`"
    if isinstance(source, str):
        return f"`{line}`, the link of `{source}`"
    return f"`{line}` at `{source[0]}:{source[1]}`"


def _run(named):
    """The lines NAMED, a run a differ added or took out, each as it is
    named, in one phrase: a refusal names every line of the run, so a body
    lacking the mark and the blank line under it names the mark, and only
    a wholly missing path section is named once, as `_lacked` names it."""
    return ", then ".join(named)


def _lacked(pairs):
    """The names of PAIRS, `(line, source)`, a run the body lacks, each as
    `_source` names it, except the path's section where the run holds its
    heading as `_path` composes it: its lines, the heading through the end
    of its `<details>` block, are named once, by the heading, since the
    drawing's lines grow with the work item and the one fact is that the
    section is missing."""
    try:
        start = pairs.index((PATH_HEADING, None))
        end = pairs.index((FOLD_END, None), start) + 1
    except ValueError:
        return [_source(pair) for pair in pairs]
    return [
        *(_source(pair) for pair in pairs[:start]),
        f"the whole section `{PATH_HEADING}`, which `agentic pr-body` writes",
        *(_source(pair) for pair in pairs[end:]),
    ]


def _givers(names):
    """`(files, one)`: NAMES, the files a run of lines comes from, each once
    in order and joined by `and`, and whether they are one file, which the
    verb after them agrees with."""
    named = list(dict.fromkeys(names))
    return " and ".join(named), len(named) == 1


def _first_part(head, parts):
    """`(None, line, why)` for each line where HEAD, the part of the body
    above `HEADING`, is not the lines of PARTS, `first_part`'s files in
    order, counted from the body's first line; each line PARTS give is
    named with the file that gives it."""
    said = BLOCKS.gfm_lines(head)
    given, owner = [], []
    for name, text in parts:
        lines = BLOCKS.gfm_lines(text)
        given += lines
        owner += [name] * len(lines)
    causes = []
    matcher = difflib.SequenceMatcher(None, said, given, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "replace":
            why = f"reads `{said[i1]}`; {owner[j1]} gives `{given[j1]}`"
        elif tag == "delete":
            run = _run(f"`{line}`" for line in said[i1:i2])
            files, one = _givers(name for name, _text in parts)
            why = f"reads {run}, which {files} {'does' if one else 'do'} not give"
        elif tag == "insert":
            run = _run(f"`{line}`" for line in given[j1:j2])
            files, one = _givers(owner[j1:j2])
            why = f"lacks {run}, which {files} {'gives' if one else 'give'}"
        else:
            continue
        causes.append((None, i1 + 1, why))
    return causes


def _check(below, body, parts):
    """Refused, at each line where it differs, counted from BODY's first
    line, where the part of BODY above `HEADING` is not the lines of PARTS,
    the files `first_part` gives, or the part below it is not BELOW's
    lines."""
    if body is None:
        raise Refused(
            [
                (
                    None,
                    0,
                    "is not there; `agentic pr-body <item> --body <file>` writes it",
                )
            ]
        )
    head, generated = split(body)
    said = BLOCKS.gfm_lines(generated)
    given = [line for line, _source in below]
    # The lines above the part: the first part's, and `HEADING`'s own.
    offset = len(BLOCKS.gfm_lines(head, keepends=True)) + 1
    causes = _first_part(head, parts)
    matcher = difflib.SequenceMatcher(None, said, given, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "replace":
            giver = "git gives" if isinstance(below[j1][1], str) else "the records give"
            why = f"reads `{said[i1]}`; {giver} {_source(below[j1])}"
        elif tag == "delete":
            run = _run(f"`{line}`" for line in said[i1:i2])
            why = f"reads {run}, which the records do not give"
        elif tag == "insert":
            why = f"lacks {_run(_lacked(below[j1:j2]))}"
        else:
            continue
        causes.append((None, offset + i1 + 1, why))
    if causes:
        raise Refused(causes)


def compared(item, body, root, manifest=None, base=None):
    """`(note, causes)` for BODY, a pull request body's text or None where
    there is none, against what `agentic pr-body` composes for the work item's
    directory ITEM in the repository at ROOT: the first part `first_part`
    gives from the two language keys, `HEADING`, the inspection mark `inspection_mark`
    gives from MANIFEST or the plugin's own, read against BASE where it is
    given, the records' copy, the screenshots' links `_leads` gives and the
    path's drawing `run_path.py#section` gives, folded
    as `_folded` folds the body `main` writes, with the mark's room from
    MANIFEST or the plugin's own. NOTE is `_noted`'s: `_leads`' sentence,
    `inspection_mark`'s and the screenshots' joined, `UNREAD_QUOTES` where a
    line of `pr.md` was not read as a quote, and `FOLD_NOTE` where a section
    was folded, joined by `; `, or None where none stands; CAUSES are the `(where,
    line, why)` of `Refused`, a record's, the root's `config.json`'s or the
    body's, empty where BODY is that composition. `main --check` and the
    pull request's check, `chain_check.py#body`, both call this, so the
    body is read by one code path in the orchestrator's check of a body file
    and at the pull request."""
    mark, links, note = _leads(item, root, manifest, base)
    name = os.path.basename(os.path.normpath(os.path.abspath(item)))
    headings, parts, texts = [], [], {}
    try:
        check, causes = declared_check(root)
        if causes:
            raise Refused(causes)
        texts = read_item(item)
        top, sections, opener = _unfolded(
            name, texts, mark, OPTIN.HOME, RUN_PATH.section(item), check
        )
        parts = first_part(item, root)
        below, headings = _folded(
            top, sections, opener, parts, texts, _room(mark, manifest), links
        )
        _check(below, body, parts)
    except Refused as refused:
        return _noted(note, headings, parts, texts), refused.causes
    return _noted(note, headings, parts, texts), []


def _place(where, line, item, body, home):
    """Where a cause stands, with no machine path in it: the body file BODY
    by its name, and a record by its path under HOME, the root's name,
    `lib/optin.py#HOME`, whatever path the work item ITEM was given by,
    `ROOT_CONFIG` as the root's `config.json`. A `refused:` line can be copied
    into a record that is committed."""
    if where is None:
        path = os.path.basename(body)
    else:
        name = os.path.basename(os.path.normpath(os.path.abspath(item)))
        path = posixpath.normpath(
            "/".join(p for p in (home, OPTIN.WORK_ITEMS, name, where) if p)
        )
    return f"{path}:{line}" if line else path


def _files(item):
    """The path of each regular file under the work item's directory ITEM,
    below it, `/`-joined and in order, tracked by git or not; a link is left
    out."""
    found = []
    for top, _dirs, names in os.walk(item):
        for name in names:
            path = os.path.join(top, name)
            if os.path.isfile(path) and not os.path.islink(path):
                found.append(posixpath.join(*os.path.relpath(path, item).split(os.sep)))
    return sorted(found)


def _leaks(item, root):
    """`(causes, note)` for the work item's directory ITEM in the repository at
    ROOT: one `(rel, line, why)` for each line of each file under ITEM that
    names this machine's home directory or the path of a worktree of the
    repository, as `lib/machine_paths.py` reads them, `why` naming which and
    never the path, and the one sentence `agentic pr-body` prints about what
    that reading did not read, or None. A file that is not UTF-8 text is not
    read. Nothing here raises."""
    named, notes = MACHINE.readings(root)
    causes = []
    for rel in _files(item):
        try:
            with open(os.path.join(item, *rel.split("/")), encoding="utf-8") as f:
                text = f.read()
        except (OSError, UnicodeDecodeError):
            continue
        for number, kinds in MACHINE.named_in(text, named):
            what = " and ".join(MACHINE.NAMES[kind] for kind in kinds)
            causes.append((rel, number, NAMES_A_PATH.format(what=what)))
    return causes, "; ".join(notes) or None


def _records(item, name, root, home):
    """The run of `--records` for the work item's directory ITEM, called NAME,
    in the repository at ROOT: the two language keys and the part below
    `HEADING` composed from the records, with no first part and no inspection
    mark, and nothing written. Exit 0 where nothing is refused and 1 with a
    `refused:` line for each cause, in the spelling the write form gives."""
    _values, causes = _languages(root)
    links, why = SHOTS.links(item, root)
    leaks, unread = _leaks(item, root)
    why = "; ".join(said for said in (why, unread) if said) or None
    texts, headings = {}, []
    check, declared = declared_check(root)
    causes += [cause for cause in declared if cause not in causes]
    try:
        texts = read_item(item)
        top, sections, opener = _unfolded(
            name, texts, None, home, RUN_PATH.section(item), check
        )
        _below, headings = _folded(top, sections, opener, (), texts, _room(None), links)
    except Refused as refused:
        causes += refused.causes
    causes += [cause for cause in leaks if cause not in causes]
    for where, line, cause in causes:
        print(f"refused: {_place(where, line, item, '', home)}: {cause}")
    if causes:
        return 1
    note = _noted(why, headings, (), texts)
    said = f"agentic pr-body: {note}\n" if note else ""
    print(f"{said}composes: the records of {item} give the part below `{HEADING}`")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic pr-body",
        description="Write a pull request body: the work item's `pr.<lang>.md` "
        f"where the two language keys differ, its `{OWN_PART}`, the line "
        f"`{HEADING}`, and the part its other records hold; or check it.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument("--body", metavar="FILE", help="the body file")
    parser.add_argument(
        "--base",
        metavar="BASE",
        help="the base the pull request merges into, as a revision git "
        "resolves, such as origin/<branch>; the inspection mark is read "
        "against it",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="write nothing; exit 1 where the part above the heading is not "
        "the files the language keys ask for or the part below it not the "
        "records' and the screenshots' links",
    )
    parser.add_argument(
        "--records",
        action="store_true",
        help="write nothing; exit 1 where a record, or a language key, would "
        "make the body refuse; takes neither --body nor --check",
    )
    args = parser.parse_args(argv)
    if args.records and (args.body or args.check):
        print(
            "agentic pr-body: --records writes and checks no body file, so it "
            "takes neither --body nor --check",
            file=sys.stderr,
        )
        return 2
    if not args.records and not args.body:
        parser.error("--body is required, except under --records")
    if not os.path.isdir(args.item):
        print(f"agentic pr-body: {args.item} is not a directory", file=sys.stderr)
        return 2
    name = os.path.basename(os.path.normpath(os.path.abspath(args.item)))
    # The mark is read in the work item's own checkout, so a run from
    # another checkout of the repository writes the body a run from the
    # item's would. A local-mode item sits under the common git directory,
    # where git finds no checkout and `repo_root` answers "", so its
    # checkout is the working directory's.
    root = OPTIN.repo_root(os.path.abspath(args.item)) or OPTIN.repo_root(os.getcwd())
    home = OPTIN.HOME
    base = args.base or None
    if args.records:
        return _records(args.item, name, root, home)
    if args.check:
        try:
            note, causes = compared(args.item, _body(args.body), root, base=base)
            # The files the part above the heading was compared with, named
            # on the line that says it matches.
            parts = [] if causes else first_part(args.item, root)
        except Refused as refused:
            note, causes = None, refused.causes
        for where, line, why in causes:
            print(f"refused: {_place(where, line, args.item, args.body, home)}: {why}")
        if causes:
            return 1
        said = f"agentic pr-body: {note}\n" if note else ""
        shots = " and the screenshots' links" if SHOTS.links(args.item, root)[0] else ""
        print(
            f"{said}matches: {args.body} is {_names(parts)} above `{HEADING}` "
            f"and the records' text{shots} below it"
        )
        return 0
    mark, links, note = _leads(args.item, root, base=base)
    leaks, unread = _leaks(args.item, root)
    note = "; ".join(said for said in (note, unread) if said) or None
    check, declared = declared_check(root)
    try:
        if declared:
            raise Refused(declared)
        texts = read_item(args.item)
        top, sections, opener = _unfolded(
            name, texts, mark, home, RUN_PATH.section(args.item), check
        )
        parts = first_part(args.item, root)
        below, headings = _folded(
            top, sections, opener, parts, texts, _room(mark), links
        )
        if leaks:
            raise Refused(leaks)
        try:
            with open(args.body, "w", encoding="utf-8", newline="") as handle:
                handle.write(
                    "".join(text for _name, text in parts)
                    + HEADING
                    + "\n"
                    + _joined(below)
                )
        except OSError as exc:
            raise Refused([(None, 0, f"cannot be written ({exc})")]) from None
    except Refused as refused:
        causes = refused.causes + [c for c in leaks if c not in refused.causes]
        for where, line, why in causes:
            print(f"refused: {_place(where, line, args.item, args.body, home)}: {why}")
        return 1
    note = _noted(note, headings, parts, texts)
    said = f"agentic pr-body: {note}\n" if note else ""
    shots = " and the screenshots git carries" if links else ""
    print(
        f"{said}wrote: {args.body} from {args.item}'s {_names(parts)} "
        f"and records{shots}"
    )
    differs = None if check else release_note(texts)
    if differs:
        print(f"agentic pr-body: {differs}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
