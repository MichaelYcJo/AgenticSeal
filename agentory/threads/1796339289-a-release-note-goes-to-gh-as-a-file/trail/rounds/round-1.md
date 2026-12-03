# Review round 1: 1796339289-a-release-note-goes-to-gh-as-a-file

```iadd
target: f373343de against origin/release/next
```

The round reviewed the whole branch against `origin/release/next` at `f8d890656`, its merge base. It worked in a `git clone --no-local` of the branch at `f373343de`. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`. No `agentory/parity.json` is declared, and `agentory/config.json` holds no `Pact` key and no `File length` key.

## Findings

### 1. The frame promises a note file with LF line ends, and the build rightly writes the note's own line ends, a reading's CRLF among them

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796339289-a-release-note-goes-to-gh-as-a-file/frame/design.md:21`, `agentory/threads/1796339289-a-release-note-goes-to-gh-as-a-file/frame/plan.md:13`
evidence: executed `git grep -n -F 'LF line ends' -- agentory/threads/1796339289-a-release-note-goes-to-gh-as-a-file .github tests/github` at `f373343de`; read `.github/scripts/publish_release_note.py:987-1001`, `.github/scripts/release_readings.py:203-225`, `.github/scripts/publish_release_note.py:1095`
```

Why it matters: *Scope* item 1 (`frame/design.md:21`) and the `chosen` row of *Alternatives considered* (`frame/plan.md:13`) both say the unit writes the note "as UTF-8 with LF line ends". The build does something else. `publish_release_note.py#notes_file` opens the file with `newline=""`, so it writes BODY's line ends untranslated, and its docstring says "with its line ends as they are". The build is right, and the frame is not. `publish_release_note.py:1095` passes the body through `release_readings.place`, which places each reading through `release_readings.py#as_text`. That docstring says a reading's line "keeps its own ending", and that ending may be `\r\n` or a lone `\r`. So a note that carries a reading written with CRLF line ends holds CRLF bytes, and the old `--notes` call passed them to `gh` unchanged. The unit keeps that behaviour. The frame's failure-scenario cell states the same intent: "its bytes are the note's on every platform".

A round holds a `chosen` row word for word. A fix pass or a later round that reads these two sentences as written would normalise the file to LF. That fix would rewrite the endings `as_text` keeps on purpose, and it would change the note `gh` publishes from the note the script built. The search printed the two frame lines and no other statement of the fact in the work item, the scripts or their cases. It also printed `tests/github/test_publish_release_note.py:1687`, which describes that case's own all-LF note and stays as it is. It printed `durations_union.py` lines too, which are a different file's fact. The search is a sample (contract rules 12 and 19), so a statement in other words would escape it. The framer owns both lines, and a fold rewrites them:

```markdown
1. One unit of `publish_release_note.py` writes a note to a file in a temporary directory, as UTF-8 with the note's own line ends and no translation of them, and yields its path; `create` and both `gh release edit` calls of `release_mark.py` pass `--notes-file <path>` and no `--notes` (S1, S2).
```

```markdown
| A temporary directory per call holding one file, written as UTF-8 with the note's own line ends and no translation of them, removed when the call returns | none found: the file is closed before `gh` opens it, and its bytes are the note's on every platform (G5) | chosen |
```

```iadd
verdict: fixed 63ebe1c48
answer: The session, which drew this frame, folded both lines as the paste-ready fix gives them, in 63ebe1c48; the build already wrote the note's own line ends, so no code changed for this finding. `git grep -n -F 'LF line ends' -- agentory/threads/1796339289-a-release-note-goes-to-gh-as-a-file .github tests/github`, run again at b1dfffc4a, prints no line of this item's frame or scripts: it prints G5 of `frame/design.md:15`, which states what Windows' text mode writes and stays; this record's own finding; `durations_union.py:14` and `:134` and `tests/github/test_durations_union.py:101`, another file's fact; and `tests/github/test_publish_release_note.py:1688`, which describes that case's own all-LF note and stays. The pass also took the round's first *Not judged* row, which names the orchestrator: Linux's `valid_arg_len` in `fs/exec.c` compares the argument's length with its closing NUL against `MAX_ARG_STRLEN`, 131,072, so an argument of 131,072 bytes or more is refused, and b1dfffc4a rewrites the bound in `publish_release_note.py#notes_file`'s docstring, the comment over `ARG_BOUND` in `tests/github/test_publish_release_note.py` and `changelog.md` to say so (read from the kernel source as the session knows it, not opened in this run); `frame/design.md` S3 and the `test_release_mark.py` case, which speak of a note past the bound, stay. Closing read: `bin/agentic range --from f373343de --fix-pass --out <scratchpad>/1796339289-a-release-note-goes-to-gh-as-a-file/fix-1.txt agentory/threads/1796339289-a-release-note-goes-to-gh-as-a-file` wrote 169 lines, the hunks of `publish_release_note.py`, `changelog.md`, `frame/design.md`, `frame/plan.md`, `trail/rounds/round-1.md` and `tests/github/test_publish_release_note.py`, then `gaps.md` and `changelog.md` whole; read whole, HEAD contradicts none of them. Narrow set at b1dfffc4a: `uv run --no-project tests/run_tests.py tests/github/test_publish_release_note.py tests/github/test_release_mark.py -q` 153 passed; `uvx ruff check .` and `uvx ruff format --check .` clean.
```

## Confirmations

What matched: *Scope* item 1, one unit in both scripts. The claim was that `release_mark.py` reaches the unit through the `note` module it already loads. `.github/scripts/release_mark.py:615-616` and `:621-622` call `note.notes_file`, and `note` is the `publish_release_note.py` module `release_mark.py:550` loads. `publish_release_note.py:1004-1017` calls the same unit. No copy of the unit stands in `release_mark.py`. Read.

What matched: the class of `--notes` calls is whole. `git grep -n -e '--notes' -- ':!agentory'` at the target prints no `--notes <body>` call left in the tree. It prints the three `--notes-file` calls, `release_mark.py:59` and `docs/releasing/release-checklist.md:345` (the hand-drawn mark, already on `--notes-file`), `tests/behaviour/test_the_release_mark_is_drawn.py:61`, and the two fakes and their cases. The other `gh` writes of `.github/scripts` that carry a text, the closing comment of `close_issues_on_release.py:301-302` and `:331-332`, carry a comment of their own and not the release note, so they are outside this item's class. Executed.

What matched: the `chosen` row's file lifetime. `notes_file` writes into a `tempfile.TemporaryDirectory` and closes the file before `yield`, so `gh` opens a closed file, as a Windows leg needs (G5). The directory goes when the `with` block ends, which is after `gh` returns (`publish_release_note.py:997-1001`). Read.

What matched: *Scope* item 2 and *Removes*. Each fake of `gh` asserts that no `--notes` argument stands and reads the note from the file `--notes-file` names at the call (`tests/github/test_publish_release_note.py:154-158`, `tests/github/test_release_mark.py:245-250`). `body_of` and the three readers in `test_release_mark.py` now read the file's text, and no reader of the note from argv is left. Read.

What matched: S1, S2 and S3 each have a case. S1 and S3 are held by `Test_notes_file::test_a_note_past_the_argument_bound_goes_whole_as_a_file`. S2 and S3 are held by `Test_main::test_a_marked_note_past_the_argument_bound_goes_whole_as_a_file`, which is parametrised over `mark` `yes` and `no`, so it covers the edit with the image and the edit without it. The phase record claims each was seen red with the old `--notes` call in place, failing on the fake's line `the note went to gh as an argument`. Reading the fakes confirms the claim's mechanism: the old call puts `--notes` in argv, and the fakes' first assertion refuses it. The round ran no revert. Read. The plan's narrow command, `uv run --no-project tests/run_tests.py tests/github/test_publish_release_note.py tests/github/test_release_mark.py -q`, passed 153 cases in the clone. Executed.

What matched: the new cases against their groups. None of the three new cases appears in the pairs that `bin/agentic layout --pairs` prints for the two `TARGET` files. Each holds something its group did not hold: the size bound on every argument, and the file's removal. Executed.

What matched: the new failure paths. The change adds one: an `OSError` while the note's temporary file is written. In `publish_release_note.py#create` it fails closed, with a traceback and exit 1 before any release is created. In `release_mark.py#main` the catch-all names it on the `::warning::` line and exits 0, as that docstring's *Any failure leaves the note as it was published* states. On the path with the image, such an error after the upload would leave `mark.png` attached without the `was uploaded` words. But `draw` wrote `mark.png` into the same temporary root moments before, so the window is a temporary filesystem that fails between two writes. The round weighs it as no finding. Read.

What matched: `gaps.md`. The broad gate is labelled unverified and named to the orchestrator, and the real `gh release create` and `gh release edit` runs on `--notes-file` are named to the orchestrator at `docs/releasing/release-checklist.md` *After the merge* (line 275). The label is honest. The phase record says the session also ran `uvx ruff check .` and `uvx ruff format --check .`, which the round did not rerun. Read.

What matched: `changelog.md`, `routing.md`, `frame/plan.md` *Phases*, *Overlap with the release*, *Operational impact* and *Judgments of the run*. The target contradicts none of them where a reader would act wrongly. Read.

`test_the_file_is_gone_once_the_block_ends` (`tests/github/test_publish_release_note.py:1698-1703`) holds the `chosen` row's removal, a fact no *Scope* item or acceptance row states, and the phase record gives no seen-red for it. Reading shows the case fails where the unit does not remove its directory.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether Linux refuses a single argument of exactly 131,072 bytes. The kernel's bound counts the terminating NUL, so the docstring, the changelog and the case comment, which say "longer than 131,072 bytes", would be one byte off. The round did not open the kernel source, and the fix does not depend on the exact edge. | `.github/scripts/publish_release_note.py:993`, `agentory/threads/1796339289-a-release-note-goes-to-gh-as-a-file/changelog.md:3`, `tests/github/test_publish_release_note.py:1677` | the orchestrator |
| The broad gate at the target, whether the suite is green and the labels match it | the whole tree | the orchestrator, in its broad run before the inspector |
| A real `gh` reading `--notes-file` on the release runner | `.github/workflows/publish-release.yml` | the orchestrator, at the next release's *After the merge* |

## Probes

| Command | Result |
|---|---|
| `uv run --no-project tests/run_tests.py tests/github/test_publish_release_note.py tests/github/test_release_mark.py -q` in the clone at `f373343de` | 153 passed |
| `bin/agentic layout --pairs` in the clone | exit 0, 162 lines; no pair names a case the diff adds |
| `git grep -n -e '--notes' -- ':!agentory'` at `f373343de` | no `--notes <body>` call left; the `--notes-file` calls, the two fakes and the hand-drawn mark's text |
