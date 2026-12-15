# Review round 1: 1797303089-the-inspector-withholds-before-the-gate-ends

```iadd
target: 42cec262 against release/next
```

This is the first round, so no fact is carried from an earlier round: every verdict below was reached at `42cec262`. The base is `release/next` at `ead72190`. `<scratch>` below stands for this round's scratch directory, and `<clone>` for the `git clone --no-local` of the branch made inside it at `42cec262`.

## Findings

### 1. The inspector is told to open "no file of the gate's run", and its own definition calls `trail/gate.md` the run's file, which steps 3 and 5 open

```iadd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:252`, `skills/code-review/gate-to-pull-request.md:156`, `tests/behaviour/test_the_inspector_inspects.py:375`, `tests/behaviour/test_the_inspector_inspects.py:419`, `tests/behaviour/test_the_inspector_inspects.py:1057`, `agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/changelog.md:3`
evidence: executed `git grep -n -i -F -e "gate's files" -e "file of the gate's run" -e "files of the gate's run" -- .`; read `agents/inspector.md:32`, `agents/inspector.md:97`, `agents/inspector.md:252`, `agents/inspector.md:255`, `skills/code-review/gate-to-pull-request.md:141`, `skills/code-review/gate-to-pull-request.md:156`
```

Why it matters: step 5 now says "Wait on the PID alone: the call names it as a number and no path, and you open no file of the gate's run, by any tool" (`agents/inspector.md:252`). The inspector is never told which files the frame's H1 makes, since it reads only its spawn prompt (H2). The one file its definition does call the run's is `trail/gate.md`: *Job* says "`trail/gate.md` is the orchestrator's run's, written through `agentic gate --record`" (`agents/inspector.md:32`). Step 3 reads that file's `failing in one run of two` lines before the wait (`agents/inspector.md:97`), and step 5's next sentence orders it opened (`agents/inspector.md:255`). So the sentence has two readings, and in one of them it forbids the reads the step and step 3 order. `skills/core/SKILL.md` *Each agent judges its own target, independently of the others* holds every sentence an agent reads to one reading. The same class stands in the orchestrator's text. The paragraph of `skills/code-review/gate-to-pull-request.md` tells it to spawn the inspector with "the path of `trail/gate.md` in the branch's working tree, where the gate writes" (line 141). Fifteen lines later it says to name "the PID the file holds, as a number, and no path of the gate's files" (line 156), and `trail/gate.md` is a file the gate writes. An orchestrator that drops that path sends an inspector that falls back to "the work item's directory where the prompt names none". The search above printed six places: the two texts, the two assertions and one docstring that pin them, and the changelog fragment. It is a search on these words, so it is a sample: a statement of the same fact in other words escapes it.

The fix names the files the sentences mean, and it keeps the decision the frame made (H1, H2, G11): the inspector opens no file of H1, and the spawn names no path of H1.

```text
agents/inspector.md, step 5, lines 252-254:
  the bound and the next call. Wait on the PID alone: the call names it as
  a number and no path, and of the gate's run you open `trail/gate.md`
  alone, by any tool. Where your prompt names no PID, no gate runs beside
  your spawn, and you read at once.

skills/code-review/gate-to-pull-request.md, line 155-156:
  Spawn the inspector once `gate.pid` stands, and name in its prompt the PID
  the file holds, as a number, and no path of `gate.pid`, `gate.exit` or
  `gate.log`.

tests/behaviour/test_the_inspector_inspects.py:
  line 375 (docstring): "the run still goes, or that opens a file of the
    gate's run other than `trail/gate.md`."
  line 419: "and of the gate's run you open `trail/gate.md` alone, by any tool.",
  line 1057: "the PID the file holds, as a number, and no path of `gate.pid`, "
             "`gate.exit` or `gate.log`.",

changelog.md, line 3: "It opens no file of the gate's run." becomes
  "Of the gate's run it opens `trail/gate.md` alone."
```

```iadd
verdict: fixed 27001fe2
answer: Step 5 of `agents/inspector.md` now says "of the gate's run you open `trail/gate.md` alone, by any tool", and the orchestrator's paragraph in `skills/code-review/gate-to-pull-request.md` says the spawn names the PID "and no path of `gate.pid`, `gate.exit` or `gate.log`", so each sentence names the files it means and the spawn still names the path of `trail/gate.md`. Pins changed in `tests/behaviour/test_the_inspector_inspects.py`, the step 5 fact, the tail paragraph's fact and the docstring, and the changelog fragment's sentence. The pins were seen red with the sentence replaced by `agentic mutate`: the step 5 sentence replaced by "and you open nothing." failed `test_step_5_reads_the_gate_record_and_runs_nothing` at the changed fact, and the paragraph's clause replaced by "." failed `test_the_gate_and_the_inspector_start_together` at the changed fact. Second commit 27001fe2: the first fix made `tests/text/test_no_passage_is_pasted_into_a_second_file.py` fail on a 16-word run shared by step 5 and the tail, which the build of phase 1 had introduced (the run passes at the base and fails at 3a063b6f), so the tail now says "as after a failed or stopped run". The class was listed by `git grep -n -i -E "file of the gate|gate's files|no path of|opens? no file|opens? neither"` over agentory, docs, skills, agents, tests and evals; it is a sample over a keyword class, and a statement of the fact in other words is not reached. What it printed that stands: `frame/design.md` H1, H2, G11 and Scope item 2, and `frame/plan.md` rows that say "H1" in the sentence, since each names H1's files and reads one way; `skills/implement/SKILL.md` and the tests it matched say "opens neither" of other files. The evidence command of the finding, run again at 27001fe2, prints `frame/design.md:97` (H1's title, which names the files of the run) and `tests/behaviour/test_the_inspector_inspects.py:375` (the docstring, now "other than `trail/gate.md`"); the other four places no longer print. Narrow files run: `tests/behaviour/test_the_inspector_inspects.py` and `tests/text`, 704 passed; `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check` ran. `agentic layout --check tests` prints byte-identical-helper reports and `bin/agentic rules --check` one not-read line for `skills/agent-contract/SKILL.md:340`, neither from this change. No unit was added, so no mutant of a new unit stands.
```

### 2. `## Removes` and *Operational impact* say the inspector waits on H1's files, where it waits on the PID alone and opens neither file

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/frame/design.md:117`, `agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/frame/design.md:119`, `agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/frame/plan.md:59`
evidence: executed `git grep -n -o -E ".{60}(H1's files|the two files|\[ -f <file> \]).{40}" 42cec262 -- agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends`; read `agents/inspector.md:252`, `agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/frame/design.md:97`
```

Why it matters: `agentic pr-body` copies `## Removes` of `frame/design.md` and *Operational impact* of `frame/plan.md` into the pull request body, and the owner reads them there to decide the merge. That reader stands in a release where #1982 bounds every agent's shell reads to three directories, because a read outside them stops a background agent on a prompt nobody sees. Three sentences tell that reader the inspector reads the gate's scratch files. `## Removes` row 1 says "the inspector waits for the run's end on H1's files". Row 3 says the case now holds "the wait on the two files with its citation". *Operational impact* says "The wait is the POSIX shell form of `skills/verify/SKILL.md`, `kill -0` and `[ -f <file> ]`". At the target the inspector waits on the PID alone, and "the call names it as a number and no path" (`agents/inspector.md:252`). H1 says "The inspector opens neither file" (`frame/design.md:97`). Only the orchestrator's wait tests a file. A reader acting on the three sentences would judge that this change brings back the read outside the three directories that #1982 removes. The owner would then hold or question the merge over a read the code does not make. The search above printed ten lines. Seven of them name the orchestrator's writes or reads of H1's files, or the framer's proposal that the fold answered, and hold. The three in `location:` are wrong. It is a search on these words, so it is a sample.

```text
frame/design.md, `## Removes` row 1, third cell, first clause:
  *Scope* item 1: the inspector waits for the run's end on the gate's PID,
  which its spawn names (H2), so a running gate no longer gives the withheld verdict.

frame/design.md, `## Removes` row 3, third cell:
  ... holds the single read before anything is written, the wait on the
  gate's PID with its citation, the read at once where the prompt names none, ...

frame/plan.md, *Operational impact*, **Platforms not tested.**:
  The wait is the POSIX shell form of `skills/verify/SKILL.md`: the
  inspector's wait runs `kill -0` alone, and the orchestrator's adds
  `[ -f <file> ]`. A session whose shell is PowerShell on Windows was not tested.
```

```iadd
verdict: fixed 3a063b6f
answer: Read `git show 3a063b6f` against the finding. `frame/design.md` `## Removes` rows 1 and 3 now name the wait on the gate's PID, and `frame/plan.md` *Operational impact*, **Platforms not tested.** says the inspector's wait runs `kill -0` alone and the orchestrator's adds `[ -f <file> ]`, the three sentences the finding names, with a correction row in *Judgments of the run*. The finding's search leaves the seven lines it called holding, and the correction's commit message names the same ones. This pass made no edit for it.
```

## Confirmations

What matched: whether the change does what the issue asks, on Asked 2 and *Done when*. Read: `agents/inspector.md:246` to `agents/inspector.md:258` has the inspector wait on the PID its prompt names before it opens `trail/gate.md`, and `skills/code-review/gate-to-pull-request.md:149` to `skills/code-review/gate-to-pull-request.md:156` writes the PID to a file and names it in the spawn. Executed: the start command of line 153, run with a 20-second stand-in for `agentic gate` in one shell call, left a process that outlived that call. A later call waited on its PID alone with `kill -0` and ended once it was gone, and `gate.exit` then held `0` (`## Probes`). So in this harness the subshell whose PID `gate.pid` holds survives the call that starts it, and a later call can see it end. Whether this holds in the inspector's own spawn is the run on the real path, in `## Not judged`.

What matched: whether what worked before still works. Read: a prompt that names no PID reads at once (`agents/inspector.md:254`). The eval prompt of `evals/behaviour/inspector/rule-inspector-no-gate/prompt.md` names no PID, so it still takes that path. The spawn after a merge of the base waits for the broad run's committed record (`skills/code-review/orchestration.md:589` to `skills/code-review/orchestration.md:596`). The re-spawn after `withheld reason: no broad run at HEAD` follows a run that passed, and **On the broad run's exit 1 spawn nothing more.** still stands (`skills/code-review/gate-to-pull-request.md:244`). `skills/implement/orchestration.md:88` still reads true, and step 1's "may still be writing `trail/gate.md`" (`agents/inspector.md:61`) still holds, since steps 1 to 4 run beside the gate. On the concurrency axis, a PID taken by a new process after the gate ended would hold the wait. The whole range of process numbers would have to wrap between the gate's end and step 5, and the new holder would have to live on, so this round judged the risk too small for a finding.

What matched: whether the tests protect the change, the seams broken. The diff narrows `test_step_5_reads_the_gate_record_and_runs_nothing`. Executed: the round broke the two places that case held before and still holds after the change. One break took the failed or stopped run and the prompt with no PID out of the step's example. The other put "now" back in place of "after that wait". Both broke the case (`## Probes`). The build's mutation claims for the new sentences of step 5 and of the tail paragraph were read as claims (`trail/phases/phase-1.md` *Seen red*) and not run again.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an inspector spawned with a PID really takes the wait calls and gets past `withheld reason: no broad run at HEAD` on a gate that outlasts its audit. That includes whether `kill -0` from the inspector's shell sees the orchestrator's process under the session's sandbox. This round's probe ran both calls in one agent's shell | `gaps.md` `## Not verified`, first row | the orchestrator, by its run on the real path |
| Whether the times in G1 are right. They answer the issue's Asked 1, and they were read from a measuring machine's directories outside the repository, which this round did not open | `frame/design.md` G1 | the orchestrator |
| The whole suite, the lint and the typecheck. The build labels them `unverified` and names the orchestrator, and that label is honest: the phase record names only narrow files | `gaps.md` `## Not verified`, second row | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `rm -f <scratch>/bg/gate.exit; (sleep 20; echo stand-in-done >"<scratch>/bg/gate.log" 2>&1; echo $? >"<scratch>/bg/gate.exit") & echo $! >"<scratch>/bg/gate.pid"`, then in a later call `kill -0 <PID>` and `until ! kill -0 <PID> 2>/dev/null \|\| [ "$i" -ge 60 ]; do sleep 2; i=$((i+2)); done` | the first call printed the PID and returned. In the later call `kill -0` exited 0 while the process ran. The wait ended after 18 seconds, and then `gate.exit` held `0` and `gate.log` held the stand-in's line |
| in `<clone>`: `bin/agentic mutate agents/inspector.md --replace "a run that failed or was stopped, or where your prompt named no PID, is" "a run that failed, is" --replace "Read it once, after that wait and before" "Read it once, now, before" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -q -k step_5_reads"` | baseline passed. Mutant 1 was red and mutant 2 was red: `test_step_5_reads_the_gate_record_and_runs_nothing` failed on each |
