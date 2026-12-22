# Review round 1: 1797918241-a-runs-reading-holds-the-orchestrator

```aicd
target: 68cc6d971 against release/next
```

This is the work item's first round, so it carries no fact from an earlier round. Every verdict below was reached at 68cc6d971 in a `git clone --no-local` of the branch. The code reviewed is the diff from the base's tip that the target merges, ac4fb2c6, to the target. The two merges of the base on the branch, 77071670 and 68cc6d97, have no combined diff, so their resolution changed nothing. The merged-in text of #2122, #2123 and #2125 contradicts no unit of this diff.

## Findings

### 1. Two documents say the reading prints a block only for a session whose segment the post carries, and the code prints one for every session of a counted segment

```aicd
severity: must
kind: unforeseen defect
location: `skills/verify/orchestration.md:253-254`, `README.md:532`, `skills/verify/scripts/session_cost.py:3708-3710`
evidence: read `skills/verify/scripts/session_cost.py:3643-3648`, `tests/skills/test_session_cost.py:6471`, `docs/running/measuring-a-run.md:31`; executed `git grep -n -e 'session that spawned' -e '세그먼트를 띄운 세션' -e 'that spawned one' -- . ':!agentory/threads'`
```

Why it matters: `session_cost.py#work_item` passes `named` to `orchestrator_window.py#read` (`session_cost.py:3646-3648`). `named` is every counted segment, including each one a comment already names. So a session whose only segments are already in the log still gets its block, and the case at `tests/skills/test_session_cost.py:6471` pins that block (`orchestrator 2  session s2.jsonl`). `docs/running/measuring-a-run.md:31` and H2's rows S4 and S5 of `frame/design.md` state the same set: each session that spawned a segment of the work item.

Two sentences the change wrote state a narrower set. `skills/verify/orchestration.md:253-254` says the reading prints "an `orchestrator <n>` row and its lines for each session that spawned one of those segments", and "those segments" are the rows the post will carry. `README.md:532` says "for each session that spawned one", and "one" is a "segment of a work item that no comment on its pull request names". The `--work-item` help at `session_cost.py:3708-3710` says "each session that spawned one" after "leaving out each one a comment on the destination already names", so it can be read either way.

The orchestrator writes the `--says` sentence from `skills/verify/orchestration.md`. Acting on that sentence, it reads a block whose session carried no row of the post as something the sentence says cannot print.

The search above is a sample, because a statement of the fact in other words escapes it. It printed `README.ko.md:524`, whose "세그먼트를 띄운 세션마다" names no subset and holds. It also printed `README.md:508`, `docs/running/measuring-a-run.md:31` and the module docstrings, which state the whole set and hold. The fix below covers the three places in this finding's `location:` line.

```text
skills/verify/orchestration.md, the sentence after the fence of the reading:
It prints the rows the post will carry, an `orchestrator <n>` row and its
lines for each session that spawned a segment naming the work item, one
already in the log among them, any
`Contract rule 6` line below them, ...

README.md, the row `agentic cost --work-item <dir>` of *Commands*:
... found by its spawn prompt naming the work item's directory or branch, and
for each session that spawned a segment naming the work item, one a comment
already names among them, the calls from its first spawn naming the work
item to its last call naming it, ...

skills/verify/scripts/session_cost.py, the --work-item help:
        "spawn prompt also names another work item. With the rows, the calls "
        "of each session that spawned a segment naming the work item, one "
        "already in the log among them, from the first spawn naming the "
        "work item to the last call naming it",
```

```aicd
verdict: fixed 481e46828
answer: the paste-ready fix holds against `session_cost.py#work_item`, which reads the blocks through every segment naming the work item, and was written in the pass's own words in `skills/verify/orchestration.md`, `README.md`, the `--work-item` help and `work_item`'s docstring; `README.ko.md`, which the finding judged as holding, states the same set explicitly for parity; `Test_work_item::test_the_help_says_a_logged_segments_session_keeps_its_block` pins the help, red under `agentic mutate` with the clause removed; the finding's `git grep` still prints the `--post` rows of both READMEs, `README.ko.md:524`, `docs/running/measuring-a-run.md:31`, the two module docstrings, the two new statements and the test lines, each of which names every session of a segment or no subset
location: `README.ko.md:524`, `skills/verify/orchestration.md:253-256`, `README.md:532`, `skills/verify/scripts/session_cost.py:3708-3712`
```

### 2. The plan has the release's orchestrator take the blocks of Done when 2 from a command that prints none once the run's own reading is posted

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797918241-a-runs-reading-holds-the-orchestrator/frame/plan.md:27`
evidence: executed `<scratch>/test_tmp_all_logged.py` run once with the clone's `.venv/bin/python -m pytest -q -s`; read `skills/verify/scripts/session_cost.py:3512`, `skills/verify/scripts/session_cost.py:3613`, `skills/verify/scripts/session_cost.py:3646`, `docs/releasing/release-checklist.md:231-236`
```

Why it matters: the *Verified by* cell of phase 1 in `frame/plan.md` says the later act for the issue's second *Done when* item is "taken with the release branch's own `bin/agentic cost --work-item` for each work item of the run". It says the orchestrator of the release then sets "each block's model calls, mean context, context at the first spawn and three sums against the table of #2115".

The command computes the block only where a segment is left (`session_cost.py:3646`). Where every segment is already named in a comment, it returns before the block, at `session_cost.py:3512` without `--post` and at `session_cost.py:3613` with it. A run posts its reading when it ends (`skills/verify/orchestration.md` *Measure the run, and feed the flow log*). So, at the release's reading step, a work item whose run posted every segment gets the line "every segment transcript that names it is already in the log" and no block. `docs/releasing/release-checklist.md:231-236` gives that same step "posts nothing where no segment is left".

The probe ran the reading over this machine's real transcripts for this work item. With no comment, it printed `orchestrator 1`. With a comment naming the four segments, it exited 0 and printed no block. The release's orchestrator, acting on the cell, runs the command, finds no block, and has no figures to set against #2115's table. The block it needs stands in the run's own posted comment, which A4 of `frame/plan.md` already says carries the window to the moment of the post.

```text
frame/plan.md, *Phases* row 1, *Verified by*, the sentence on the later act:
The later act is the reading step of `docs/releasing/release-checklist.md`
*The release pull request*. For each work item of the run, the orchestrator
of the release reads the `orchestrator <n>` block of the newest
`agentic cost` reading posted on that work item's pull request, since
`bin/agentic cost --work-item` prints no block where every segment is
already named in a comment.
```

The other repair changes the code so that `--work-item` without `--post` prints the block where every segment is in the log. That changes S7 and the reading's early return, so it is a decision for the orchestrator and not this fix.

```aicd
verdict: fixed 0086b332d
answer: the orchestrator rewrote the *Verified by* cell of phase 1 so the later act reads each block from the newest posted reading; no code changed, since the frame was the place
```

## Confirmations

What matched: whether the change does what #2118 asks. *Asked* 1: `bin/agentic cost --work-item` over this machine's real transcripts printed an `orchestrator 1` row and its six lines, with the context at the first spawn (Probes). *Asked* 2: the hook prints the line once, at the call that makes the mark (`hooks/spawn-marks-orchestrator.py:123-131`), with no permission decision (`hooks/spawn-marks-orchestrator.py:83-95`). Whether the payload carries `transcript_path` is the orchestrator's run (`## Not judged`). *Asked* 3: `docs/running/the-run.md` *The run* states that a run starts in a fresh or a cleared session, and the issue's *Done when* 1 holds by the same real reading.

What matched: whether what worked before still works. `lib/session_mark.py#mark` now answers whether this call made the mark. Its one caller is the hook, and `hooks/ask-under-automation.py:373` reads `marked`, which is unchanged. `CONTEXT_FIELDS` keeps its three names and its order, read from `lib/session_context.py`. The early returns of `report_work_item` and `work_item` keep their lines and exit codes. `test_tmp_real_transcript.py` showed `lib/session_context.py#newest` gives the same figure as the window's last model call over the real session transcript.

What matched: whether the tests protect the change. The seams listed from the diff are: the call of `orchestrator_window.py#read` from `session_cost.py#work_item`, and what `report_work_item` prints of it; the `meter()` namespace the window reads with; the load of `CONTEXT_FIELDS` from `lib/session_context.py`; and the hook's calls of `session_mark.py#mark` and `session_context.py#newest`. The phase records claim breaks of each of these except the `meter()` namespace, and this round broke that one, red (Probes). The hook's output read by the harness is the orchestrator's run.

What matched: where the diff put each subject the frame placed. The window's logic stands in `skills/verify/scripts/orchestrator_window.py`, and `session_cost.py` holds only its load, the `meter()` namespace and the print of the rows and lines. The context read stands in `lib/session_context.py`, and the hook holds only the line it prints, which H1 gives to the hook.

What matched: each new test read against its group. `bin/agentic layout --pairs` printed no pair naming the new cases of `tests/skills/test_orchestrator_window.py`, `tests/skills/test_session_cost.py`, `tests/hooks/test_spawn_marks_orchestrator.py`, `tests/lib/test_session_context.py` or `tests/lib/test_session_mark.py`. Each new case covers an input its group did not cover before.

What matched: the suite's label. `gaps.md` row 2 names the full suite, the lint and the typecheck `unverified`, with the broad run as the answerer.

## Nits

| What differs | Location |
|---|---|
| Row S13 says the hook reads the usage numbers and whether each row holds a `timestamp`, and nothing else, and that "the hook's docstring states it". The hook's docstring (`hooks/spawn-marks-orchestrator.py:18-21`) and the row of `docs/running/what-a-script-gates.md:114` name the usage numbers alone. The timestamp read is stated only in `lib/session_context.py`'s docstring. | `agentory/threads/1797918241-a-runs-reading-holds-the-orchestrator/frame/design.md:46` |
| *What it reads* says the hook reads "the usage blocks of the transcript it names". The hook also reads whether each row holds a `timestamp`, as S13 now says. | `agentory/threads/1797918241-a-runs-reading-holds-the-orchestrator/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the payload of a main session's `PreToolUse` on `Agent` holds `transcript_path`, and whether the harness takes H1 as a report and shows it to the person and the session (S9, S10 and S12 on the real path, Q1) | `gaps.md` row 4 | the orchestrator, by the run on the real path before the preflight |
| The full suite, the repository-wide lint and the typecheck at the target | `gaps.md` row 2 | the orchestrator's broad run |
| The cases on Windows and Ubuntu | `gaps.md` rows 3 and 5 | the pull request checks |
| The issue's second *Done when* item, read over the whole run | `gaps.md` row 1 | the orchestrator of the release, at the later act (see finding 2) |

## Probes

`<scratch>` is this round's scratch directory, holding the clone at `<scratch>/clone` with the worktree's `.venv` copied into it. Each command ran from the clone unless it names another place.

| Command | Result |
|---|---|
| `bin/agentic cost --work-item agentory/threads/1797918241-a-runs-reading-holds-the-orchestrator` | exit 0. Four segment rows and `orchestrator 1`, with lines for one session: window 2026-12-22T05:44:42Z to 2026-12-22T06:36:53Z, 183 model calls, context 308,133 at the first spawn, 277,135 mean and 466,312 largest. The pull request lookup could not run from the clone, whose remote is a local path, so nothing was left out. |
| `<scratch>/clone/.venv/bin/python -m pytest -q -s <scratch>/test_tmp_real_transcript.py`, from `<scratch>` | 1 passed. In the real session transcript, only `assistant` rows that are not sidechain carry a stamped usage block (579), and no unstamped row carries one. `newest` gave 327,353, the same as the window's last model call. |
| `bin/agentic mutate skills/verify/scripts/session_cost.py --replace '        DELEGATING=DELEGATING,' '        DELEGATING=("Task",),' --replace '        message_key=message_key,' '        message_key=lambda m, r, n: f"row-{n}",' --tests "bin/test tests/skills/test_orchestrator_window.py -x -q -p no:xdist" --out <scratch>/mutants-meter` | 2 mutants, 2 red, 0 survived: the `meter()` seam is held by the window's cases. |
| `<scratch>/clone/.venv/bin/python -m pytest -q -s <scratch>/test_tmp_all_logged.py`, from `<scratch>` | 1 passed. Over the real transcripts with no comment, the block printed. With a comment naming the four segments, the reading exited 0, printed "every segment transcript that names it is already in the log", and printed no block (finding 2). |
| `bin/agentic layout --pairs` | exit 0, no pair naming a case the diff adds |
| `bin/agentic rules --check` | exit 0, every `check:` line holds |
