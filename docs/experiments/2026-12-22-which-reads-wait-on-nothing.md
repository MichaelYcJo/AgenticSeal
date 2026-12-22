# Which of an agent's reads wait on nothing, and would one command for them pay?

Measured on 2026-12-22 for #2113, over the subagents that worked the six work
items of milestones `release: 0.68.0` and `release: 0.68.1`. The probe stands
in `2026-12-22-which-reads-wait-on-nothing/probe.py`.

## Question

The measured agents made 1.26 tool calls for each model call, and each model call pays the
whole context again. How much of that comes from reads that waited on nothing
and so could have gone out in one call, and at which steps, so that a command
printing what a step names could save it? Reading the step texts cannot answer
this, because they name reads and not how an agent grouped them.

## What it established

1. **The totals agree with the issue's table.** 25 agents made 1,797 model calls
   and 2,259 tool calls, with 290.1 M tokens of context summed over the calls.
   The median first call held 30,799 tokens and the mean call 161 k. A model
   call is counted once for each `message.id`, since Claude Code writes one
   transcript line for each content block and each line repeats the call's
   `usage`.
2. **Runs of reads that wait on nothing hold 247 model calls beyond each
   run's first, 35.6 M tokens, 12.3 % of the context summed.** A run is two
   or more model calls in a row that only read, where each path, searched word
   and commit of every later call already stood in the agent's context before
   the run's first call. Such a run could have been one call. The figure is no
   upper bound on reads that waited on nothing: a name that stood in the context
   does not show that the agent could have known it wanted that read, which
   makes it high, and a read that a call that is no read parts from the others
   is outside the run, which makes it low.
3. **Most of those calls read files no step names.** 177 of the 247 read code,
   tests, documents and searches that no step's text names, and 70 read what a
   step names.
4. **The runs of reads a step names hold 2.5 % of the context summed in the
   three steps where they gather, and 3.6 % over every step.** The steps that
   made two such calls or more for each agent are proofer step 5, proofer step 6
   and the framer's reads of the implement skill, the templates and the
   writing-style section. Their runs hold 40 calls beyond a run's first and
   7.35 M tokens. All 70 such calls of the reads a step names, the steps with
   fewer among them, hold 10.5 M tokens, 3.6 %. A run counts only calls in a
   row, so these figures do not bound what a command printing a step's files
   would save. A stretch of work is what an agent does between two prompts.
   Among the calls that hold only one step's reads, those after that step's
   first in the stretch that read a step-named file the stretch had not read
   before, in a run or not, hold 67 calls and 10.55 M tokens in those three
   steps, 3.6 %, and 105 calls and 15.8 M tokens over every step, 5.4 %.
   Whether a command saves such a call depends on where the step's text calls
   it, and a file printed earlier is carried by every call in between.
5. **In the reads of the tree, the name a call stood on came most often from an
   earlier result**, so a command that takes its list from a step's text has no
   name for those reads.
6. **What a step's reads print can pass what the harness shows inline.** The
   records that step 5 of `agents/proofer.md` names came to between 14 KB and
   69 KB for the six work items, and in the session that framed #2113 a command
   output of 45.5 KB was saved by the harness and not shown. The measured
   proofers printed those records in two to four calls of `cat`. The bound's
   value belongs to the harness and was not measured.

The issue's second ask, a command that prints what a step names, is answered as
measured and not built. The owner answered on 2026-12-22 that the work ends at
this measure. The figure put to the owner was 2.5 % of the context summed, held
by the runs of the three steps of item 4, and the owner judged that it does not
outweigh a new command, its cases and four longer step texts. The issue's
*Done when* 2 reads the effect of that command after its release, so with no
command built there is no release to read it after.

## Method

Run from the repository's root:

```
python3 -I docs/experiments/2026-12-22-which-reads-wait-on-nothing/probe.py <transcripts> <work-item>... [--repo <clone>]
```

`<transcripts>` is the directory Claude Code keeps this project's sessions in,
under `~/.claude/projects/`. The six `<work-item>` names of this measure are:

```
1797893126-sentences-are-read-against-the-code
1797893127-a-fenced-heading-ends-no-section
1797893128-unverified-rows-are-blocks
1797893129-the-parity-set-goes
1797904837-the-deferred-last-phase-names-its-writer
1797904838-a-status-cell-keeps-the-tables-cells
```

The probe reads files and writes nothing, so there is nothing to restore. It
takes each agent's party from the transcript's `.meta.json`, keeps the largest
copy of a transcript that stands under two sessions, and matches a transcript to
a work item where the first 600 characters of the agent's first prompt hold the
directory name after its number. A
shell call counts as a read where each of its commands opens with a reading
verb, `cat`, `sed`, `grep`, or a reading `git`, `gh` or `agentic` subcommand
among them. The definitions and preloaded skills an agent held are read with
`git show` at `v0.67.0`, `v0.68.0` and `HEAD` of `<clone>`, by default the
clone the probe stands in.

The probe prints the figures by party, by run and by step. The columns for each
agent, the sums over the parties in *Where the name of a read came from* and the
totals of the looser count are worked from its output. The sizes in item 6 were
not taken with the probe.

## Results

### By party

| Party (agents) | Model calls | Tool calls | Tool calls per model call | Context summed, M tokens | Context summed per agent, M tokens | Model calls that only read |
|---|---|---|---|---|---|---|
| framer (5) | 504 | 552 | 1.10 | 86.5 | 17.3 | 226 |
| crafter (8) | 446 | 773 | 1.73 | 80.4 | 10.1 | 71 |
| proofer (6) | 469 | 520 | 1.11 | 72.7 | 12.1 | 256 |
| inspector (6) | 378 | 414 | 1.10 | 50.5 | 8.4 | 180 |
| all (25) | 1,797 | 2,259 | 1.26 | 290.1 | 11.6 | 733 |

The crafters ran on another model than the other three parties.

### Runs of reads that wait on nothing

| Party | Runs | Model calls in runs | Calls beyond a run's first | Context of those calls, M tokens | Share of the party's context |
|---|---|---|---|---|---|
| framer | 48 | 124 | 76 | 11.1 | 12.9 % |
| crafter | 4 | 8 | 4 | 1.0 | 1.3 % |
| proofer | 63 | 175 | 112 | 16.6 | 22.8 % |
| inspector | 33 | 88 | 55 | 6.8 | 13.5 % |

A run was 2 calls long 91 times, 3 calls 34 times, 4 calls 12 times and 5 or
more 11 times.

### By step

A run is given to the step most of its tool calls belong to, by the file each
reads. The step numbers are those of each party's *Order of work* at
`23f3c6bc7`, and for the framer those of `skills/implement/framing.md` *Order of
work*.

| Party | Step | Runs | Calls beyond a run's first | Context of those calls, M tokens | Mean context of such a call, k tokens | Such calls per agent |
|---|---|---|---|---|---|---|
| framer | 1 and the write: the sections of the implement skill, the templates, the writing-style section | 9 | 13 | 2.08 | 160 | 2.6 |
| framer | 2: the ticket, `routing.md`, `agentory/follow-up.md`, the policy index, other issues | 5 | 8 | 0.47 | 59 | 1.6 |
| framer | the tree | 34 | 55 | 8.59 | 156 | 11.0 |
| crafter | 9: the fix pass's file, its range and the round record | 4 | 4 | 1.05 | 262 | 0.5 |
| proofer | 1: the review skill | 3 | 3 | 0.15 | 49 | 0.5 |
| proofer | 3: the issue and `routing.md` | 2 | 5 | 0.27 | 53 | 0.8 |
| proofer | 5: the work item's records | 9 | 12 | 2.22 | 185 | 2.0 |
| proofer | 6: the round template, the writing-style section, the record's check | 7 | 15 | 3.05 | 203 | 2.5 |
| proofer | the tree | 42 | 77 | 10.91 | 142 | 12.8 |
| inspector | 2: the issue, the diff, `changelog.md`, `routing.md`, `user-flow.md` | 2 | 3 | 0.13 | 43 | 0.5 |
| inspector | 3: records opened for sampled claims | 2 | 2 | 0.39 | 196 | 0.3 |
| inspector | 5: the gate's record and the inspection's form | 3 | 5 | 0.68 | 136 | 0.8 |
| inspector | the tree | 26 | 45 | 5.64 | 125 | 7.5 |

The probe also prints a looser count, which takes every model call that holds
only one step's reads, beyond the first in each stretch of work: 159 calls and
24 M tokens over the reads a step names. Of those, 105 calls and 15.8 M tokens
read a step-named file for the first time in the stretch, and item 4 gives what
they hold in its three steps. The other 54 calls and 8.3 M tokens read no
step-named file that the stretch had not read before.

### Where the name of a read came from

Tool calls inside runs, by where their target was first named:

| Reads | An earlier result | The agent's own earlier text | A prompt | The definition or a preloaded skill |
|---|---|---|---|---|
| the tree | 163 | 52 | 52 | 20 |
| named by a step | 34 | 25 | 42 | 32 |

## What it did not establish

- **The sort of a read is a heuristic.** Which verbs open a shell command,
  which step a file belongs to and which words a call stood on are guessed from
  names. The totals of item 1 are read from `usage`; the figures past them are
  estimates, and no upper or lower bound.
- **Why the parties differ.** The crafters made more tool calls for each model
  call than the other parties and ran on another model. The measure does not
  separate the model from the steps.
- **What the command would have changed in an agent's habit.** No command was
  built, so no run used one.
- **A reprint is not guaranteed.** The probe reprints the figures only while
  those transcripts exist, and it reads the definitions at the `HEAD` it is run
  at, so the figures past the totals can move as the definitions do.
