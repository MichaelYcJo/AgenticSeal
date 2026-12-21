---
name: config
description: Show what this repository decided for itself and change any of it, such as the languages it writes in, where its records live, and the command its broad gate runs. Reads agentory/config.json, and routes a change to whatever owns that key.
disable-model-invocation: true
---

# /agentic:config, what this repository decided and how to decide otherwise

`agentory/config.json` holds what a repository says about itself, one JSON
object with one key per item. The table below says what each absent key
means. A person runs this command to see every key and to change one; the
session running it follows the procedure below. First setup asks its
questions once and never again, and this command is how a person answers
them again later.

## Where the file is

`config.json` sits directly in the root, which stands where the opening
paragraph of `skills/core/SKILL.md` says, under the common git directory in
local mode. Resolve it that way rather than spelling the first place and
stopping.

**No root at any of those places** means this repository has not been set
up. Say so, name the `implement` skill's bootstrap as what does it, and
stop. Do not create the file: the root at one of those places, with the
README first setup copies from `templates/setup/agentory-README.md`, is what
opts a repository in, so a root is the bootstrap's to create, and an `agentory/`
made here without that README would read as the project's own directory.

## Procedure

**1. Show every key, present or not.** Read the file, and print every key of
the table below with its current value, including the ones the file does not
carry, with the default and where it comes from. A key a repository never set
is the most likely one somebody wants to change, and showing only what is
present hides exactly those.

| Key | Default | What it governs |
|---|---|---|
| `Commit and pull request language` | *none, as the paragraph below the table says* | the commit subject and body, the pull request title and body, and a review report posted as a pull-request comment |
| `Record language` | *none, as the paragraph below the table says* | the prose of the work-item records `templates/setup/config.md` *Record language* lists |
| `Mode` | *the folder decides* | which of the two places the root should live at |
| `Broad gate` | *none: `agentic gate` refuses without it* | the one shell command line `agentic gate` runs once the build and any review rounds have ended: the full suite, the repository-wide lint, the typecheck |
| `Fast checks` | *not declared: a builder runs nothing over the tree at its hand-back* | the one shell command line a builder runs over the tree before a phase's closing commit and before a fix pass hands back: the checks of the broad command that read the whole tree in seconds, as `"uvx ruff check . && uvx ruff format --check ."` |
| `Document token ceiling` | *not declared: no length is checked* | the estimated tokens past which `agentic fold` reports a document of the policy root or of one of its groups as one to split |
| `Policy root` | `docs` | the directory of the ratified policy documents; a work item's build and the settle write them |
| `Reference specs` | *every directory named `specs` outside the root* | the directories this repository kept its own specifications in, which the plugin reads as history and never takes |
| `Pact` | *none: no pact is held elsewhere* | the origin remote URL of the repository holding a pact this repository signs, several separated by `;` |
| `Pact signers` | *none: in a repository holding `agentory/pact.md`, `agentic pact` refuses the pact without it* | in the pact's repository, the origin remote URL of every other signer, separated by `;` |
| `Pull request inspection mark` | *off: no mark* | whether `agentic pr-body` writes the plugin's inspection mark under the pull request body's `## From the records` heading once the work item is cleared at HEAD; `yes` turns it on |
| `File length` | *not declared: no file is counted* | the line counts this repository holds its files to, as one JSON object: a `guide` the pull request's check names each grown file past, a `limit` it refuses each unlisted file past, the `paths` it counts, and the `exceptions`, each a file with the reason it stays |
| `Small change` | *not declared: the plugin's bound and globs* | the bound of the counted clause of the test of a small change and the globs of the paths it reads as tests, as one JSON object: the `lines` the commits after the last round record stay under, and the `tests` they leave uncounted |
| `Rerun wait` | *not declared: the wait ends at a cancelled check as it always did* | the seconds `agentic pr-wait` and `agentic pr-merge` hold a cancelled check whose job no runner took as pending, for a repository that reruns such a job; a string of digits, as `"300"` |
| `Test runner` | `local`, as an absent key reads: the orchestrator takes the broad run and `trail/gate.md` records it | `local`, or the name of the one CI check of the pull request workflow that runs what the `Broad gate` command runs, as `gh pr checks` lists it, whose passing on the pull request's head is the broad gate's evidence; only a person writes a check's name, after confirming that the check runs that command |
| `Release note inspection mark` | *off: no image* | whether the release's `mark` job attaches the mark image and shows it beside the results in the release note's header; `yes` turns it on. Read only by this plugin's own release workflow, so a key in any other repository changes nothing |

**The two language keys are required.** The ways a key is absent, and what
an absent one does, are `templates/setup/config.md` *An absent language key
is a refusal at the pull request body, and never at a commit*, and the
orchestrator asks for both in the batch of the next request, before its first
edit. Show each as absent and say what happens without it. **The `Broad gate` key
has no default at all**: absent, `agentic gate` names the key and exits 2 with
nothing run, because what a command nobody chose reports proves nothing.
Show it as absent and say what happens without it.

**2. For the mode, show what is true as well as what is written.** That key is
what the repository *wants*; the folder's location is what it *has*, and the
two are separate on purpose. Run `agentic mode` and report what it says: the
folder, the key, and whether they agree. Do not read the key directly for
this one: `agentic mode` is what the pull-request checks run, and a second
reader is a second answer. Then run `agentic pr-checks` and report its line:
whether `.github/workflows/hygiene.yml` is this plugin's, and the release it
pins. No key records that; the file is the record.

**3. Take a change, and route it.**

- **A language key, or the `Broad gate` key,** is only a key. Edit the value
  in place, leaving the rest of the file as it is. Where the file carries no
  such key at all (the file `agentic mode` writes holds only `Mode`), add it to
  the object as a key alone, `"<key>": "<value>"`, because
  `templates/setup/config.md` is the documentation of every key and the
  root's `README.md` already names it. A JSON file carries no prose, so
  nothing from the template is copied beside a key.

  **`templates/setup/config.md` *Broad gate* is pointed at, never copied
  down.** That section, and its *The criterion for choosing a value*, are
  the plugin's and change when the plugin changes, so a copy of either in a
  repository's own files says something false about the tool at the
  plugin's next release. Point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *Broad gate*. The
  `Broad gate` value is one shell command line, run from the repository
  root.

  **How to choose that value is written down, and not here.**
  `templates/setup/config.md` *The criterion for choosing a value* owns the
  criterion: three rules, with the reason for each. Read it to the person
  before they answer, rather than summarising it back to them.

  **A `"` or a `\` in a value is written `\"` or `\\`.** The value is a JSON
  string, so `"Broad gate": "bin/test -q -k \"not slow\""` is the key that
  runs `bin/test -q -k "not slow"`, and a pipe is written as it stands.
  `templates/setup/config.md` *Broad gate* says what a single `\` before `t`
  or `n` does to a Windows path.

  **The file is read by a JSON parser, or refused.** A file that does not
  parse, such as one with a trailing comma, is refused for every key, and a
  key written twice, or holding a JSON type its key does not take, is
  refused for that key; each
  refusal names the file, and `templates/setup/config.md` says which
  commands print it and stop and which read their defaults. Read the
  refusal to the person in plain words, and correct the JSON rather than
  any key the refusal did not name.

  **The `Broad gate` key is looked at before it is run**, and a value that
  would not run as the command it reads as is refused with nothing run:
  the whole command wrapped in backticks or in `$(…)`, a trailing `&`, or,
  where the shell is `cmd.exe`, a command name that starts in a directory
  with `/`. Nothing is stripped or repaired: rewriting the key is the
  person's act, which is what brings them here. `templates/setup/config.md`
  *What is refused, and what stays allowed* lists the refused forms and the
  ones that stay legal, each with its reason, and it is where this is
  decided.
- **A fold key**, `Document token ceiling` or `Policy root`, is only a key
  too. Edit or add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *The fold's values* for what
  each accepts and what an absent one means, rather than restating it. A
  value `agentic fold` will not parse makes it exit 2 naming the key, so run it
  once after the edit.
- **`File length`** is only a key too, and its value is a JSON object rather
  than a string. Edit or add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *File length* for what
  each member accepts and what an absent key means, rather than restating
  it. The numbers, the globs and each exception's reason are the person's,
  so ask for each rather than proposing one. A value that will not read is
  refused by the pull request's check, so run
  `agentic gate --preflight --base <the base branch>` once after the edit,
  where the repository holds a `Broad gate` key.
- **`Small change`** is only a key too, and its value is a JSON object
  rather than a string. Edit or add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *Small change* for what
  each member accepts, what a member left out reads as, and the act of a
  repository whose `.github/workflows/hygiene.yml` follows no record, rather
  than restating it. A key that will not read gives no count, and the
  pull request's check then reads no last pass as small by count and says
  why at the refusal it gives such a pass, so read the value back against
  that section after the edit.
- **`Fast checks`** is only a key too, and its value is a string. Edit or
  add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *Fast checks* for what it
  accepts and what an absent one means, rather than restating it. Which of
  the repository's checks end in seconds is the person's to say, so ask
  rather than proposing one, and refuse a command that fixes the tree.
- **`Rerun wait`** is only a key too. Edit or add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *Rerun wait* for what it
  accepts and what an absent one means, rather than restating it. The
  number of seconds is the person's, longer than the repository's rerun
  takes to start, so ask for it rather than proposing one. A value that
  will not read ends `agentic pr-wait` and `agentic pr-merge` at exit 2, so
  read it back against that section after the edit.
- **`Test runner`** is only a key too, and its value is a string. Whether a
  CI check runs the `Broad gate` command is the person's to confirm before
  naming it, so ask rather than proposing one: no party of a run proposes one,
  and where the person has named none the key is `local`, or absent, and the
  recorded run stands. Setup writes `local`. Edit or add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *Test runner* for what it
  accepts and what it changes, rather than restating it. A value that will
  not read ends `agentic pr-wait` and `agentic pr-merge` at exit 2, so read
  it back against that section after the edit.
- **`Reference specs`, `Pact` or `Pact signers`** is only a key too. Edit
  or add it in place, and point at
  `$CLAUDE_PLUGIN_ROOT/templates/setup/config.md` *Reference specs* or *Pact*
  for what each accepts and what an absent one means. `Pact` and `Pact
  signers` are read strictly by `agentic pact` at the pact's repository, so a
  value it will not parse is named there.
- **The `Mode` key moves files.** Run `agentic mode local` or `agentic mode shared`.
  It moves the root, stages the change and writes the key, so the file and
  the folder agree afterwards, and it leaves `.github/` alone. Do not do any
  of that by hand. A person who wants the pull-request checks added or taken
  out is sent to `agentic pr-checks install` or `agentic pr-checks remove`.

**4. Say what happened beyond the key.** A language key changes a key. The
switch the `Mode` key asks for moves the directory and stages the move, and
the line the switch prints about the pull-request checks says what it left
under `.github/`. The person is shown what moved, what was staged and that
line, rather than *done*.

## Before switching to shared, say what cannot be undone

Going to shared puts the records in the tree. **The commit is the point of no
return, not the move**: once it lands, the records stay in the history
whatever later leaves the tree. `docs/layout/one-root-by-lifetime.md` *Shared or
local* holds that rule. Until that commit, `git reset -- :/agentory` and then
`agentic mode local` walk the whole thing back. The reset comes first because
the switch stages the move, and `agentic mode` refuses a switch over a staged
change under the root. The pathspec is there because a bare `git reset`
unstages the whole index, and the guard has never looked outside the root.

Say it before running the command, not after. Local mode exists for the
repository whose tree must not carry this plugin's files, and shared is the
direction that cannot be walked back.

A switch to local costs every other clone the records at its next pull.
`agentic export` here and `agentic import` there is how a teammate gets a
copy.

## What this does not do

- **It does not define a schema.** It reads the keys that are there and routes
  them. A generic setter would be a writer for a file people edit by hand,
  and would invite a short file to drift into settings nobody documents.
- **It does not start over.** Discarding the records means discarding the
  evidence chain every gate here reads. That stays a deliberate act done by
  hand, and `agentic export` first is the order.
- **It does not replace the file.** A person can still open `config.json` and
  edit it.
