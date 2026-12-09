# Review round 2: 1796850564-a-crafter-reads-one-short-call-at-a-time

```iadd
target: 4ef35b360, fixes 7d2b9c766..4ef35b360
```

A verifying round over the diff since round 1's target, `7d2b9c766..4ef35b360`. The range holds round 1's record at `85b2913d8`, the framer's fold `bb21c8bc4` (round 1 finding 3), the fix pass `7c5b42aeb`, `463da9e77`, `72da036e1`, `a6b4d9d6f`, `458ea5f46` and `b85f34ab5`, the closes at `eccbb4986`, the framer's fold `4e3646969` (the reads hook removes nothing through a link at `agentic-reads/`), and the orchestrator's real-path row at `4ef35b360`. The range holds no merge of the base (executed, `git log --merges 8ef23ec1d..HEAD`, which prints nothing). The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md`, `trail/phases/phase-2.md` and `trail/rounds/round-1.md` whole at the target. The repository declares no `agentory/parity.json` and no `File length` key, and the diff changes neither.

Carried from round 1, not re-established: the framer's readings G1 to G14 of `frame/design.md`; round 1's reading of Claude Code 2.1.335's hook table, that `PostToolUse` runs after a call that succeeds and `PostToolUseFailure` after one that fails, which the fold `bb21c8bc4` and the fix pass `463da9e77` now state; round 1's count of 34 failed results of 5,873, which the new rejected row of `frame/plan.md` *Alternatives considered* cites; and round 1's answers to the `gaps.md` rows that name the proofer, the *Older harness* row and the `O_EXCL` flag of `hooks/crafter-reads-in-a-row.py#_keep`. The orchestrator's real-path rerun after the fix pass, the closed row of `gaps.md` that `4ef35b360` wrote with session `4c465074`, was read as a claim and not run again. Every verdict below is this round's own.

The implementer's account was read as claims against the code.

- Claimed in round 1 finding 2's close: `hooks/crafter-reads-in-a-row.py#main` calls `_forget(path)` on a batch that ends the run only where `READS_DIR` is no link. Found: `hooks/crafter-reads-in-a-row.py:280-285` does that (read). Claimed: the case's `reads` arm was seen red against the unfixed hook, failing with `FileNotFoundError` at the read of the file outside. Found: with the guard replaced by `True` in this round's clone, the case failed at `tests/hooks/test_crafter_reads_in_a_row.py:385` with `FileNotFoundError` on `outside/<agent_id>`, and the other arm passed (executed, `## Probes`). Claimed: the class is every write and removal under each hook's directory, and no other path reaches a link. Found: in the reads hook, `_keep` raises at `:224-225` on a link at `READS_DIR` before its `_forget` and its open, and `_prune` runs at `:288` only after `_keep` returns. In `hooks/crafter-output-held.py`, `_write` calls `_directory` at `:153-154`, which raises on a link at `HELD_DIR` and at the crafter's directory, before any open; `_prune` runs at `:236` only after `_write` returns, and it lists only entries that are no link, by `is_dir(follow_symlinks=False)` (read). The fix adds a guard to the way that stands and replaces no mechanism, and it is no race: the window between `islink` and `os.remove` needs write access to the clone's git directory, which `SECURITY.md` *What is not* leaves out of scope, as round 1 weighed for `O_EXCL`.
- Claimed in round 1 finding 3's close: every statement of what the held-output hook holds carries the condition, and the others state a threshold or a case. Found: the finding's listing command, run again at the target, prints the places the close names and no other (executed). The wider search the close names, run at the target without the work item's records, prints the module docstring at `hooks/crafter-output-held.py:2-3` and `:17-18` with the condition, its new paragraph at `:31-33`, `CONTRIBUTING.md:526-530`, `README.md:439-447`, `README.ko.md:435-442`, `SECURITY.md:37-39` and the case file's docstring at `tests/hooks/test_crafter_output_held.py:1-4` with it, and the places the close says stand: `README.md:483` and `:497`, `README.ko.md:477` and `:489`, `hooks/crafter-output-held.py:200` and `tests/behaviour/test_chain_hooks_hardening.py:529`, each of which says what the hook does with an output it holds or names the hook by its purpose (executed). Both searches are a sample under contract rules 12 and 19.
- Claimed in round 1 finding 1's close: each figure of `changelog.md` was read against the tree. Found: 6,000 and 2,000 bytes are `THRESHOLD` and `KEPT` at `hooks/crafter-output-held.py:72-73`, 7 days is `AGE` of both hooks, the line between the two parts counts lines and bytes as `_shown` writes it, the reads line comes at `RUN`, 3, exactly, by `count != RUN` at `hooks/crafter-reads-in-a-row.py:289`, and 5,436 of 5,916 is G7 (read). The fragment takes the `### Changed` and `### Process changes` form the two sibling fragments of the release branch take (read), and `tests/github/test_publish_release_note.py` passed in this round's run (executed).

The records a later step acts on were read at the target for what their reader would do. *Scope* item 1, row *Long output held*, H1 and the first `add` of `## Rule changes` carry the condition the fold gave them, and the hook and the harness's table keep it. The second `add` now says the hook removes nothing through a link at `agentic-reads/` when a batch ends the run, which `hooks/crafter-reads-in-a-row.py:283-284` keeps. The new rejected row of `frame/plan.md` *Alternatives considered* and phase 1's changed *Delivers* cell say what the code does. `gaps.md` adds one row in the range, at `a6b4d9d6f`, and `4ef35b360` closes it in place; no row left (read, `git diff 7d2b9c766..4ef35b360 -- <the work item>/gaps.md`). The README sentences that say the count file is removed when a batch ends the run stay true for every case but a link at `agentic-reads/`, where a person reading them does nothing different. `trail/phases/phase-2.md`'s sentence "No write follows a link" states phase 2's commit and is a record no later step acts on.

The fix diff adds no case; it changes the `reads` arm of `tests/hooks/test_crafter_reads_in_a_row.py::Test_main::test_refuses_a_link_on_the_counts_path`, which now reaches the removal a batch that ends the run takes, and which no other case of its group reaches through a link. So no new case is read against its group.

This round leaves nothing open. What comes due is the orchestrator's: the A/B run of phase 2's *Verified by* cell and the open rows of `gaps.md` that name it, then the broad run of `agentory/config.json`'s `Broad gate`, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them. Round 1's two rows of `## Not judged` stand with the answerers round 1 named, and this round does not judge them again.

## Findings

None.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/changelog.md` stands at the target, written at `72da036e1`, and each figure in it is the tree's at `hooks/crafter-output-held.py:72-79` and `hooks/crafter-reads-in-a-row.py:67-77` (read). Its first entry carries the fold's condition on a call that succeeds. It holds the `### Process changes` row the change to `agents/crafter.md` owes (`docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*). `tests/github/test_publish_release_note.py` passed in the clone at the target (executed).

```iadd
confirms: round-1#2
```
What holds: `hooks/crafter-reads-in-a-row.py:280-285` removes the crafter's count on a batch that ends the run only where `agentic-reads` is no link, and the module docstring at `:39-40` says so. The `reads` arm of `tests/hooks/test_crafter_reads_in_a_row.py:370-396` plants the crafter's file outside the clone, ends the run with a batch of two, and reads the file still there. With the guard replaced by `True` the arm failed on the missing file (executed, `## Probes`), and at the target it passed (executed). The class the close lists, every write and removal of both hooks under their directories, was read in the code, and no other removal reaches a link at a hook's directory (read, as the prose above states). The fold `4e3646969` states the same in the second `add` of `## Rule changes`, and the orchestrator's rerun after the fix is the closed row of `gaps.md` written at `4ef35b360` (read as a claim).

```iadd
confirms: round-1#3
```
What holds: each statement the finding's listing command prints carries the condition on a call that succeeds, or states a threshold, a case or a reading dated to the frame's commit, at `frame/design.md:185`, `:246`, `:263` and `:273`, `frame/plan.md:27` and `:63`, `hooks/crafter-output-held.py:2-3`, `:17-18` and `:31-33`, `README.md:439-447`, `README.ko.md:435-442`, `CONTRIBUTING.md:526-530`, `SECURITY.md:37-39` and `tests/hooks/test_crafter_output_held.py:1-4` (executed, the listing command and the wider search the close names, both at the target). The hook stays on `PostToolUse` alone, as the rejected row at `frame/plan.md:27` states. `tests/behaviour/test_both_editions_carry_the_same_folds.py` and `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` passed at the target (executed).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, labelled `unverified`: the round ran only the case files the fix touched and the files that read the READMEs, the hooks and the changelog, by contract rule 2 | the broad gate of `agentory/config.json` | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/hooks/test_crafter_reads_in_a_row.py tests/hooks/test_crafter_output_held.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_both_editions_carry_the_same_folds.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py tests/github/test_publish_release_note.py -q` in `<scratchpad>/1796850564-a-crafter-reads-one-short-call-at-a-time/round-2/clone`, a `git clone --no-local` at 4ef35b360 with the worktree's `.venv` copied in | exit 0, 237 passed |
| `bin/test tests/hooks/test_crafter_reads_in_a_row.py -q -p no:xdist -k link_on_the_counts_path` in the same clone, with `if not os.path.islink(reads):` at `hooks/crafter-reads-in-a-row.py:283` replaced by `if True:` through the `Edit` tool, then the file restored with `git checkout` | exit 1: 1 failed, 1 passed; the `reads` arm failed at the read of `outside/<agent_id>` with `FileNotFoundError` |
| `git log --merges 8ef23ec1d..HEAD` at the target | prints nothing |
