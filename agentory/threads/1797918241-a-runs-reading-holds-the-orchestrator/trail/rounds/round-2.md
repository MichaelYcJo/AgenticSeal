# Review round 2: 1797918241-a-runs-reading-holds-the-orchestrator

```aicd
target: ea5ba0214, fixes 68cc6d971..ea5ba0214
```

This round verifies round 1's fixes. The proofer of round 1 was resumed for it and worked in a new `git clone --no-local` at ea5ba0214. The fix diff is 0086b332d, 481e46828 and 5ce0d78bf, and ea5ba0214 adds round 1's close blocks. Carried from round 1, and not established again: where the window's subject lives, and which seams of the work item's diff earlier claims hold. Each verdict below was reached again at ea5ba0214.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the three sentences round 1 named now state the set the code reads. `skills/verify/orchestration.md:253-255` says each session that spawned a segment naming the work item, one whose segments are all in the log among them. `README.md:532` and the `--work-item` help at `skills/verify/scripts/session_cost.py:3708-3710` say the same, and so does the `work_item` docstring at `session_cost.py:3573-3575`. The code at `session_cost.py:3646-3648` is unchanged and still passes every counted segment. The finding's `git grep` was run again. Every line it printed names every session of a counted segment or no subset, `README.ko.md:524` among them, which the fix pass made explicit. The new case `Test_work_item::test_the_help_says_a_logged_segments_session_keeps_its_block` (`tests/skills/test_session_cost.py:6390-6403`) pins the help's clause. It is the one case of its group that reads the `--work-item` help, and `bin/agentic layout --pairs` names no pair for it. The fix replaces no mechanism and is no race, so it owes no further list.

```aicd
confirms: round-1#2
```
What holds: the *Verified by* cell of phase 1 in `frame/plan.md` now has the release's orchestrator read each block from the newest reading posted on the work item's pull request. It also says why: once every segment is named in a comment, `bin/agentic cost --work-item` prints no block. The probe of round 1, written again, still shows that behaviour at the target (Probes). So the reader the cell directs finds the block where the cell sends it. No code changed, and the cell was the place the defect stood.

What matched: the fix diff touches no seam between units. It changes sentences, a help string and a docstring, and it adds one case that reads the help. So no break was owed, and none was run.

What matched: round 1's two nits were corrected in the same range. 481e46828 and 5ce0d78bf make the hook's docstring (`hooks/spawn-marks-orchestrator.py:18-21`) state the `timestamp` read. The hook's row of `docs/running/what-a-script-gates.md:114` and *Operational impact* of `frame/plan.md` state it too.

## Nits

| What differs | Location |
|---|---|
| The rewritten cell says the newest posted reading's block "covers the whole window". It covers the window up to the post: a call naming the work item after the post, such as the merge, is outside it. The figures the later act sets against #2115 are the same either way. | `agentory/threads/1797918241-a-runs-reading-holds-the-orchestrator/frame/plan.md` *Phases* row 1 |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the payload of a main session's `PreToolUse` on `Agent` holds `transcript_path`, and whether the harness takes H1 as a report and shows it to the person and the session (S9, S10 and S12 on the real path, Q1) | `gaps.md` row 4 | the orchestrator, by the run on the real path before the preflight |
| The full suite, the repository-wide lint and the typecheck at the target | `gaps.md` row 2 | the orchestrator's broad run |
| The cases on Windows and Ubuntu | `gaps.md` rows 3 and 5 | the pull request checks |

## Probes

`<scratch>` is this round's scratch directory, holding the clone at `<scratch>/clone` with the worktree's `.venv` copied into it. Each command ran from the clone unless it names another place.

| Command | Result |
|---|---|
| `git grep -n -e 'session that spawned' -e '세그먼트를 띄운 세션' -e 'that spawned one' -- . ':!agentory/threads'` | round 1's search, run again. Each statement it printed names every session of a counted segment or no subset. |
| `<scratch>/clone/.venv/bin/python -m pytest -q -s <scratch>/test_tmp_all_logged.py`, from `<scratch>` | 1 passed. Over the four real segments, the block printed with no comment. With a comment naming all four, the reading exited 0 and printed no block. |
| `bin/agentic layout --pairs` | exit 0, no pair naming the new case |
| `bin/agentic rules --check` | exit 0, every `check:` line holds |
