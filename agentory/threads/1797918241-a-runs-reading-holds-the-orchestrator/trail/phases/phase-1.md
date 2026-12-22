# Phase 1: 1797918241-a-runs-reading-holds-the-orchestrator

## What this phase found

**A gap of the frame, filled: a session transcript holds rows that repeat the conversation's calls.** The orchestrating session's transcript holds rows of type `api-request-blob` with a `message`, its `tool_use` blocks and no `timestamp`. Read as messages, they put the run's first window 100 messages late and the turn count at 145 against 92 model calls, which this run's own reading showed. `orchestrator_window.py#messages_of` leaves out each row with no `timestamp`, as `session_cost.py#load` does. Phase 2's read of a transcript meets the same rows: they carried no `usage` in the session read here. Whoever reads a session's transcript reads the result, the proofer first.

**A gap of the frame, filled: where the window ends when no later call is paired.** The window ends at the later of the first spawn's model call and the last paired naming call, so an unanswered first spawn is a window of one call.

**A gap of the frame, filled: what a session's order is taken from.** A session with a window is ordered by the stamp of its window's first model call.

**A choice of the frame's build: each string of an input is read by itself.** A JSON dump of an `Agent` input joins the `n` of an escaped newline to a key that opens a line, so `orchestrator_window.py#names` walks the input's values.

**Left to the build: the new conversions of a number to text** stand in `orchestrator_window.py`, as integers (the mean is an integer division), so `session_cost.py`'s enumeration gains no member.

**Left to the build: the further places that state what the reading holds.** Rewritten: in `session_cost.py` the module docstring, the `--work-item` help, the docstrings of `work_item` and `report_work_item` and the comment above that section; `skills/verify/orchestration.md` *Measure the run, and feed the flow log*, the `Segments` row of its table among them; the rows `agentic cost --post` and `agentic cost --work-item` of `README.md` and of `README.ko.md`; `docs/running/measuring-a-run.md` under both headings of `## Rule changes` rows 2 and 3, with the sentence on which transcripts a posted reading names on a `# <file name>` line. Left as they stand: `docs/releasing/release-checklist.md` *The release pull request*, which runs the command and states nothing of its content, and `reading_pull.py`, which states which pull request takes it. The search is a sample (G15, G16).

**For phase 2.** `session_cost.py#meter` hands `CONTEXT_FIELDS` to `orchestrator_window.py`, so the move of the names to `lib/session_context.py` needs no change there while `session_cost.py` keeps the name `CONTEXT_FIELDS`. A new name `meter` needs goes into its list, since the cases load the script without putting it in `sys.modules`. `## Rule changes` rows 1 and 4 are phase 2's.

**Run on the real path**, from the branch's tree over this run's own transcripts: `bin/agentic cost --work-item agentory/threads/1797918241-a-runs-reading-holds-the-orchestrator` printed `orchestrator 1` with 92 model calls, a context of 308,133 at the first spawn, a mean of 326,905 and a largest of 466,312, over a window from 2026-12-22T05:44:42Z to 2026-12-22T06:10:49Z, and eight other work items named in the window (`executed`, before the phase's commit of records).

**Mutation claims.** In each command `<scratch>` is the phase's scratch directory. The module's units, seen red with `orchestrator_window.py#session_of`, `#names`, `#messages_of`, `#context_of`, `#bounds`, `#figures` and `#read` broken; the two survivors were the guard on a last part named `subagents` and the maximum over a split message's rows, and `test_refuses_a_path_with_no_subagents_directory` and `test_accepts_a_message_split_over_rows_once_at_its_largest` were sharpened:

```
agentic mutate skills/verify/scripts/orchestrator_window.py <19 --replace pairs> --tests "bin/test tests/skills/test_orchestrator_window.py -x -q -p no:xdist" --out <scratch>/mutants-window
agentic mutate: 19 mutants, 17 red, 2 SURVIVED, 0 with no verdict (19.0s)
```

```
agentic mutate skills/verify/scripts/orchestrator_window.py --replace 'if "subagents" not in parts[:-1]:' 'if "subagents" not in parts:' --replace 'held["usage"].get(field, 0), meter.count(usage.get(field))' '0, meter.count(usage.get(field))' --tests "bin/test tests/skills/test_orchestrator_window.py -x -q -p no:xdist" --out <scratch>/mutants-window-2
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (3.0s)
```

The two negative claims of the block's lines, seen red with the full path given to `lines_of` and with a line opened by `# <name>`:

```
agentic mutate skills/verify/scripts/orchestrator_window.py <2 --replace pairs> --tests "bin/test tests/skills/test_orchestrator_window.py -x -q -p no:xdist -k Test_lines_of" --out <scratch>/mutants-lines
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.2s)
```

The seam, the call `session_cost.py#work_item` makes of `orchestrator_window.py#read` and what `report_work_item` prints of it; the survivors passed the segments left in place of those counted and no other work items, and `test_a_logged_segments_session_keeps_its_block_and_names_the_others` was written for both:

```
agentic mutate skills/verify/scripts/session_cost.py <7 --replace pairs> --tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist -k Test_work_item" --out <scratch>/mutants-cost
agentic mutate: 7 mutants, 5 red, 2 SURVIVED, 0 with no verdict (86.9s)
```

```
agentic mutate skills/verify/scripts/session_cost.py --replace 'meter(), named, [name, branch], others' 'meter(), left, [name, branch], others' --replace 'meter(), named, [name, branch], others' 'meter(), named, [name, branch], {}' --tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist -k Test_work_item" --out <scratch>/mutants-cost-2
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (35.1s)
```
