# Repository config

What this repository says about itself: `config.json`, one JSON object with
one key per item, read by the skills and commands that need it. Each value
is a JSON string in the grammar this file gives its key, except the values
of `File length` and `Small change`, each a JSON object (*File length* and
*Small change* below).

The root is the first of the places the opening paragraph of the plugin's
`skills/core/SKILL.md` names that holds the marker: committed in shared
mode, and under the common git directory, never committed, in local mode.
The file goes wherever that root already is, and `agentic mode` creates it.

**An absent key is not an error, with five exceptions: the two language keys,
`Mode` and `Broad gate`, and `Pact signers` in the pact's own repository,
where `agentic pact` refuses the pact at exit 2 (*Pact*).** Every other item
reads as the default its row in *Each key's choices* gives, a value or `none`
with what the absent key then does, and the defaults are what every repository
got before the key existed. Beyond those five, a repository writes a key only
where its answer is not the default; a key that restates a default is a key
nobody needs. An item is named by its key spelt as this file spells it, case
included. A key spelt otherwise, such as `Policy Root`, names no item, so the
item reads as absent.

**`Mode` has no default.** An absent one is filled in from where the folder
is, by `agentic mode` (*Mode* below). Nothing else reads the key, so an absent
one stops nothing: every script finds the root by where the folder is,
`agentic mode --check` reports the key as not declared and exits 0, and the
next bare `agentic mode` writes it.

**An absent `Broad gate` is a refusal, not a prompt:** `agentic gate` names the
key and exits 2 with nothing run, because a run over a command nobody chose
proves nothing (*Broad gate* below).

**An absent language key is a refusal at the pull request body, and never
at a commit.** A language key is absent in four ways: no file, no such key,
an empty value, and a file that cannot be read or does not parse as one
JSON object, a key written twice or holding no string among them. The
fourth way is the refusal the next paragraph gives, and for these two keys
it counts as absent wherever this file or a skill speaks of an absent key.
In each, `agentic pr-body` refuses with nothing written, naming the key, or printing
the refusal the next paragraph gives where the file or the key will not
read. A commit or a record is written in English, because a config nobody
can read must not stop the work. Who asks for the two keys is *Commit and
pull request language* below.

**A key written twice has no value, and a file that will not read is
refused rather than read as absent.** One reader answers every key of this
file, `lib/config.py`, through the standard library's JSON parser. A key
written more than once is neither its first nor its last: it is refused in
the sentence "`<item>` appears N times — one value". A value that is not of
the JSON type this file gives its key, a string for every key but `File
length` and `Small change`, is refused for its key alone, naming its JSON
type, and every other key is read. A file that is there and cannot be read
as UTF-8 text, does not parse as JSON (a trailing comma, a quote left
open), or whose top level is not one object is refused for every key,
naming its path and the
parser's message; a file that is absent still declares nothing, and a byte
order mark an editor wrote reads. `agentic fold`, `agentic gate`, `agentic mode` and
`agentic pact`, `agentic pr-wait <N>` and `agentic pr-merge` print the
refusal and exit 2 with nothing judged, as they do
for a value they cannot parse; `agentic pr-body` prints it and exits 1 with
nothing written. `agentic rules`,
`agentic settle` and `agentic unverified` read the `Policy root` and
`Reference specs` defaults instead, as they do for a key written twice.
Whoever writes the file repairs it by deleting the extra key or by
correcting the JSON.

```json
{
  "Commit and pull request language": "English",
  "Record language": "English",
  "Mode": "",
  "Broad gate": "",
  "Reference specs": "",
  "Pact": ""
}
```

An empty value declares nothing, as an absent key does. `Mode` is empty in
this example on purpose (*Mode* below).

## Each key's choices

One row for each key, the values it takes, its default, and what each value
does. A value written as a command, a list or an object is given by its shape,
and the key's own section gives its grammar. A key a row names is the only
spelling that item reads.

| Key | Values | Default | What each value does | Section |
|---|---|---|---|---|
| `Commit and pull request language` | a language's English name, such as `English`, `Korean` or `Japanese` | none: a commit is written in English, and `agentic pr-body` refuses to compose a pull request body | the language of the commit subject and body, the pull request's title and body and the review report posted as a comment | *Commit and pull request language* |
| `Record language` | a language's English name, such as `English` or `Korean` | none: `agentic pr-body` refuses to compose a pull request body | the language of the prose in the work item's records | *Record language* |
| `Mode` | `local`, `shared` | none: `agentic mode` writes the key from where the folder is | `local` keeps the records root under the common git directory, never committed; `shared` keeps it in the tree, committed | *Mode* |
| `Broad gate` | one shell command line | none: `agentic gate` names the key and exits 2 with nothing run | the command `agentic gate` runs from the repository root as the full suite, the repository-wide lint and the typecheck | *Broad gate* |
| `Fast checks` | one shell command line that ends in seconds and fixes nothing | none: a builder runs nothing over the tree at its hand-back | the command a builder runs once over the tree at each hand-back | *Fast checks* |
| `Document token ceiling` | a positive whole number of estimated tokens, written as a string | none: no length is checked | a document of the policy root or of one of its groups past it is reported as one to split | *The fold's values* |
| `Policy root` | a repository-relative directory | `docs` | the directory of the ratified policy documents, which a build and the settle write and every reader of them reads | *The fold's values* |
| `Reference specs` | repository-relative directories separated by commas, each with or without a trailing `/`; `none` | every directory named `specs` outside the plugin's root, at any depth | the listed directories and everything under them are reference roots, read as history and never written; `none` names no reference root | *Reference specs* |
| `Pact` | the origin remote URL of the pact's repository, several separated by `;` | none: no pact is held elsewhere | names the repository that holds the pact this repository signs | *Pact* |
| `Pact signers` | the origin remote URL of every other signer, separated by `;` | none: in the pact's repository `agentic pact` refuses the pact at exit 2 | lists the signers of the pact this repository holds | *Pact* |
| `Pull request inspection mark` | `yes`, written exactly so | no mark, and nothing is said | `yes` has `agentic pr-body` write the inspection mark into a cleared work item's pull request body; any other value, such as `Yes`, `on` or `true`, writes none and is named as not read | *The inspection mark* |
| `Release note inspection mark` | `yes`, written exactly so | no mark, and nothing is said | `yes` has this plugin's own release workflow attach the mark to the release note; any other value, such as `Yes`, `on` or `true`, attaches none and is named as not read | *The inspection mark* |
| `File length` | a JSON object with the members `guide`, `limit`, `paths` and `exceptions` | none: no file is named or refused for its length | `guide` names each counted file a pull request grew past it, `limit` refuses each counted file past it that `exceptions` does not name, `paths` says which files are counted | *File length* |
| `Small change` | a JSON object with the members `lines` and `tests` | `lines` 50, and `tests` `**/tests/**`, `**/test/**` and `**/__tests__/**` | `lines` is the count below which the commits after the last round record are a small change, and `tests` names the paths not counted | *Small change* |
| `Rerun wait` | a whole number of seconds of 1 or more, written as a string | none: the wait ends at a cancelled check as it always did | the seconds `agentic pr-wait` and `agentic pr-merge` hold a check whose job no runner took | *Rerun wait* |
| `Test runner` | `local`, or a CI check's name exactly as `gh pr checks <N> --json name` lists it; only a person writes a check's name, after confirming that the check runs the `Broad gate` command | `local` | `local` has the orchestrator take the broad run and record it; a check's name makes that check passing on the pull request's head the broad gate's evidence | *Test runner* |

## Commit and pull request language

The language the **commit subject and body**, the **pull request title and
body**, and the **review report posted as a pull-request comment** are written
in. `commit-pr-convention` reads this key before writing any of them. The
value is a language's English name, such as `English`, `Korean` or
`Japanese`, because the reader is a model choosing prose, not a lookup table.

In the body of a work item's pull request, the key
governs the lines of the work item's `pr.md` that quote no record: its
`Closes`, `Part of` and attribution lines. `pr.md` stands in the body's
first part, above the line `skills/code-review/scripts/pr_body.py#HEADING`
holds. A quote in
`pr.md` is its record's sentence as it stands, and the part below that line
is the records' own text, copied by `agentic pr-body`, so both are in
`Record language`. Where this key and `Record language` name different
languages, the key also governs the mirror that opens the body (*What no
key governs* below).

**This key is required, and so is `Record language`.** First setup asks
for both, and the orchestrator asks for both before a work item's first
edit wherever either is missing. What an absent one does is the paragraph
opening *An absent language key* at the head of this file.

## Record language

The language the **prose** in the work-item records is written in:
`frame/design.md`, `frame/grounding.md`, `frame/plan.md`, `gaps.md`,
`frame/questions.md`, `changelog.md`, `trail/phases/phase-N.md`, and in
`trail/rounds/round-N.md` each finding's heading and
account, the value of its close block's `answer:` line, the prose after each
confirmation block, and the cells of its tables.

**Independent of the key above, and required like it.** Setting one does
not carry the other: a key that silently inherited another's value would
declare a language nobody chose. Someone who set the commits to Korean and
left this one alone did not ask for Korean records, so both are asked.

The pull request body copies the records, so a person reads them there, and
the size of that audience differs by repository. Where the whole team reads the
body, English is a tax on every reader; where the repository is aimed outward,
English is the point. That is a fact about the people rather than about the
file, which is why it is a key and not a rule.

**The review splits across the two keys on purpose.** The report posted to a
pull request is prose for whoever opens it, and follows the key above.
`trail/rounds/round-N.md` is half structure (`chain_check.py` reads its
headings and its `aicd` blocks literally), and its prose follows this one.

## What no key governs

Changing a language changes prose and nothing else. These stay English in
every repository, whatever either key says:

- **The prefix vocabulary is not translated.** `feat:`, `fix:`, `docs:` and
  the rest are scanned in a log and parsed by tooling, and a translated
  prefix teaches neither.
- **Branch names.** ASCII, in the shapes `skills/commit-pr-convention/SKILL.md`
  *Branch names* states: a branch name is typed into a shell and pasted into
  a URL.
- **The field names, section headings and vocabulary a checker reads
  literally**: the info string `aicd` that opens each block of a round
  record, an `inspection.md`, a `trail/gate.md` and a `gaps.md`, and every
  key of those blocks and every fixed word of their values, whose one
  spelling is `lib/fields.py`, which `chain_check.py`, the stamp and
  `lib/gaps.py` read them through; a round record's `## Findings` heading,
  which `chain_check.py` reads; a `gaps.md`'s `## Not verified` and
  `## Not done` headings; a `frame/plan.md`'s `## Phases`
  and `## Operational impact` headings and a `frame/design.md`'s
  `## Removes` heading, which `agentic pr-body` copies a section under, as
  it does those two of `gaps.md`; the label `check:` of a check line in a rule
  document, which `skills/settle/scripts/rules.py` reads; a
  `frame/plan.md`'s `## Judgments of the run` heading with its `Date`,
  `Judgment`, `Grounds` and `Judged against` columns, which `agentic settle`
  groups the run's judgments by; and a `changelog.md`'s
  `### Process changes` heading, under which the release note lifts each
  fragment's rows into one table.
  A translated field name is not a translation, it is a broken gate.
- **The markers and anchors.** The values `open` and `closed` of a `gaps.md`
  block's `state:` line and `none` of its `unverified:` line, the openings of
  the `answerer:` value of an open row, `a later act, phase <N>`, `the broad
  run`, `` the pull request checks, `<path>` `` and `before the preflight`,
  which `lib/answerer.py` reads, the openings of the `closure:` value of a
  closed row, `` ran `<command>` at `<commit>` `` and `` recorded in `<path>`
  ``, which `lib/closed_row.py` reads, the line `## From the records` that
  opens the part of a pull request body `agentic pr-body` copies from the
  records, and the anchor table's header cells `Pact`, `Clause` and `Hash`.
- **The statement of a case that drives another program.** The label
  `Cases that drive another program:` of a phase record, a round record, a
  close block's `answer:` or `gaps.md` `## Not done`, and its words `none` and
  `none in`, which the round and the orchestrator read
  (`skills/code-review/when-a-case-acts.md` *The statement of a case*).
- **Code.** Identifiers, comments, docstrings, file names, and test function
  names.
- **The keys of this file**, and the members of `File length`'s and
  `Small change`'s objects, which a reader matches by their spelling
  rather than reads as prose.
- **The response language**, what a session says to the person it works
  for. That is a person's setting, not a repository's, and it stays in the
  user's own configuration. Two people working in one repository can want different
  answers there and the same answer here.

Where the two language keys name different languages, the pull request body
opens with a mirror: the work item's own folder holds `pr.<lang>.md` beside
`pr.md`, written in `Commit and pull request language`, and `agentic pr-body`
writes it above `pr.md`. It is named for **its own** language, the commit
key's: a repository whose records are English and whose commits are Korean
keeps `pr.ko.md`. What `pr.md` and `pr.<lang>.md` hold is stated in
`skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's
first part*. A record has no
mirror: there is one file and a checker reads it, so its prose is whatever
`Record language` says and nothing else.

## Mode

Which of the two places this repository's root should live at: `local` or
`shared`. Empty in the example above on purpose (*There is no default*
below).

**This key is what the repository wants. The folder's location is what it
has.** They are separate on purpose, and the second is the only one anything
at runtime reads: every gate resolves the root by looking at the places the
opening paragraph of the plugin's `skills/core/SKILL.md` names, in its
order, and a gate that trusted this key instead would go looking in a place
with no folder. The key can be
edited by anyone with a text editor; the folder is where the files are.

`agentic mode` is the only thing that reads it:

```bash
agentic mode            # the folder, the key, and whether they agree
agentic mode local      # switch to local mode, and write the key
agentic mode shared     # switch to shared mode, and write the key
agentic mode --apply    # switch to whatever this key says
```

A disagreement is the input the command consumes: a person edits the key,
runs `agentic mode --apply`, and the folder moves. `agentic mode --check`, which
the pull-request checks run, exits non-zero for a disagreement left
standing, so the key cannot quietly go false.

**There is no default, and an absent key is filled in from the folder.**
An item with a default falls back to what repositories got before the key
existed; for the mode, what they got is *the folder decides*. So the first
`agentic mode` in a repository with no such key writes one from where the
folder actually is, an observation rather than an assumption, and says
that it did. Where there is no file at all, it writes `{"Mode": "<the
folder's mode>"}` and nothing else. A fixed default of `shared` would write
a lie into every local-mode repository that had not declared one.

That is also why the key is empty in the example above. A file written from
that example with `shared` in it would hand every local-mode repository a
key that is wrong from the moment it lands.

## Broad gate

The repository's own broad command (the full suite, the repository-wide
lint, the typecheck) as **one shell command line**, run from the repository
root by `agentic gate` once the build and any review rounds have ended. The
plugin's own checks follow it and are not part of the key; the module docstring of
`skills/verify/scripts/broad_gate.py` lists them, in the order they run.
`agentic gate --preflight` runs those checks alone, reading the key and not
running its command, and writes nothing; the orchestrator runs it before
the inspector is spawned.

```json
"Broad gate": "uvx ruff check . && uvx ruff format --check . && bin/test -q"
```

**An absent key is a refusal, not a default.** `agentic gate` names this key
and exits 2 with nothing run. It is a refusal rather than a prompt because
the orchestrator runs the command unattended, with no other run of the suite
and no build beside it, the inspector it spawns at the same commit aside,
and asks nobody anything: a refusal that names whose the key is and where it is
answered reaches that person through whoever read it, where a question stops
a session that may have nobody at the keyboard. It does **not** name a
command to write, because the party reading it is the one party that may not
choose one.

**There is no default, and the reason is the Inspection Test.** `verify` names the
counterfeit: a check that cannot fail. A default of `pytest` passes a
repository that runs `npm test`; a default of `true` passes everything. The
orchestrator that runs the gate does not pick a command either: a key is a
thing a person wrote, and what the broad run covers is exactly that. What the
command does is the repository's own claim: a command that exits 0
without running anything passes over nothing, and *the narrow command
still has to be able to fail* is the reader's rule, not the gate's.

**The value is a JSON string, so a `"` and a `\` in the command are
escaped.** A `"` is written `\"` and a `\` is written `\\`; a pipe, a `$`
and every other character are written as they stand. A single `\` before
`t` or `n`, as in a Windows path such as `C:\tools\new\pytest.exe`, reads as
a tab or a new line, and the gate runs a command nobody wrote. No reader
refuses it, because a value is a string the person wrote and the command it
then runs fails loudly.

**Which shell runs the command, and what the gate refuses there.**
`/bin/sh` on macOS and Linux. On Windows it is whatever `%COMSPEC%` names,
which is `cmd.exe` unless somebody changed it. `cmd.exe` reads a `/` inside
a command name as the start of a switch: handed `bin/test -q`, it runs a
command called `bin` and fails before any test does, and the report reads
as the suite failing. So where the shell is `cmd.exe`, the gate refuses a
command name that starts in a directory with `/`, and the refusal names
the name's `\` spelling. The example key above is refused there in a
repository that holds `bin/`. Every shell is handed the key's value as
written. One value cannot carry both spellings, because `/bin/sh` reads
`bin\test` as another name. So a key that runs under both shells names its
commands with no directory in front, and hands a script's path to an
interpreter as an argument.

**Which words the gate reads as command names.** The gate reads the value
up to its first `"`, `^` or `%`, because each of the three can move where
`cmd.exe` ends a command: a `"` hides a separator, a `^` escapes one, and a
`%VAR%` can expand to one. It splits that part at blanks and tabs. A word
is read as a command name where it is the first word, or where the word
before it is exactly `&&`, `||`, `&` or `|`. A command name is refused
where it holds a `/` and the part before its first `/` names a directory
under the repository root, where the command runs. An empty part (a name
that opens with `/`), `.` and `..` each name one, and on Windows so does a
drive, so `C:/Python/python.exe` is refused naming `C:\Python\python.exe`.
So `pytest tests/x.py` and `uvx ruff check src/` are not refused, because
`tests/x.py` and `src/` are arguments, and `bin -q` is not, because it
holds no `/`. A name that holds the `"`, `^` or `%` the reading stops at,
such as `bin/%TOOL%`, is never refused, and nor is any name after it.

**What the gate does not read is named, and decides nothing.** Where the
value holds a `"`, `^` or `%`, the gate names each word that holds the
first of them or stands after it, and that the same reading of the whole
value would refuse, with the character the reading stopped at. It names
the word as far as the blanks on either side of it, which is not always
the name `cmd.exe` reads. Where nothing is refused, that is one
line before the run, and the command then runs as written. Where a name is
refused, the refusal carries the same line. Under `/bin/sh`, or a
`COMSPEC` naming another shell, the gate reads nothing of the command for
this form and names nothing.

**Where the reading and `cmd.exe` differ.** The reading above is the
whole of what the gate decides by. It models nothing else of how `cmd.exe`
splits a line, and the root is read before anything runs. So wherever a
key uses more of `cmd.exe`'s syntax than the reading reads, the two can
disagree, in either direction.

- **A name `cmd.exe` runs where the reading takes none is neither refused
  nor named**, and `cmd.exe` fails on it as it does on `bin/test -q`. That
  is any command name that does not stand as the first word, or as the
  word after a separator word with a blank on each side, or whose part
  before the `/` is a directory only once the line has run. Examples are a
  name behind a leading `@`, as in `@bin/test`, a name after a redirection
  that opens its command, as in `>out.txt bin/test`, a name after a
  separator glued to a word, as in `a&& bin/x`, and a name in a directory
  an earlier command makes or a `cd` enters. A key stays inside the
  reading where each command name, with nothing glued in front of it, is
  the first word of its command and stands before the first `"`, `^` or
  `%`, and every separator has a blank on each side.
- **A word the reading takes for a command name that `cmd.exe` would not
  run is refused**, where its part before the `/` names a directory of the
  root. Examples are the text after `rem`, as in `rem a && bin/test`, and a
  switch glued to a program named like a directory of the root, as in
  `xcopy/e/i` in a repository with an `xcopy/` directory. The `\` spelling
  answers the first, and a blank before the switch (`xcopy /e/i`) answers
  the second.

The gate grows no reading for any such shape, because each one read is
one more piece of a model of `cmd.exe`, and the gate carries none.

**A commit after the run that changes only the work item's records does not
run the command again** (`skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared*). So a part of
the command that reads those records, such as a Markdown lint over every
`.md` file or a suite case over `agentory/threads/`, reads them as they stood at
the run. Where the repository runs the same command in its pull request's
CI, that run reads the later records. Where it runs the command nowhere
else, the repository answers for what the command would have found in
them.

### What is refused, and what stays allowed

**A value that would not run as the command it reads as is refused, not
repaired.** `agentic gate` looks at the key's command before it hands it to a
shell, and each form in the table below comes back exit 2 with nothing run,
the same shape an absent key gets. The criterion is one sentence with two
halves, and a form is refused only for breaking one of them:

> **The value must run as the command it reads as, and the exit code the
> gate reads must be that command's.**

| Refused | Written as | What a shell does with it |
|---|---|---|
| the whole command wrapped in backticks | `` `bin/test -q && ruff check .` `` | runs the content, **discards its exit status**, then executes its OUTPUT as a command. The same content exits 1 bare and 0 wrapped, with the failure still on the screen |
| the whole command wrapped in `$(…)` | `$(bin/test -q && ruff check .)` | the same semantics in the spelling somebody who knows shell reaches for first |
| a trailing `&` that is not part of `&&` | `bin/test -q &` | `/bin/sh` backgrounds the whole line and answers 0 before any check has finished. `cmd.exe` separates two commands instead, so what the gate reads is the second one's status. Two different wrong answers, refused for the same half of the criterion |
| a command name that starts in a directory with `/`, where the shell is `cmd.exe` | `uvx ruff check . && bin/test -q`, in a repository that holds `bin/` | `cmd.exe` reads the `/` as the start of a switch, runs a command called `bin`, and fails before any check has run, so the report reads as the suite failing. `/bin/sh` runs the same value as written, so the form is refused only where the shell is `cmd.exe`. *Broad gate* above says which words the gate reads as command names |

**Nothing is stripped.** A value quietly repaired here would leave the file
still wrong and teach the next person that the way they wrote it was right,
so the refusal names the form, quotes the key's value as written, and shows
it as meant. The value as meant removes the form the refusal names and
nothing else, so a key that holds a second refused form, such as
`` `bin/test -q` `` on `cmd.exe` in a repository that holds `bin/`, is
refused for that one by name on the next run. Rewriting it is the person's
act, and `/agentic:config` is the door to the key.

**Everything else stays legal**, because the value is an arbitrary shell
command line by design. A gate that could tell a status-discarding `;` from
one inside a quoted argument would need a shell parser, whose own failure
modes would make legitimate values unwritable. What each costs is stated
here rather than paid for by a refusal:

| Stays legal | What it costs |
|---|---|
| `$(…)` **inside** a longer line | nothing. `pytest -n $(nproc)` still runs as the command it reads as |
| `;`, `\|\|`, quotes, redirection, variables, globs | the command answers with whatever the composition the repository wrote answers with. That is the repository's own claim about itself, which is what this key already is. A pytest session the command runs that did not pass by its own record still fails the suite, whatever the composition exits, unless the command's second run passes (*What the gate reads when a test fails* below) |
| a pipe | the same, and one thing more. A piped command exits with the pipe's LAST status, so `bin/test -q \| tee out.txt` exits 0 whenever `tee` does. That exit is the repository's own claim about itself, and the gate still fails the suite where a pytest session under the pipe did not pass by its own record and the command's second run does not pass (*What the gate reads when a test fails* below). A JSON string carries a pipe as written, so the value holds it with nothing escaped |
| an `&` anywhere but at the end | the command before it is backgrounded and its status discarded, exactly as a `;` discards one. Unlike a `;`, it may still be running when the gate reports, writing into the tree the report is about. That is `/bin/sh`; `cmd.exe` sequences the two commands instead, so nothing is left running and the status read is the second command's. Telling an operator `&` from a `2>&1` or a quoted `&` needs the shell parser this list exists to avoid, so it stays the repository's own composition. The **trailing** form is refused, because nothing composes after it and the whole line goes to the background |

### The criterion for choosing a value

Three rules, and this section is their one home: every other document that
mentions the key links here.

| # | Rule | Why |
|---|---|---|
| 1 | A check that is red repository-wide for reasons unrelated to any branch does not belong in the command | It would block every future work item for something none of them caused, and a gate that always fails is read as noise and then ignored |
| 2 | A command that **fixes** the tree (`--fix`, `--write`, a formatter in write mode) is not a gate command | A gate asks what is wrong. One that changes the answer while reading it can only come back green, which is the counterfeit `skills/verify/SKILL.md` names |
| 3 | Every pytest the command runs keeps the environment the gate hands it | The gate reads a failing test from a recorder it loads into the command's environment and never from what pytest printed, so a command that rebuilds that environment cannot be measured. *What the gate reads when a test fails* below gives each run, each word the gate prints and what the measurement costs. |

### What the gate reads when a test fails

This section is the account of rule 3 of *The criterion for choosing a value* above, and
the rule's row cites it.

On a failing test the gate reads each failing file against a second run of the command
at `HEAD` and, where that run does not settle it, against the base, from records, never
from what pytest printed. It runs the command with a pytest recorder of its own loaded:
the recorder's directory first on `PYTHONPATH`, `-p agentic_pytest_record` appended to
`PYTEST_ADDOPTS`, and a key made fresh for the run. The first pytest session in each
process that finds the key takes it out of that process's environment and writes down
every test it ran with its outcome, and every file it could not collect, each by the
path pytest collected it from, under `records/` in the kept output. A pytest a test
starts, and an xdist worker, inherit no key and write nothing, so nothing a test prints
or runs changes a word. The failing files are the ones that record holds failing, listed
from the repository root with `/`.

**Then the command runs a second time at `HEAD`, unchanged**, in the repository root,
with the recorder under a key of its own, kept as `suite-again.txt`. A file either run
failed that the other run's record holds passing, as the table below reads `new` and
with nothing left out, reads `failing in one run of two` and goes no further: a test
whose result turns on timing or load can fail in one run and pass in the next. The
second run is the whole command and never one file, because a file that passes alone can
still fail under the order, the shared state or the load the whole command brings. The
suite passes where the second run passes by its exit and its record and holds passing
every file the first run failed; otherwise it fails, whatever word each file reads.
Under `--record`, a run that fails, except the one described below, appends no run block
to `trail/gate.md`, and appends at the end of the file one line for each file it read
`failing in one run of two`, naming the failed run's tree and base, for the inspector to
read against the diff. A command that keeps state in the working tree from one run
to the next, as a pytest cache read by `--lf` or `--ff` does, has its second run read
that state as any later run of it would, which is the command's own composition and
the repository's claim.

**Then, for the files both runs failed or that the other run cannot show passing, and
only for them, the command runs once more, unchanged, at the base** (nothing appended,
no part cut, every part run as written) in a scratch worktree the gate removes
afterwards, kept as `suite-at-base.txt`, and each file reads one row of a table: where
no pytest at the base left a record (the command ended before it started one, none
loaded the recorder, or the one that did could not write its record and warned in
`suite-at-base.txt`), `new?`; where the base's record holds a failing test or a failed
collection of the file, and each case, by the part of its node id after the file, that
either run at `HEAD` failed in the file is held failing there, `failing on base too`;
where it holds the file and nothing of it failed, or fails other cases of it and not one
of those, `new`, and the report names each such case; where it does not hold the file
and the command exited 0, `new`, because the command ran to its end and never collected
the file; and where it does not hold the file and the command exited otherwise, `new?`
naming the exit, because the run may have ended before reaching it; so a file the branch
added reads `new?` wherever the base's command already fails. Either `new` reads `new?`
naming the count instead where a session of the base that ended non-zero left any test
or collection out of every list, because one of them may be the file's failure: a test
whose xdist worker died in its setup, before any report of it reached the controller, is
one. A session that exited 0 failed nothing, so what it left out cannot be. One
over-strictness is named rather than closed: a red session whose left-out reports all
passed, such as a passing item a conftest parents to the session, still turns `new` into
`new?`. Either `new` reads `new?` naming the count, too, where a session of the base
stopped part-way, so the file's tests there may not have finished: it wrote no `end`
line to its record, because its process died, as plain pytest does on a test that calls
`os._exit` or segfaults, or its recorder stopped writing, a disk that filled among the
causes; or its `end` line says pytest stopped it (an interrupt, `pytest.exit()` whatever
code it chose, `-x` or `--maxfail`, a plugin's stop) or shows an exit other than 0, 1
and 5. Where a red session also left reports out, that count is the one named. Where no
pytest the command ran at `HEAD` left a record, for any of those causes, the files come
from its `FAILED` lines, each file reads `new?` with the reason, and neither the second
run nor the base is run; where one runner loaded it and another did not, the other's
failures stay in `suite.txt` and out of the list.

**A run that failed only in files that fail at the base is recorded, and passes the
gate's exit.** The suite is the only check that failed, the second run counts no session
that stopped part-way, no report left out of every list at a non-zero exit and no line
that did not parse, each file that run failed reads `failing on base too` or reads
`new?` and is named with `--on-base-by-hand`, and every file only the first run failed
reads `failing in one run of two`. The run then exits 0 under the passing form's head
and appends a run block whose `on-base:` line names each file the record of the gate's
own run at the base holds failing and whose `on-base-by-hand:` line names each file
named by hand, the inspector reading both. A file that reads `new`, a file that reads
`new?` and is not named, and another check that failed leave the run failed with no
block. A file's path that holds a backtick or a line break fails the run, since the line
would leave it out. The caller names a file only after it ran the file at the base's
code itself and saw it fail there, and where the command's run at `HEAD` left no record,
as for a command that starts no pytest, only the files named by hand are recorded. **A
part of the command after the runner is shown by no run while a file fails at the
base**: the failing suite keeps it from running, or its exit hides the part's own, so
the inspector reads such a part as unshown and the person who writes the key puts the
runner last.

**The cost is up to two more runs of the whole command, and only when the suite fails**,
whatever the number of failing files: the second run at `HEAD`, and the run at the base
where a file goes there. A failure the second run does not repeat costs the one run.
Every part of the command runs in each of them as written, so a part after the runner
that the first run never reached, because `&&` stopped at its failing suite, runs in the
second run wherever its suite passes, as any run of the command does, and at the base
wherever the base's suite passes, its writes inside the scratch worktree removed with it
and its writes outside it kept. So the runner may come first or last, and the order is
the repository's trade: either way the command runs whole each time.

**A command earns the measured word** by letting every pytest it runs load the recorder:
it adds to the `PYTHONPATH` and `PYTEST_ADDOPTS` the gate hands it rather than replacing
them, and runs pytest in that environment rather than in one it builds. A runner started
by `tox`, `nox`, `env -i`, a container or a wrapper that rebuilds the environment
without either variable writes no record, and so does a command that sets
`PYTEST_ADDOPTS` to a value of its own; its files read `new?`. A command that keeps
`PYTEST_ADDOPTS` and loses `PYTHONPATH` fares worse (one that replaces `PYTHONPATH`, an
interpreter run with `-I` or `-E`, a wrapper that passes `PYTEST_ADDOPTS` or `PYTEST_*`
on and not `PYTHONPATH`): pytest cannot import the module the `-p` names and exits 1
before any test runs, so the command fails at the gate. The person writing the command
puts its directory in front of the variable instead (`PYTHONPATH=src:$PYTHONPATH` under
`/bin/sh`), and passes `PYTHONPATH` on wherever `PYTEST_ADDOPTS` goes.

The record names each file by the path pytest itself holds for the test or the
collector, read in the process that holds it (an xdist worker too) and carried on the
report, never by a name pytest made from that path, so a file outside the rootdir, a
`--pyargs` module wherever Python imports it from and a collector a conftest builds are
each named by their own path. It leaves three kinds of report out of every list, counts
them on the record's `end` line, and the gate says how many under the failing files: a
test with no file of its own, which a conftest or a plugin parents to the session or to
a directory; a failed collection of the whole session, which is where pytest 7 lays a
conftest's import error anywhere below the root; and a report that reached the recorder
without its path, one a plugin built or rebuilt itself, unless the same xdist worker's
last report was of the same test and not its teardown, as a test whose worker crashed in
its body has; a report's node id alone never places it, because two tests can share one.

The gate also says there how many sessions at `HEAD` stopped part-way, because the test
such a session stopped in may be in no list. Where one did, the suite fails even where
the command exited 0, as it does when a test calls `pytest.exit()` with a return code of
0 or `os._exit(0)`, because a stop that chooses the exit code says neither that the
session ran every test it collected nor that nothing it ran failed. So does a session
whose `end` line shows exit 1 with nothing stopping it, whatever the command exited:
that exit is the one pytest's run loop gave, which pytest hands every
`pytest_sessionfinish` hook alike, so an act after the loop that turns the command's
exit into 0 does not change it. Such an act is a hook that sets the session's exit
status, a later `pytest_sessionfinish` hook that raises `pytest.exit()`, a
`pytest_unconfigure` hook that ends the process, or a part of the command after pytest,
such as `; true` or a pipe. In either case the failure form says so and no run block is
appended to `trail/gate.md`, except in two cases. The first is a second run at `HEAD`
that passes as above. The second is a second run that counts no session stopped part-way
and fails only in files the base fails too, or files named by hand, which the paragraph
above opening **A run that failed only in files that fail at the base is
recorded** states. A second run that counts a stopped session fails the
run. One stop is out of the record's reach. A stop raised before the recorder writes a
session's first line, such as a `pytest.exit()` in a conftest's `pytest_configure`,
leaves no record of that session, so the gate reads the run as though that session never
started: it judges the run on the command's exit and on the records the command's other
sessions left, where there are any.

The path travels as a report attribute of the recorder's own, so a plugin that writes
reports whole, pytest-reportlog's `--report-log` among them, writes it into the
command's own log while the gate measures the command. One limit is named rather than
closed: a test written to append to the record file the recorder is writing, or to write
a record of its own with the gate's key, can put a line into a keyed record

## Fast checks

The checks of a repository's broad command that read the whole tree in
seconds, which the builder runs once at each hand-back, so a failure of
format, lint or layout that its own change made is repaired before the broad
run shows it. A repository that names none writes no key, and its builders
run nothing over the tree at the hand-back, as they never did.

```json
"Fast checks": "uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check"
```

Its value is a JSON string holding one shell command line. The builder runs
the value as written, from the repository's top level, with its `Bash` tool.
The command passes at exit 0 and fails at any other code. An absent key, an
empty value and an absent `config.json` declare nothing, so the builder runs
nothing over the tree.

**The criterion for a value is the one *The criterion for choosing a value*
gives the `Broad gate` key's, and a value must also end in seconds.** A
command that fixes the tree, a formatter in write mode or a `--fix` flag
among them, is no value: it exits 0 whatever it changed, and the builder
would commit what nobody read. A check that is red for reasons unrelated to
any branch does not belong either. A value runs in every builder's worktree
of the clone at once, so it writes only into directories that worktree
ignores, such as a tool's cache. Name the checks of the `Broad gate` key
that read the whole tree in seconds, and leave the test suites to that key:
the *Phase boundary* row of `skills/verify/SKILL.md` *Scope: cheap and
often, broad and once* gives the tree-wide test files to the broad run. A
check that reads a record a phase writes at its close, such as `gaps.md`,
fails the first phase's run, which comes before that record stands, so it
is no value.

**What the builder does with the result is `skills/verify/SKILL.md` *Scope:
cheap and often, broad and once*'s.** `agentic gate` and every other script
read no `Fast checks` key, and what the broad run runs after the hand-back is
`docs/running/the-broad-gate.md` *One act, one owner, and the owner is the
orchestrator*'s.

**A key that will not read declares nothing.** A value that is no string, a
key written twice and a `config.json` that does not parse are not read, and
the builder names the key as not read in its hand-back. A build released
before this key reads a `config.json` that holds it as one that does not.

## Reference specs

The directories this repository keeps its own specifications in: history the
plugin reads and never takes. A person joining a project that had a
`specs/` before the plugin arrived keeps it where it is. The plugin writes
only to its own root, and it never moves, edits, absorbs or deletes a
reference root.

```json
"Reference specs": "specs/, docs/adr/"
```

**The value** is one or more repository-relative directories, separated by
commas, each with or without a trailing `/`; those directories and everything
under them are reference roots. `none` names no reference root.

An absent or empty key, and no records root at either place, read the
default of the key's row in *Each key's choices*.

**What it governs.** The checks that would read a record leave a reference
root out: `agentic unverified` prunes it from a directory walk while still
reading a file named to it explicitly. A prefix naming the plugin's own root
or anything under it is dropped, because the root's records are read whatever
this key says; `agentic settle --apply` removes only under `agentory/threads/`.
`agentic settle --from` reads a reference root only where a person names it at
the settle, whatever this key says, and writes nothing there. One reader
answers the key, `lib/config.py#reference_roots`, and one predicate the
path question, `lib/config.py#under_reference_root`.

**What it asks of the party that frames or builds a change.** That party
reads a reference root when the change touches what it describes, and cites
what it read, in `frame/design.md` or in the statement `settle` folds into `docs/`,
so the next reader can open the same file.

## Pact

Two keys, each written in one repository of a pact
(`docs/layout/the-pact.md`). A work item that commits in more than one
repository, where those repositories keep a contract together, keeps the one
copy of that contract in `agentory/pact.md` in one of them, the pact's
repository. Every repository of the work item is a signer. Every one except
the pact's repository names the pact in a `Pact` key. The pact's repository
needs no `Pact` key, because it is identified by holding `agentory/pact.md`, and
lists every other signer in a `Pact signers` key.

- **`Pact`**: the origin remote URL of the pact's repository, such as
  `git@example.com:org/orders-api.git`; a signer of pacts held in more
  than one repository lists them separated by `;`. Absent: no pact is held
  elsewhere.
- **`Pact signers`**: in the pact's repository, the origin remote URL of
  every other signer, separated by `;`, such as
  `https://example.com/org/orders-web; git@example.com:org/orders-mobile.git`.
  The pact's repository does not list itself: it cites its own clauses as
  it cites any other heading of its own. Absent or empty: `agentic pact`
  refuses the pact at exit 2, because a pact nobody signs is not a pact.

**The URL is compared normalised**, so `git@example.com:org/orders-api.git`
and `https://example.com/org/orders-api` name one repository. A pact anchor
names the pact by the same URL, in the `Pact` cell of a
`| Pact | Clause | Hash |` row of a work item's `frame/design.md`.

**A key that will not parse is refused in a sentence**, never read as
absent. `agentic pact`, run at the pact's repository, reads its `Pact signers`
through `lib/config.py#signer_declaration` and each signer's `Pact` through
`lib/config.py#pact_declaration`, and exits 2 on either; a signer's CI reads
nothing of the pact. A signer whose config holds no `Pact` key naming the
pact is read as naming no pact, and `agentic pact` exits 2 on a relationship
recorded on one side only.

## The inspection mark

A key per surface the inspection mark is shown on beside the terminal stamp. Each
is off unless its key turns it on, and no key stops anything by itself. The
pull request's check reads the body against what `agentic pr-body` composes, so
there a body whose mark line differs from the composition fails a ready pull
request, as any other differing line does.

```json
"Pull request inspection mark": "yes",
"Release note inspection mark": "yes"
```

**`Pull request inspection mark`** is read by `agentic pr-body`
(`skills/code-review/scripts/pr_body.py#inspection_mark`). Under `yes` it writes
one line, the plugin's icon at the default branch of the plugin's
repository, between the line
`skills/code-review/scripts/pr_body.py#HEADING` holds and the fold,
where the newest verdict block of the work item's `inspection.md` reads
`cleared` at a commit that only the closing records, `trail/gate.md`,
`inspection.md`, `pr.md` and each `pr.<lang>.md`, follow. A work item not
cleared at HEAD gets no mark, and the
inspector and the pull request's check name why. The mark's address is the
plugin's repository and names no version, so the installed plugin and the
copy the pull request's check runs compose one line whatever release each
is. A body carrying it shows the image while that repository stays public
and the icon stays at its path on the default branch.

**`Release note inspection mark`** is read by the `mark` job of this plugin's own
release workflow, at the release's tag. Under `yes` the job attaches the
plugin's icon to the release as `mark.png` and the note's header shows it
beside the results the stamp states; under any other value it attaches
nothing and the header holds the results alone. The plugin ships no release
workflow, so in any other repository nothing reads this key.

**A key that will not read writes no mark and is named**, a key written
twice or holding no string among them; the command's exit code is what it
would be without the key.

## The fold's values

Two keys, read by `agentic fold` and `settle` (`skills/settle/SKILL.md`). The
plugin sets no value; these keys are where a repository states its own.

```json
"Document token ceiling": "25000",
"Policy root": "docs"
```

**The estimate is a document's UTF-8 bytes halved, rounded up.** Measured
English ran 2.85 bytes a token and mixed Korean 2.15, so halving
overestimates both. What a document past the ceiling owes is
`skills/settle/SKILL.md` *A document past its ceiling is split, never
trimmed*.

**An absent key means not declared, and the command says so rather than
refusing.** A `Policy root` value that is empty, absolute or climbs out with
`..` reads as `docs`. The cost is stated rather than hidden: a key deleted
while tidying this file turns its check off, and the only trace is the one
line `agentic fold` prints about it.

**A value that will not parse is refused.** A ceiling that is not a positive
whole number exits 2 naming the key, and nothing is checked. The `--ceiling`
flag overrides its key for one run.

## File length

The line counts this repository holds its files to. The plugin sets no
number, no path and no default: each is the repository's, and first setup
asks nothing about the key. Its value is one JSON object, as `Small
change`'s is and every other value of this file is not, because its
exceptions are a list of paths, each with a reason in a person's words,
and a list the parser returns is read exactly where a string cut at a
separator is not.

```json
"File length": {
  "guide": 400,
  "limit": 800,
  "paths": ["src/**", "tests/**/*.py"],
  "exceptions": {
    "src/schema_table.py": "generated from the schema, and split at its source"
  }
}
```

| Member | Value | Left out |
|---|---|---|
| `guide` | a JSON whole number of 1 or more. Each counted file a pull request grew past it is named, and nothing is refused for it | no file is named as grown |
| `limit` | a JSON whole number of 1 or more, and no smaller than `guide`. Each counted file past it that `exceptions` does not name is refused | no file is refused |
| `paths` | a JSON array of strings, each a glob that git reads as a pathspec under its `glob` magic, from the top of the repository and with case as written: `*` matches within one directory, a leading `**/` matches in every directory, and a trailing `/**` matches everything inside. So `tests/*.py` names the files directly under `tests/` and none below it, and `tests/**/*.py` names them at every depth | nothing is counted |
| `exceptions` | a JSON object. Each member's name is one file's path from the top of the repository, joined with `/`, with no glob, and its value is a string holding the reason the file stays past the limit | no file is excused |

A JSON number with a fraction, a boolean and a number written as a string
are not whole numbers. A file stands outside `paths` rather than in
`exceptions` where it should not be counted at all, so an exception names
one file somebody decided on.

**What is counted.** A counted file is a regular file of HEAD's tree whose
path one glob or more matches; a symbolic link and a submodule entry are
not counted. Its count is the number of line feeds in it, plus one where
the file is not empty and does not end with one. The count reads bytes, so
it reads no language and counts a binary file as it counts any other.

**What is refused, and what is named.** The pull request's check
(`skills/code-review/scripts/chain_check.py`) reads the key on every pull
request, whether or not the pull request declares a work item:

- A counted file past `limit` that `exceptions` does not name is refused
  at its own path, with its count and the limit. The limit is read over
  HEAD's tree whatever the pull request changed, so a tree that passes
  holds no unlisted file past it, and a repository that first sets a limit
  names each file already past it in the same pull request. A ready pull
  request fails on the refusal, and a draft prints it and passes.
- A counted file whose count is past `guide` and greater than at the merge
  base of HEAD and the base is named, and nothing is refused for it.
  Whether such a file still holds one subject is the proofer's judgment at
  review, and a script that answered it would judge meaning.
- A member the grammar does not name, a glob that matches no file and an
  exception that excuses no counted file past the limit are each named at
  `agentory/config.json`, and decide nothing.

`agentic gate` runs the same check as its chain arm, so a file past the
limit fails the preflight and the broad run, and the gate has no arm of its
own for it. The gate also names each file the pull request grew past
`guide`, with its count and the guide, in every form it prints, and
`agentic gate --record` writes them as the `grew:` line of the run block,
which `agentic pr-body` copies into the pull request body. It refuses
nothing for them. `lib/file_length.py` is the key's one reader for the
check and the gate.

**No key is no check, and says nothing.** No root, no `config.json` and no
`File length` key count nothing and print nothing, because the check runs on
every pull request of every repository and most never write the key. The
cost is stated rather than hidden: a key deleted while tidying this file
turns the check off with no trace in its output. A key that names no glob,
or neither count, counts nothing and is named once at
`agentory/config.json`. At a local root the gate on that machine reads the
key there, and the check in CI finds no root in the tree and reads none.

**A key that will not read is refused, and nothing is counted.** A value
that is not an object, a member of another JSON type than the table gives,
a `guide` greater than the `limit`, a member written twice at either level,
a reason that is empty or blank, a glob git will not read as a pathspec,
and a `config.json` that will not read are one refusal at
`agentory/config.json` naming each, never read as absent: a written limit
read as none would pass every file it was written to stop. A ready pull
request fails on it until it is corrected, and `agentic gate` fails through
its chain arm.

**An entry of `exceptions` is a person's to write**, with the reason in
their own words. No command writes one, and `/agentic:config` is the door to
the key.

**A repository whose `.github/workflows/hygiene.yml` follows the record sets
the key with nothing else to move.** Its checks run from the release the gate
record of the pull request's work item names, the release that wrote the
key's lines. A workflow written before the release that carries that step
runs its pin whatever a record names. So does a workflow pinned to a
release before v0.62.0, whose step, where it has one, reads only a run
block opened with `iadd` and so reads no release from the records this
release writes (`docs/checks/the-pull-request-check.md` *What the check
reads at the pull request*). A check from an earlier release reads no limit
and refuses a `trail/gate.md` whose run block holds a `grew:` line, so such
a repository runs `agentic pr-checks remove` and then
`agentic pr-checks install` and commits the file first, once.

## Small change

The bound of the counted clause of the test of a small change, and the
paths that clause reads as tests. `skills/implement/start-of-a-run.md` *A
small change* states the test, and this section is the key's one home. Its
value is one JSON object, because its tests are a list of globs, and a
list the parser returns is read exactly where a string cut at a separator
is not. The plugin gives each member a default, so a repository writes the
key only where its answer differs, and first setup asks nothing about it.

```json
"Small change": {
  "lines": 50,
  "tests": ["**/tests/**", "**/test/**", "**/__tests__/**"]
}
```

| Member | Value | Left out |
|---|---|---|
| `lines` | a JSON whole number of 1 or more. The commits after the last round record are small by count only where the lines they add and delete in their counted files number fewer | 50 |
| `tests` | a JSON array of strings, each of one character or more and each a glob that git reads as a pathspec under its `glob` magic, from the top of the repository and with case as written. A path a glob matches is a test, and is not counted; an empty array names no file a test | `**/tests/**`, `**/test/**` and `**/__tests__/**` |

A JSON number with a fraction, a boolean and a number written as a string
are not whole numbers. A repository whose tests stand in directories named
`tests`, `test` or `__tests__` needs no key, and one whose tests stand
beside its source, as `*.test.ts` files do, has them counted as source
until it names them here, so its small passes still take a round.

**What is counted.** The pull request's check
(`skills/code-review/scripts/chain_check.py`) reads the key through
`lib/small_change.py` for a work item routed through the review chain,
where the last round record holds a `fixed` finding outside the work
item's records or a commit after it touches a path outside them. It reads
the commits after that record's `target:` that HEAD holds and the base
does not, merges left out, each by git's `--numstat` with no rename
followed. A path under the work item's directory and a path a glob of
`tests` matches are not counted. The commits are small by count where they
change one counted file or none, in fewer lines than `lines`, and no
counted file holds a change whose lines git does not count, as a binary
file's. Where they are, no verifying round is owed, and the inspector
names each `fixed` finding of the last record on a `confirms:` line of its
verdict block once it has read the close. Where they are not, a verifying
round reads the pass, and the check's refusal gives the count and the
bound.

**A member of another name decides nothing**, and is named at
`agentory/config.json`. **A key that will not read gives no count**: a
value that is not an object, a member of another JSON type than the table
gives, a member or the key written twice, a glob git will not read as a
pathspec, and a `config.json` that will not read. The check then holds the
pass to a verifying round and says why, since a written bound read as the
default would leave to the inspector a pass the repository wrote to send
to a round.

**A repository whose `.github/workflows/hygiene.yml` follows no record and
names a release from before this key writes the workflow again**, with
`agentic pr-checks remove` and then `agentic pr-checks install`, whether
or not it writes the key. A workflow that follows the record runs the
release that wrote the record, so it needs no such act, unless it is pinned
to a release before v0.62.0, which reads no release from the records this
release writes (`docs/checks/the-pull-request-check.md` *What the check
reads at the pull request*). One that follows none runs its pin, and a
check from an earlier release reads no count, refuses the last round record
of a small pass the inspector read, and refuses a verdict block that holds a
`confirms:` line, so a ready pull request of such a work item fails until a
person writes the workflow again.

## Rerun wait

How long `agentic pr-wait` and `agentic pr-merge` hold a check as pending
for a job that GitHub cancelled because no runner took it, where the
repository reruns such a job. A repository that reruns nothing writes no
key, and its wait ends at that check as it always did.

```json
"Rerun wait": "300"
```

Its value is a JSON string of one or more of the digits `0` to `9` and no
other character, naming a whole number of seconds of 1 or more, as `"300"`
does. No number is its upper bound: a value of so many digits that Python
will not convert it to an integer, a limit the interpreter sets and which
counts leading zeros, will not read, as the paragraph *A key that will not
read is refused* below says. Write more seconds than the repository's rerun
takes to start after the run ends. The key declares that the repository
reruns, so an absent key, an empty value, no `config.json` and no records
root declare nothing, and the wait then holds nothing and reads no job.

**What the wait does with it.** At a read where no check is pending and
every run of the pull request has completed, the wait looks at each check
in `gh`'s `cancel` bucket. A check of GitHub Actions has a `link` that ends
`/actions/runs/<run id>/job/<job id>`, and the wait reads that job with `gh
api`. A job whose `conclusion` is `cancelled`, whose `steps` is an empty
list and whose `runner_id` is the number 0 is a job no runner took. A job
that ran holds a runner or a step, and a check whose `link` names no job
of GitHub Actions is not read; neither is held. While a read holds such a
check, the wait polls on as for a pending check, up to the key's seconds
from the first read of that run of reads, which the wait counts on its own
clock. A rerun that starts makes the run and its check pending, and the
wait then answers from the rerun. Where no rerun starts, the wait ends at
the exit 1 it gives without the key, the key's seconds on, and the line of each
check it held says that no runner took its job and for how many seconds it
held. A job a person stopped, or a newer run cancelled, while it was
queued holds the same three values as one no runner took, and the wait
holds it too and then ends as it would have. The wait never asks GitHub to
rerun anything.

**A key that will not read is refused.** A value of another form, such as
`0`, `-5`, `1.5`, `5m` or `" 300"`, a value past that conversion limit, a
key written twice, a value that is no string and a `config.json` that will
not read end `agentic pr-wait <N>`
and `agentic pr-merge` at exit 2 with nothing read of the pull request,
naming the key or printing the refusal of the file. `agentic pr-wait <N>
--once` reads no key. A build released before this key reads a
`config.json` that holds it as one that does not.

## Test runner

Where the step that runs what the `Broad gate` command runs takes place: the
lint and the typecheck with the suite, which "test" stands for here. Its
evidence is the recorded broad run, or a CI check of the repository's pull
request workflow that runs the same command.

```json
"Test runner": "local"
```

`local` is the default, and an absent key reads as it: the orchestrator takes
the broad run, `trail/gate.md` records it, and the inspector and the pull
request's check read that record, as *Broad gate* above states. Any other
value is a CI check's name, exactly as `gh pr checks <N> --json name` lists
it, which carries no matrix value: a string of one line, not empty, with no
blank at either end, as `"broad gate"` is. That check passing on the pull
request's head is then the broad gate's evidence, and no party takes a broad
run of its own. A mistyped `local` reads as a check's name, and `agentic
pr-wait <N>` ends at exit 1 naming the check the pull request does not list,
so the mistake fails loud and never reads as the default. A value that is a
JSON boolean, a number or a list is no string, an empty value and a value
with a line break or a blank at either end are no name, and each is refused,
so the default is written `"local"` and not `false`. A check named `local`
cannot be declared.

**Only a person writes a check's name, after confirming that the check runs
what the `Broad gate` command runs.** No party of a run writes it or
proposes it: this plugin reads no ruleset, and nothing it reads in a
workflow file tells whether a CI that reports a check of that name runs the
whole suite, and a wrong name lets a pull request merge with no broad run anywhere. The
default is `local`, and the recorded run stands until a person changes it.

**What the key changes where it names a check.** `agentic pr-wait <N>` and
`agentic pr-merge` require the deciding read to list at least one check of
that name and each of them passed; a skipped check, a failed or cancelled
one and a read that lists none end the wait at exit 1 naming the check. The
pull request's check opens no `trail/gate.md`, so a record that is absent
or behind HEAD fails nothing there, and it prints a single notice that names
the key and the check. `agentic pr-body` writes one fixed line under `##
Broad gate` and copies no run block, and `agentic path` draws no run of the
gate to come. A key that will not read, as the paragraph *A key written
twice has no value, and a file that will not read is refused rather than
read as absent* above says, ends `agentic pr-wait <N>` and `agentic
pr-merge` at exit 2 with nothing read of the pull request, is refused at
`agentory/config.json` by the pull request's check and by `agentic
pr-body`, and is named on stderr by `agentic path`. `agentic pr-wait <N>
--once` reads no key.

**The check must report on every pull request, and the repository's ruleset
is what holds a person's merge.** A check the workflow reports only on some
events, such as one skipped on a pull request into the default branch,
waits at exit 1 there. A person's merge is held only where the base
branch's ruleset requires the check; the key holds the orchestrator's merge
through the wait and nothing else. A check of a matrix carries its matrix
values in its name and a version move skips it, so name a job of one name
that needs the legs, as this repository's `broad gate` job does
(`.github/workflows/test.yml`).

**A repository whose pull request workflow runs from a pinned release pays
one of two costs.** A workflow pinned to a release that reads no key runs a
check that refuses the work item's absent `trail/gate.md`, so such a
repository writes the workflow again with `agentic pr-checks remove` and
then `agentic pr-checks install` at a release that reads the key. A
workflow pinned to a release that reads it runs its checks from that pin,
since no gate record names a release, so after each plugin update the
repository writes the workflow again for its check to read what the
records' release wrote.
