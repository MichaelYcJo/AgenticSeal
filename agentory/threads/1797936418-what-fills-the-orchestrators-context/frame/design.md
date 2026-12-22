# Design: what fills the orchestrator's context (#2133)

The tree as read at `ea3793464`.

## Scope

The work ends at the measure the issue asks for, by the first row of `frame/plan.md` *Alternatives considered*. Q1 of `frame/questions.md` puts to the owner whether a kind is cut.

In:

1. **The measure is kept where the repository keeps what it measured.** `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md` holds it in the form `docs/experiments/README.md` gives, and `docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py` holds the probe. The probe is the framer's script `test_tmp_probe.py`, whose path the handoff names. The build changes it only as far as the tree's checks and rows S2 to S5 ask. The document states E1 to E8, the method M1 to M6 and the list *Not established* below, the command line with a placeholder for the transcript's path, and how Q1 stands when the build writes it.
2. **The posting on the issue is the orchestrator's**, from the reading the framer's report hands it. The build posts nothing.

What the measure established on 2026-12-22, over the session that orchestrated the 0.69.0 run under harness 2.1.354 on `claude-opus-5-5`, from its first model call at 05:01:04Z to its report of the release at 09:54:26Z:

- **E1.** The session made 507 model calls and summed 136,861,932 tokens of context, 466,656 at its largest. At the weights of M4 that is 10.70 M priced tokens: 6.79 M cache read, 2.17 M cache write and 1.75 M output.
- **E2.** The harness compacted the session twice inside the run, at 06:06Z and 08:30Z, and not once as the issue says. The three stretches held 185, 236 and 86 calls. The session's first call held 54,560 tokens, and the first calls after the two compactions held 131,558 and 131,665.
- **E3.** Calls above 200,000 tokens held 82.1 % of the context summed, and calls above 300,000 held 54.4 %.
- **E4.** The split by kind:

| Kind | Tokens entered | Context summed | Share | Priced | Share of priced |
|---|---|---|---|---|---|
| **The orchestrator's own output** | 347,853 | 38.85 M | 28.4 % | 4,412 k | 41.2 % |
| shell commands it wrote | 144,045 | 15.87 M | 11.6 % | 1,824 k | 17.0 % |
| text to the person | 72,341 | 7.56 M | 5.5 % | 882 k | 8.2 % |
| spawn prompts and messages to agents | 57,325 | 6.53 M | 4.8 % | 739 k | 6.9 % |
| thinking | 51,506 | 6.32 M | 4.6 % | 683 k | 6.4 % |
| other tool calls, file writes among them | 22,635 | 2.56 M | 1.9 % | 285 k | 2.7 % |
| **Command and tool output** | 244,661 | 32.79 M | 24.0 % | 2,147 k | 20.1 % |
| plugin rule texts and skills | 72,323 | 10.90 M | 8.0 % | 686 k | 6.4 % |
| work item records | 59,858 | 8.53 M | 6.2 % | 555 k | 5.2 % |
| CI, gate, cost and pull request output | 39,181 | 4.08 M | 3.0 % | 292 k | 2.7 % |
| receipts and tool look-ups | 31,965 | 4.03 M | 2.9 % | 268 k | 2.5 % |
| other output | 41,333 | 5.25 M | 3.8 % | 345 k | 3.2 % |
| **Session start** | 112,306 | 27.27 M | 19.9 % | 1,544 k | 14.4 % |
| system prompt and tool definitions | 69,108 | 11.68 M | 8.5 % | 584 k | 5.5 % |
| list of skills | 11,146 | 5.65 M | 4.1 % | 348 k | 3.2 % |
| `CLAUDE.md`, memory, git status | 9,743 | 3.60 M | 2.6 % | 222 k | 2.1 % |
| servers' instructions and deferred tools | 10,483 | 3.29 M | 2.4 % | 202 k | 1.9 % |
| list of agents, environment, mode | 7,265 | 2.23 M | 1.6 % | 137 k | 1.3 % |
| the core, as the hook prints it | 4,560 | 0.82 M | 0.6 % | 50 k | 0.5 % |
| **Agents' hand-back reports** | 177,695 | 23.11 M | 16.9 % | 1,596 k | 14.9 % |
| 25 of crafters | 53,664 | 6.86 M | 5.0 % | 465 k | 4.3 % |
| 14 of inspectors | 50,466 | 6.50 M | 4.7 % | 454 k | 4.2 % |
| 10 of framers | 43,730 | 6.25 M | 4.6 % | 430 k | 4.0 % |
| 15 of proofers | 29,834 | 3.51 M | 2.6 % | 246 k | 2.3 % |
| **Harness notifications and reminders** | 89,928 | 10.36 M | 7.6 % | 724 k | 6.8 % |
| **Compaction summary and the skill it reloads** | 21,462 | 4.40 M | 3.2 % | 274 k | 2.6 % |
| **The person's messages** | 902 | 0.09 M | 0.1 % | 6 k | 0.1 % |

- **E5.** Passages that an agent had already written into a file or a command, repeated in its hand-back, held 4.62 M tokens of context, 3.4 %, and 321 k priced, 3.0 %. The inspectors' repeats were 3.01 M, 2.2 %, and 210 k priced, 2.0 %. Step 7 of `agents/inspector.md` *Order of work* asks for them. The other parties' repeats held 1.2 % together, 112 k priced.
- **E6.** A compaction at a smaller context is the largest cut found. The replay of M5 gives, against the run's two compactions at 466,312 tokens:

| Compacted at | Compactions | Context summed saved | Priced tokens saved, and their share of E1's |
|---|---|---|---|
| 200,000 | 11 | 39.1 % | 349 k, 3.3 % |
| 250,000 | 6 | 32.3 % | 1,175 k, 11.0 % |
| 300,000 | 4 | 24.1 % | 1,129 k, 10.6 % |
| 350,000 | 3 | 13.8 % | 683 k, 6.4 % |
| 400,000 | 2 | 3.4 % | 251 k, 2.3 % |

- **E7.** The harness reads the size it compacts at from the environment variable `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, which a `settings.json` can set under `env`, by its documentation as read on 2026-12-22. That is the person's setting and no file of the plugin.
- **E8.** What each kind offers a cut:

| Kind | What could cut it | Most it would save, priced | Cost in rounds or withholds |
|---|---|---|---|
| The whole history | the person sets the harness to compact at 250,000 | 1,175 k, 11.0 % | not measured: four more compactions, each replacing what was read by a summary |
| Skill list, servers' instructions, deferred tools | the person turns off plugins and servers the run does not use | 550 k, 5.1 %; this plugin's own entries are 8 % of the skill list | none expected |
| Inspectors' hand-backs | the report gives the file's path, the verdict, each reason and note, and not the file's text | 210 k, 2.0 % | none seen in the measure; an orchestrator that opens the file after a withhold takes part of it back |
| Other agents' repeats | the same for the other three definitions | 112 k, 1.0 % | not measured; a framer's rows for a person are repeated by rule |
| Rule texts, records, CI output | no cut proposed: they are what a step reads | not measured | a step taken without its text |
| The orchestrator's own output | no cut proposed: it is the run's work, its status to the person and its prompts | not measured | not measured |
| Notifications | no cut: the harness writes them | none | none |

The method the document states:

- **M1.** A model call is counted once for each `message.id`. Its context is its input, cache-write and cache-read tokens together. A token counts once for each call that holds it, and stops at the compaction that drops it.
- **M2.** The transcript records what each request sent, so what entered between two calls is known piece by piece. The growth between two calls is split into the earlier call's output, taken from its `usage` with its thinking apart, and the rest, divided over the pieces that entered by their characters. Cached tokens of the first call of a stretch are the system prompt and the tool definitions.
- **M3.** The split therefore sums to the `usage` figures by construction, with a difference of 0.0 %. As a check that is not by construction, one rate for every character that entered, 0.426 tokens, sums to 100.8 % of `usage`, and no kind's share moves by more than 1.0 point.
- **M4.** Priced tokens weigh a token against an input token: cache write 2, cache read 0.05, output 5. These weights reproduce the cost the harness wrote for this session's model to the cent. The two earlier measures of 2026-12-22 used 1.25 and 0.1. At those weights this window is 16.68 M priced tokens, and no kind's share of E4's bold rows moves by more than 5 points.
- **M5.** The replay takes the run's own growth from call to call and cuts the context to 131,611 tokens, the mean after the run's two compactions, whenever it reaches the size. A cut pays one read of the context, the summary's 7,612 tokens as output and the write of what stands after it. Two cuts at the run's own size give 136.2 M tokens against the 136.9 M measured.
- **M6.** A repeated passage is six words in a row that stand in a `Write`, `Edit` or `Bash` call the same agent made.

*Not established*, which the document lists under the README's last section:

- What an earlier compaction costs in rounds, withholds or wrong prompts. Of the 14 inspections, one of the ten of the second stretch was undecided and two were withheld, one of the two of the third was undecided, and neither of the two of the first was held. The measure shows no cause.
- What a compaction's own model call cost. The transcript holds no `usage` for it.
- Whether other runs split alike. This is one session that ran a milestone's work items side by side.
- The sort of a command's output is read from the command's words, so the rows under *Command and tool output* are estimates. The bold rows do not depend on it.

Out:

- **A change to `agents/inspector.md` or any other text a party acts on**, and a setting that moves the compaction. Each is an option of Q1.
- **Any rule that has the orchestrator read less.** The owner's standing rule is that a saving comes from stopping earlier or from not holding bytes.
- **The earlier experiment documents' weights.** They state the weights they used. At a cache read of half that weight the handover #2114 weighed saves less, so its decision stands.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the measure | The document of *Scope* item 1 holds the sections `docs/experiments/README.md` names, in its order, and states E1 to E8, M1 to M6 and *Not established*. The probe run from its place in the tree over the transcript of the measure prints the totals of E1 | a case that reads the document in the tree for the README's sections; the build's run of the probe |
| S2 a call is counted once | Given a transcript whose model call stands on several lines with one `message.id`, the probe counts one call and takes its context as M1 states. A line that is no JSON is passed over | a case through the probe's command line over a transcript the case writes |
| S3 the split adds up, and a compaction drops what it drops | Given a transcript in which a hand-back enters, is held for two calls and is dropped by a compaction, the hand-back kind counts it for those two calls alone, and the split's sum equals the summed `usage` | a case through the probe's command line over a transcript the case writes |
| S4 no call, or no argument | Given a transcript with no model call up to the timestamp, or a command line without the arguments, the probe says which, prints no table and ends non-zero | a case through the probe's command line |
| S5 the probe names no machine and quotes no transcript | The probe's source holds no absolute path of one machine, and a sentence placed in a transcript's hand-back does not stand in its output | a case over the source, and one through the command line |

## User flow

The work changes no flow a user follows: it adds a dated experiment document and its probe.

## Data & interfaces

The work has no handover: one phase builds it, and no program reads what it writes.

## Rule changes

The work changes no rule.

## Statements of a rewritten fact

- nothing
  why: the work adds a document, a probe and its cases, and rewrites no fact of the tree

## Removes

- nothing
  why: the work adds no mechanism and replaces none

Framed 2026-12-22 by framer, before the build.
