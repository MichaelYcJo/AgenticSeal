# Grounding: an agent's reads that wait on nothing take one call

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source, so the list of what a step reads stays in the step's text and the command holds no list of its own (`frame/plan.md` *Alternatives considered*, the row on a generic command). A mechanism that is added names what it takes out, which `frame/design.md` `## Removes` answers |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **A document is cut by who opens it and at which step** | The command is named in the text of the step that makes the reads, and not in the contract every spawn preloads (`frame/design.md` *Scope*, *Out*) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A pull request that adds a mechanism states what it removes, its failure direction, its prompt budget and the platforms not tested: `frame/design.md` `## Removes` and `frame/plan.md` *Operational impact* |
| `docs/experiments/README.md` | A measurement that outlives its work item is a dated document there, in the sections that file names, with its probe beside it: *Scope* item 4 |
| `docs/README.md`, its line on `docs/experiments/` | That directory is no policy, so the document of *Scope* item 4 is no row of `## Rule changes` |

## Facts

### The measure of the issue's Asked 1

Taken on 2026-12-22, `executed`, with `python3 -I <scratch>/test_tmp_measure2.py <root>`. `<scratch>` is the framer's scratch directory, `<scratchpad>/1797915869-independent-reads-take-one-call/frame/`, and `<root>` the worktree. The probe read the subagent transcripts of the 25 agents whose spawn prompt names one of the six work items of milestones `release: 0.68.0` and `release: 0.68.1` (#2095, #2076, #2090, #2038, #2097, #2101). A model call is counted once for each `message.id`.

**M1. The totals agree with the issue's table.** 25 agents, 1,797 model calls, 2,259 tool calls, 290.1 M tokens of context summed, a median first call of 30,799 tokens and a mean of 161 k tokens for each call.

| Party (agents) | Model calls | Tool calls | Tool calls per model call | Context summed, M tokens | Context summed per agent, M tokens | Model calls that only read |
|---|---|---|---|---|---|---|
| framer (5) | 504 | 552 | 1.10 | 86.5 | 17.3 | 226 |
| crafter (8) | 446 | 773 | 1.73 | 80.4 | 10.1 | 71 |
| proofer (6) | 469 | 520 | 1.11 | 72.7 | 12.1 | 256 |
| inspector (6) | 378 | 414 | 1.10 | 50.5 | 8.4 | 180 |
| all (25) | 1,797 | 2,259 | 1.26 | 290.1 | 11.6 | 733 |

**M2. Runs of reads that wait on nothing hold about 247 model calls beyond each run's first, 35.6 M tokens, 12.3 % of the context summed.** A run is two or more model calls in a row that only read, where each path, searched word and commit of every later call already stood in the agent's context before the run's first call. Such a run could have been one call. The count is an estimate with no upper or lower bound: a name that stood in the context does not show that the agent could have known it wanted that read, and a step-named file first read outside a run is not counted (M3).

| Party | Runs | Model calls in runs | Calls beyond a run's first | Context of those calls, M tokens | Share of the party's context |
|---|---|---|---|---|---|
| framer | 48 | 124 | 76 | 11.1 | 12.9 % |
| crafter | 4 | 8 | 4 | 1.0 | 1.3 % |
| proofer | 63 | 175 | 112 | 16.6 | 22.8 % |
| inspector | 33 | 88 | 55 | 6.8 | 13.5 % |

A run was 2 calls long 91 times, 3 calls 34 times, 4 calls 12 times and 5 or more 11 times.

**M3. By step, 177 of the 247 calls lie in reads no step names, and 70 in reads a step names.** A run is given to the step most of its tool calls belong to, by the file each reads. The step numbers are those of each party's *Order of work* at `23f3c6bc7`, and for the framer those of `skills/implement/framing.md` *Order of work*.

| Party | Step | Runs | Calls beyond a run's first | Context of those calls, M tokens | Mean context of such a call, k tokens | Such calls per agent |
|---|---|---|---|---|---|---|
| framer | 1 and the write: the sections of the implement skill, the templates, the writing-style section | 9 | 13 | 2.08 | 160 | 2.6 |
| framer | 2: the ticket, `routing.md`, `agentory/follow-up.md`, the policy index, other issues | 5 | 8 | 0.47 | 59 | 1.6 |
| framer | the tree: code, tests, documents and searches no step names | 34 | 55 | 8.59 | 156 | 11.0 |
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

The steps with two such calls or more for each agent are proofer 5, proofer 6 and the framer's first row. Together they hold 40 calls and 7.35 M tokens, 2.5 % of the context summed, the share the runs hold, and M5 lowers it for proofer 5. Counting also each step-named file's first read in a stretch of work, in a run or not, as the probe at 85ea764cc does, gives about 3.6 % in those steps and 5.4 % over every step; each is an estimate of what the four texts of `frame/design.md` *Scope* item 3 could save, with no upper or lower bound. A looser count, which takes every model call that holds only one step's reads beyond the first in each stretch of work, gives 159 calls and 24 M tokens over all step-named reads. It counts a later look-up in a file already read, which depends on what the agent met in between, so it is no figure of what a command saves.

**M4. In the reads of the tree, the name a call stood on came most often from an earlier result.** Of the tool calls inside runs of tree reads, 163 stood on a name an earlier result gave, 52 on the agent's own earlier text, 52 on a prompt and 20 on the definition or a preloaded skill. Inside runs of step-named reads the same count is 34, 25, 42 and 32.

**M5. What a step's reads print can pass what the harness shows inline.** The records step 5 of `agents/proofer.md` names came to between 14 KB and 69 KB for the six work items, `executed` with `git ls-tree -r -l <merge commit> -- agentory/threads/<item>` at each item's merge commit on the release branch. In the framer's own session on 2026-12-22 a command output of 45.5 KB was saved by the harness and not shown. The proofers of the measure printed those records in two to four calls of `cat`. The bound's value is the harness's and stands outside the repository: `unverified`, and the frame states no number that rests on it. Contract rule 23 already gives the form for such an output, a file of the scratch directory that `Read` then opens, and step 5's text names the command in that form.

**M6. The probe.** `<scratch>/test_tmp_measure2.py` is one file of about 19 KB. It takes each agent's party from the transcript's `.meta.json`, keeps the largest copy of a transcript that stands under two sessions, and matches a transcript to its work item by the directory name's words in the spawn prompt, since the two framers of `release: 0.68.1` were spawned under directory numbers their items no longer carry. A Bash call counts as a read where each of its commands opens with a reading verb, `cat`, `sed`, `grep`, a reading `git` or `gh` subcommand or a reading `agentic` subcommand among them. It holds the name of this repository's transcript directory and of the six work items, which *Scope* item 4 turns into arguments.

### What produces the symptom

**P1. An agent's model call holds 1.26 tool calls, so each read re-pays the context.** Three producers were read:

- The model's habit of one read for each call. It stands outside the repository. The crafters, which the owner runs on another model than the other three parties, made 1.73 tool calls for each call and 4 calls in runs (M1, M2).
- The harness's bound on a result shown inline (M5). It stands outside the repository.
- Step texts that name their reads in sequence, and a two-call form. This one stands in the repository. `agents/proofer.md` *Order of work* steps 5 and 6 and `agents/framer.md` *Order of work* step 4 name several files or sections with no form that takes them together. The proofers and framers of the measure listed the headings of `skills/writing-style/SKILL.md` in one call and took the section with `Read` in the next, the two-call form contract rule 24 gives beside `agentic section`. The frame changes this producer, in the four texts of *Scope* item 3.

### Structural assumptions

- `skills/implement/scripts/agentic.py` holds the table that hands each subcommand to a script, and `agentic section` is a row of it. `bin/agentic --help`, `executed`, lists the subcommands of that table.
- `skills/implement/scripts/section_read.py` finds a section through units of its own that stand on `lib/lines.py`, and loads its modules through `lib/sibling.py`, so a second module can load its units the same way.
- A script of the plugin finds the plugin's root from its own place, as `section_read.py` finds `lib/`, so `--plugin` needs no argument and no environment.
- `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` names each command of that table with what it reads, and `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` holds its list of subcommands to the table's length. Phase 1's commit therefore carries the new command's entries, or these two fail on it.
- `docs/running/what-a-script-gates.md` *The checks* holds one row for each command, `agentic section`'s among them.
- `agentic cost <transcript>`, `executed` on one proofer's transcript of the measure, prints its turns, its tool calls, its cache write and cache read, and the context of its first and last call. The reading after the release therefore needs no new command.

### The statements the four texts leave standing

Searched at `23f3c6bc7` with `git grep -l -E 'every earlier .trail/rounds|each whole at the target|Then read the work item.s records' -- . ':!agentory/threads'`, with `git grep -l -E 'read three sections|Bound each call, not the reading|about six reads' -- . ':!agentory/threads'` and with `git grep -l -E 'writing-style section rule 11 names' -- . ':!agentory/threads'`, each `executed`. The searches are a sample.

- `tests/text/test_a_later_round_resumes_its_agent.py` pins words of step 5 of `agents/proofer.md` that say in which rounds the records are read. `tests/text/test_a_moved_rule_leaves_its_definition.py` pins the opening of step 1 of `skills/implement/framing.md` and the opening of its rule on bounding a call, which `tests/text/test_the_handoff_before_round_one.py` reads too. The four texts keep the words these cases pin, since each keeps its conditions and gains a command line, so no case is removed or narrowed.
- `agents/crafter.md` holds the same words on the writing-style section as `agents/framer.md`. It stays as it is: the crafter's steps are out of scope.
- `docs/running/what-a-script-gates.md` and `docs/running/the-agent-set.md` name `agentic section` as the command for a section a step names. Both stay true, since contract rule 24 is unchanged.

### The checks that read the whole tree

- The `Fast checks` key of `agentory/config.json`: `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check`. The lint reads the probe of *Scope* item 4 as it reads every Python file, and the layout check places the new test file.
- `bin/agentic fold` exits 0 at `23f3c6bc7`, `executed`. The two documents of `## Rule changes` each gain a row or a paragraph, and `docs/running/what-a-script-gates.md` is the larger at 49,091 bytes against a `Document token ceiling` of 25,000 estimated tokens.
- `tests/text/test_no_passage_is_pasted_into_a_second_file.py` counts the runs of words two rule documents share. The four texts each gain a command line with the same opening words, and `frame/plan.md` *Alternatives considered* leaves their wording to the build under this check. It is no part of `Fast checks`, so phase 2 runs its file by name.
- The Windows legs of the pull request's workflow run the new cases. #2116 names two items of the measured releases that failed there on a line-end fixture, which is why S9 has its fixture written as bytes.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| `agentic section` takes several files and headings | `agentic section <file>` with no heading prints the file's headings. A step that names `a.md b.md` to have both whole would get two listings and need a second call | The bare path already has a meaning there, and a flag for the other meaning makes one command with two grammars |
| A command for each party and step, such as `agentic reads proofer records <item>`, its list in the code | A definition's step gains a record and the command's list does not. The agent reads what the code lists and misses the new record | A second statement of the step's list, kept beside the text to stay in step with it, which `skills/core/SKILL.md` *The rule a mechanism is kept against* rules out |
| A rule that a step's reads go out as parallel `Read` calls | Contract rule 10 states it now, and the three parties it would move made 1.10 and 1.11 tool calls for each call (M1) | The issue's own reading, which the measure confirms |
| A hook that notes a lone read after a lone read | The hook cannot read whether the second read waited on the first. 486 of the 733 calls that only read were not beyond a run's first (M1, M2), and the probe's own sort is a guess from names | A reading guessed from words is reported and never used to steer, and a note in the context is paid on every later call |
| The command named in contract rule 10 or rule 24, for every party | Every spawn preloads the sentence. The crafters show 4 such calls and the reads of the tree take their names from results (M3, M4) | No measured run for it to save |
| Every step of the four parties names the command | The crafter's and the inspector's definitions grow for 0.5 to 0.8 calls an agent (M3) | The text is paid on every call of every spawn |
| Step 2 of `skills/implement/framing.md` *Order of work* names the command | Its reads hold `gh issue view`, and `agentory/follow-up.md` alone can pass the inline bound | 0.47 M tokens over five framers, at the lowest context of the run (M3) |
| `agentic reads` takes over the section form, and `agentic section` keeps its listing or leaves | Contract rule 24 and the cases that pin its two forms are rewritten, for no call saved | `frame/design.md` `## Removes` gives the premise that keeps it |
| A heading that is not found prints nothing for that read | Contract rule 24 has the agent read the file whole then, which is a second call at the whole context | S5 prints the file whole in the same call |
| A flag that writes the output to a file | It is a second form of what contract rule 23 gives, a redirect into the scratch directory | No call saved over the redirect |
| The measure stays on the issue alone | The reading after the release has figures by party to set against and no method to repeat them with | `docs/experiments/README.md` is where the repository keeps a measurement so that nobody takes it twice |
| A generic command, `agentic reads`, named in four step texts of the proofer and the framer | A new command, its cases and four longer step texts are kept for a saving estimated at 2.5 % of the context summed in the three steps the runs hold, about 3.6 % there and 5.4 % over every step once first reads are counted (M3) | The owner's answer of 2026-12-22 to Q1 of `frame/questions.md`, after first answering to build it; the other rows of this table weigh the forms that command could have taken |
