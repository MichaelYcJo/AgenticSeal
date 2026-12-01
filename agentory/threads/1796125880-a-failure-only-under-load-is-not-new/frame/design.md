# Design: a failure that does not hold from run to run is not read as new (#1716)

## Grounding

The tree as read at `5d3f91b57`.

| Policy clause | What it fixes for this work |
|---|---|
| `templates/setup/config.md` *The criterion for choosing a value*, rule 3 | The gate runs the `Broad gate` command unchanged, with nothing appended and no part cut, and carries no model of the repository's runner. So a second measurement at `HEAD` is the whole command run again, never one file run alone (D1 of `frame/plan.md` *Alternatives considered*) |
| `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator* | A suite passes only where its record says every pytest session passed and the command exited 0. The second run at `HEAD` passes the suite by that same reading, and only where its record also shows each file the first run failed passing (D2). The sentence that a red session fails the run whatever else happened changes in `## Rule changes` |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | A script answers what it reads exactly, and judgment is spent where meaning is the question. The gate measures whether a file failed in one run of two; whether the diff reaches what that file tests is a question of meaning, and it goes to the inspector (D6) |
| `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* | A field a check reads stands inside an `iadd` block, and a line outside every block is prose that no check reads as a field. H2 stands outside the run block for that reason (D4) |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | The check reads `trail/gate.md` through the run block alone. H2 changes what the file holds, so the sentence that states its shape changes in `## Rule changes` |
| `docs/running/what-a-script-gates.md` *The checks* | The gate's words are reported and the orchestrator acts on them. The row gains the new word and the inspector's reading of it in `## Rule changes` |
| `skills/verify/orchestration.md` *The broad gate* | A `new` file goes back to the implement and review loop, and *Three returns and stop* counts trips through the gate. Both are rewritten in place by *Scope* items 3 and 6 |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A change to a gate states its failure direction and what it removes. This change allows more than the gate allows today (D2), and `## Removes` says what goes |

- **G1** (read, `skills/verify/scripts/broad_gate.py`). The gate runs the command once at `HEAD`. Only where the record of that run holds a failing file does it add a scratch worktree at the base and run the command there once. Any failing check, the suite among them, gives exit 1 and writes no `trail/gate.md`, so a file read `failing on base too` fails the run as a file read `new` does. Nothing runs a failing file a second time at `HEAD`.
- **G2** (executed). The reader of the gate record reads a run block followed by prose lines as one block with no refusal, and refuses a run block that holds a key it does not know. This holds both at `5d3f91b57` and at `v0.44.1`, a release older than the `grew:` key. The probe `test_tmp_gate_prose.py` called `fields.read(text, fields.GATE)` on each text from a `git clone --no-local` of the repository checked out at each commit, run as `python3 -I test_tmp_gate_prose.py <clone>`. Prose below the block gave `blocks: 1 | refusals: []` at both commits. A block holding `once: ...` gave `blocks: 0` and a refusal at line 5 at both commits. A repository whose `hygiene.yml` pins an older release runs that older reader at its pull request.
- **G3** (read, `skills/code-review/scripts/chain_check.py`). The pull request check opens `trail/gate.md` through the same reader and judges only the newest run block's `run:` line.
- **G4** (executed, `git grep -n -F 'failing on base too' -- ':!agentory/threads'` at `5d3f91b57`). The texts that name the gate's words are `agents/crafter.md`, `docs/running/what-a-script-gates.md`, `skills/verify/orchestration.md`, `skills/verify/scripts/broad_gate.py` and `templates/setup/config.md`, and among the tests `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, `tests/skills/test_agentic_pytest_record.py` and `tests/skills/test_broad_gate.py`. *Scope* items 1 to 4 and the rule change on `docs/running/what-a-script-gates.md` cover each text. `git grep -n -F 'Three returns and stop'` printed `skills/verify/orchestration.md` alone. This listing finds the texts that name the words, and the proofer reads for a text that states the reading in other words.
- **G5** (read, `agents/inspector.md` *Order of work*, step 1). The inspector opens `trail/gate.md` first and reads its newest run. Step 2 reads the diff against the base. Both reads exist, and phase 2 adds no read of a new file.
- **G6** (read, `agentory/config.json`). The repository sets no `File length` key, so no limit binds the growth of `skills/verify/scripts/broad_gate.py` here (D8).
- **G7** (nobody's finding, from the issue's text; its author answers for it). In another repository that uses the plugin, the broad gate ran about sixteen times, about five minutes each. Close to half of the runs failed, almost every failure was one of a handful of existing timing-dependent cases, and each such case passed when run alone. D1 orders the second run at `HEAD` before the base run on this report: a failure that does not repeat costs one more run, the same as today's one base run.
- **G8** (read, `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md` `## Rule changes`). An unsettled design, merged before this one, changes the sentence of `docs/checks/the-pull-request-check.md` that states what `agentic gate --record` appends. The policy in force is that design's `to`, and this design's `from` on the same sentence quotes a part of it.
- **G9** (read, `skills/code-review/scripts/pr_body.py` and `templates/setup/hygiene.yml`). `agentic pr-body` copies the run blocks of `trail/gate.md` into the pull request body, and no line outside them. The installed workflow runs the pull request check from a clone of the plugin at the release its version line names, and the check's body arm compares the body with what that clone's `agentic pr-body` composes. So a body composed by a newer `agentic pr-body` that copied more lines would differ from what an older pinned check composes (D5).

## Scope

In:

1. `skills/verify/scripts/broad_gate.py`, and its module docstring. Where the record of the command's run at `HEAD` holds a failing file, the gate runs the command a second time at `HEAD`, unchanged, in the repository root, with the recorder loaded under a key of its own. It takes this run before any run at the base. Each failing file then reads the word that rows S1 to S6 of *User scenarios & acceptance* give it. The suite passes where the second run passes and its record shows each file the first run failed passing, as S5 reads a record (D2), and the gate runs the base only for the files S2, S3 and S5 send there. The failure form and the passing form name each file with its word (H1), and under `--record` a run that passes, and a run that fails, each write H2 into `trail/gate.md` for each file they read `failing in one run of two` (D10, *Scope* item 7).
2. `templates/setup/config.md` *The criterion for choosing a value*, rule 3: the account of the comparison, and of its cost, rewritten in place to the second run at `HEAD`, the new word and the base run that follows only for the files it names. The cost becomes up to two more runs of the whole command, and only where the suite fails.
3. `skills/verify/orchestration.md` *The broad gate*: the comparison paragraph, the bullet on `new`, a bullet for `failing in one run of two` (H1), and *Three returns and stop*, each rewritten in place to D7. Before it reads a failed run by its words, the orchestrator opens the output of the command's second run at `HEAD`, which the failure form names. Where that run failed on a part of the command that no file's word covers, such as a lint or a type check after the tests, the run is a failing check that names no file, and a failure the branch brought there is a return and a trip. Otherwise, a failed run whose files read only `failing in one run of two` or `failing on base too` sends nothing back and counts no trip, and the orchestrator runs the gate again with nothing else running. Where a second such run fails the same way, the suite does not hold on that machine under that command. That is the person's under rule 1 of *The criterion for choosing a value*, and the orchestrator ends the run there for the person. On every gate run that reads a file `failing in one run of two`, passing or failing, the orchestrator names the file in its report (D5).
4. `agents/crafter.md`, the paragraph opening **The broad gate is not yours, and its label is.**: at a file read `failing in one run of two` in a failure handed to it, the crafter does not chase the file.
5. `agents/inspector.md` *Order of work*: for each file a line H2 names anywhere in `trail/gate.md`, below a run block or from a failed run, the inspector reads whether the diff changes that file or the code its tests exercise. Where the diff does, the inspector writes H3.
6. `skills/verify/orchestration.md` *The broad gate*, *Three returns and stop*: an inspector's H3 is a return to the implement and review loop and counts as a trip, as a `new` file does.
7. A failed run's H2 (D10), delivered by phase 3: `skills/verify/scripts/broad_gate.py` writes the failed run's lines of H2 under `--record`; `templates/setup/config.md` *The criterion for choosing a value*, rule 3, and the module docstring say that a failed run writes those lines and no run block; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* has the orchestrator commit `trail/gate.md` after a failed run that changed it, which it learns from H4, before anything else is spawned, so that no later party's commit carries it; and *Scope* item 5's read reaches every such line.
Out:

- A run of one failing file alone at `HEAD`. The gate carries no model of the runner (Grounding, rule 3), and passing alone says nothing of order, shared state or load (D1).
- What a file read `failing on base too` does to the run. It still fails the run, as G1 reads, since a check that is red whatever the branch is the person's under rule 1 of *The criterion for choosing a value*. Nothing in the issue's *Done when* asks for a change there.
- A lock or a check that keeps other suites from running beside the gate. It would be a new mechanism, and the second run at `HEAD` already meets the load the first run met (D1).
- The policy documents under `docs/`. This work's subject is the gate, so the rules it changes stand in `## Rule changes` for the settle, as `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* states.
- The table of `skills/verify/orchestration.md` *Measure the run, and feed the flow log*. It counts the run blocks of `trail/gate.md`, and H2 adds none.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 A failure that does not repeat | Given the command's first run at `HEAD` fails file F, when its second run at `HEAD` passes by its record and its exit, and that record holds F passing with nothing left out, then the gate exits 0 with `BROAD GATE PASSED`, runs nothing at the base, names F with H1 in the passing form, and under `--record` writes the run block followed by H2 for F. The passing form's suite counts are the second run's | a case of the gate's test file over a fixture repository; phase 1's run on the real path |
| S2 A failure that repeats at `HEAD` and not at the base | Given F fails in both runs at `HEAD`, including a failure that shows only under the full run's order or load, when the base's record holds F with nothing of it failing, then F reads `new`, the gate exits 1 and appends no run block to `trail/gate.md` | a case of the gate's test file; phase 1's run on the real path |
| S3 A failure that repeats at `HEAD` and at the base | Given F fails in both runs at `HEAD` and the base's record holds F failing, then F reads `failing on base too` and the gate exits 1 | a case of the gate's test file |
| S4 Two runs that fail different files | Given the first run fails F alone and the second fails G alone, and each run's record holds the other file passing with nothing left out, then F and G each read `failing in one run of two`, nothing runs at the base, and the gate exits 1 because no run at `HEAD` passed. Under `--record` it appends no run block and appends the failed run's H2 line for F and for G | a case of the gate's test file |
| S5 A second run that cannot say the file passed | Given F failed in the first run, when the second run's record cannot show F passing (no pytest left a record, F was not collected and the command exited non-zero, a session stopped part-way, a red session left reports out of every list, or a line did not parse), then F goes to the base and reads `new`, `failing on base too` or `new?` exactly as it reads today, and the gate exits 1 and appends no run block to `trail/gate.md`, even where the second run exited 0. A file that failed in the second run alone is held to the same test against the first run's record | a case of the gate's test file |
| S6 Runs the comparison does not reach | Given the first run's record holds no failing file (a lint step failed, or a session stopped with no failing file), or no pytest of the first run left a record, then the gate runs nothing more and reads the run as it reads it today | the gate's existing cases, unchanged |
| S7 Interruption | Given the gate is stopped during the second run at `HEAD` or the run at the base, then it writes nothing to `trail/gate.md`, and the scratch worktree at the base is removed as today | a case of the gate's test file, or the existing case of the worktree's removal |
| S8 Concurrent load | Given other suites run on the machine while the gate runs, then each run at `HEAD` meets the load of its own moment. A file that fails in one of them reads S1 or S4, and one that fails in both reads S2 or S3. The orchestrator's instruction to run the gate with nothing else running stands | the cases of S1 to S4 |
| S9 A command that keeps state in the tree | Given the command keeps state in the working tree from one run to the next, as a pytest cache read by `--lf` or `--ff` does, then the second run reads that state as the command would on any later run. This is the command's own composition, which rule 3 of *The criterion for choosing a value* names as the repository's claim | the rule 3 text in `templates/setup/config.md`, read by the proofer |
| S10 Older builds | Given a `trail/gate.md` holding H2, when the pull request check of `v0.44.1` or of this commit reads it, then it reads one run block per run and refuses no line (G2) | a case that writes the record through the gate and reads it back through `lib/fields.py`; G2 |
| S11 The inspector's read | Given `trail/gate.md` names F with H2, below a run block or from a failed run, when the diff changes F or the code F's tests exercise, then the inspector writes H3. Where the diff reaches neither, H2 is no reason to withhold | phase 2's run on the real path, which the orchestrator takes |
| S12 No trip for a failure that does not repeat | Given a gate run that failed with every file reading `failing in one run of two` or `failing on base too`, and whose second run at `HEAD` failed on no part of the command outside what those words cover, then the orchestrator sends nothing back to the implement and review loop and counts no trip. A `new` file, H3, and a failure the branch brought in a part of the command that no file's word covers, such as a lint or a type check after the tests that fails the second run, are each a return and a trip | a case reading `skills/verify/orchestration.md` in the tree |
| S13 A mixed failure | Given the first run fails F and N, the second fails N alone, and the base passes N, then F reads `failing in one run of two` and N reads `new`, and the gate exits 1, under `--record` appending the failed run's H2 line for F. The crafter repairs N and does not chase F | a case of the gate's test file; a case reading `agents/crafter.md` in the tree |
| S14 A failed run, then a run that passes | Given a gate run under `--record` failed with F read `failing in one run of two`, when the next gate run at the same or a later `HEAD` passes, then `trail/gate.md` holds F's failed-run line above the passing run's block, the pull request check reads that block as the newest run and refuses no line, and the inspector reads F against the diff as S11 reads it. A failed run's lines in a file that holds no run block yet leave the check's refusal of a file with no run block as it stands | a case of the gate's test file over two runs; phase 3's run on the real path |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The word `failing in one run of two`, spelt exactly so. In the failure form it stands as the word of a failing file's row, in the row's shape today: two spaces, the path, two spaces, the word. In the passing form each such file stands on a line of its own that holds its path and the word | the orchestrator by `skills/verify/orchestration.md` *The broad gate*; the crafter by `agents/crafter.md`; the person reading the gate's output |
| H2 | In `trail/gate.md` under `--record`, one line for each file a run reads `failing in one run of two`, with the path as the record names it, from the repository root with `/`. On a run that passed on its second run at `HEAD`, each line is `` `<path>` failing in one run of two `` and stands directly below the run block the run appends; where the last block already names the same run, the gate appends nothing, as today. On a run that failed, the gate appends no run block, and appends at the end of the file, which it makes with its usual heading where none stands, one line for each such file: `` `<path>` failing in one run of two, in a failed run at <tree> against <base commit> ``, the two commits as the run block's `run:` line spells them (D10). Every such line stands outside every block, and no run block holds a new key (D4) | the inspector, which reads every such line of the file, by `agents/inspector.md` *Order of work* (phases 2 and 3); the person, in the record the pull request commits. `agentic pr-body` copies the run blocks alone and leaves these lines out of the body (G9), and no script decides on them |
| H3 | The inspector's verdict over such a file is `Verdict: withheld reason: <reason>`, where the reason names the file's path and the word `failing in one run of two` and says the diff reaches it | the orchestrator by `skills/verify/orchestration.md` *The broad gate*, *Three returns and stop* (*Scope* item 6) |
| H4 | Where a run under `--record` failed and wrote H2's failed-run lines, and git still sees `trail/gate.md` uncommitted when the run ends, the failure form's last line is `agentic gate: this failed run's files of one run of two are written to <path> and not committed; commit it before you spawn anything or run the gate again`, with `<path>` the record's path. A run that wrote no such line, or whose record git sees committed, prints no such line. The passing form keeps its own line on an uncommitted `trail/gate.md`, as today | the orchestrator by `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, which cites the line, and commits the record at it (D10) |

## Rule changes

- change
  file: docs/running/the-broad-gate.md
  section: One act, one owner, and the owner is the orchestrator
  from: Where any session at `HEAD` reads either way, the run fails and writes no `trail/gate.md`.
  to: Where any session of the command's run at `HEAD` reads either way, the run fails and appends no run block to `trail/gate.md`, unless that run's record holds a failing file and the command's second run at `HEAD`, which the gate takes for that reason, passes by the same reading and by its exit, and its record shows each file the first run failed passing (*What the gate runs*).
- add
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  to: **A file that fails at `HEAD` is run again at `HEAD`, in the whole
    command, before anything is compared with the base.** The run at the
    base and the run at `HEAD` meet different load on the machine, so a
    comparison with the base alone would send the work back for a failure
    that the tree does not give again. Only a failure that repeats at
    `HEAD` is compared with the base, and the base still tells a failure
    it already had from one the branch brought.
    `templates/setup/config.md` *The criterion for choosing a value*, rule
    3, is the one home of the rest: why the second run is the whole
    command, which word each file reads, when the suite passes on that run,
    and what the runs cost.
    check: tests/skills/test_broad_gate.py
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: none; `new`, `failing on base too` and `new?` are reported and the orchestrator acts
  to: none; `new`, `failing on base too`, `failing in one run of two` and `new?` are reported and the orchestrator acts; whether the diff reaches a file read `failing in one run of two`: the inspector
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: below the block of every earlier run, and appends nothing where the last block names the same run.
  to: below the block of every earlier run, and appends nothing where the last block names the same run. Where the run passed on the command's second run at `HEAD`, the gate also appends one line directly below that block for each file the first run failed, which names the file in backticks and the word `failing in one run of two`. A run that fails appends no block, and appends at the end of the file one such line for each file it read `failing in one run of two`, which also names the failed run's tree and base. Those lines stand outside every block, so the check reads them as prose and decides nothing on them, and a file that holds such lines and no run block is refused as one with no run block.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence that *Three returns and stop* counts every trip through the gate | `skills/verify/orchestration.md` *The broad gate* | The same paragraph, rewritten by *Scope* items 3 and 6 to count the returns a `new` file, H3, or a failure the branch brought in a part of the command that no file's word covers sends to the loop. A failed run that sends nothing back counted as a trip, so an unrelated timing test could stop a run that broke nothing, the cost the issue reports |
| The statement that the gate runs its whole command once more at the base for every failing file | `skills/verify/orchestration.md` *The broad gate*; `skills/verify/scripts/broad_gate.py`, module docstring | The same places, rewritten by *Scope* item 1 and item 3 to the second run at `HEAD`, followed by the base run only for the files S2, S3 and S5 send there |
| The sentence that the cost is one more run of the whole command, and only when the suite fails | `templates/setup/config.md` *The criterion for choosing a value*, rule 3 | The same row, rewritten by *Scope* item 2 to up to two more runs |

The work adds mechanisms: the second run at `HEAD`, the word of H1, the lines of H2 and the inspector's read of them. No existing mechanism can go in return.

- The run at the base is still the only reading that tells a failure the base already had from one the branch brought, which S3 needs. Where the suite passes on the second run at `HEAD`, the base run is no longer taken. On G7's report, that is where most failing runs end.
- The recorder is what both runs at `HEAD` are read from. Without it, neither run could say which file failed.
- The `new?` reasons still name every case in which a run cannot say a file passed, and S5 sends those cases to the base as today.

The second run costs one more run of the whole command where a suite fails, and nothing where it passes. The inspector's read costs one reading of the lines H2 writes, which a run writes only where a file failed once.

Framed 2026-12-01 by framer, before the build.
