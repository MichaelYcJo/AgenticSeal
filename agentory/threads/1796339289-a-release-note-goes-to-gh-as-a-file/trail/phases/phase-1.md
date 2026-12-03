# Phase 1: 1796339289-a-release-note-goes-to-gh-as-a-file

## What this phase found

- **The cases pass with the note as a file** (executed). `uv run --no-project tests/run_tests.py tests/github -q` at `279a5647c` exited 0, 547 passed; `uvx ruff check .` and `uvx ruff format --check .` exited 0 (S1, S2, S3).
- **Seen red** (executed, S1, S2, S3). With both scripts' calls set back to `--notes <body>` in the working tree and a bare `notes_file` left so the unit's case could load, `uv run --no-project tests/run_tests.py tests/github/test_publish_release_note.py tests/github/test_release_mark.py -q` exited 1 with 46 failed, among them `Test_notes_file::test_a_note_past_the_argument_bound_goes_whole_as_a_file` and both parameters of `Test_main::test_a_marked_note_past_the_argument_bound_goes_whole_as_a_file`, each on `the note went to gh as an argument`. The scripts were restored before the commit.
- **The fakes refuse an argument note.** Each fake of `gh` asserts that no `--notes` argument stands and reads the note from the file `--notes-file` names at the call, since the file is gone once the call returns; so every case that publishes or marks a note holds the file form, and the cases that read the note now read the file's text.
- **One unit of the fake's direct call moved.** `Test_module`'s case of `release_mark.py#gh` refusing a failed edit passed `--notes x` as an argument; it now passes `--notes-file x`, and what it holds, the refusal's line, is unchanged.
- **The unit's shape**, left to the build by `frame/plan.md`: `publish_release_note.py#notes_file` is a context manager yielding the file's path; `release_mark.py#mark_release` reaches it through the `note` module it already loads.
