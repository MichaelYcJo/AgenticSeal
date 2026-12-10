# Review round 1: 1796916374-a-run-spends-most-of-its-time-after-the-code

```iadd
target: bad553731 against release/next
```

A finding round over the whole build, `e01f5d52e..bad553731`. The base is `origin/release/next`, and its merge base with the branch is `e01f5d52e`, so the range holds no merge of the base. The round read issue #1938 and its comments through `gh issue view`, `routing.md`, the diff and the code it calls, and reached its answers to stage 1 before it opened `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` to `phase-3.md`, each whole at the target. No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json` and no `File length` key. No case of the diff drives a window or a process it does not own.

Carried, not re-established: the transcripts and clones behind G1 to G7 of `frame/design.md`, which this round did not open; and phase 3's run of `records.py` over owlery#1130's transcript, which the plan's *Verified by* cell gives to the build and which `trail/phases/phase-3.md` labels `executed`.

The implementer's account, checked against the code where it differs. Claimed in `trail/phases/phase-2.md`, the paragraph on the narrow set: the fix pass's set loses nothing a later run does not read again. Found: that holds only where the `Broad gate` key's command runs every suite a fix pass's set used to reach (finding 1). Each other claim of the three phase records that this round checked held: the cases the phases name stand where they say, and the narrow run below passed.

Each new case was read against its group. `test_a_claim_found_to_hold_takes_no_line` stands beside `test_an_answer_of_stage_one_leaves_a_trace` in `tests/text/test_review_axes.py` and holds a sentence of `agents/proofer.md` and of *The record* that no other case of the group holds. `test_a_fix_pass_runs_its_own_files_and_leaves_the_rest_to_the_broad_run` is the first case that reads the *Review rounds 1..n* row (design G10). `tests/docs/test_records.py` is the new module's one file and holds `Test_main` and `Test_module`.

## Findings

### 1. A test file that reads a changed path, of a suite the broad gate's command does not run, is run by nobody after a fix pass

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/SKILL.md:213`, `skills/verify/SKILL.md:219-225`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md:421`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md:446`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md:478`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/changelog.md:4`
evidence: read `skills/verify/SKILL.md:211-225`, `skills/verify/SKILL.md:242-248`, `templates/setup/config.md:228-241`, `skills/implement/bootstrap.md:92-115`; executed `git grep -n -F -e "the broad run's" -e "broad run reads the rest" -e "leaves the rest to the broad run" -e "in the broad run" -- .` at `bad553731`
```

Why it matters: the *Review rounds 1..n* row now gives "each test file that reads a path the fixes changed and the tree-wide test files" to "the broad run's, in the last row", and the paragraph under the table grounds it: "the broad run follows the last fix pass, so a fix pass's run of the files that read a changed path or of the tree-wide files measures a tree that the broad run measures again". The broad run runs one command, the `Broad gate` key of `agentory/config.json` (`templates/setup/config.md` *Broad gate*). Nothing makes that command run every suite. `skills/verify/SKILL.md:242-243` defines a suite as "a unit runner, a built-app or end-to-end runner, an eval harness", and `skills/implement/bootstrap.md` proposes the key from what CI gates a pull request on, which often leaves a costly end-to-end or eval suite out. Before this change, a fix pass ran each file of its set under the suite that owns it, so such a file that reads a changed path ran there. Now the row hands it to a run that never opens it. A fix that breaks it passes the verifying round, the broad gate and the inspector, and the paragraph's sentence "A fix that breaks a test file it did not change fails the broad run there" is false for it. The frame states the same at *Scope* item 2 (line 421), row A5 (line 446) and the last row of `## Removes` (line 478), and `changelog.md:4` repeats it, so a fix pass that reads the frame builds the same gap. The frame never weighs a suite outside the key's command: G10, G12 and G14 read only this repository, whose key runs the one suite its tree-wide files belong to.

The search above printed the row, the paragraph, `skills/verify/SKILL.md:238`, `CONTRIBUTING.md:311`, `changelog.md:4` and `changelog.md:15`, `frame/design.md:421` and `frame/plan.md:40`. `CONTRIBUTING.md:311` and line 238 hold for this repository and for any repository whose tree-wide files run under its broad command, so the fix leaves them. The search is a sample: a sentence that says the same in other words escapes it.

```markdown
| Review rounds 1..n | the cases the fixes added or changed and each test file the fixes changed, with one command for each suite that owns a file of the set; each test file that reads a path the fixes changed and the tree-wide test files are the broad run's, in the last row, where the `Broad gate` key's command runs their suite, and stay in this set where it does not | `executed`, scoped |

**A fix pass runs the files its fixes changed, because the broad run reads
the rest.** The broad run follows the last fix pass, so a fix pass's run of
the files that read a changed path or of the tree-wide files measures a
tree that the broad run measures again, wherever the `Broad gate` key's
command runs their suite. A file of a suite that command does not run, such
as a built-app or end-to-end runner a repository keeps out of it, has no
later run, so the fix pass runs it under its own suite as before. A fix that
breaks a test file of the broad run's suites that it did not change fails
the broad run there, which names the file, and the work returns to the
implement and review loop as `skills/verify/orchestration.md` *The broad
gate* states of a `new` failure.
```

The fix pass owes the same condition in `frame/design.md` *Scope* item 2, row A5 and the last row of `## Removes`, in `changelog.md:4` and `changelog.md:15`, and an assertion in `tests/text/test_broad_gate_rule.py#test_a_fix_pass_runs_its_own_files_and_leaves_the_rest_to_the_broad_run` that the row and the paragraph keep a suite outside the key's command in the fix pass's set.

```iadd
verdict: fixed 8d9a0cc7b
answer: `112dd22c9` adds the condition to the *Review rounds 1..n* row of `skills/verify/SKILL.md` as the paste-ready text gives it, and to the paragraph under the table in the build's own words after reading it against design *Scope* item 2, A5 and G15 as the fold at `0b4653291` left them: the example names "a built-app or end-to-end suite", since a file belongs to a suite and not to a runner, the paste's "as before" goes because it states history, and the paragraph's bold lead now reads "because the broad run reads the rest of each suite its command runs". The same commit gives `changelog.md` the condition at line 4 (its bold lead and the sentences on the broad run) and at line 15 (the process row), and adds to `tests/text/test_broad_gate_rule.py#test_a_fix_pass_runs_its_own_files_and_leaves_the_rest_to_the_broad_run` the assertions that the row keeps "where the `Broad gate` key's command runs their suite" and "stay in this set where it does not", and that the paragraph keeps "wherever the `Broad gate` key's command runs their suite", "A file of a suite that command does not run" and "the fix pass runs it under its own suite"; `8d9a0cc7b` names the condition in that case's docstring. Seen red, executed: before the skill changed, `bin/test tests/text/test_broad_gate_rule.py -q -p no:xdist -k fix_pass_runs_its_own` failed on the row's "where the `Broad gate` key's command runs their suite", and with the row changed and the paragraph not, on the paragraph's "wherever the `Broad gate` key's command runs their suite". Mutation, executed at `112dd22c9`: `agentic mutate skills/verify/SKILL.md` with `--tests "bin/test tests/text/test_broad_gate_rule.py -q -p no:xdist -x -k fix_pass_runs_its_own"` took out the row's condition, the paragraph's "wherever" clause and its "so the fix pass runs it under its own suite" clause, one at a time, and printed `3 mutants, 3 red, 0 SURVIVED, 0 with no verdict`. The pass's set under the row as it now reads is the one test file the fixes changed, executed at `8d9a0cc7b`: `bin/test tests/text/test_broad_gate_rule.py -q` exited 0 with `13 passed`; the files that read the changed paths and the tree-wide files are this repository's one suite, which its `Broad gate` key runs (design G15), so they are the broad run's, and no run on the real path of a promise covers these paths. The finding's listing command, `git grep -n -F -e "the broad run's" -e "broad run reads the rest" -e "leaves the rest to the broad run" -e "in the broad run" -- .`, run again after `8d9a0cc7b`, still prints these places of the fact: `skills/verify/SKILL.md:213` and `:226`, the fixed row and paragraph; `skills/verify/SKILL.md:242` and `CONTRIBUTING.md:311`, which run the tree-wide files "in the broad run" and stand, as the finding says, wherever those files run under the broad command, while the row and the paragraph above line 242 keep a file of another suite in the fix pass; `changelog.md:4` and `:15`, fixed; `frame/design.md:422`, folded at `0b4653291`; `trail/phases/phase-2.md:13`, a mutation account at its own commit; and this record's own finding. Its other lines name the broad run's record, its exit codes or its output, another fact. The search is a sample: a sentence that says the same in other words escapes it. `trail/phases/phase-2.md`, the paragraph on the choices of the `left to the build` rows, says the row "gives each test file that reads a changed path and the tree-wide test files to the broad run of the table's last row"; it stays as it reads at `798298b9b`, and at HEAD the row gives them to the broad run only where the key's command runs their suite.
location: `tests/text/test_broad_gate_rule.py`
```

### 2. The issue's Asked 2, Asked 3's `inspection.md` and phase-memo parts, and Asked 4 are left undone on the frame's own measurement, with no owner word that drops them

```iadd
severity: should
kind: unforeseen defect
location: `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md:428-431`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/questions.md`, `agents/proofer.md`, `agents/inspector.md`, `agents/crafter.md`, `templates/records/sdd-inspection.md`, `templates/records/sdd-phase.md`
evidence: executed `gh issue view 1938` and `gh issue view 1938 --comments`; read `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md:416-436`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/plan.md:16-25`, `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/questions.md`
```

Why it matters: this is stage 1's first question, whether the change does what the issue asks, and for these parts the answer is no. The issue asks for four things beside the measurement. Asked 2: `gate.md` committed with `inspection.md`, and the close blocks once per fix pass. Asked 3: `## Confirmations` keeps its `confirms:` and `One subject` lines, `inspection.md` keeps the commands and the claims that do not hold, and a phase memo is written only where the build departs from the plan. Asked 4: `agents/proofer.md` step 6, `agents/inspector.md` step 2 and `agents/crafter.md` read the sections they act on. The owner's comment of 2026-12-10, *The design review's items: where they go*, keeps items 1, 3 and 4 in this issue, "except the crafter's own part", and sends only items 5 and 6 to #1925. The diff builds the `## Confirmations` part of Asked 3 and the fix pass's narrowing that the owner chose in Q1. The frame's *Scope* *Out* drops the rest: the commit rule on G4, `inspection.md` as "#1925's", the session's phase memo on G7 and G11, and reading by section on G5. Its grounds are its own measurement and its reading of the scope comments. The owner's one recorded answer, Q1, offers "Narrow the fix pass's runs too" against "Keep to the records". Both options take the frame's *Out* as given, so neither asks whether the asked parts may go. The orchestrator's first row of *Judgments of the run* says the frame "meets the issue's *Asked* 1, 3 and 4 as the scope comments give them". The comments give item 4 and `inspection.md` to this issue, so that row cannot ground the drop. By `agents/proofer.md` *The implementer's account is a claim*, the SDD set's word is grounds only where the issue asks for the behaviour or leaves it open. Here the issue asks, so the drop is a question for the owner and no pass. The measurement may well justify the drop: G5 puts the frame sections at under 0.6% of a run per reader. But dropping what the issue asks is the owner's call, and the reading posted on #1938 states the figures without asking it.

The `crafter` half of Asked 3 and 4 may stand on #1926's frame, as the owner's comment allows. The `inspection.md` half may stand on #1925 if #1925's frame takes it. This round did not read #1925's frame and holds neither as shown.

```markdown
A row of `frame/questions.md`, `Who can answer` a person, put to the owner by the
orchestrator: the issue's Asked 2 (`trail/gate.md` with `inspection.md`), Asked 3's
`inspection.md` part and its part on a phase memo the session writes, and Asked 4
(each party reads the sections it acts on) are dropped by `frame/design.md` *Scope*
*Out* on G4, G5, G7 and G11. Options: **Drop them as the frame does**: the fix pass
closes this finding `rejected`, citing the answer. **Keep them here**: a fold adds
them to *Scope* and *Phases*. **Move them**: each part names the issue that takes it,
#1925 for `inspection.md` where its frame holds that part.
```

```iadd
verdict: deferred #1941
answer: Routed by the row of `frame/plan.md` *Judgments of the run* that opens "How are round 1's findings routed?": the issue's *Asked* 2, the session's part of its *Asked* 3 and its *Asked* 4 moved to #1941, where the owner decides whether each is built or closed on the frame's measurement, and design *Scope* *Out* now says so at `0b4653291` and that this work's pull request reads `Part of #1938`; the `inspection.md` part of *Asked* 3 stands on #1925's frame and the crafter's part on #1926's. The routing row finds the finding holds, so the close is `deferred` and not `rejected`, which `docs/forms/the-round-record.md` gives to a finding that does not hold. No code or record of this pass changes for it. The pass's read of its range, `bin/agentic range agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code --from bad553731 --out <scratch>/fix-1/range.txt --fix-pass` after `8d9a0cc7b`'s parent `112dd22c9`, printed `agentic range: bad55373137b8f310f64c65ce2a84115d771ae0a..112dd22c90689fa76e8ddac0078dccb000b7f35b`, `wrote: <scratch>/fix-1/range.txt, 445 lines`, `bytes: 88634 in the file, 80068 in its hunks, 8356 in its records`, `bound: 40 lines, printed hunks cut at it: 0`, and the four `not printed whole` lines for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`; the read reached line 445, the last, except lines 210 to 313, the new `trail/rounds/round-1.md`, read in their place whole by `cat trail/rounds/round-1.md` in the work item's directory at `0b4653291`, which no commit of the pass touched. `8d9a0cc7b` changes only the case's docstring, printed by `git show --format= HEAD -- tests/text/test_broad_gate_rule.py`. The read finds no statement HEAD contradicts in a record this pass writes and none in `routing.md` or a frame file; the statements left standing are the ones closes 1 names.
```

## Confirmations

What matched: whether the tests protect the change. Yes: `bin/test tests/docs/test_records.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py -q` in the clone at `bad553731` printed `55 passed`, and each new case reads the sentence or the table its acceptance row names (`tests/text/test_review_axes.py:896-936`, `tests/text/test_broad_gate_rule.py:228-265`, `tests/docs/test_records.py:246-378`), executed.

What matched: the diff splits no module and removes, moves or narrows no case. It adds an assertion to `test_an_answer_of_stage_one_leaves_a_trace` and rewrites that case's docstring, and no case held the *Review rounds 1..n* row's old set (design G10; `git grep -n -e "drawn over" -e "every fix pass" -e "Review rounds 1..n" e01f5d52e -- tests evals` printed no such case), so the diff touches no seam to break, executed.

What matched: whether what worked before still works, for the round record and its readers. The change edits prose outside every `iadd` block, and `## Confirmations`, `## Findings` and the `### <n>.` headings stand in `templates/records/sdd-round.md` as before. `tests/skills/test_chain_check.py` and `tests/skills/test_pr_body.py` are unchanged in the diff, read.

## Nits

| What differs | Location |
|---|---|
| The first operation's `to` says a claim "of the frame or the build" takes no line, where *The record* at `skills/code-review/SKILL.md:434-435` says "of the frame, of the build or of a record". It also omits the line of a diff with no seam, the migration walk's line and `One subject:`, which *The record* now names. The decided fold of phase 1's gap is where the operation can take them | `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md` *Rule changes* |
| G5's session, inspector and run figures (101K, 50K, 321K) and what is drawn from them (about 0.38M, 5.5% of the run, 1.9 times the writing) are phase 3's miscount, which the row of *Judgments of the run* records; `records.py` reads 80,430, 30,612 and 282,773. G7's "The session read 1,656 characters of it" was a commit's output. The fold that takes the decided row should restate the derived share and ratio from the new figures, not only the three counts. The reading posted on #1938 (issuecomment-7591631221) carries the old figures, and #1925 takes G7 from this frame (`frame/plan.md` *Overlap with the release*), so the orchestrator's correction should reach the issue comment as well as the frame | `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md` *The reading of Asked 1* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the `to` of the second operation of `## Rule changes`, which names each record's readers, holds for `inspection.md` and `trail/gate.md` once #1925 has rewritten the inspector and the tail. The frame's *Overlap with the release* gives that sentence to #1925's own operation | `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/frame/design.md` *Rule changes* | the orchestrator, at the merge of #1925 |
| The suite over the whole tree, the repository-wide lint and the typecheck | the branch at `bad553731` | the orchestrator, in the broad gate |
| The new cases on Linux and Windows | `tests/docs/test_records.py`, `tests/text/test_broad_gate_rule.py`, `tests/text/test_review_axes.py` | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/docs/test_records.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py -q`, in a `git clone --no-local` at `bad553731` with the worktree's `.venv` copied in | `55 passed` |
