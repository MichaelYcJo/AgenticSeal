# Review round 1: 1796850564-a-crafter-reads-one-short-call-at-a-time

```iadd
target: 7d2b9c766 against release/next
```

A finding round over the whole branch, `8ef23ec1d..7d2b9c766`. The range holds the routing at `d30a048f9`, the frame at `5d0746098` and `a90587f16`, phase 1 from `7de3074cf` to `d01f421c3` with its Status cell at `a9db8ef39`, phase 2 from `39f7bd96f` to `0bbc93a7b` with its record at `d34db093f`, the orchestrator's real-path rows at `057a0a885` and `960e8133b`, and the framer's four folds at `cf5f85d3a`, `0c4203f75`, `754fc4a93` and `7d2b9c766`. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `trail/phases/phase-1.md` and `trail/phases/phase-2.md` whole at the target. The work item holds no `changelog.md` (finding 1). No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json` and no `File length` key, and the diff changes neither.

Carried, not re-established: the framer's readings G1 to G4 and G6 to G12 of `frame/design.md`, which rest on the Owlery transcripts and on the framer's probe sessions, and the orchestrator's real-path runs recorded in the closed rows of `gaps.md`. G5 was re-derived in one part, the share of the held results that came back as a failed call, because finding 3 rests on it. The phase records' `seen red` and mutation claims were read as claims and not run again. One of them was tested by a probe, the claim of `trail/phases/phase-2.md` that no write follows a link (finding 2).

The implementer's account was read as claims against the code. Claimed in `trail/phases/phase-1.md`: the hook reads the common git directory through `lib/optin.py#repo_root` and `lib/optin.py#git_common_dir`, which name the directory H2's `git rev-parse --git-common-dir` names. Found: `hooks/crafter-output-held.py:227` does that, and `lib/optin.py:127-149` answers a main worktree's `.git` directory without a process and asks git from the top of a linked worktree (read). The two readings differ only for a `cwd` inside the git directory itself, where `--show-toplevel` fails and the output passes whole. Claimed: the held file opens with `O_CREAT | O_EXCL` and mode `0o600`, and a link at `agentic-held/` or at the crafter's directory is refused. Found: `hooks/crafter-output-held.py:129-158` (read), held by `tests/hooks/test_crafter_output_held.py:383-402` (executed). Claimed in `trail/phases/phase-2.md`: "No write follows a link, as `SECURITY.md` *What is in scope* asks. A link at `agentic-reads/` makes the hook print nothing." Found: the hook prints nothing there, but a batch that ends the run removes a file through that link (finding 2, executed). Claimed: a crafter's last batch is its hand-back, which is no read, so a crafter that finishes leaves no count. Found: `hooks/crafter-reads-in-a-row.py:278-280` removes the count on any batch that is not a single read (read), so this holds wherever the hand-back is a tool call.

Each promise was read four ways. Rows *Long output held* to *Older harness* and *Reads line* to *Opening read* of `frame/design.md` *User scenarios & acceptance* are kept by the code, except where finding 3 says. Each is held by a case of `tests/hooks/test_crafter_output_held.py`, `tests/hooks/test_crafter_reads_in_a_row.py` or `tests/text/test_every_agent_reads_the_contract.py:422-450` (executed: 109 and 748 passed, `## Probes`). Phase 1's and phase 2's *Verified by* runs on the real path are the orchestrator's, and the closed rows of `gaps.md` name them with their sessions. The row *A/B run* and *Done when* item 4 stand open in `gaps.md` and name the party and the act the phase 2 cell names, so neither is a finding. H1 to H4 were compared word for word with `hooks/crafter-output-held.py`, `hooks/crafter-reads-in-a-row.py` and `hooks/hooks.json:54-73`, and they match, apart from what finding 3 names. Each `chosen` row of `frame/plan.md` *Alternatives considered* holds at the target. The subjects stand where *Scope* items 1 and 2 place them: each hook is a module of its own, and `hooks/hooks.json` and the tests only call them.

The two rows of `gaps.md` that name the proofer are answered here.

- *Hold fails open*, *Held files age out* and *Older harness*. The cases stand in for the first two. Each condition of *Hold fails open* has a case in `tests/hooks/test_crafter_output_held.py:244-402`. A directory that cannot be written has none of its own, but it raises an `OSError` at the same `os.mkdir` or `os.open` the file-at-the-path cases reach, and the `__main__` block catches every raise. `tests/hooks/test_crafter_output_held.py:404-445` holds *Held files age out* for files, for an empty directory past the age, for a young directory, and for a call that holds nothing. For *Older harness*, the case with no `agent_type` holds that part for both hooks. For a harness that ignores `updatedToolOutput`, the code shows the crafter gets the output whole: the hook writes the file and prints an object such a harness drops, and the file ages out (read). Whether a harness that has no `PostToolBatch` event still loads a `hooks/hooks.json` that names one is not settled by the hooks reference, so it is a row of `## Not judged`.
- The `O_EXCL` flag of `hooks/crafter-reads-in-a-row.py:225`. It stays. `_forget` removes the crafter's file just before the open, so the flag refuses only a link planted in that window. Planting one needs write access to the clone's git directory, which `SECURITY.md` *What is not* leaves out of scope. The flag costs one name in one expression and nothing at run time. Removing it would make the hook write through a link in that window, against `SECURITY.md` *What is in scope*. A case could reach it only by importing the module and replacing `_forget`, which no case file of `tests/hooks/` does. The guard holds no fact the frame states beyond the second `add` of `## Rule changes`, whose "never followed" the existing case at `tests/hooks/test_crafter_reads_in_a_row.py:369-392` holds for a link that stands before the batch. So the surviving mutant is named here and is no finding.

The new cases were read against their groups. Each case file is the only one whose `TARGET` names its hook, and `bin/agentic layout --pairs` printed no pair that names a new case (executed). `test_the_crafter_opens_the_files_its_frame_names_in_one_call` is the one case of its file that reads step 2 of `agents/crafter.md`.

Read and judged no finding:

- The first `add` of `frame/design.md` `## Rule changes` lists what the held-output hook reads and leaves out `tool_name`, which `hooks/crafter-output-held.py:200` reads. Its *When* column already says "each `Bash` call", so a reader of the settled row does nothing different.
- `NAMEABLE` is the same regular expression at `hooks/crafter-output-held.py:80`, `hooks/crafter-reads-in-a-row.py:79` and `lib/session_mark.py:39` (executed, `git grep -n "NAMEABLE\s*="`). Each hook's comment names the copy it follows, and no tool does anything wrong with the copies. A fix pass that touches the hooks could import it from `lib/session_mark.py`, which imports only `os` and `re`, once `LIB` is on the path.
- How the reads hook guesses that a `Bash` command only reads is left to the build by `frame/plan.md` *Alternatives considered*. Some writes pass as reads: `awk` with `system()` or `print >`, `git diff --output=<file>` and `sed`'s `w` command. A quoted lone `>` is taken as a redirection (read, `hooks/crafter-reads-in-a-row.py:86-125`). A wrong guess only adds or leaves out the line, which the module docstring says.

## Findings

### 1. The last phase closed with no `changelog.md`, so the work item has no fragment for the release note or the pull request body

```iadd
severity: must
kind: unforeseen defect
location: `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/changelog.md`
evidence: executed `git ls-tree -r --name-only 7d2b9c766 -- agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time`, which lists no `changelog.md`; executed `git grep -n -i changelog 7d2b9c766 -- agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time`, which prints nothing; read `agents/crafter.md:30`, `docs/layout/the-record-layout.md:80-83`, `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame/plan.md:61-63`
```

Why it matters: `agents/crafter.md:30` gives the crafter `changelog.md` "in the last phase", and `docs/layout/the-record-layout.md:82` states "The build's last phase writes the fragment". `frame/plan.md` *Phases* has two phases, and phase 2 closed at `0bbc93a7b` with its Status cell filled. No commit of the range adds the file, and neither phase record nor `gaps.md` names it as left. `agentic pr-body` copies the fragment into the pull request body. The release note is built from it at the tag, so without it this work ships with no entry. The inspector is spawned once "the changelog fragment is written".

The fix is a fix pass's new file. Below is a draft the fix pass checks against the tree before it commits. Every figure in it is one the frame or the hooks state at the target.

```markdown
### Changed

- **A crafter's long command output waits in a file, and the crafter sees its first and last lines (#1917).** A `Bash` result stays in an agent's context and is read again on every later call of its spawn. Where a crafter's command prints more than 6,000 bytes, stdout and stderr together, `hooks/crafter-output-held.py`, a `PostToolUse` hook on `Bash`, writes the whole output to `<git-common-dir>/agentic-held/<agent_id>/<tool_use_id>.txt`. The crafter receives a first line `Output held: <N> bytes at <path>` and then the output's first and last lines, 2,000 bytes at most, with one line counting what was left out. A command that names a held file gets its output whole. The hook removes held files older than 7 days when it next holds an output. It acts only for `agentic:crafter` and prints nothing for the session and every other agent.
- **A crafter whose reads go out one call at a time is told so (#1917).** `hooks/crafter-reads-in-a-row.py`, a `PostToolBatch` hook, counts a crafter's batches in a row that each hold one call that only reads. At the third, the crafter receives one line that reads which do not wait on each other's results go out in one message, as `skills/agent-contract/SKILL.md` rule 10 states. The count stands in a file under `<git-common-dir>/agentic-reads/`, removed when a batch ends the run. The hook refuses nothing and never stops the crafter.
- **The crafter opens the files its frame names in one call.** Step 2 of `agents/crafter.md` *Order of work* reads the work item's records in one call. In the next call it opens every file the frame's *Scope* items name that the tree holds, before any search of the tree for them.
- `README.md`, `README.ko.md`, `CONTRIBUTING.md` *House rules* and `SECURITY.md` name both hooks and the files they leave under the common git directory.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-10 | `agents/crafter.md` *Order of work* step 2 reads the work item's records in one call, then opens the files the frame's *Scope* items name in one call before any search for them; `hooks/crafter-reads-in-a-row.py` tells a crafter at its third single read in a row that independent reads go out in one message | in the 15 heaviest Owlery crafter spawns, 5,436 of the 5,916 calls that issued a tool issued one, though contract rule 10 asked for batches | https://github.com/MichaelYcJo/AgenticSeal/issues/1917 |
```

```iadd
verdict: fixed 72da036e1
answer: The fix pass wrote `changelog.md` from the round's draft after reading each figure against the tree at HEAD: 6,000 and 2,000 bytes are `THRESHOLD` and `KEPT` of `hooks/crafter-output-held.py`, 7 days is `AGE` of both hooks, the first line is `_shown`'s, the reads line comes at `RUN`, 3, and 5,436 of 5,916 is `frame/design.md` G7. It departs from the draft in three places. The first entry says the hook holds the output of a `Bash` call that succeeds and that a command exiting non-zero gets its output whole, since finding 3's fold at `bb21c8bc4` made that the frame's statement. The line between the first and last lines is described as counting the lines and bytes left out, which is what `_shown` prints. The third entry carries `(#1917)` like the other two. The `### Process changes` row is the draft's, owed because the diff changes `agents/crafter.md` (`docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*). No version moves: `frame/plan.md` *Operational impact* names none, and `routing.md` says the version moves at the release in a pull request of its own. `bin/test tests/github/test_publish_release_note.py` ran in the pass's narrow set (executed, exit 0).
```

### 2. A batch that ends a crafter's run removes a file through a link at `agentic-reads/`, outside the clone

```iadd
severity: should
kind: unforeseen defect
location: `hooks/crafter-reads-in-a-row.py:276-280`, `hooks/crafter-reads-in-a-row.py:33-41`, `tests/hooks/test_crafter_reads_in_a_row.py:369-392`
evidence: executed `bin/test tests/hooks/test_tmp_round1_probes.py -q -p no:xdist -s` in a `git clone --no-local` at 7d2b9c766 (probe 3 of `## Probes`); read `hooks/crafter-reads-in-a-row.py:204-227`, `CONTRIBUTING.md:506`, `SECURITY.md:66-79`
```

Why it matters: `main` computes `reads` and `path` at `hooks/crafter-reads-in-a-row.py:276-277`. A batch that is not a single read goes to `_forget(path)` at `:278-280`. Only `_keep` tests whether `reads` is a link, at `:222-223`, and `_keep` runs only for a single read. So where `agentic-reads` is a link to a directory outside the clone, a batch of two calls, an edit or the hand-back removes the file named for the crafter's `agent_id` in that directory. The probe planted the link and the file and sent one batch of two reads. The hook printed nothing and removed the file.

`CONTRIBUTING.md:506` says "The plugin's hooks write nothing outside the repository", and the module docstring at `:33-41` lists a link at `READS_DIR` among what the hook does nothing through. The case at `tests/hooks/test_crafter_reads_in_a_row.py:369-392` says "the hook writes nothing through it", but it sends only single reads, so it never reaches the removal. `trail/phases/phase-2.md` claims the same for the build. Planting the link needs write access to the clone's git directory, which `SECURITY.md` *What is not* leaves out of scope, so this is a correctness defect of the hook and not a security report. The `## Rule changes` row says only that the hook "prints nothing" for such a link, which stays true, so the frame needs no fold.

The fix adds a guard on the removal path and keeps `_keep`'s own test, which the existing case holds. Precondition: `os.path.islink` reads the link itself, without following it, on every platform the hook runs on. No other assumption is made.

```python
    reads = os.path.join(common, READS_DIR)
    path = os.path.join(reads, agent)
    if not alone:
        # A link at `READS_DIR` can name a directory outside the clone,
        # and the removal would reach a file there.
        if not os.path.islink(reads):
            _forget(path)
        return
```

The module docstring, `:37-38`, then reads "a directory that cannot be made and a link at `READS_DIR` each print nothing and remove nothing". The case's `reads` arm plants the crafter's file outside, ends the run, and reads that the file is still there:

```python
        if at == "reads":
            symlink_or_skip(str(outside), str(reads), directory=True)
            (outside / AGENT).write_text("1\n", encoding="utf-8")
            batches = [[call()]] * 3 + [[call(), call()]]
            assert lines_over(repo, batches) == ["", "", "", ""]
            assert (outside / AGENT).read_text(encoding="utf-8") == "1\n"
        ...
        assert sorted(os.listdir(str(outside))) == (
            [AGENT] if at == "reads" else ["n"]
        )
```

```iadd
verdict: fixed 7c5b42aeb
answer: `hooks/crafter-reads-in-a-row.py#main` now calls `_forget(path)` on a batch that ends the run only where `os.path.islink(reads)` is false, and the module docstring says the hook writes and removes nothing through a link at `READS_DIR`, a batch that ends the run among them; `458ea5f46` and `b85f34ab5` rewrapped that docstring paragraph and changed no word. The fix adds a guard to the way that stands and replaces no mechanism. The `reads` arm of `tests/hooks/test_crafter_reads_in_a_row.py::Test_main::test_refuses_a_link_on_the_counts_path` now plants the crafter's file outside the clone, sends three single reads and then a batch of two, and reads that the file is still there. Before the hook changed, it was seen red against the unfixed hook in the worktree, failing with `FileNotFoundError` at the line that reads `outside/<agent_id>` (executed, `bin/test tests/hooks/test_crafter_reads_in_a_row.py -q -p no:xdist -k link_on_the_counts_path`: 1 failed, 1 passed). After the change the whole file passed (71 passed). `agentic mutate hooks/crafter-reads-in-a-row.py` ran three mutants under `bin/test tests/hooks/test_crafter_reads_in_a_row.py -q -p no:xdist -x`: the guard replaced by `True`, the guard testing `path` in place of `reads`, and the removal replaced by `pass`. It printed `3 mutants, 3 red, 0 SURVIVED` (executed). The finding carries no `recurs:` line. The class, by contract rule 12's second method, is every write and removal under each hook's directory, read from both hooks' code at HEAD. In the reads hook: `_keep` raises on a link at `READS_DIR` before its `_forget` and its open, held by the same case's `reads` arm through the three single reads; `_prune` runs only after `_keep` returns; and `main`'s removal on a batch that ends the run was the defect, now guarded. In `hooks/crafter-output-held.py`: `_write` raises through `_directory` on a link at `HELD_DIR` or at the crafter's directory, held by `tests/hooks/test_crafter_output_held.py`'s link cases, and `_prune` runs only after `_write` returns. So no other path reaches a link. `trail/phases/phase-2.md` *Choices the frame names nowhere* says "No write follows a link" and stands as it reads, since it states phase 2's commit; at HEAD the hook also removes nothing through a link at `agentic-reads/`. The second `add` of `frame/design.md` `## Rule changes` says the count file is removed "when a batch ends the run" and lists a link at `agentic-reads/` among what prints nothing. HEAD contradicts neither, and the row does not say that nothing is removed through such a link, which the crafter's hand-back names for the orchestrator. Phase 2's *Verified by* run on the real path covers the changed branch, and it is a new open row of `gaps.md` `## Not verified` for the orchestrator (`a6b4d9d6f`).
```

### 3. A crafter's failed `Bash` call is never held, though the frame, the READMEs and the hook say any output past 6,000 bytes is

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame/design.md:185`, `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame/design.md:245`, `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame/design.md:262`, `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame/design.md:272`, `hooks/crafter-output-held.py:13-18`, `README.md:439-447`, `README.ko.md:435-442`, `CONTRIBUTING.md:524-528`, `SECURITY.md:37-40`
evidence: executed `python3 -I test_tmp_failed_share.py <the Owlery transcripts folder>` (probe 4 of `## Probes`); executed a Python `mmap` search of the Claude Code 2.1.335 executable for `PostToolUseFailure`, which printed the harness's own hook table rows "PostToolUse | Tool name | Run after successful tool" and "PostToolUseFailure | Tool name | Run after tool fails", and the failure event's input "tool_name, tool_input, tool_use_id, error, and is_interrupt"; executed a read of the crafter transcripts of this item's probe and A/B folders, where each failed `Bash` result has `is_error` true and a `toolUseResult` that is the string `Error: Exit code 1` and the output, not an object with `stdout` and `stderr`; executed `git grep -n -e "6,000" -e "6_000" -e "H1's threshold" -- README.md README.ko.md CONTRIBUTING.md SECURITY.md hooks agents agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame`
```

Why it matters: Claude Code runs `PostToolUse` after a tool call that succeeds and `PostToolUseFailure` after one that fails. A `Bash` command that exits non-zero is a failed call in the transcripts, with `is_error` set and the output folded into an error string. So `hooks/crafter-output-held.py`, registered on `PostToolUse` alone, never sees a crafter's failing command, and a failing run's long output reaches the crafter whole. No hook run on a failing call confirmed this, so the claim stands on the harness's own table and on the transcripts' shape. Even if a `PostToolUse` hook fired for a failure, its payload by the same table would carry `error` and no `tool_response`, so the hook would raise at `:206` and pass the output whole.

Row *Long output held* at `frame/design.md:245` says that when "a `Bash` call's output passes H1's threshold, then the result the crafter receives is H1". H1 at `:262` and *Scope* item 1 at `:185` say the same, with no condition on the exit status. HEAD contradicts that sentence for a failed call, and `agents/inspector.md` step 4 withholds on a frame sentence HEAD contradicts. The settled row of `:272` would tell a reader of `docs/running/what-a-script-gates.md` that the hook runs on "each `Bash` call". `README.md:439-447` and its Korean edition tell a person that output past 6,000 bytes is written under `agentic-held/`.

The share is small. Of 5,873 crafter `Bash` results past 6,000 bytes in the Owlery transcripts, 34 failed: 0.6% of the results and 0.4% of their bytes, since crafters mostly end a command in `; echo $?` as contract rule 1 asks. So G5's bound and row *A/B run*'s targets move by under one percent and stand. The defect is the sentences.

The frame's sentences are the framer's fold, and the others are a fix pass's. The search above is a sample under contract rules 12 and 19, since a statement in other words escapes it. It printed these statements of the condition: `frame/design.md:185`, `:245`, `:262` and `:272`, `README.md:441`, `README.ko.md:437`, `CONTRIBUTING.md:527`, `SECURITY.md:38` and `hooks/crafter-output-held.py:67`, whose constant stays. Every statement that says what is held gains the condition.

```markdown
<!-- frame/design.md:245, row Long output held, the Given / When / Then cell -->
Given a sub-agent whose `agent_type` reads `agentic:crafter`, when a `Bash`
call that succeeds prints output past H1's threshold, then the result the
crafter receives is H1 and the file of H2 holds the whole output. A call
that fails, as a command that exits non-zero does, runs Claude Code's
`PostToolUseFailure` event and not this hook, and its output reaches the
crafter whole.

<!-- frame/design.md:262, H1, its first sentence -->
A `Bash` output of a call that succeeds is held where its `stdout` and
`stderr` together pass 6,000 bytes.

<!-- frame/design.md:185, Scope item 1, and :272, the When column -->
... a `PostToolUse` hook on `Bash` that, inside a sub-agent whose
`agent_type` reads `agentic:crafter`, holds the output of a call that
succeeds past H1's threshold ...
| each `Bash` call that succeeds, of a subagent whose payload's `agent_type` reads `agentic:crafter` |

<!-- README.md:439-441 -->
- **`PostToolUse`**, after each `Bash` call of the plugin's crafter that
  succeeds, runs `hooks/crafter-output-held.py`. ... A command that exits
  non-zero, and one that names a held file, receives its output whole.
```

```python
# hooks/crafter-output-held.py, the module docstring after line 18
# (prose inside the docstring, shown here as a comment):
# Claude Code runs this event after a call that succeeds; a `Bash` command
# that exits non-zero runs `PostToolUseFailure` instead, so its output
# reaches the crafter whole.
```

`README.ko.md:435-437`, `CONTRIBUTING.md:525-527` and `SECURITY.md:37-38` take the same condition in their own words. In the Korean edition it is "성공한 `Bash` 호출", with a sentence that a command exiting non-zero receives its output whole.

```iadd
verdict: fixed 463da9e77
answer: The frame's sentences came from the framer's fold at `bb21c8bc4`, and the hook stays on `PostToolUse` alone, as the rejected row of `frame/plan.md` *Alternatives considered* states. This pass gave the condition to each other statement of what the hook holds. In `hooks/crafter-output-held.py`'s module docstring, the summary line and the threshold sentence now name a call that succeeds, and a new paragraph says a call that fails, as a command that exits non-zero does, runs `PostToolUseFailure`, which the plugin does not hook, so its output reaches the crafter whole. The pass also changed `README.md` and `README.ko.md` *What runs on your machine*, `CONTRIBUTING.md` *House rules* and `SECURITY.md`. The pass also gave the condition to the docstring of `tests/hooks/test_crafter_output_held.py`, a path the finding's `location:` does not name. The finding's listing command, run again at `b85f34ab5`, `git grep -n -e "6,000" -e "6_000" -e "H1's threshold" -- README.md README.ko.md CONTRIBUTING.md SECURITY.md hooks agents agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame` (executed), still prints these places. `CONTRIBUTING.md:526`, `README.ko.md:437`, `README.md:441` and `SECURITY.md:37` carry the condition in the same sentence or bullet. `frame/design.md:246`, `:263` and `:273` and `frame/plan.md:27` and `:63` are the fold's. `frame/design.md:81` (G5) and `:96` (G6) are readings dated to the frame's commit. `frame/design.md:247`, `:249` and `:282` and `frame/plan.md:32` state a threshold or a case and do not say which calls are held. `hooks/crafter-output-held.py:72` is the constant. A wider search, `git grep -n -i -e "crafter-output-held" -e "agentic-held" -e "output held" -e "long output" -e "long command output" -e "THRESHOLD" -- ':!agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/trail' ':!agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame'` (executed before the edits and again at `b85f34ab5`), found the case file's docstring, changed here. `README.md:483`, `README.md:495-498`, `README.ko.md:477` and `README.ko.md:487-489` stand, since they say what the hook hands the crafter or leaves for each output it held, not which outputs it holds. `hooks/crafter-output-held.py:200`, `main`'s docstring, stands for the same reason: it speaks of the payload the event hands the hook. `tests/behaviour/test_chain_hooks_hardening.py:529` stands too: a docstring that names the hook by its purpose in a history of hooks. Both searches are a sample under contract rules 12 and 19: a statement in other words escapes them, and the part they did not reach stands in the tree's prose outside these files. The held-output module's change is to its docstring alone, so no run on the real path can show a difference, and the pass wrote no `gaps.md` row for phase 1's run. The pass's narrow set, `bin/test tests/hooks tests/text tests/behaviour tests/skills/test_stamp.py tests/test_censuses.py tests/github/test_publish_release_note.py -q`, exited 0 at `b85f34ab5` with 1945 passed and 23 skipped (executed); the broad gate is `unverified` and is the orchestrator's. The account of the read of the range: the read ran at `a6b4d9d6f` with `bin/agentic range agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time --from 7d2b9c766 --out <scratch>/fix-1-2/range.txt --fix-pass`. It printed `agentic range: 7d2b9c766a0dfce63a9db85570522a0d0fc40dc3..a6b4d9d6fdb838c0ed93152c6af40e157f4ed6c5`, `wrote: ..., 886 lines`, `bytes: 107474 in the file, 96976 in its hunks, 10288 in its records`, `bound: 40 lines, printed hunks cut at it: 3`, and one `not printed whole:` line each for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`, since `--fix-pass` prints them by their hunks. The read reached line 886, the file's last. It found the module docstring line that `7c5b42aeb` left past the wrap in `hooks/crafter-reads-in-a-row.py`, corrected at `458ea5f46` and `b85f34ab5`, whose hunks `git -C /Users/michael/Documents/GitHub/AgenticSeal show --format= HEAD` and `git -C /Users/michael/Documents/GitHub/AgenticSeal show --format=%h HEAD` printed after each commit. Statements the read leaves standing: the second `add` of `frame/design.md` `## Rule changes`, as finding 2's close says, and the sentence of `trail/phases/phase-2.md` that finding 2's close names.
location: `tests/hooks/test_crafter_output_held.py:1-4`
```

## Confirmations

What matched: H4's two entries at `hooks/hooks.json:54-73` take the form of the other entries, `python3` then `py -3` then `exit 0`, and `tests/behaviour/test_chain_hooks_hardening.py` holds them (read; executed in the run of the cells' files).

What matched: H3's text at `hooks/crafter-reads-in-a-row.py:66-70` opens `Reads in a row:`, holds two sentences, and cites contract rule 10 by path and number. The hook prints only `hookSpecificOutput` with `additionalContext`, never `decision`, `continue` or `stopReason` (read; `tests/hooks/test_crafter_reads_in_a_row.py:79-87` executed).

What matched: *Scope* item 4 as folded at `7d2b9c766`. `agents/crafter.md:44-50` reads the records in one call and then opens the *Scope* files in one call before any search, and it keeps every record step 2 listed at the base (read; `tests/text/test_every_agent_reads_the_contract.py:422-450` executed).

What matched: *Scope* items 5 and 6. `HOOK_ENTRIES`, `HOOK_FILES` and `README_FACTS` take the new entries and files, and both README editions, `CONTRIBUTING.md` *House rules* and `SECURITY.md` name both hooks and the directories they leave (read; executed in the run of the cells' files).

What matched: `gaps.md` adds rows and removes none, and each open row names the party the phase's *Verified by* cell names (read, `git diff 8ef23ec1d..7d2b9c766 -- agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/gaps.md`).

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a Claude Code build that has no `PostToolBatch` event still loads the rest of a plugin's `hooks/hooks.json` that names one, or refuses the whole file and with it the `SessionStart`, `PreToolUse`, `PostToolUse` and `Stop` entries. Row *Older harness* reads this part "from the docs (G8, G9)", and the hooks reference describes the event, not how an older build treats an event key it does not know. Both builds on this machine, 2.1.331 and 2.1.335, know the event (executed, a byte search of each executable for `executePostToolBatchHooks`) | `hooks/hooks.json:64-73`, `agentory/threads/1796850564-a-crafter-reads-one-short-call-at-a-time/frame/design.md:252` | the orchestrator, from the oldest Claude Code the plugin supports, or the owner where no oldest build is stated |
| Whether a crafter that follows step 2 with one `Bash` call, such as one `cat` of every record, gets its records back held. `frame/design.md` alone passes 6,000 bytes, so that output would be held, and the crafter would spend a call reading the held file. A `Read` per record in one message is not held | `agents/crafter.md:44-47`, `hooks/crafter-output-held.py:200-213` | the orchestrator's A/B record, from side B's opening calls, which row *Opening read* already has it read |
| The suite, labelled `unverified`: the round ran only the case files the phases' *Verified by* cells name, by contract rule 2 | the broad gate of `agentory/config.json` | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/hooks/test_crafter_output_held.py tests/hooks/test_crafter_reads_in_a_row.py -q` in `<scratchpad>/1796850564-a-crafter-reads-one-short-call-at-a-time/round-1/clone` at 7d2b9c766 | exit 0, 109 passed |
| `bin/test tests/hooks tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py tests/behaviour/test_both_editions_carry_the_same_folds.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py tests/text/test_every_agent_reads_the_contract.py tests/skills/test_stamp.py tests/test_censuses.py -q` in the same clone | exit 0, 748 passed |
| `bin/test tests/hooks/test_tmp_round1_probes.py -q -p no:xdist -s` in the same clone. The probe makes a repository with `conftest.git_repo`, links `.git/agentic-reads` to a directory outside it that holds a file named for the crafter's `agent_id`, and sends one `PostToolBatch` payload of two `Read` calls through `test_core_start.start` | exit 1: the hook printed nothing and exited 0, and the file outside the repository was gone |
| `python3 -I test_tmp_failed_share.py <the Owlery transcripts folder>` in `<scratchpad>/1796850564-a-crafter-reads-one-short-call-at-a-time/round-1`. The probe reads each sub-agent transcript whose `meta.json` names `agentic:crafter`, and counts the `Bash` results past 6,000 bytes of UTF-8 by their `is_error` flag | 433 crafter spawns; 5,839 results succeeded with 75,950,576 bytes, and 34 failed with 324,166 bytes, 0.6% of the results and 0.4% of the bytes |
| `bin/agentic layout --pairs` in the same clone | exit 0; no pair names a case of `tests/hooks/test_crafter_output_held.py`, `tests/hooks/test_crafter_reads_in_a_row.py` or the new case of `tests/text/test_every_agent_reads_the_contract.py` |
