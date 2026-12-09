# Design: 1796850564-a-crafter-reads-one-short-call-at-a-time

## Grounding

The tree as read at `d30a048f94f8a883804aee78ce24e4d684488539`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Each hook this work adds stays only while what it saves outweighs what it costs, so the A/B run of *Scope* item 9 measures each hook's own reading beside the total, and `## Removes` says why nothing goes in return |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The failure direction, the prompt budget, the platforms not tested and what each hook reads stand in `frame/plan.md` *Operational impact*, and what the work removes in `## Removes` |
| `CONTRIBUTING.md` *House rules* | **The plugin's hooks write nothing outside the repository.** The held outputs of H2 stand under the clone's common git directory, as the `Agent` hook's marks and the stamp's files do, and the paragraph under that rule names the two new hooks (*Scope* item 6) |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the plugin's hooks and an agent definition, not the policy root, so the rows `docs/running/what-a-script-gates.md` gains stand as operations of `## Rule changes` for the settle |
| `skills/agent-contract/SKILL.md` *6 You return a report* | No agent spawns an agent, and `agents/crafter.md` lists no `Agent` tool, so a search handed to a short-lived agent is no candidate (`frame/plan.md` *Alternatives considered*) |
| `skills/agent-contract/SKILL.md` *10 Batch independent reads and runs* | The rule asks every agent to issue independent reads together, and it stays: the reads line of H3 cites it and restates none of it (`## Removes`) |
| `docs/running/measuring-a-run.md` *A band flags a reading for judgment* | The A/B record weighs a difference against the spread of side A's own two runs, and a reading past the target toward more cost is weighed beside what the change bought (*User scenarios & acceptance*, row *A/B run*) |

The readings below were run on 2026-12-10 on this machine with Claude Code
2.1.335 (`claude --version`, executed), over the Owlery transcripts under
the Owlery repository's folder under `~/.claude/projects/`, with the
weights of the issue: input 1, output 5, cache write 1.25, cache read 0.1.
The scripts of the 2026-12-10 reading (`carry.py`, `streaks.py`) and of
the earlier framer (`ctx.py`, `fold.py`, `attrib.py`) are the issue's
comments' text, unchanged. The corrected scripts this frame ran are
`test_tmp_recount.py`, `test_tmp_cap.py`, `test_tmp_hold.py`,
`test_tmp_texts.py` and `test_tmp_survey.py`, which load `carry.py` from
their own directory; they stand in the framer's scratch directory, which
the framer's hand-back names, for the orchestrator to post on #1917 beside
the other readings' scripts. "Top 15" is the 15 heaviest crafter spawns of
20 calls or more, the sample of the 2026-12-10 reading (296.1M weight);
"all" is every such crafter spawn, 395 of them (1,458.3M).

- **G1, the 2026-12-10 reading reproduces.** `TRANSCRIPTS=<the folder>
  python3 carry.py 15` and `python3 streaks.py` print the comment's figures
  to the digit: 395 spawns, median 328 calls, a median context per call of
  402k, read-only runs folded 30.6%, waits 8.2%, results capped at 2k
  tokens 19.6% (executed).
- **G2, the reading's kinds misfile writes and blocking waits, and its
  batching bound counts what a batch keeps.** `test_tmp_survey.py`
  printed 25 sampled commands of three of its kinds (executed). `wait/poll`
  holds Python heredoc edits whose text holds `while ` or `until `, and
  one-call blocking loops such as `until grep -q '^exit' <file>; do sleep
  15; done`. `git other` holds `git add` and `git commit`, and
  `records (bash)` holds `cat >>` writes and Python edits of a record;
  `streaks.py` counts all three as reads. A folded call's output and its
  result's cache write stay in a batch, and `streaks.py` counts the folded
  calls' whole weight. Recounted by `test_tmp_recount.py top` and
  `test_tmp_recount.py all` with writes, runs and waits told apart
  (executed):

  | Candidate | Top 15 | All |
  |---|---|---|
  | read-only runs folded, whole weight of the folded calls (the 2026-12-10 measure, kinds corrected) | 21.0% | 25.0% |
  | the same, cache read and input of the folded calls only | 16.7% | 17.1% |
  | the same, a read naming a path or a searched name an earlier result of the run printed starts a new run | 9.8% | 9.7% |
  | waits: every call of a run of wait calls | 3.8% | 2.9% |
  | waits: the calls of such a run past its first | 1.0% | 0.7% |
  | records and the plugin's texts read, carry | 8.6% | 11.8% |

  The weight is 71.5% cache read, 19.3% cache write and 9.2% output in the
  top 15, and 69.4%, 17.9% and 12.7% in all (executed). The 30.6% and the
  8.2% of the 2026-12-10 reading are corrected to these rows.
- **G3, what the context holds and why each read was made, over the five
  heaviest product items of this machine.** `python3 ctx.py 5`, run from
  the Owlery repository's top, read 1796100364, 1796100367, 1795925893,
  1795925677 and 1796766777: 32 crafter spawns, 4,068 calls, a median
  context per call of 248k and a median first call of 51k (executed). The
  crafter's context by kind, as carry over the calls after each result:
  code read 21.5%, its own output 18.0%, the floor 15.7%, compaction
  summaries 7.0%, records 6.4%, the plugin's texts 5.0%, searches 4.5%,
  suite and mutation output 1.6%. The reads by purpose, as the calls' own
  turns and as carry: (a) finding a coordinate 27.5% and 16.7%, (b) reading
  code to change it 9.2% and 9.5%, (c) records 13.8% and 11.5%, (d)
  checking after an edit 6.3% and 0.6%. Before its first code edit a
  crafter added a median 153k tokens in a median 26 calls (executed).
- **G4, the frame already names a third of what the crafter searches
  for.** `python3 fold.py` over the same five items: of 1,263 calls of
  purpose (a), 495 (35.3%) read a file or a name the item's frame names;
  read up front in one call, they would have saved 9.7% of the crafter's
  weight in turns and cost 2.1% in longer carry, 7.7% net (executed).
- **G5, holding a crafter's long command output.** `test_tmp_cap.py all`
  and `test_tmp_hold.py` (executed). A `Bash` result over 6,000 bytes that
  keeps 2,000 bytes in the context saves at most 12.5% of the weight in the
  top 15 and 15.6% in all, with no read of the held file counted. Charging
  each held result one further call, at the weight of the call after it,
  takes 145% and 121% of that saving's worth of calls to cancel it. Leaving
  out the results that print a file's lines (`sed -n`, `cat`, `head`,
  `tail`) leaves at most 2.8% at a 2,000-token cut, against 11.3% with
  them. 6,011 results of 43,358 calls would have been held, 15.2 a spawn.
- **G6, the harness keeps a much longer output out already.** Claude Code
  replaces a result past about 30 KB with `Output too large (<size>). Full
  output saved to: <path>` and a 2 KB preview; the smallest of 2,218 such
  notices in the Owlery sub-agent transcripts reads 29.3 KB, and the files
  stand under `<session>/tool-results/` beside the transcript (executed,
  `grep` over the transcripts). Sub-agents read those files 1,789 times,
  1,569 by `Read` and 220 by `Bash` (executed). An output the harness has
  already replaced reaches a hook as its notice, within H1's threshold.
- **G7, a rule a crafter must remember did not make it batch.** Contract
  rule 10 has stood since 438cffe4a (2026-09-03, executed: `git log -S`);
  in the top 15, 5,436 of the 5,916 calls that issued a tool issued one
  (executed, `streaks.py`). The harness's own system prompt asks the same
  of every agent.
- **G8, a plugin `PostToolUse` hook reaches a sub-agent and can replace a
  `Bash` result (structural assumption).** A probe plugin named `probe`
  with an agent `crafter` and a `PostToolUse` hook on `Bash`, run by
  `claude -p <prompt> --plugin-dir <probe> --settings
  '{"enabledPlugins":{"agentic@agenticseal":false}}' --model sonnet
  --max-budget-usd 1 --allowedTools Bash Agent` from an empty git
  repository under the framer's scratch directory (session `abc01161`, USD
  0.21, executed). The hook's payload inside the sub-agent held
  `agent_type` reading `probe:crafter`, `agent_id`, `tool_use_id`, `cwd`,
  `transcript_path` and `tool_response` with `stdout`, `stderr`,
  `interrupted`, `isImage` and `noOutputExpected`, and no `scratchpad_dir`.
  `transcript_path` named the main session's transcript, and the
  sub-agent's own stands at `<session>/subagents/agent-<agent_id>.jsonl`.
  The `updatedToolOutput` the hook printed was the result the sub-agent
  received, and its `additionalContext` reached the sub-agent as
  `PostToolUse:Bash hook additional context: <text>`.
- **G9, a plugin `PostToolBatch` hook sees one batch as one event
  (structural assumption).** The same probe with a `PostToolBatch` hook
  (session `ba21528b`, USD 0.20, executed): inside the sub-agent the
  payload held `agent_type`, `agent_id` and `tool_calls`, two entries for
  two `Bash` calls issued in one message and one for a call issued alone;
  its `additionalContext` reached the sub-agent once per batch; the main
  session's batch carried no `agent_type`. The docs at
  `https://code.claude.com/docs/en/hooks` *PostToolBatch* say a `decision:
  "block"` or `continue: false` from this event stops the loop (read).
- **G10, only `hooks/hooks.json` can carry a hook for one plugin agent.**
  `https://code.claude.com/docs/en/sub-agents` states that plugin
  sub-agents ignore the `hooks` frontmatter field, and
  `https://code.claude.com/docs/en/hooks` that plugin hooks fire inside
  sub-agents with `agent_type` in the payload (read). `.claude-plugin/plugin.json`
  names the plugin `agentic` (read), so the crafter's `agent_type` reads
  `agentic:crafter`, the form G8 showed; the transcripts' `meta.json` files
  name the crafter `agentic:crafter` too (executed, the scripts select on
  it).
- **G11, a background command's completion notice reaches a sub-agent.**
  This framer, a sub-agent, ran `sleep 3; echo probe-bg-done` with
  `run_in_background` and received the completion notice between two later
  calls (executed). A sub-agent with nothing else to do still makes a call
  to wait, so a notice saves only the polls past a wait's first call, which
  G2 measures.
- **G12, the A/B item.** Owlery commits `174d592f78fc` and `545e37ce8f63`
  stand on Owlery's `main` (executed: `git for-each-ref --contains`), and
  `545e37ce8f63`, the squash of item `1796730553`, changes 997 lines outside
  its records (executed: `git show --numstat`). Owlery commit `2ad9bcba`,
  the item's frame commit, stands on Owlery's `origin/release/v0.6.0`
  (executed: `git for-each-ref --contains`); its parent is `c6ad4c44`, the
  item's routing commit, whose parent is `174d592f78fc` (executed: `git log
  --format='%h %p'`), so it holds the same base and the frame as first
  committed. At `545e37ce8f63` the item's `frame/plan.md` holds the run's
  later records: its phase 1 Status cell reads `built, ebe47010, ...`, and
  its *Judgments of the run* holds four dated rows, where at `2ad9bcba` the
  cell is empty and the section holds none (executed: `git show`). The item's `routing.md` at
  `2ad9bcba` names the branch
  `refactor/1044-the-daemons-decisions-are-tested-through-a-running-daemon`
  (executed: `git show`). The earlier A/B of 2026-12-09 (the issue's second
  comment, read) built that item's phase 1 on another machine with v0.54.0:
  a mean crafter weight of 3.78M over 101 and 122 calls, a median context
  per call of about 263k, runs of 3,487,254 and 4,063,497. `agents/crafter.md`
  at the tag `v0.54.0` carries no `tools:` line, and at `8ef23ec1d`, this
  branch's base on the release branch, it carries #1919's list (executed:
  `git show v0.54.0:agents/crafter.md`, `git show 8ef23ec1d:agents/crafter.md`).
- **G13, the places that state the plugin's hook set.** `git grep` at the
  commit above for the hook scripts' names, `PostToolUse` and the house
  rule's words (executed) prints `README.md` and `README.ko.md` *What runs
  on your machine*, `CONTRIBUTING.md` *House rules*,
  `SECURITY.md` *What this project is, and where its risk actually sits*,
  `docs/running/what-a-script-gates.md` *The checks*,
  `tests/behaviour/test_chain_hooks_hardening.py`, which lists the entries
  and files of `hooks/`, `docs/running/measuring-a-run.md`, which cites the
  house rule by its heading, and `skills/code-review/orchestration.md`,
  which names `hooks/edit-leaves-copies.py` by its file. The last two hold
  as they stand: the heading stays true, and the file name stays one hook's.
- **G14, what a check of the tree holds the work to.** `agentory/config.json`
  sets `Document token ceiling` to 25,000 and no `File length` key (read);
  `docs/running/what-a-script-gates.md` is 34,517 bytes, an estimate of
  17,259 tokens (executed, `wc -c`), and the two rows of `## Rule changes`
  stay far under the ceiling. The broad gate is the key's command, the
  orchestrator's.

## Scope

1. `hooks/crafter-output-held.py`, a module of its own: a `PostToolUse` hook
   on `Bash` that, inside a sub-agent whose `agent_type` reads
   `agentic:crafter`, holds the output of a call that succeeds past H1's
   threshold in the file of H2
   and hands the crafter H1 in its place; it also removes held files past
   H2's age. Rows *Long output held* to *Older harness* of *User scenarios &
   acceptance* are its results.
2. `hooks/crafter-reads-in-a-row.py`, a module of its own: a `PostToolBatch`
   hook that, inside the same sub-agent, adds the line of H3 when the
   crafter's reads go out one call at a time. Rows *Reads line* and *Reads
   line, other parties* are its results.
3. `hooks/hooks.json` registers both, as H4 states.
4. `agents/crafter.md` *Order of work* step 2: the crafter reads the work
   item's records in one call, and in the next call opens the files the
   frame's *Scope* items name and the tree holds, before it searches the
   tree for any of them (row *Opening read*), which G4 measures. The
   crafter learns those files only from `frame/design.md`, one of the
   records, so they cannot go out in the records' call. The step keeps
   every file it lists now.
5. `tests/behaviour/test_chain_hooks_hardening.py`'s lists of the entries
   `hooks/hooks.json` registers and of the files `hooks/` holds take the two
   new entries and files.
6. `README.md` and `README.ko.md` *What runs on your machine*,
   `CONTRIBUTING.md` *House rules* and `SECURITY.md` *What this project is,
   and where its risk actually sits* name both hooks beside the others, with
   the files H2 leaves under the common git directory among the side
   effects the READMEs state outright. Where one of them names "the
   `PostToolUse` hook" as if there were one, it names the hook by its file.
7. The rows of `docs/running/what-a-script-gates.md` *The checks*, as
   `## Rule changes` states them.
8. The reading the issue's *Done when* asks for is G1 to G7 above, with
   its scripts posted as the paragraph above G1 says; the target is row
   *A/B run*.
9. The A/B run of row *A/B run*, which the orchestrator takes
   (`frame/plan.md` *Phases*).

Out of scope, each with why:

- **The proofer, the framer, the inspector and the orchestrator's own
  session.** The A/B measures the crafter alone, and a hook acting on the
  others would ship unmeasured; both hooks act only in the crafter.
- **A `Read` result, and a `PowerShell` result.** A `Read` result is the
  text an `Edit` is built from, and holding it turns carry into reads at
  full context, the failure the rejected budget cut showed. `PowerShell` is
  the Windows shell, whose output this work did not read and whose
  platform no run here has.
- **The records and the plugin's texts a crafter reads, trimmed.** G2 puts
  their carry at 11.8%, most of it the frame, the plan and the phase
  records the build stands on; the largest single text,
  `skills/implement/SKILL.md` read whole in 227 of 395 spawns, carries 2.31%
  (executed, `test_tmp_texts.py`), and cutting it changes a skill every
  party opens.
- **Waits.** G2 puts what a completion notice can save at 0.7% to 1.0%.
- **The floor of a spawn**, which #1918 took, and a longer limit or a
  narrower suite, which the issue excludes.
- **The issue's last *Done when* item**, the rerun of MichaelYcJo/owlery#1168's
  `attrib.py` and `deep.py` over the next Owlery milestone run under the
  release: a later act, which `frame/plan.md` *Phases* gives to its party.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| Long output held | Given a sub-agent whose `agent_type` reads `agentic:crafter`, when a `Bash` call that succeeds prints output past H1's threshold, then the result the crafter receives is H1 and the file of H2 holds the whole output. A call that fails, as a command that exits non-zero does, runs Claude Code's `PostToolUseFailure` event and not this hook, and its output reaches the crafter whole | the module's cases, which feed the hook a payload and read its output and the file; the orchestrator's run of phase 1's *Verified by* cell |
| Short output, other parties | Given an output within H1's threshold, or a payload whose `agent_type` is absent or reads anything other than `agentic:crafter`, when the hook runs, then it prints nothing and the result reaches the agent or the session unchanged | the module's cases; side A of the A/B holds no H1 line |
| Last lines kept | Given a held output whose command ends in `echo $?`, as contract rule 1 writes an exit-code read, when the crafter receives H1, then the exit code's line stands among the last lines shown | the module's cases |
| A held file read again | Given a `Bash` command whose text names the path of a held file, when its output passes H1's threshold, then the output reaches the crafter whole, so a read of a held file never yields a second held file | the module's cases |
| Hold fails open | Given a payload that is no JSON object, a field of another shape, an image result, an `agent_id` or a `tool_use_id` that cannot name a file, a relative `cwd`, a `cwd` in no git repository, a git that does not start, a directory that cannot be written, a link at `agentic-held/`, at the crafter's directory or at the call's file, a file of the call that stands already, or anything that raises, when the hook runs, then it prints nothing, exits 0, and the result reaches the crafter unchanged | the module's cases; H4's ` \|\| exit 0` |
| Concurrent calls | Given parallel `Bash` calls of one crafter, or two crafters working in one clone, when each holds an output, then each file stands under its own `agent_id` and `tool_use_id`, and no call writes another's file | the module's cases |
| Held files age out | Given held files under `agentic-held/` of the clone, when the hook holds an output, then it removes each held file older than H2's age, and each crafter's directory under `agentic-held/` left empty whose own last change is older than H2's age, and leaves every younger file and directory | the module's cases |
| Older harness | Given a harness whose payload carries no `agent_type`, or that ignores `updatedToolOutput`, or that has no `PostToolBatch` event, when the crafter runs, then it works as under v0.54.0: the result is whole and no line of H3 appears | the module's cases for the absent field; read, for the other two, from the docs (G8, G9) |
| Reads line | Given a crafter, when the third batch in a row holds exactly one tool call and that call only reads, then H3 reaches the crafter once; a batch of two or more calls, or a call that edits, writes or runs, ends the run, and H3 comes again only in a later run; the hook never prints `decision`, `continue` or `stopReason` | the module's cases; the orchestrator's run of phase 2's *Verified by* cell |
| Reads line, other parties | Given a batch of the main session or of another agent, or a payload the hook cannot read, when the hook runs, then it prints nothing and exits 0 | the module's cases |
| Opening read | Given a crafter spawned for a phase, when it reads the work item at step 2 of its *Order of work*, then the work item's records go out in one call, and the files the frame's *Scope* items name and the tree holds go out together in the next call, before any search of the tree for one of them | a case reading `agents/crafter.md` in the tree; in the A/B, side B's opening calls |
| A/B run | Given Owlery item `1796730553` built twice by side A, AgenticSeal at this branch's base `8ef23ec1d`, and twice by side B, this branch at phase 2's commit, as `frame/plan.md` *Phases* runs it, when the orchestrator reads the four runs' crafter transcripts, then side B's mean weight per spawn is at most 90% of side A's mean, its median context per call at most 90% of side A's, its calls per spawn at most 110% of side A's, and the item's suite passes in all four runs; a difference smaller than the spread between side A's own two runs is read as no result | the orchestrator's A/B record, posted on #1917, against these targets and against G2's and G5's computed savings |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The held result.** The output of a `Bash` call that succeeds is held where its `stdout` and `stderr` together pass 6,000 bytes. The result's `stdout` is then replaced by text whose first line reads exactly `Output held: <N> bytes at <path>`, where `<N>` is the byte count of the whole output, `stdout` and `stderr` together, as a decimal integer, and `<path>` is H2's absolute path. The lines after it are the output's first lines and its last lines, at most 2,000 bytes together, with one line between the two parts saying how many lines were left out. The result's `stderr` is empty, and `interrupted` and `isImage` keep their values. The wording of every line after the first is the build's | the crafter; the orchestrator's A/B reading, which counts the results whose text opens with `Output held: ` and the later calls naming their `<path>` |
| H2 | **The held file.** `<git-common-dir>/agentic-held/<agent_id>/<tool_use_id>.txt`, `<git-common-dir>` being `git rev-parse --git-common-dir` read from the payload's `cwd` and made absolute, holding the output's `stdout` and then its `stderr`, as the tool reported them. A held file whose last change is more than 7 days old, and a crafter's directory under `agentic-held/` left empty whose own last change is more than 7 days old, are removed by the hook when it next holds an output | the crafter, by the path H1 names; the orchestrator's A/B reading; `README.md` *What runs on your machine*, which states the side effect |
| H3 | **The reads line.** The `additionalContext` of a `PostToolBatch` output whose text opens exactly `Reads in a row:`, followed by one or two sentences, stated as facts, that the crafter's last calls each read one thing and that reads which do not wait on each other's results go out in one message, as contract rule 10 states | the crafter; the orchestrator's A/B reading, which counts the `hook_additional_context` attachments of side B's transcripts whose content opens with `Reads in a row:` |
| H4 | **The entries of `hooks/hooks.json`.** A `PostToolUse` entry with the matcher `Bash` and a `PostToolBatch` entry with no matcher, each with one command in the form the other entries take: `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/<file>" \|\| py -3 "${CLAUDE_PLUGIN_ROOT}/hooks/<file>" \|\| exit 0`, `<file>` being `crafter-output-held.py` and `crafter-reads-in-a-row.py` | Claude Code; `tests/behaviour/test_chain_hooks_hardening.py`; phase 2, which adds the second entry beside the first |

## Rule changes

- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | the `PostToolUse` hook on `Bash` (`hooks/crafter-output-held.py`) | each `Bash` call that succeeds, of a subagent whose payload's `agent_type` reads `agentic:crafter` | the payload's `agent_type`, `agent_id`, `tool_use_id`, `cwd` and `tool_input`'s `command`, and the `tool_response`'s `stdout`, `stderr` and `isImage`; where the output passes 6,000 bytes, it writes the whole output under `<git-common-dir>/agentic-held/<agent_id>/`, hands the crafter the output's first and last lines under a line naming the file, and removes held files older than 7 days and each crafter's directory under `agentic-held/` left empty whose own last change is older than 7 days | prints nothing, and the crafter receives the output whole, for a payload or a field it cannot read, an image, an `agent_id` or a `tool_use_id` that cannot name a file, a relative `cwd`, a `cwd` in no repository, a directory it cannot write, a link at `agentic-held/`, at the crafter's directory or at the call's file, and a file of the call that stands already | the crafter judges which lines of a held output it reads |
- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | the `PostToolBatch` hook (`hooks/crafter-reads-in-a-row.py`) | each batch of tool calls of a subagent whose payload's `agent_type` reads `agentic:crafter` | the payload's `agent_type`, `agent_id`, `cwd` and `tool_calls`, each call's `tool_name` and `tool_input`; whether a `Bash` command only reads is guessed from its words, and the guess decides only whether a line reaches the crafter's context; for a crafter's batch it starts git for the common git directory and keeps the length of the crafter's run of reads in one file, `<git-common-dir>/agentic-reads/<agent_id>`, which it removes when a batch ends the run, and where it writes a count it removes each count whose last change is older than 7 days | prints nothing for a payload or a field it cannot read, an `agent_id` that cannot name a file, a relative `cwd`, a `cwd` in no repository, a git that does not start, a directory it cannot make and a link at `agentic-reads/`, through which it also removes nothing when a batch ends the run; a link at the crafter's own file is read as no count and removed as a link, never followed; it refuses nothing and never stops the crafter's loop | the crafter judges which of its reads wait on each other's results |

## Removes

- nothing
  why: the work adds two hooks and one sentence of the crafter's order of work, and no mechanism of the tree does what either hook does, so none can go in return. Contract rule 10 asks the same as H3 and stays: it binds every agent and every run of independent commands, while H3 reaches only the crafter's reads, and its record in the crafter is G7's, 5,436 single-tool calls of 5,916, which is why a hook now stands beside it. The harness's own replacement of an output past about 30 KB (G6) stands outside the repository and keeps doing its part above H1's threshold.

Framed 2026-12-10 by framer, before the build.
