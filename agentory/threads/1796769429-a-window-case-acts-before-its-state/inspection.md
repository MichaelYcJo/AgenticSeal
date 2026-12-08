# Inspection: 1796769429-a-window-case-acts-before-its-state

The inspector audited `cb2e2f285` against `release/next`, which resolves through `release/next@{upstream}` to `6b7947e95`. `trail/gate.md` names its newest run at `9d8fd97a8`. `git log --ignore-submodules=none --no-merges --name-only 9d8fd97a8..HEAD ^6b7947e95` lists two commits after it, `441c4a7cc` and `cb2e2f285`, and they touch `trail/gate.md` and `gaps.md` of this work item alone, so the broad run stands at HEAD. `trail/gate.md` holds no line naming a file `failing in one run of two`. The issue was read with `gh issue view 1862 --json title,body,comments,state`, which printed the body and no comment.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| Three of the four new cases were red against the code before the change | `trail/phases/phase-1.md:15` | In a `git clone --no-local` at `6b7947e95` in the inspector's scratch, with HEAD's test file written in: `.venv/bin/python -m pytest tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k window_case` | holds, executed: 3 failed, 1 passed. The two cases that read `skills/code-review/when-a-case-acts.md` fail on its absence, and `test_each_reader_of_a_window_case_names_the_file_and_the_condition` fails on step 4 of the proofer. `test_the_three_readings_of_a_window_case_have_one_home` passes, as a case that asserts an absence does |
| S6's case was shown red with a reading added to a definition, its guard removed | `trail/phases/phase-1.md:28` | The same clone at `cb2e2f285`, with "an act sent before the state it assumes is reached among them" added to step 4 of `agents/proofer.md`, the same pytest line | holds, executed: only `test_the_three_readings_of_a_window_case_have_one_home` fails, on "states a reading of the file ...: 'before the state it assumes is reached'", which is the guard |
| The pin of the issue's "still" instance goes red without it | `trail/rounds/round-1.md:44` (close of finding 1) | The same clone at `cb2e2f285`, "enabled it and let it stand still" cut to "enabled it" in the file, the same pytest line | holds, executed: `test_the_file_of_a_window_case_names_the_three_readings_and_the_cause` fails at the assertion "the first reading does not name a control that is drawn and enabled but still moving" |
| S5's `withheld` sentence is pinned | `trail/phases/phase-1.md:27` | The same run, with "and says a verifying round reads the pass" cut from step 4 of `agents/inspector.md` | holds, executed: `test_each_reader_of_a_window_case_names_the_file_and_the_condition` fails at "the inspector's step does not say what a case acting early gives" |
| The narrow run over the changed texts passes | `trail/rounds/round-2.md:48` | `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_record_is_written_in_words.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` at `cb2e2f285` | holds, executed: 109 passed, 1 warning, exit 0 |
| The changed test file passes ruff | `trail/rounds/round-1.md:73` | `uvx ruff check` and `uvx ruff format --check` on `tests/text/test_a_moved_rule_leaves_its_definition.py` | holds, executed: exit 0 and exit 0 |
| The chain owes no confirmation of a close | `agents/inspector.md` step 4 | `python3 skills/code-review/scripts/chain_check.py --baseline 6b7947e95 --root <worktree> --inspecting` | holds, executed: exit 0, no finding named as owing confirmation; the inspection arm prints that no `inspection.md` stands yet |
| The broad run passed at `9d8fd97a8` with the counts `gaps.md` row 1 quotes | `gaps.md:7` | read the gate's log in the work item's scratch | holds, read: `BROAD GATE PASSED ... @ 9d8fd97a8 against origin/release/next @ 6b7947e95`, `suite ✓ 7287 passed · 22 skipped`, `chain ✓ exit 0` |
| The file is guidance with its reason and names no list of the calls a harness spells a wait or a press with (issue, second *Done when* item) | `gaps.md:9` | read `skills/code-review/when-a-case-acts.md` whole at `cb2e2f285` | holds, read: it names the class by its cause (`:14-21`), gives each of the three forms its reason (`:31-32`, `:36-38`, `:42-44`), sends a form outside the three back to the cause (`:23-25`), and names no harness call. "Five seconds" at `:34` is an example of a deadline |
| Each instance the issue's first *Done when* item names stands in the file | issue #1862, first *Done when* item; `frame/design.md:52` | read the file at `cb2e2f285` | holds, read: drawn, enabled and still, and a chain rested (`:27-30`); a deadline shorter than the harness's bound and a span of time (`:33-35`); git, a file and a socket (`:39-41`) |
| `## Rule changes` has a `from` line that stands in the policy root | `frame/design.md:65-70` | `grep -n merge-round.md docs/layout/the-record-layout.md` | holds, executed: `:57` reads the `from` line whole, and the file does not yet list `skills/code-review/when-a-case-acts.md` |
| `## Removes` is `nothing` | `frame/design.md:74` | read | nothing to confirm; `changelog.md` names no removal |
| The `gaps.md` row of `## Rule changes` is closed | `gaps.md:8` | read against `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* and `skills/implement/SKILL.md` *The second cell of a closed row names exactly what closed the item* | does not hold. The phase's *Verified by* cell gives the promise to a later act, the settle after the release, taken by the settling session. The order inside a ticket says the orchestrator closes none of such a row, which stays open naming that act and party. `758649401` closed it, and its second cell claims a part the round did not show: at HEAD `docs/layout/the-record-layout.md:57` still lists no new file |
| The `gaps.md` row of the second *Done when* item is closed by the verifying round | `gaps.md:9` | read against `trail/rounds/round-2.md:42` | does not hold as written. The cell says the verifying round confirmed "no list of spellings" for the file. Round 2's *Not judged* says it read only the fixed lines for that, and left the whole-file reading to the inspector. The cell also keeps the inspector as answerer beside the word `closed`. Round 1's *Confirmations* (`trail/rounds/round-1.md:88`) read the whole file for it at `d444fe807`, and round 2 read the fix, so the item is covered by the rounds. The cell names the wrong reader |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | A file of `skills/code-review/` holds the reading of a case that drives a window or a process it does not own: its cause, three forms with a reason each, and no list of spellings. Step 4 of the proofer opens it where the diff holds such a case. Step 4 of the inspector opens it where a fix no round read adds or changes one, and a case acting early is a `withheld` reason sending the pass to a verifying round | the issue's two *Done when* items; the diff; H1 and A17 agree with each other and with the three sentences at HEAD | none in the code. `frame/plan.md` *Phases* gives the `## Rule changes` operation to the settle, while `gaps.md:8` closes its row |
| the build | `trail/phases/phase-1.md` builds *Scope* items 1 to 4 at `5c5bec350`, with four cases each shown red; the fix pass `daeb047f8` restores "still" and the third reading's reason | the diff; the re-runs above; the frame | none |
| the last round | `trail/rounds/round-2.md` confirms both closes of round 1 and leaves the whole-file reading of the second *Done when* item to the inspector | the fix diff; the file at HEAD | `gaps.md:9`, which credits round 2 with that whole-file reading |
| the changelog | `changelog.md` says what each step 4 now opens, the three forms, the sentence on a pass at full speed, and that a case under `straight to the PR` is read by no party for this class; its process row names the two steps | the diff, the design and the issue | none |
| the orchestrator's records after the last round | `758649401` closes three rows of `gaps.md`, `9d8fd97a8` writes the prefix row `fix:`, `441c4a7cc` records the gate, `cb2e2f285` closes the gate row. `routing.md` *Why this way* gives grounds that match the diff: text in two definitions, the file they send a reader to, and cases | the gate record, the gate log, the diff | the two `gaps.md` rows above: `:8` against `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* and the tree, `:9` against `trail/rounds/round-2.md:42` |

`routing.md` answers `Implementation` with `crafter`, and the one phase whose Status cell holds a commit has `trail/phases/phase-1.md`. `gaps.md:10` is closed on the ground that the frame owes no spawn on such a diff (`frame/plan.md` A13), which its cell says plainly, so it gives no reason here. `agentory/parity.json` is not in git, so no parity comparison is owed.

```iadd
target: cb2e2f285 against 6b7947e95
Verdict: withheld reason: the orchestrator's records disagree with the rules and the tree in gaps.md. Row gaps.md:8, the operation of frame/design.md ## Rule changes, is closed by 758649401, while the phase's Verified by cell gives that promise to the settle after the release, taken by the settling session, and skills/implement/orchestration.md *Orchestrator: the order inside a ticket* has the orchestrator close none of such a row; at HEAD docs/layout/the-record-layout.md:57 still does not list the new file. Reopen the row with its Item saying the settle first applies the operation and its Who must answer naming the settle and the settling session. Row gaps.md:9 credits the verifying round with the whole-file reading of "no list of spellings", which trail/rounds/round-2.md:42 leaves to the inspector, and keeps the inspector beside the word closed; its cell should name round 1's Confirmations at trail/rounds/round-1.md:88 for the whole file and round 2 for the fix.
```

## Re-run at `1de7533ca`

Two commits follow the block above. `23da56947` commits this file. `1de7533ca` rewrites rows 8 and 9 of `gaps.md`. Both touch only the work item's records, so this run re-reads those two rows and the records that state the same facts. It carries the rest of the run above, because no commit since `cb2e2f285` touched the code or the claims it re-ran. The newest broad run is still `9d8fd97a8`. `git log --ignore-submodules=none --no-merges --name-only 9d8fd97a8..HEAD ^6b7947e95` lists no path outside `agentory/threads/1796769429-a-window-case-acts-before-its-state/`.

### Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| Row 8 is an open later-act row: the settle after the release first applies the operation, and the settle and the session that settles it answer the row | `gaps.md:8` | `git diff cb2e2f285..HEAD -- <item>/gaps.md`, read against `frame/plan.md:42` *Verified by* and `agents/inspector.md` step 4 | holds, read. The row has no `closed`. Its Item says the settle first applies the operation, and its Who must answer names that settle and the session that settles it. The phase's *Verified by* cell names the round's reading before the merge, the same act and the same party. No party could apply the operation before the pull request, because the settle runs after the release. So the row clears under step 4's later-act exception |
| Row 9 credits round 1 for the whole-file reading and round 2 for the fix lines, with no inspector beside `closed` | `gaps.md:9` | read against `trail/rounds/round-1.md:88` and `trail/rounds/round-2.md:17-25`, `:42` | holds, read. Round 1's paragraph opening "What matched: the issue's second *Done when* item" read the whole file at `d444fe807` and found no harness call named. Round 2 confirms `round-1#1` and `round-1#2` over the fix lines. The cell claims no more than those two records show |
| No other record still says the `## Rule changes` row is closed, or credits round 2 with the whole-file reading | `frame/design.md:14`, `frame/design.md:61`, `frame/plan.md:42`, `trail/phases/phase-1.md:34` | `git grep -n -i -E 'settl\|gaps.md:9\|row.*closed' -- <item> ':!<item>/inspection.md' ':!<item>/trail/rounds'`, a sample under rule 12 | holds, executed. Each line printed gives the operation to the settle, which agrees with the reopened row. `trail/rounds/round-1.md:88` names `gaps.md:9` as the row that gave the item to that round, a statement of that round's time |
| The chain names no confirmation owed, and names this file as behind HEAD only through `1de7533ca` | `agents/inspector.md` step 4 | `python3 skills/code-review/scripts/chain_check.py --baseline 6b7947e95 --root <worktree> --inspecting` | holds, executed: exit 0. It names no finding owing confirmation. It prints that the inspection is behind HEAD at `1de7533ca`, which is the commit this run reads |

### The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the orchestrator's records after the last round | `1de7533ca` reopens row 8 for the settle and its session, and credits rounds 1 and 2 in row 9 | `frame/plan.md:42`, `trail/phases/phase-1.md:34`, `trail/rounds/round-1.md:88`, `trail/rounds/round-2.md:42`, and `docs/layout/the-record-layout.md:57` at HEAD, which does not yet list the file the row leaves to the settle | none |
| the design, the build, the last round, the changelog | unchanged since `cb2e2f285`, as the table above records | the issue and the tree, as the table above records | none |

```iadd
target: 1de7533ca against 6b7947e95
Verdict: cleared
```

## Re-run at `f94bfb0c0`

Four commits follow the block above. `0bcf663a1` commits this file, and `0bb289cae` writes `pr.md`, both closing records. `82758590a` changes `tests/text/test_a_moved_rule_leaves_its_definition.py`, after the pull request's CI failed on one Windows leg. `f94bfb0c0` records a new broad run. `trail/gate.md` names its newest run at `82758590a`. `git log --ignore-submodules=none --no-merges --name-only 82758590a..HEAD ^6b7947e95` lists only `f94bfb0c0`, which touches `trail/gate.md` alone, so the broad run stands at HEAD. `trail/gate.md` holds no line naming a file `failing in one run of two`.

No round record names `82758590a`. It touches a path outside the work item's records, so this run reads it as a fix no round read: against the issue, the frame and the two judged clauses of `skills/implement/orchestration.md` *A small change*. It carries the rest of the runs above, because no other commit since `1de7533ca` touched the code or a record those runs read.

### Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The old spelling of the cited path fails the step-4 assertion where `os.path` joins with `\` | the coordinator's spawn message; commit `82758590a` | The inspector's scratch clone at `f94bfb0c0`, with `WHEN_A_CASE_ACTS_CITED` built by `ntpath.join` as the old line built it on Windows: `.venv/bin/python -m pytest tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k test_each_reader_of_a_window_case` | holds, executed: 1 failed, at the assertion "step 4 of `agents/proofer.md` does not name the file of the reading" |
| HEAD's cases pass where the disk path is joined with `\` | commit `82758590a` | The same clone at `f94bfb0c0`, with only `WHEN_A_CASE_ACTS` joined by `ntpath.join`: the same pytest line with `-k "test_each_reader_of_a_window_case or have_one_home"` | holds, executed: 2 passed. Neither case compares the disk path to the definitions' text now |
| The repair keeps the four cases and the file green at HEAD | commit `82758590a` | `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q` and the same with `tests/text/test_no_passage_is_pasted_into_a_second_file.py`; `uvx ruff check` and `uvx ruff format --check` on the test file | holds, executed: 37 passed; exit 0; ruff exit 0 and exit 0 |
| No other case of the file compares a path joined by `os.path.join` with text that cites it | rule 12, the class of the CI failure | `grep -n` over the file for each constant built by `os.path.join` from `"skills"`, read at each use | holds, executed and read, a sample: `ONE_RUN_OF_TWO`, `CODE_REVIEW_ORCHESTRATION`, `CORE`, `MERGE_ROUND`, `FILE_LENGTH`, `FRAMING` and `FOLD` are only read from disk or printed in a message. Only the new cases compared one with cited text, and `82758590a` changes all three of those comparisons |
| The counted clause holds | `skills/implement/orchestration.md` *A small change* | `git show --stat 82758590a` | holds, executed: one file, under `tests/`; no file outside the tests and the records |
| The first judged clause holds: a test holds the changed behaviour | the same | the two runs above | holds, executed: the step-4 assertion fails with the old spelling and passes with HEAD's on a `\` platform |
| The second judged clause holds: no format another program reads changes | the same | read `82758590a` | holds, read: it changes only a test module's constants and three assertions |
| The chain names no confirmation owed | `agents/inspector.md` step 4 | `python3 skills/code-review/scripts/chain_check.py --baseline 6b7947e95 --root <worktree> --inspecting` | holds, executed: exit 0. It names no finding owing confirmation. Before this block was written, it named `82758590a` as the commit that lapsed this inspection |

### The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the build | `82758590a` compares the cited path in its `/` spelling on every platform, and reads the file from disk by a path joined from it | the frame's *Scope* item 4, whose cases still hold S1 to S6 by the same names `trail/phases/phase-1.md:15` gives; the re-runs above | none |
| the orchestrator's records after the last round | `f94bfb0c0` records the broad run at `82758590a`; no other record states the repair, and no record states a fact the repair changed | `trail/gate.md`; a `git grep -n -i -E "windows\|82758590\|ntpath"` over the records outside this file prints only the gate's `run:` line | none |
| the design, the last round, the changelog | unchanged since `1de7533ca` | the issue and the tree, as the tables above record | none |

The new gate run's counts (7287 passed, chain exit 0) are the orchestrator's account in its spawn message. The inspector read the `run:` line in `trail/gate.md` and did not open that run's log.

```iadd
target: f94bfb0c0 against 6b7947e95
Verdict: cleared
```
