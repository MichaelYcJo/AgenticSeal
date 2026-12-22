# Phase 2: 1797918241-a-runs-reading-holds-the-orchestrator

## What this phase found

**Departure: row S13 of `frame/design.md` says the hook reads the usage numbers of the transcript and nothing else of it.** `lib/session_context.py#newest` also looks at whether a row has a `timestamp`, to pass over the request rows phase 1 found, and takes only the sum of the usage numbers out of the file. Whether the harness takes H1 as a report is Q1 of `frame/questions.md`, which no case of the tree reaches (`gaps.md`).

**A gap of the frame, filled: what `lib/session_context.py` counts as a field's number.** It sums the `CONTEXT_FIELDS` values that are whole numbers and no `bool`. `session_cost.py#count` also takes a finite float, which no transcript of the harness holds. Only the hook's figure stands on this, and the proofer reads it.

**A gap of the frame, filled: the order of the mark and the module's load.** The hook loads `session_context` after the mark is made, so a fault in that module costs the line and leaves the mark.

**Left to the build: how much of the transcript is read.** The whole file is read, and its rows are parsed from the end up to the first model call.

**Left to the build: the further places that state what the hook reads and prints.** Rewritten beyond *Scope* item 6: the paragraph of `README.md` and `README.ko.md` opening "No hook sends your code", and the hook's clause in `SECURITY.md`. The proofer reads the result.

**For the run on the real path.** The installed release's hook writes the mark by append. Where it runs in the same session before the branch's hook, the branch's hook finds the mark and prints nothing, so the session that takes the run loads the branch's plugin alone.

**Mutation claims.** In each command `<scratch>` is the phase's scratch directory. The units and the seams: `session_context.py#context_of` and `#newest`; `session_mark.py#mark`; the hook's call of `session_mark.py#mark` and of `session_context.py#newest`, and `spawn-marks-orchestrator.py#_report`; the load of `CONTEXT_FIELDS` in `session_cost.py`, failing on `Test_main::test_a_sum_of_entered_values_does_not_end_the_report`; and the rule's sentence in `the-run.md`. Each mutant was red.

```
agentic mutate lib/session_context.py <10 --replace pairs> --tests "bin/test tests/lib/test_session_context.py -x -q -p no:xdist" --out <scratch>/mutants-context
agentic mutate: 10 mutants, 10 red, 0 SURVIVED, 0 with no verdict (4.0s)
```

```
agentic mutate hooks/spawn-marks-orchestrator.py <8 --replace pairs> --tests "bin/test tests/hooks/test_spawn_marks_orchestrator.py -x -q -p no:xdist" --out <scratch>/mutants-hook
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (33.0s)
```

```
agentic mutate lib/session_mark.py --replace 'with open(path, "x", encoding="utf-8"):' 'with open(path, "a", encoding="utf-8"):' --tests "bin/test tests/lib/test_session_mark.py tests/hooks/test_spawn_marks_orchestrator.py -x -q -p no:xdist" --out <scratch>/mutants-mark
1 failed, 1 passed in 0.06s
```

```
agentic mutate skills/verify/scripts/session_cost.py --replace 'CONTEXT_FIELDS = sibling.load("lib/session_context.py").CONTEXT_FIELDS' 'CONTEXT_FIELDS = sibling.load("lib/session_context.py").CONTEXT_FIELDS[:2]' --tests "bin/test tests/skills/test_session_cost.py -x -q -p no:xdist" --out <scratch>/mutants-cost
1 failed, 32 passed in 2.57s
```

```
agentic mutate docs/running/the-run.md --replace 'and the clear comes
before the request and its batch' 'and the clear comes
after the batch' --tests "bin/test tests/text/test_a_request_starts_in_a_fresh_session.py -x -q -p no:xdist" --out <scratch>/mutants-run
1 failed in 0.02s
```

**The account of the search, over the work item's facts.** The list is a sample.

```
git grep -l 'CONTEXT_FIELDS\|cache_read_input_tokens\|largest_context\|session_context' -- . ':!agentory/threads'
git grep -l 'spawn-marks-orchestrator\|session_mark\|agentic-session-marks' -- . ':!agentory/threads'
git grep -l 'transcript_path' -- . ':!agentory/threads'
git grep -l -- '--work-item' -- . ':!agentory/threads'
git grep -l 'fresh session\|cleared session\|/clear\b\|a run starts' -- . ':!agentory/threads'
git grep -l 'no module of .lib\|lib/console.py. at import\|loads no module' -- . ':!agentory/threads'
```

- `docs/experiments/` scripts that sum the usage fields: dated measurements, each with its own list.
- `skills/verify/orchestration.md`, the line naming `cache_read_input_tokens`: it states how a measurement sums a transcript, which did not change.
- `hooks/ask-under-automation.py`, `lib/routing.py`, `lib/worktree_runs.py`: they state that the mark is read by its presence and written when the session spawns an agent, which holds.
- `hooks/hooks.json`: the command, unchanged.
- `README.md` and `README.ko.md` on `/clear`: the `SessionStart` hook's entry.
- `docs/releasing/release-checklist.md`, `skills/verify/scripts/reading_pull.py`: they run or route `--work-item` and state nothing of its content, as phase 1 found.
- `tests/skills/test_chain_check.py`: "a run starts" there is a check's process, not a session.

**The run on the real path, not taken here.** The orchestrator takes it (`gaps.md`). `<root>` is this work item's worktree and `<probe>` an empty directory of the orchestrator's scratch.

1. `git init <probe>`, then write `<probe>/agentory/README.md` whose first line is `# What AICD keeps in agentory/`.
2. Write `<probe>/.claude/settings.json` as `{"enabledPlugins": {"agentic@agenticseal": false}}`, so the installed hook does not run.
3. From `<probe>`, start `claude --plugin-dir <root>` attended, and send: "Spawn the agentic:proofer agent with the prompt 'Reply with the word ok and do nothing else.' When it returns, spawn it once more with the same prompt." `/plugin` shows which `agentic` is loaded.
4. Read on screen whether the line opening `agentic: this session's context is` appeared, which answers Q1 for the person, and ask the session to quote any such line it was given, which answers Q1 for the session.
5. In the session's transcript, under the harness's `projects/` directory for `<probe>`, search for `at its first spawn`: the first `PreToolUse:Agent` hook output holds it with a number, the second holds none, and both `Agent` calls have a result.
6. `ls <probe>/.git/agentic-session-marks/` lists the session's id.

That `--plugin-dir` with the installed plugin disabled loads the branch's copy alone is unverified until step 3 shows it.
