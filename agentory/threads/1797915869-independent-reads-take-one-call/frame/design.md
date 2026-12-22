# Design: an agent's reads that wait on nothing take one call

The tree as read at `23f3c6bc7`.

## Scope

In:

1. **A command, `agentic reads`, prints several reads in one call.** It lives in a module of its own, `skills/implement/scripts/step_reads.py`, and `skills/implement/scripts/agentic.py` hands the subcommand `reads` to it. Its arguments and what it prints are H1, and its results are rows S1 to S9 of *User scenarios & acceptance*. It finds a section through the units `skills/implement/scripts/section_read.py` already holds, so one reader decides what a heading is.
2. **The command is entered where the tree lists its commands.** These are the entry of `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` that names what each command reads, and the row of `docs/running/what-a-script-gates.md` *The checks* (`## Rule changes`).
3. **Four step texts name the command, each with the reads the step already names.** The steps are the ones where the measure of `frame/grounding.md` *Facts* M3 shows two calls or more beyond a run's first for each agent on average. Each text keeps every condition it states now, such as which record a proofer does not open, and the words a case pins in it (`frame/grounding.md` *The statements the four texts leave standing*). Row S11 holds each:
   - `agents/proofer.md` *Order of work* step 5: the work item's records, in the form H1 gives with `--in`.
   - `agents/proofer.md` *Order of work* step 6: the round record's template and the writing-style section, in the form H1 gives with `--plugin`.
   - `skills/implement/framing.md` *Order of work* step 1: the three sections of `skills/implement/SKILL.md`, with `--plugin`.
   - `agents/framer.md` *Order of work* step 4: the writing-style section and the templates of the frame files the framer has not yet begun, with `--plugin`.
4. **The measure is kept where the repository keeps what it measured.** `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` holds it in the form `docs/experiments/README.md` gives, and `docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py` holds the probe. The document states M1 to M5 of `frame/grounding.md` *Facts*, the figures by party that the reading after the release is set against, and what the measure did not establish. The probe is the framer's script (`frame/grounding.md` *Facts* M6), changed so that it takes the transcripts' directory and the work items' directory names as arguments and names no path of one machine.
5. **`docs/running/the-agent-set.md` *What a spawn costs* states why a step's reads take one call**, with the document of item 4 as its measurement and how the figures are read again after the release (`## Rule changes`).

Out:

- **The reads of the tree that no step names.** They hold most of the runs (M2): a search prints paths, and the agent then opens them one call at a time. Their targets come from an earlier result, so no text can name them ahead of the run, and a command that prints what a step names does not reach them. The agent can already put them into one shell call. The issue's Asked 3 keeps a read that depends on an earlier one as its own call, and telling these apart is the agent's judgment.
- **The crafter's and the inspector's steps.** The measure shows 4 calls beyond a run's first across the 8 crafters, and 10 across the 6 inspectors in step-named reads (M3). A command line in their definitions is paid on every call of every spawn and has no measured run to save.
- **Step 2 of `skills/implement/framing.md` *Order of work*.** Its reads hold `gh issue view`, which is no file, and they are made at the lowest context of the run (M3).
- **Contract rules 10 and 24.** They stay as they are. The issue reads the contract's own batching rule as not moving the figure, and the measure gives no ground to add a sentence every spawn preloads.
- **`agentic section`.** Both of its forms stay (S10).
- **Any sentence that tells a party to read less.** The owner's rule of 2026-12-21 stands: each changed step names the same reads it named before.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 several reads, one call | Given two files and a heading of the second. When `agentic reads <a> <b> '<heading>'` runs. Then it prints the first file whole and then each section of the second whose heading line opens with the heading, in the order of the arguments, each under a line that names its path, and exits 0 | a case of `tests/skills/test_step_reads.py` through `bin/agentic` |
| S2 a base | Given `--in <dir>`, each relative path resolves against `<dir>`. Given `--plugin`, each resolves against the root of the plugin copy the command runs from, whatever the current directory holds at that path. Given neither, against the current directory. An absolute path stands as typed | cases of the same file, one of them run from a directory that holds a file at the same relative path as the plugin's |
| S3 a directory | Given a path that is a directory. Then each file directly in it is printed whole under its own path line, and no directory below it is opened | a case of the same file |
| S4 a path that is absent or unreadable | Given one named path that does not exist, or a file that is not UTF-8. Then the output names that path as not read on its own line, every other read is printed, and the exit is 1 | cases of the same file |
| S5 a heading that is not found | Given a heading no heading line of the file opens with. Then the file is printed whole, its path line says the heading was not found, every other read is printed, and the exit is 1 | a case of the same file |
| S6 a fenced heading | Given a `## ` line inside a fenced block or an HTML comment. Then it neither starts nor ends a section, as `agentic section` reads it | a case of the same file |
| S7 an argument list that cannot be read | Given no path, a heading before the first path, or `--in` beside `--plugin`. Then nothing is printed on stdout, one line on stderr says why, and the exit is 2 | cases of the same file |
| S8 a run beside another, an interrupted run | The command writes no file and changes nothing it reads, so two runs at once and a run that is stopped leave nothing behind | a case that compares the listing of the directory before and after a run |
| S9 the file's own bytes | Each line is printed as the file holds it, its line end included. Where a file ends without a line end, the next path line still starts a line of its own | cases of the same file, the fixture written as bytes |
| S10 the older form | `agentic section <file>` and `agentic section <file> '<heading>'` print and exit as they did at the commit this design names, so a definition that names them reads as before | `tests/skills/test_section_read.py`, with no case of it changed |
| S11 the step texts | Each of the four texts of *Scope* item 3 names `agentic reads` with the base H1 gives it and with each read the step named at the commit this design names | a case for each text that reads the file in the tree; and each command line typed as its text gives it, run through `bin/agentic` against this work item's directory and the plugin's root |
| S12 the measure | `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` states M1 to M5, and its probe run over the same transcripts prints the totals of M1 | the probe's run by the build; a case that reads the document for the sections `docs/experiments/README.md` names |

## User flow

The work changes no flow a user follows: it changes which calls an agent makes at four of its steps.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The command line is `agentic reads <read>...`, with `--in <dir>` or `--plugin` before the first read where the call gives a base. A `<read>` is a path followed by no heading, or by one heading or more. A heading is the opening text of a heading line as `agentic section` takes it: one to six `#`, a space and words, given as one argument. A path alone that is a file means the file whole. A path alone that is a directory means each file directly in it. A path with headings means, for each heading, each section whose heading line opens with it. `--in <dir>` and `--plugin` give the base of each relative path, as S2 states, and one call holds one base. Exit 0 means each read was printed as asked, 1 that the output names a read as not found or not read, and 2 that the argument list could not be read and nothing was printed | phase 2, whose four texts spell the command line; each agent that types it under those texts; the framer of #2114, where its hand-back list is read with it |

## Rule changes

| Rule | Document |
|---|---|
| `agentic reads` is a command an agent runs where its step names more than one file or section; it reads only the paths it is named, gates nothing, and the agent judges whether what it printed is what the step needs | `docs/running/what-a-script-gates.md`, the heading *The checks* |
| A step's reads that wait on nothing go out in one call, because an agent pays its whole context on each model call; the steps whose text names the command are the ones a measure showed runs in, and the figures are read again by party after the release that carries the command | `docs/running/the-agent-set.md`, the heading *What a spawn costs* |

## Removes

The work removes no unit, sentence or case of the tree.

It adds one mechanism, a command, and takes none out. `agentic section` is the one it could replace, and it stays: contract rule 24 names its two forms for every party's section reads, its listing form is what `Read` takes a section's offset from, and no step this work changes named it. Its record is #2095, where a shell form ended a section at a fenced `## ` line. Its cost is one module and its cases, which this work reuses and does not grow.

Framed 2026-12-22 by framer, before the build.
