# Design: a run's reading holds the orchestrator (#2118)

The tree as read at `23f3c6bc7`.

## Scope

In scope:

1. **The orchestrator's window of a work item is a new subject, and it lives in `skills/verify/scripts/orchestrator_window.py`.** The module answers which calls of an orchestrating session belong to a work item's window and what that window cost. `skills/verify/scripts/session_cost.py` loads it on first use, as it loads `skills/verify/scripts/reading_pull.py`, and wires it into the `--work-item` reading.
2. **The `--work-item` reading prints the orchestrator's block**, in the form H2 gives, for the cases rows S1 to S8 of *User scenarios & acceptance* state.
3. **Each statement of what the `--work-item` reading holds is rewritten in place**: the module docstring and the `--work-item` help of `session_cost.py`, with each docstring there that lists what the work item's page prints; `skills/verify/orchestration.md` *Measure the run, and feed the flow log*; and the row of `agentic cost --work-item` in `README.md` *Commands* and in `README.ko.md` under the same heading.
4. **The context of a session's newest model call is a new subject, and it lives in `lib/session_context.py`.** The module reads that context from a transcript and owns the names of the usage fields that make up one call's context. `session_cost.py` takes those names from it and keeps no list of its own. The module keeps the floor `lib/session_mark.py` states for itself, because the same hook loads both.
5. **`hooks/spawn-marks-orchestrator.py` prints H1 once for a session**, at the call that makes the session's mark, for the cases rows S9 to S14 state. `lib/session_mark.py` makes the mark so that one call among several arriving at once is the one that made it.
6. **Each statement of what the hook reads and prints is rewritten in place**: the hook's docstring; the docstring of `lib/session_mark.py`; the hook's entry in `README.md` *What runs on your machine* and in `README.ko.md` under the same heading; the hook's clause in `CONTRIBUTING.md` *House rules*; the docstrings of `tests/hooks/test_spawn_marks_orchestrator.py`; and the list of files in the docstring of `tests/behaviour/test_chain_hooks_hardening.py`, which gains `lib/session_context.py` and its test file.
7. **The rules of *Rule changes* are written into their documents.**

Out of scope:

- **The readings `--latest`, `--spawns`, `--segments`, `--json` and the plain reading stay as they are.** The plain reading of a session's transcript already prints that session's calls and the first and last call's context. The gap the issue names is the reading a run posts, which is `--work-item`'s.
- **No script divides a shared window among work items.** G4 of `frame/grounding.md` shows why: more than half of an orchestrator's model calls name no work item. The reading names the other work items and the session judges the share.
- **A work item with no segment transcript gets no orchestrator block.** The session is found through the work item's segments, and the reading already says where no segment names the work item.
- **The hook holds no threshold, refuses nothing and asks nothing.** The issue asks for a report.
- **The reading prints token counts and no cost in price units.** The unit `eq` of #2115 stands on price ratios its author calls an assumption.
- **`hooks/hooks.json` is not changed.** The print is the existing `Agent` hook's.
- **No new record carries the batch's answers across a clear.** The rule places the clear before the request, and a clear after the batch is the hand-over to another session that `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* already governs.
- **What makes the orchestrator's context grow inside a run is not changed.** The issue asks about the context a session carries into a run. G5 measures the growth, and the block this work adds is what shows it for each later run.

## User scenarios & acceptance *(mandatory)*

In the rows below, *the work item's key* is its directory's name or the branch its `routing.md` names, matched as a whole token, which is the test the reading already applies to a segment's spawn prompt. *A model call* is one assistant message of a transcript that carries a usage block whose context is above zero. *Context* is the sum the fields of `lib/session_context.py` give for one model call.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. The orchestrator's block | Given a work item with a counted segment under a session's `subagents/` directory, and that session's transcript beside the directory, when `agentic cost --work-item <dir>` prints segment rows, then it prints one orchestrator row in the segment table and the lines H2 gives under the table. | a case of `orchestrator_window.py`'s test file and a case of `tests/skills/test_session_cost.py` over a transcript the case lays out |
| S2. The window | The window's first model call is the one whose message holds the session's first `Agent` call whose input names the work item's key. Its last model call is the one whose message holds the session's last paired call, of any tool, whose input names the key. Every model call between the two, both included, is the window's. The context at the first spawn is the context of the first. | a case with calls before, inside and after the window |
| S3. A shared window | Each other work item that an `Agent` call inside the window names by its key is listed on the block's last line, by its directory's name. Where no such call names another, the line says that none is named. | a case with a second work item beside the first |
| S4. Several sessions | Where the work item's counted segments stand under more than one session, the reading prints one block for each, in the order of the windows' first calls, numbered from 1 in that order. A session with no window, by row S5, follows the others in the order of its file's name. | a case with segments under two sessions |
| S5. No window to read | Where the session's transcript is absent or cannot be opened, or holds no `Agent` call naming the work item's key, the block is one line that names the session's file and says which of the two holds. It prints no row and no figure, and the reading's exit code does not change. | a case for each of the two |
| S6. A figure with nothing to count | A figure the window holds no model call for prints as a dash and never as zero, as the segment table prints a slice that holds no message. A message whose usage sums to a context of zero, which G6 shows the harness writes for a refused request, is no model call. | a case with a zero-usage message inside the window |
| S7. The posted comment | With `--post`, the block stands inside the comment's fence with the segment rows. No line of it takes the form `# <file name>.jsonl`, so the reading of posted names counts no session as a posted segment. Nothing is posted where every segment is already named, as before. A comment posted for a later segment carries the block over the whole window again. | a case that posts twice and reads the posted names |
| S8. What the block may carry | The block names the session's transcript by its file name. It carries no path, no prompt, no command text and no description of a spawn. | a case that asserts the temporary directory's path and the prompt's words are absent from the posted body |
| S9. The first spawn prints | Given a main session in a repository that holds a records root, a payload whose `transcript_path` names a transcript holding a model call, and no mark for the session, when the session spawns one of the plugin's agents, then the hook writes the mark and prints H1 with the context of the newest model call the transcript holds. | a case of `tests/hooks/test_spawn_marks_orchestrator.py` that runs the hook's command as `hooks/hooks.json` spells it |
| S10. Once for a session | A later spawn of the same session prints nothing. Where several spawns of one session arrive at once, as the spawns of one message do, one of them prints H1 and the others print nothing, and each exits 0. | a case that starts the command several times at once and counts the outputs |
| S11. Nothing to print | The hook prints nothing, exits 0 and marks as it did before where the payload holds no `transcript_path` or one that is no string; where the file is absent, cannot be opened or holds no model call; where the mark already stands, the mark an older build of the hook wrote among them; and where the mark cannot be written. It prints nothing and writes no mark for a payload that holds `agent_id`, for a spawn of an agent that is not the plugin's, and in a repository with no records root. | a case for each input |
| S12. The spawn goes on | H1 holds no permission decision, so the `Agent` call is neither allowed nor refused by the hook. | the case of S9 reads the printed object's members; the orchestrator's run of row 2 of `frame/plan.md` *Phases* shows the spawn starting |
| S13. What the hook touches | The hook reads the usage numbers of the transcript the payload names, and whether each row holds a `timestamp`, which skips the request rows `trail/phases/phase-1.md` names; nothing else of it, and only the usage sum leaves `lib/session_context.py`. It writes the mark and no other file, and it reaches no network. | the hook's docstring states it, and the case of S9 asserts the directory holds no new file but the mark |
| S14. A transcript the harness has not finished writing | The transcript can lag the conversation, as G9 states. The hook prints the context of the newest model call the file holds at that moment, which may be the call before the one that spawns. | a case whose transcript ends before the spawning message |
| S15. The rule on the session a request starts in | `docs/running/the-run.md` *The run* states the rule row 1 of *Rule changes* gives. | a case under `tests/text/` that reads the document in the tree |

## User flow

The work changes no flow a user follows. A person starts and follows a run by the same steps. The work adds a line the person reads at the session's first spawn, a block in the reading posted on the pull request, and a rule on which session a request starts in.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The hook's output at the call that makes the session's mark: one line on stdout, one JSON object with two members and no other. `systemMessage` is a string. `hookSpecificOutput` is an object with two members, `hookEventName`, which reads `PreToolUse`, and `additionalContext`, which holds the same string. The string states three things: the context as a whole number of tokens, written as `agentic cost` writes a count; that the number is this session's context at its first spawn of one of the plugin's agents; and that the line asks nothing and refuses nothing. | Claude Code, which parses the object; the person at the session, through `systemMessage`; the orchestrating session, through `additionalContext`; the orchestrator's run of row 2 of `frame/plan.md` *Phases*, which reads the hook's output in the session's transcript |
| H2 | The orchestrator's block of a `--work-item` reading, one for each session by rows S4 and S5. In the segment table, one row whose label is `orchestrator <n>`: its span, calls, calls per turn and gap are taken over the window's paired calls as a slice's are, its tokens are the output, cache write and cache read summed over the window's model calls, and its context is the largest of them. Under the table, lines that open with the same label: the session transcript's file name; the stamps of the window's first and last model call; the count of model calls; the context at the first spawn, the mean context and the largest; the output, the cache write and the cache read, each as its own sum; and the other work items of row S3. A block with no window is the one line of row S5, opening with the label. | the orchestrator, which writes the `--says` sentence from it; the person and the settling session, who read the comment; the reading of posted names in `session_cost.py`, which must count no line of it; the release note's gathering, which quotes the comment as text |

## Rule changes

| Rule | Document |
|---|---|
| A request's run starts in a fresh or a cleared session, and the clear comes before the request and its batch; the hook reports the session's context at its first spawn of a plugin agent; the orchestrator goes on, asks nothing, and says the figure once in what it next tells the person; a clear after the batch is a hand-over to another session. | `docs/running/the-run.md`, the heading *The run* |
| A work item's reading holds the orchestrator's rows: for each session that spawned a segment of the work item, the calls from the first spawn naming the work item to the last call naming it, with the context at that first spawn; a window that also holds another work item's spawns names that work item, and what share is this work item's is the judgment of the session that writes what the reading says. | `docs/running/measuring-a-run.md`, the heading *The unit is a segment, and a segment has its own transcript* |
| A posted reading carries the orchestrator's block wherever it carries a segment row and never alone; the block names no transcript in the form the posted segments are named in; a later comment's block covers the whole window again. | `docs/running/measuring-a-run.md`, the heading *Where a reading goes* |
| The `Agent` hook also reads the payload's `transcript_path` and the usage numbers of the transcript it names, and prints the session's context once, at the call that makes the mark; it refuses no call and prints nothing where the path, the file or a model call is missing. | `docs/running/what-a-script-gates.md`, the heading *The checks* |

## Removes

- nothing
  why: the print joins a hook that already runs at each `Agent` call and the block joins a reading that is already posted, so the work adds no hook, no command and no check. No mechanism in the tree reported the orchestrator's own context. The nearest is the row *Model turns, output tokens, cache write and cache read* of the run's table in `skills/verify/orchestration.md` *Measure the run, and feed the flow log*, which sums the session with its agents; it stays because the segment rows are read against it.

Framed 2026-12-22 by framer, before the build.
