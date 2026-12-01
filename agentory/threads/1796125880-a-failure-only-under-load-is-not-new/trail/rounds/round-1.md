# Review round 1: 1796125880-a-failure-only-under-load-is-not-new

```iadd
target: 82fbbc935 against 95795b2a8
```

The round read the branch at `82fbbc935` against `origin/release/next` at `95795b2a8`, in a `git clone --no-local` under the round's scratch directory. It is the first round, so no earlier round's coordinate is carried. One fact is carried from the frame rather than re-established: G2's reading of `v0.44.1`'s reader, which the framer executed. This round read a record holding H2's lines through the released 0.45.0 `lib/fields.py` and found two blocks and no refusal, which agrees with G2 (*Probes*).

## Findings

### 1. A second run at `HEAD` that fails on a part of the command after the tests reads, under *Three returns and stop*, as a run that sends nothing back

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/orchestration.md:132-145`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/changelog.md:3`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/changelog.md:10`
evidence: executed `bin/test tests/skills/test_tmp_second_run_other_part.py -q -p no:xdist` in the clone at `82fbbc935` (the probe of *Probes*), and `git grep -n -F 'read only `failing in one run of two`' 82fbbc935`; read `skills/verify/scripts/broad_gate.py:2238-2254`, `skills/verify/scripts/broad_gate.py:1934-1941`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/plan.md:27`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/plan.md:42`
```

Why it matters: the orchestrator acts on *Three returns and stop*, and on this run it sends a breakage the branch made to the person as a suite that does not hold on the machine.

The gate fails the run where the second run at `HEAD` fails by its exit (`broad_gate.py:2250-2254`, `passed_again` needs `not ran.failed`). That is right, and the frame's rejected row under D2 names the reason: in `pytest; mypy .` the exit cannot be split between the parts (`frame/plan.md:27`). But no file word reports such a failure. The probe ran the gate over a fixture whose `Broad gate` value is the suite row joined by `&&`, and in a second case by `;`, to a part that exits 1 wherever a file `lint_bad` stands in the working tree. That part stands for a lint or a type check the branch broke. A test fails in the first pytest session alone. In both cases the gate exited 1, took no base run, and its failure form listed one file, `tests/test_once.py  failing in one run of two`. The only sign of the other failure was the line `the command's second run here: exit 1, 2 passed; full output: <keep>/suite-again.txt`.

`skills/verify/orchestration.md:137-145` then tells the orchestrator that "A failed run whose files read only `failing in one run of two` or `failing on base too` shows no breakage the narrow scope missed, so it sends nothing back and counts no trip". It runs the gate again. On G7's report the test fails in close to half the runs. So the next run fails the same way about half the time, and the paragraph then has the orchestrator name the files to the person as a suite that "does not hold on this machine". The lint failure the branch brought is never sent back to the implement and review loop. The old gate stood no better here, since `&&` hid the later part behind the `new` file. But a failure that `;` exposed in the first run is now covered by a word that says nothing about it.

`git grep -n -F 'read only `failing in one run of two`' 82fbbc935` printed `skills/verify/orchestration.md:138`, `changelog.md:3`, `changelog.md:10`, `frame/design.md:34` (*Scope* item 3) and `frame/plan.md:42` (D7). S12 (`frame/design.md:62`) states the same rule in other words ("with every file reading"). A search on these words is a sample, and a statement in other words can escape it. The snippet below covers `skills/verify/orchestration.md`. The fix pass owes the two `changelog.md` sentences the same condition. D7, *Scope* item 3 and S12 are the framer's to fold (`skills/implement/fold-and-reframe.md`), since the build holds D7 as written and the gap is in what D7 covers.

```markdown
**Three returns and stop.** This counts the returns the broad gate's
reading sends to the implement and review loop, not the review chain's
rounds. A `new` file of a failed gate run is a return and a trip, and so
is the inspector's `withheld` over a file a passing run read `failing in
one run of two`, where the diff reaches that file or the code its tests
exercise (`agents/inspector.md` *Order of work*, step 3). Before it reads
a failed run by its words, the orchestrator opens the output of the
command's second run here, which the failure form's last suite line names
with that run's exit. Where that run failed on a part of the command that
no file's word covers, such as a lint or a type check after the tests, the
run is read as a failing check that names no file, and a failure the
branch brought there is a return and a trip. Otherwise, a failed run
whose files read only `failing in one run of two` or `failing on base too`
shows no breakage the narrow scope missed, so it sends nothing back and
counts no trip: the orchestrator runs the gate again with nothing else
running. Where that run fails the same way, the suite does not hold on this
machine under the repository's own command, which is the person's under
rule 1 of `templates/setup/config.md` *The criterion for choosing a value*,
and the orchestrator names the files in its report to the person rather
than run the gate a third time. A fourth trip is not another bug; it means the
narrow scope is missing a class of breakage, which is an architecture
question for the user, the same reading as the three-fix rule of
`skills/implement/SKILL.md` *2. Implement test-first, and let each rule
name its test*.
```

```iadd
verdict: fixed 38d87d541
location: `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`
answer: Built to D7 and *Scope* item 3 as the framer folded them at `2380e3480`. `skills/verify/orchestration.md` *Three returns and stop* now has the orchestrator open the output of the command's second run at `HEAD` before it reads a failed run by its words; where that run failed on a part of the command no file's word covers, such as a lint or a type check after the tests, the run is read as a failing check that names no file, and a failure the branch brought there is a return and a trip; the sentence on a failed run whose files read only `failing in one run of two` or `failing on base too` now opens with "Otherwise". The paste-ready text was read against D7 and applied with two changes in the pass's own words: "the command's second run here" became "at `HEAD`", as D7 and *Scope* item 3 say it, and "which the failure form's last suite line names" became "where the failure form names it with that run's exit on the line `skills/verify/scripts/broad_gate.py#AGAIN_LINE` gives", so the sentence holds where the gate took no second run and points at the constant that prints the line. The two sentences of `changelog.md` the finding locates, line 3 and the second process row at line 10, carry the same condition, and the row's `Why` cell says the file words name test files alone. The fix adds a condition and replaces no mechanism, so no list of what a replaced unit handled is owed. `test_a_failure_that_sends_nothing_back_counts_no_trip` (S12) gains one assertion, which is why this block names the test file: the paragraph names `skills/verify/scripts/broad_gate.py#AGAIN_LINE`. It was seen red against the paragraph at `2380e3480` at "does not send the orchestrator to the second run's output". `agentic mutate` at `38d87d541` broke the unit twice, by cutting the new sentences and by replacing the coordinate with "the gate's", and both runs were red at that line, so no mutant survived. The finding's search `git grep -n -F 'read only `failing in one run of two`' HEAD`, run again at `38d87d541`, prints `changelog.md:3` and `:10`, which now carry the condition; `frame/design.md:34` and `frame/plan.md:42`, *Scope* item 3 and D7, which the fold rewrote; and `frame/plan.md:78` with its quote at `pr.md:8`, the prompt-budget row, which speaks of the run *Three returns and stop* now reaches only through its "Otherwise" and stands. The new sentence in `skills/verify/orchestration.md` wraps across lines 144 and 145, so the search no longer prints it; that is the line wrap, not a missing statement. The narrow set at `38d87d541`: `bin/test` over the changed test file and the files that read `skills/verify/orchestration.md` gave 1037 passed, `bin/test tests/text tests/behaviour tests/github/test_publish_release_note.py -q` gave 1070 passed and 11 skipped, and ruff check and format on the test file exit 0. The fix changes no path a run on the real path covers.
```

### 2. `pr.md` states none of what `CONTRIBUTING.md` asks the pull request of a gate change to state

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/pr.md:1-7`
evidence: executed `bin/agentic pr-body agentory/threads/1796125880-a-failure-only-under-load-is-not-new --body <scratch>/body.md --base 95795b2a8` (exit 0) and `grep -n -i -E 'prompt budget|failure direction|allows more|blocks? more|## Removes|What it reads|No existing mechanism' <scratch>/body.md` (no line printed); read `CONTRIBUTING.md:369-414`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/plan.md:26`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/design.md:121`, `skills/code-review/scripts/pr_body.py:17-29`
```

Why it matters: the orchestrator opens the pull request with this body, and the person reviewing it reads the body for what `CONTRIBUTING.md` *What a change to a gate must carry* makes a gate change state. `agentic gate` decides whether a run goes ahead. The frame names this change a gate change (`frame/design.md` *Grounding*, the `CONTRIBUTING.md` row) and states that it allows more than the gate allows today (D2).

`CONTRIBUTING.md:379-414` asks the pull request to state four things the body here does not: the failure direction, the prompt budget, what the change removes, and what it reads. `pr.md` quotes the title's prefix, its grounds, and one out-of-scope item. The part `agentic pr-body` writes below the heading copies the changelog fragment, `## Phases`, the phase records' paths, the round and gate blocks, `gaps.md` and `frame/questions.md` (`pr_body.py:17-29`). It copies no row of *Alternatives considered* and no `## Removes`. So the composed body holds none of the four. Platform honesty alone reaches the body, through the `gaps.md` row on Linux and Windows. The failure direction stands at `frame/plan.md:26` and what the change removes at `frame/design.md:121`. No record sentence states the prompt budget or what the gate reads and names as not read. The orchestrator writes one row of `frame/plan.md` *Judgments of the run* for them before it quotes it, as it wrote the prefix row.

```markdown
Closes #1716

- "Which prefix the pull request's title takes: `fix:`" (`frame/plan.md` *Judgments of the run*)
- "the gate read a failure the change did not cause as the change's own and sent the work back for it; the change corrects that verdict and adds no command" (`frame/plan.md` *Judgments of the run*)
- "This allows more than today's gate: a change that makes a test fail only some of the time can pass. That is the failure direction `CONTRIBUTING.md` *What a change to a gate must carry* asks for, and D6 reads it" (`frame/plan.md` *Alternatives considered*, D2)
- "The work adds mechanisms: the second run at `HEAD`, the word of H1, the lines of H2 and the inspector's read of them. No existing mechanism can go in return." (`frame/design.md` *Removes*)
- "<the sentence of the new *Judgments of the run* row: the prompt budget, which is no question put to a person; and what the gate reads, which is its own recorder's record of each run through `read_record`, the count it names of record lines that did not parse, and the lines H2 writes, which no script reads and the inspector judges at `agents/inspector.md` *Order of work*, step 3>" (`frame/plan.md` *Judgments of the run*)
- "What a file read `failing on base too` does to the run." (`frame/design.md` *Scope*)

(the attribution line of `pr.md:7`, unchanged)
```

The fifth bullet's sentence does not exist yet. The orchestrator writes the row first, then quotes it word for word, since `agentic pr-body` refuses a quote whose words do not stand in the file the quote names. The snippet's last line stands for the attribution line of `pr.md:7`, which opens with the mark U+1F916, and the fix keeps that line as it stands.

```iadd
verdict: fixed b1aedde65
location: `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/pr.md`
answer: The orchestrator repaired it in `b1aedde65`, which added a row to `frame/plan.md` *Judgments of the run* for the prompt budget and for what the gate reads, and added four bullets to `pr.md`: D2's sentence on the failure direction, the `## Removes` sentence that no existing mechanism can go in return, and the new row's judgment and grounds. The attribution line stands as it was. This pass made no commit for the finding. It read `git diff 82fbbc935 b1aedde65 -- <item>/pr.md`, and `bin/agentic pr-body agentory/threads/1796125880-a-failure-only-under-load-is-not-new --body <scratch>/body.md --base 95795b2a8` exited 0 at `38d87d541`. Its body holds the four statements at lines 5 to 8, which `grep -n -i -E 'prompt budget|failure direction|No existing mechanism|recorder'` printed.
```

### 3. The `add` of `## Rule changes` repeats a sentence `templates/setup/config.md` rule 3 keeps after the settle

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/design.md:83-101`, `templates/setup/config.md:395`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 95795b2a8 --root <the branch worktree> --worktree` and `git grep -n -i -F 'whose result turns on timing or load can fail in one run and pass in the next' 82fbbc935`; read `templates/setup/config.md:395`, `docs/running/the-broad-gate.md:66`
```

Why it matters: the settle writes this `to` into `docs/running/the-broad-gate.md` *What the gate runs*. After that, the same reason stands in two files, and the next change to it has to find both. The check printed:

> agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/design.md:83  this `to` repeats a passage of `templates/setup/config.md`: 4 of its runs of 15 words stand there, one of them "a test whose result turns on timing or load can fail in one run and"

The repeated passage is the sentence "a test whose result turns on timing or load can fail in one run and pass in the next". The `git grep` above printed only `templates/setup/config.md:395`, because the `to` wraps the sentence across lines. In other words, the reason that one file passing alone is no evidence is stated twice too. The `to` says "a file can pass alone and still fail under the order, the shared state or the load the change brought". Rule 3 says "a file that passes alone can still fail under the order, the shared state or the load the whole command brings". The `to` already sends the reader to rule 3 for "what each word means and what the runs cost". The reason the gate takes the second run is the policy's. So the fix keeps the reason in the `to` and has rule 3 cite the section, which already stands in `docs/running/the-broad-gate.md:66`. In `templates/setup/config.md:395`, replace this passage:

```text
reads `failing in one run of two` and goes no further: a test whose result turns on timing or load can fail in one run and pass in the next. The second run is the whole command and never one file, because a file that passes alone can still fail under the order, the shared state or the load the whole command brings. The suite passes
```

with:

```text
reads `failing in one run of two` and goes no further. Why the gate takes the second run, and why it is the whole command and never one file, is `docs/running/the-broad-gate.md` *What the gate runs*. The suite passes
```

The fix pass runs the check again over the `to`. Where a run of 15 words still stands in rule 3, it names that run in its close.

```iadd
verdict: fixed 2380e3480
location: `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/design.md`
answer: The framer's fold at `2380e3480` repaired it by rewriting the `add`'s `to`, and chose D9 of `frame/plan.md` *Alternatives considered*: the reasons for the second run at `HEAD` stay in `templates/setup/config.md` rule 3, the `to` states the rule on its own ground and cites rule 3 for the rest, and the finding's rejected alternative stands as the row under D9. So this pass did not apply the paste-ready text to `templates/setup/config.md`, as the orchestrator's row for `round-1#3` and its prompt to this pass ask. The `to` no longer holds the sentence on a test whose result turns on timing or load, or the reason a file passing alone is no evidence. `python3 skills/code-review/scripts/chain_check.py --baseline 95795b2a8 --root /Users/yc/Documents/GitHub/AgenticSeal --worktree`, run at `38d87d541`, exited 0 and printed no line naming `frame/design.md`. The repeat notice is gone. It printed the three open findings of this record, since no close block stood when it ran, and that git carries no `trail/gate.md` and no `inspection.md` yet.
```

## Confirmations

What matched: *Scope* item 1 and S1 to S5, S13. `broad_gate.py:2238-2254` runs the command a second time at `HEAD`, unchanged, under a fresh key (`record_key`, `broad_gate.py:1016-1022`), before the chain and mode arms and before any base run. `words_of_two_runs` (`broad_gate.py:1427-1451`) reads `failing in one run of two` only where `base_word` gives the other run `new`. The failure loop (`broad_gate.py:2305-2318`) sends the base only the files whose word is None. `passed_again` needs the second run to pass by its exit and its record, and needs every first-run file to read `failing in one run of two`, as the fold at `1e2a96c62` decided. Read, and executed through `bin/test tests/skills/test_broad_gate.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py -q` (244 passed, 1 skipped).

What matched: the build's `seen red` claim for `Test_gate::test_refuses_a_second_run_that_exits_0_and_cannot_show_the_file_passing` (`trail/phases/phase-1.md:44`). With the `all(...)` of `passed_again` replaced by `True`, the case failed at `assert 0 == 1` and the other one-of-two cases stayed green (*Probes*). Executed.

What matched: H1, H2 and D4. `once_rows` (`broad_gate.py:1972-1977`) writes the failure form's row shape, and `once_line` and `write_gate_file` (`broad_gate.py:1576-1621`) write the lines below the run block, outside every block, with nothing appended where the last block names the same run. The panel takes the second run's counts where the suite passed on it (`broad_gate.py:2362`). Read, and held by `Test_write_gate_file::test_accepts_a_line_per_file_of_one_run_of_two_below_the_run_block` and `Test_gate::test_accepts_a_file_that_fails_in_one_run_of_two`, both green in the run above.

What matched: *Scope* items 2 to 6 and `## Removes`. `templates/setup/config.md:395` states the second run, the word, the base run for the other files alone, the cost of up to two more runs, and S9's working-tree state. `skills/verify/orchestration.md:62-95` and `:132-145` hold the comparison paragraph, the `new` bullet, the new bullet, and the rewritten *Three returns and stop*. `agents/crafter.md:134-139` and `agents/inspector.md:93-110` hold the crafter's and the inspector's parts. Each of the three `## Removes` rows is gone from its coordinate. Read.

What matched: the texts that state the gate's reading, at `82fbbc935`. `git grep -n -i -E` over the old reading's phrasings ("once more at the base", "one more run", "trips through the gate", "fails the suite whatever", and others), with `agentory/threads`, the gate and its test file left out, printed no stale statement outside `docs/`, which the settle writes. `skills/code-review/gate-to-pull-request.md:146-161` sends the reader to `skills/verify/orchestration.md` *The broad gate* for what each word means and does, and states no reading of its own. A search of `evals/` on the gate's words printed no scenario that states one. This list is a sample under contract rule 12. Executed.

What matched: the two sentences the build left standing, judged as the prompt asked. `templates/setup/config.md:382` says a red session fails the suite "unless the command's second run passes", and cites rule 3 below, which states the full condition. A reader writing the command does nothing differently for the shorter clause, so no finding. The comment at `skills/verify/scripts/broad_gate.py:1178-1179` cites `gate` for the same condition, and its readers are those who edit the code. Read.

What matched: the run's records a later step acts on. `routing.md`, `frame/questions.md` (no row open), `gaps.md` `## Not verified` (each row names the orchestrator, and the suite is labelled for the orchestrator's broad run as rule 2 asks), `changelog.md` apart from finding 1, and the quotes of `pr.md`, each of which stands in its record. The settle reads the three `from` lines of `## Rule changes` from `docs/running/the-broad-gate.md:55-57`, `docs/running/what-a-script-gates.md:93` and `docs/checks/the-pull-request-check.md:57`. Read.

The test modules that read the changed documents ran green: `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_broad_gate_rule.py tests/behaviour/test_docs_line_wrap.py tests/text/test_a_document_has_room_for_the_next_fold.py tests/text/test_the_rules_have_one_owner.py tests/skills/test_agentic_pytest_record.py -q` gave 190 passed. The phase records do not label phase 1's *Verified by* runs of `bin/test tests/text tests/behaviour -q` and the ruff checks. This round did not take them, and the orchestrator's broad run covers them.

## Not judged

| What | Location | Who answers |
|---|---|---|
| phase 1's new cases of `tests/skills/test_broad_gate.py` under Linux and under `cmd.exe` on Windows; this round ran them on macOS alone | `tests/skills/test_broad_gate.py:1905-1925` and the `Test_gate` cases of #1716 | the orchestrator, by the pull request's `tests` workflow legs (`gaps.md` `## Not verified`) |
| whether the inspector reads the diff rightly for a file `failing in one run of two` (S11) | `agents/inspector.md:97-110` | the orchestrator, by the inspector's eval cases and phase 2's run on the real path (`gaps.md` `## Not verified`) |
| the crafter's eval cases after the change to `agents/crafter.md` | `agents/crafter.md:134-139` | the orchestrator (`gaps.md` `## Not verified`) |
| the full suite, the repository-wide lint and the format check | the tree at the target | the orchestrator, by its broad run once the rounds settle |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_second_run_other_part.py -q -p no:xdist`, a probe in the clone that imports the gate's test fixtures and runs `gate.gate` over a fixture whose `Broad gate` value is the suite row joined by `&&`, and in a second case by `;`, to a part that exits 1 where `lint_bad` stands, with `tests/test_once.py` failing in the first pytest session alone | both cases: exit 1, no `suite-at-base.txt`, the one file read `tests/test_once.py  failing in one run of two`, and the last suite line `the command's second run here: exit 1, 2 passed; full output: <keep>/suite-again.txt` |
| in the clone, `passed_again`'s `all(words[path] == ONE_OF_TWO for path in head.failing)` replaced by `True` through the `Edit` tool, then `bin/test tests/skills/test_broad_gate.py -q -p no:xdist -k "exits_0_and_cannot_show or one_run_of_two or both_runs_fail or different_files"`, then the line restored | 1 failed, 6 passed: `test_refuses_a_second_run_that_exits_0_and_cannot_show_the_file_passing` at `assert 0 == 1`; `git status` after the restore showed only the probe file |
| `python3 -I` loading the released 0.45.0 `lib/fields.py` and calling `read(text, GATE)` over a record of two run blocks with two H2 lines between them, one naming a path that holds a backtick as a JSON string | `2 []`, with the `run:` values of both blocks |
