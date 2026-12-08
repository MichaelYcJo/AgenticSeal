# Review round 1: 1796686612-mutate-restores-the-original-after-an-ended-run

```iadd
target: 10ff54a62 against e8a519ff1
```

The first finding round of #1863, over the branch at `10ff54a62` against `e8a519ff1`, the tip of the release branch on 2026-12-08. No earlier round exists, so nothing is carried: every fact below was opened at the target, in a `git clone --no-local` under the proofer's scratch directory. The implementer's account read as claims is `trail/phases/phase-1.md`, `gaps.md`, `changelog.md` and the commit messages.

No case holds a copy a start cannot open (`skills/verify/scripts/mutation_copy.py:320-326`) or a target that stands and cannot be read (`skills/verify/scripts/mutation_copy.py:264-274`). Neither is a fact the frame states (finding 8), so the gap is named here and opens no finding.

## Findings

### 1. On Windows the copy is written through a text-mode descriptor, so a start refuses every left copy instead of restoring it

```iadd
severity: must
kind: promise not shown
location: `skills/verify/scripts/mutation_copy.py:172`, `skills/verify/scripts/mutation_copy.py:235-236`
evidence: read `skills/verify/scripts/mutation_copy.py:172`, `skills/verify/scripts/mutation_copy.py:177`, `skills/verify/scripts/mutation_copy.py:218`, `skills/verify/scripts/mutation_copy.py:235`, and the standard library's `tempfile.py:56-58` under the clone's interpreter; not executed, since no Windows host was in reach
```

Why it matters: *Scope* item 2, S7 and `changelog.md` promise that on Windows "a run ended by anything but Ctrl-C is restored by the next start". `Copy.create` opens the copy with `os.O_CREAT | os.O_EXCL | os.O_RDWR` (`mutation_copy.py:172`) and wraps the descriptor with `os.fdopen(descriptor, "r+b")` (`mutation_copy.py:177`). On Windows, `os.open` without `os.O_BINARY` returns a C runtime descriptor in text mode, and the `b` of `fdopen` does not change that mode. The standard library's `tempfile` adds `os.O_BINARY` to its own `os.open` flags for this reason (`tempfile.py:56-58`). The runtime's write then turns each `\n` of the first line and of the original into `\r\n`.

The run's own restore reads through the same text-mode handle (`Copy.original_bytes`), which turns them back, so the in-run restore likely holds. A start opens the copy with `open(path, "r+b")` and reads the bytes as they stand on disk. `_readable` (`mutation_copy.py:218`, `:235`) hashes bytes holding `\r\n` against `original`, which was taken over `\n`, so for any original that holds a newline the start refuses the copy as one it cannot read. The person reading that refusal is told the original's bytes follow the copy's first line, and those bytes hold `\r\n` where the original held `\n`. A text-mode read also stops at a byte `0x1A`, so an original holding one would not be restored in the run either. The Windows leg should show this on `test_accepts_a_target_holding_a_mutant_the_copy_names_and_restores_it` (`tests/skills/test_mutation_copy.py:153`) and on every other case of `Test_start` that restores.

The fix pass owes a case that reads the copy's bytes from disk with a binary read after the copy ends, which the Windows leg runs. Finding 2's snippet is such a case.

```python
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            # O_BINARY exists on Windows alone and is 0 elsewhere: without it
            # the descriptor is in text mode there, and every `\n` is written
            # as `\r\n`. Precondition: none.
            descriptor = os.open(
                path,
                os.O_CREAT | os.O_EXCL | os.O_RDWR | getattr(os, "O_BINARY", 0),
                0o644,
            )
```

```iadd
verdict: fixed 76ec1802c
answer: `Copy.create` ORs `getattr(os, "O_BINARY", 0)` into its `os.open` flags, as the proofer's snippet has it; `Test_Copy::test_accepts_a_copy_opened_in_binary_mode_on_every_platform` gives `os.O_BINARY` a stand-in bit, strips it before the real call and asserts every open of the copy carries it, seen red against the code before the change (6 cases red in the first run) and red under the mutant that drops the `getattr` term in `agentic mutate`; only the Windows leg shows the bytes on disk hold no `\r\n`, so `gaps.md` `## Not verified` names the orchestrator, which reads that leg in CI
location: `tests/skills/test_mutation_copy.py`
```

### 2. A case of `Test_Copy` reads the copy through a second handle while the run's lock is held, which the Windows lock refuses

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_mutation_copy.py:98-116`
evidence: read `tests/skills/test_mutation_copy.py:105`, `skills/verify/scripts/mutation_copy.py:115-117`, `tests/skills/test_mutation_check.py:481-483`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/gaps.md:8`
```

Why it matters: `test_accepts_a_target_and_writes_one_json_line_then_the_originals_bytes` opens `copy.path` a second time and reads it at line 105 while the `Copy` it created still holds its lock. On Windows the lock is `msvcrt.locking` over the first byte (`mutation_copy.py:115-117`), and a second handle cannot read a locked range, even in the same process. The build knows this: `POSIX_READ` (`tests/skills/test_mutation_check.py:481-483`) skips the cases of `Test_main` that read the copy during a run, for that reason, and `gaps.md:8` says those cases are skipped on Windows. This case carries no such mark, so the Windows leg the orchestrator reads before the pull request opens should fail on it, whatever finding 1's fix does.

```python
    def test_accepts_a_target_and_writes_one_json_line_then_the_originals_bytes(
        self, tmp_path
    ):
        repo = git_repo(tmp_path / "repo")
        target = a_target(repo)
        copy = mod.Copy.create(str(target), ORIGINAL, [mod.sha256(MUTANT)])
        assert copy.original_bytes() == ORIGINAL
        # Windows locks the first byte against every other handle, so the bytes
        # on disk are read once the run's lock is released.
        copy.kept = True
        copy.end()
        try:
            with open(copy.path, "rb") as f:
                first, newline, rest = f.read().partition(b"\n")
            assert newline == b"\n" and rest == ORIGINAL
            assert json.loads(first) == {
                "format": 1,
                "target": os.path.realpath(target),
                "original": mod.sha256(ORIGINAL),
                "mutants": [mod.sha256(MUTANT)],
            }
        finally:
            os.remove(copy.path)
```

```iadd
verdict: fixed 76ec1802c
answer: The case now reads `original_bytes()` while the lock is held, then ends the copy with `kept` set and reads the file with a binary read after the lock is released, as the proofer's snippet has it, and removes the copy itself; the Windows leg is named in `gaps.md` `## Not verified` for the orchestrator to read in CI
```

### 3. An exception inside the start leaves `main` as a traceback at exit 1, `SURVIVED`'s code

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/mutation_check.py:871`, `skills/verify/scripts/mutation_copy.py:356`
evidence: executed `bin/test tests/skills/test_tmp_proofer.py -q -p no:xdist -s`, cases `test_tmp_start_remove_raising_escapes_main` and `test_tmp_start_restore_then_remove_raising_escapes_main`; read `skills/verify/scripts/mutation_check.py:869-879`, `skills/verify/scripts/mutation_check.py:929-939`, `skills/verify/scripts/mutation_copy.py:130-140`
```

Why it matters: `main` calls `mutation_copy.start(args.path)` at line 871, before the `try` that opens at line 879. Its own comment at lines 930-933 says why every other exception is caught: "Left to Python, an uncaught exception exits 1, which is SURVIVED's code". Inside `start`, the removal of a decided copy (`mutation_copy.py:356`, through `_remove` at `:130-140`) is in no `try`. Where the copies directory cannot be written, `os.remove` raises `PermissionError`, and the race of finding 4 raises `FileNotFoundError` at the same call.

The probe left a copy whose target held the original, made the copies directory read-only and ran the command on another file: exit 1, nothing on standard output, a `PermissionError` traceback on standard error. With the target holding the mutant, the start wrote the original back and then exited 1 the same way, with no `restored:` line printed, and the copy still stood. So every later start in that work tree exits 1 until a person makes the directory writable, and `agentic mutate … && agentic mutate …` reads each as a unit nothing watches. S16 refuses at exit 2 and names the place where the run's own copy cannot be written. The start's removal meets the same directory and is not held to it.

The first snippet names the place and keeps the `restored:` line already appended. The second catches whatever else the start raises.

```python
        for path, handle, action, meta, original in plan:
            if action == "restore":
                line = _restore(path, handle, meta, original)
                if line:
                    lines.append(line)
                    refused = True
                    continue
                lines.append(
                    f"restored: {meta['target']} held a mutant of a run that "
                    f"ended; its original is written back from {path}, and the "
                    f"copy is removed."
                )
            try:
                _remove(path, handle)
            except OSError as exc:
                # `_remove` has closed the handle; `finally` closes it again,
                # which a closed file allows.
                lines.append(
                    f"refused: the copy {path} could not be removed "
                    f"({type(exc).__name__}: {exc}). Remove it once "
                    f"{meta['target']} holds what it should."
                )
                refused = True
                continue
            held.remove((path, handle))
        return lines, refused
```

```python
    # A start decides the copies ended runs left before it reads its own
    # target, so a mutant left on disk is never held as the original.
    try:
        left, refused = mutation_copy.start(args.path)
    except Exception as exc:
        # Left to Python, an exception exits 1, which is SURVIVED's code.
        print(
            f"{COULD_NOT_RUN}: the start could not decide the copies ended runs "
            f"left ({type(exc).__name__}: {exc}). No verdict.",
            flush=True,
        )
        return 2
```

```iadd
verdict: fixed 76ec1802c
answer: `main` wraps `mutation_copy.start` in a `try` whose `except Exception` prints `could not run` and returns 2, and `start` takes a `say` callback so each `restored:` line is printed as its restore lands and a later failure does not lose it; the fix is written in my own words and not the proofer's first snippet, which prints `refused:` where the start may already have written a target, as the orchestrator's row of 2026-12-08 in `frame/plan.md` *Judgments of the run* rules for this end; held by `Test_start::test_says_each_line_as_its_restore_lands_though_a_later_removal_raises`, seen red before the `say` parameter existed
```

### 4. The start locks a copy it opened earlier and never checks that the path still names that file, so it can act on a copy whose run has ended

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/mutation_copy.py:317`, `skills/verify/scripts/mutation_copy.py:327`
evidence: executed `bin/test tests/skills/test_tmp_proofer.py -q -p no:xdist -s`, cases `test_tmp_stale_handle_after_the_run_ends` and `test_tmp_stale_handle_restores_over_a_new_run`; read `skills/verify/scripts/mutation_copy.py:130-140`
```

Why it matters: S12 says a run beside another neither reads, restores nor removes the other's copy or target. `start` opens each copy at line 317 and takes its lock at line 327. A run that ends between those two acts unlinks the path and closes its handle (`_remove`, lines 137-140), which releases the lock. The start then locks the unlinked file, reads the ended run's whole copy, and acts on a path that now names another file or none.

The probe drove that window by ending the live copy inside a patched `_lock`. Where the run had restored its target, the start's removal raised `FileNotFoundError`, which leaves `main` at exit 1 (finding 3). Where a second run on the same target had already created its copy at the same path and written its mutant, the start printed `restored:`, wrote the original over that run's mutant, and removed the second run's copy while that run held its lock. That run then measures its cases against the original and reads `SURVIVED` for a mutant that was not on disk. The window is the few microseconds between the open and the lock, so this is rare, and the usual guard for a lock file closes it. On Windows the run's own removal meets the start's open handle instead, and `os.remove` there likely raises in the run's `copy.end()`, which turns a verdict into `could not run`. That half is a row of `## Not judged`.

```python
            if not _lock(handle):
                handle.close()
                if path == mine:
                    lines.append(
                        f"refused: a run is in progress on {os.path.realpath(target)}; "
                        f"it holds {path}. Nothing was written."
                    )
                    refused = True
                continue
            # The run that held the copy can end between the open and the lock,
            # and the path then names another run's copy or none. Precondition:
            # `os.path.samestat` compares device and file index, which
            # `os.stat` fills on POSIX and on Windows alike.
            try:
                same = os.path.samestat(os.fstat(handle.fileno()), os.stat(path))
            except OSError:
                same = False
            if not same:
                handle.close()
                continue
            held.append((path, handle))
```

```iadd
verdict: fixed 76ec1802c
answer: `start` compares `os.fstat` of the opened handle with `os.stat` of the path through `os.path.samestat` after the lock and skips a copy whose path names another file or none, as the proofer's snippet has it; `Test_start::test_skips_a_copy_whose_run_ended_between_the_open_and_the_lock` opens the window by ending the copy inside a patched `_lock` and runs as `gone` and `new-run`, seen red before the change, and the first start left of the `FileNotFoundError` skip is held by `test_skips_a_copy_gone_from_its_path_when_the_start_opens_it` after a mutant on that `except` survived the first run; on Windows the run's own removal against the start's open handle is not judged here and stays a row of the proofer's `## Not judged` for the Windows leg
```

### 5. The verify file and the module docstring say the command writes nothing to git or to the work tree but the file it is named, and its start writes another file

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/agentic-mutate.md:77-78`, `skills/verify/scripts/mutation_check.py:124-126`
evidence: executed `git grep -n -i -E "writes nothing to git|nothing to the work tree|to the work tree but" -- . ':!agentory/threads'` at the target, which printed those two places; read `skills/verify/scripts/mutation_copy.py:171-172`, `skills/verify/scripts/mutation_copy.py:369-370`
```

Why it matters: `skills/verify/agentic-mutate.md:77-78` says "it writes nothing to git or to the work tree but the file it is named", and `mutation_check.py:124-126` says the same in the module docstring. The start writes the original back to any file of the work tree whose left copy names a mutant (`mutation_copy.py:369-370`, S7), which is not the file the command is named. The run also creates its copy inside the git directory (`mutation_copy.py:171-172`). A builder that reads the verify file before running the command on `b.py` learns that every other file is left alone, and the same paragraph then says the opposite. The search is a sample: a sentence saying this in other words would escape it. The two places it printed are the ones the snippets cover.

For `skills/verify/agentic-mutate.md`:

```markdown
say. That is the one thing the command reads from git. It writes the copy
there and nothing else to git, and to the work tree it writes the file it is
named and, at its start, a file an ended run left holding a mutant. The run
holds a lock on
```

For the module docstring of `skills/verify/scripts/mutation_check.py`:

```text
The only thing it reads from git is where the git directory is, to place the
copy. It writes the copy there and nothing else to git, and to the work tree
it writes the file it is named and, at its start, a file an ended run left
holding a mutant.
```

```iadd
verdict: fixed 76ec1802c
answer: Both sentences are rewritten as the proofer's snippets have them, in `skills/verify/agentic-mutate.md` and in the module docstring of `skills/verify/scripts/mutation_check.py`, and the verdict list and the docstring's table now state what each word of a start's line says; the finding's search, `git grep -n -i -E "writes nothing to git|nothing to the work tree|to the work tree but" -- . ':!agentory/threads'`, run again after the last fix commit, prints none
```

### 6. `frame/design.md` G4 holds a real user path, which the census of every tracked file refuses

```iadd
severity: must
kind: acted-on record
location: `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:44`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:46`
evidence: executed `bin/test tests/skills/test_mutation_copy.py tests/skills/test_mutation_check.py tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q`, which printed `1 failed, 149 passed`
```

Why it matters: the crafter's claim holds. `test_every_file_no_module_file_declares_meets_every_census` refuses `frame/design.md:44` and `:46`, each with `real_identifiers: /Users/x/ is a real user path, and fixtures use /Users/x/` (the user's name is written here as `x`, since the record is a tracked file the same census reads). The broad gate runs that case, so the frame as it stands fails the gate before the inspector can be spawned. The coordinate G4 states is the framer's measurement, and only the user's name has to go.

```markdown
- G4 `executed`. `git rev-parse --absolute-git-dir`, run in
  `skills/verify` of this worktree, printed
  `/Users/x/Documents/GitHub/AgenticSeal/.git/worktrees/fix-1863`;
  run in `skills` of the main checkout of the same clone, it printed
  `/Users/x/Documents/GitHub/AgenticSeal/.git`; run in a directory
```

```iadd
verdict: fixed 8c9986325
answer: The framer's fold `8c9986325` writes G4's home directory as `<home>`; `tests/behaviour/test_every_tracked_file_meets_every_census.py` passes at `76ec1802c`, with the record of finding 7 corrected beside it
```

### 7. The phase record quotes the census's refusal with the real user path, so the census refuses the phase record too, and the fold of the frame alone leaves it red

```iadd
severity: must
kind: acted-on record
location: `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/trail/phases/phase-1.md:5`
evidence: executed the run of finding 6, which also printed `trail/phases/phase-1.md:5: real_identifiers: /Users/x/ is a real user path, and fixtures use /Users/x/`, the user's name written here as `x`
```

Why it matters: line 5 of `trail/phases/phase-1.md` quotes the census's refusal of the frame, and the quote holds the user path itself, so the census refuses line 5 as well. `gaps.md:7` and `trail/phases/phase-1.md:5` and `:37` name `frame/design.md` as the only file the census refuses. The orchestrator, acting on them, folds G4 and runs the broad gate, which fails again on the phase record.

```markdown
`tests/behaviour/test_every_tracked_file_meets_every_census.py` refuses it with `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:44: real_identifiers: /Users/x/ is a real user path, and fixtures use /Users/x/` (the user's name written as `x`), and again at line 46.
```

```iadd
verdict: fixed 76ec1802c
answer: Line 5 of `trail/phases/phase-1.md` quotes the census's refusal without the user path, in words, so the census passes on it; that is a sentence false of its own commit, which a repair may correct; the same file's other sentences that the fix pass made false of HEAD stay as they read, among them its account of the `refused:` line for a restore that did not land, which HEAD prints as `not restored:`
```

### 8. The start decides cases the frame names nowhere: three refusal classes beyond S9 and S10, and its own restore that does not land

```iadd
severity: should
kind: frame gap
location: `skills/verify/scripts/mutation_copy.py:235-236`, `skills/verify/scripts/mutation_copy.py:320-326`, `skills/verify/scripts/mutation_copy.py:264-274`, `skills/verify/scripts/mutation_copy.py:344-350`, `skills/verify/scripts/mutation_copy.py:306-310`
evidence: read `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:159-162`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/design.md:184`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/frame/plan.md:66-69`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/trail/phases/phase-1.md:15-16`, `skills/verify/scripts/mutation_check.py:45-47`
```

Why it matters: the phase record (`phase-1.md:15-16`) claims these as frame gaps the build filled, and the code holds them. S9 names a target that holds neither the original nor a mutant, or no longer exists. S10 names a first line that is no JSON object of H1, or a `format` that is not `1`. S7 says the start compares the written bytes' sha256 with `original`, and stops there. The build took four more choices:

- (a) a copy whose bytes after the first line do not hash to `original` is refused as a copy that cannot be read (`mutation_copy.py:235-236`);
- (b) a copy the start cannot open is refused, and nothing is written (`:320-326`);
- (c) a target that stands and cannot be read is refused like one that is gone (`:264-274`);
- (d) where the start's own restore does not land, it prints a line opening `refused:`, goes on to restore and remove the other copies, and ends at exit 2 (`:344-350`).

Each refuses or keeps the copy, which is the cheaper mistake by `frame/plan.md` *Operational impact*, so the code is not wrong on its face. Three readers break on what the frame does not state. The settle writes the `to` of `## Rule changes` (`frame/design.md:184`) into the policy row of *The checks*, and its refusal list holds none of (a) to (d). `agentic pr-body` copies *Operational impact*, whose failure direction (`frame/plan.md:66-69`) lists the same refusals and none of these. Under (d), a builder reads `refused` against the verdict table, which says of a refusal that "nothing was written" and counts "a start refused one" among them (`mutation_check.py:45-47`), and against the start's docstring (`mutation_copy.py:306-310`), which says that where a copy is refused nothing was written to any target. Yet the start may have written the refused target, partly or whole, and other targets beside it. The framer answers each with a handover row, a `chosen` row or a `left to the build` row.

```text
The choices the frame leaves open, for the framer's fold:
- whether a left copy whose bytes after the first line do not hash to
  `original` is refused, and under which scenario and refusal class;
- whether a copy the start cannot open, and a target that stands but cannot
  be read, are refused, and whether S9's "no longer exists" covers the second;
- what the start does where its own restore of a left copy does not land:
  the verdict word its line opens with (`refused` or `not restored`), whether
  it goes on to the other copies, and what the verdict table and the start's
  docstring then say of what was written;
- whether `## Rule changes` `to` and `frame/plan.md` *Operational impact*
  name the refusals the frame settles on.
```

```iadd
verdict: fixed 76ec1802c
answer: The build meets the fold `8c9986325`: a copy that cannot be opened and a target that stands and cannot be read are refused (S9, S10) with cases on POSIX, `_restore` returns a `not restored:` line, `start` keeps that copy, restores and removes the others and returns for exit 2 (S19, H2) with `Test_start::test_refuses_a_restore_that_did_not_land_as_not_restored_and_goes_on`, and the changelog fragment, `skills/verify/agentic-mutate.md`, the verdict table and the docstrings of `mutation_check.py` and of `mutation_copy.py` say what H2 says; a copy gone from its path at the open is skipped; mutants of the build seen red are the `O_BINARY` term, the `samestat` guard, the `not restored` branch and the `say` guard, and the one that survived, the `FileNotFoundError` skip, is closed by `test_skips_a_copy_gone_from_its_path_when_the_start_opens_it` The account of the read of the range: I ran `bin/agentic range --from 10ff54a62 --out <scratch>/range-fix1.txt --fix-pass agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run` at HEAD `d1a0e096d`, which printed the hunks of `changelog.md`, the frame, `trail/rounds/round-1.md`, `agentic-mutate.md`, `mutation_check.py`, `mutation_copy.py` and `tests/skills/test_mutation_copy.py` with `gaps.md` and `changelog.md` whole, and read the 1382 lines it wrote from the first to the last; the read found a docstring that called a restore that did not land a refusal and a citation that wrapped past its line, both corrected in `d1a0e096d`, and no sentence of the range that disagrees with H2.
location: `skills/verify/agentic-mutate.md`, `skills/verify/scripts/mutation_check.py`, `agentory/threads/1796686612-mutate-restores-the-original-after-an-ended-run/changelog.md`
```

## Confirmations

What matched: H1, word for word, at `skills/verify/scripts/mutation_copy.py:99-106`, `:143-194` and `:109-127`: the place under `git rev-parse --absolute-git-dir` run in the target's directory, with the sha256 of the real path as the name; `<target>.agentic-mutate` where git exits non-zero or cannot start, through `lib/gitcmd.py#Failed`; one JSON line with the four keys and no newline inside, then the bytes; the create, write, flush and `fsync` before the baseline (`skills/verify/scripts/mutation_check.py:547`, `:610`); `fcntl.flock` with `LOCK_EX` and `msvcrt.locking` over the first byte; removal once the last restore lands and a kept copy where it did not; a locked copy of another target skipped unread. Read.

What matched: the `chosen` rows of `frame/plan.md` *Alternatives considered*. The start decides before the run reads its target (`skills/verify/scripts/mutation_check.py:871` before `:543` and `:601`). The copy is written before the baseline. `SIGTERM` and `SIGHUP` raise `Signalled`, a `KeyboardInterrupt`, on POSIX from the main thread (`:766-790`). The copy and the start stand in a module of their own, and `mutation_check.py` calls into it as wiring. Read.

What matched: S1 to S7, S11, S12, S13, S14, S16 and S18 each have the case the frame names, in `tests/skills/test_mutation_check.py` and `tests/skills/test_mutation_copy.py`. They passed in the narrow run of finding 6, which printed `1 failed, 149 passed`, the one failure being the census. Executed on macOS.

What matched: S17. `test_the_texts_state_the_copy_the_next_start_and_the_two_signals` pins both texts, and the diff of `skills/verify/agentic-mutate.md` and `skills/implement/SKILL.md` drops "Nothing is read from git", "the bytes it read" and the restore from the commit made before the run. `phase-1.md:10` names the one place outside G6 that the build found, `argparse`'s description, changed in `afb248bbf`. Read, apart from finding 5.

What matched: `bin/agentic layout --check tests/skills/test_mutation_copy.py` exited 0, and `bin/agentic layout --pairs` over both test files printed `0 pairs`. Executed.

What matched: the crafter's real-path runs at `d6a120c14` and its account of mutants seen red are read as the phase record states them, not re-run. The cases they name hold the guards they say: a removed guard in `start` or in `_put_back` fails the assertion the case names. Read.

What matched: `gaps.md` `## Not verified` names the orchestrator for the broad gate and for the Linux and Windows legs, as phase 1's *Verified by* cell gives them. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the copy holds `\r\n` on Windows (finding 1) and whether the Windows leg fails on the case of finding 2; this round read both and ran neither | `skills/verify/scripts/mutation_copy.py:172`, `tests/skills/test_mutation_copy.py:105` | the orchestrator, which reads the suite's Windows leg in CI before the pull request opens |
| On Windows, whether a start's open handle makes a run's `os.remove` in `copy.end()` raise, turning a verdict into `could not run` | `skills/verify/scripts/mutation_copy.py:130-136` | the fix pass of finding 4, and the orchestrator through the Windows leg |
| The Linux leg of the suite for the lock, the signals and the kill | `tests/skills/test_mutation_copy.py`, `tests/skills/test_mutation_check.py` | the orchestrator, which reads the suite's Linux leg in CI |
| The broad gate at the target, labelled `unverified` by the build | the whole suite, lint and typecheck | the orchestrator (contract rule 2) |
| Owlery's run of 2026-12-05 that the issue cites | `frame/design.md` G9 | the orchestrator, where the pull request quotes it |

## Probes

| Command | Result |
|---|---|
| `bin/test` over the six files of finding 6, in the clone | `1 failed, 149 passed`. The failure was `test_every_file_no_module_file_declares_meets_every_census`, on `frame/design.md:44`, `:46` and `trail/phases/phase-1.md:5` |
| `bin/test tests/skills/test_tmp_proofer.py -q -p no:xdist -s`, first run | three probes passed. The fourth failed in the probe's own code: its patched `_lock` called `Copy.create`, which calls `_lock` again. Corrected, and the file run once more |
| the same, second run | `4 passed`. A start whose removal meets a read-only copies directory: exit 1, empty standard output, `PermissionError` traceback. The same with the target holding the mutant: the target written back to `VALUE = 1`, exit 1, no `restored:` line. A copy whose run ends between the start's open and lock: `FileNotFoundError` out of `start`. The same where a second run's copy stands at the path and the target holds its mutant: `restored:` printed, the target written to `VALUE = 1`, the second run's copy removed |
| `bin/agentic layout --check tests/skills/test_mutation_copy.py` | exit 0, `1 files read, 0 refused`, two report lines for functions with no class of their own |
| `bin/agentic layout --pairs tests/skills/test_mutation_copy.py tests/skills/test_mutation_check.py` | exit 0, `0 pairs` |
| `git grep -n -i -E "writes nothing to git\|nothing to the work tree\|to the work tree but" -- . ':!agentory/threads'` | `skills/verify/agentic-mutate.md:78` and `skills/verify/scripts/mutation_check.py:125` |
