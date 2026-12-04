# Implementation Plan: a release's note goes to gh as a file

## Technical context

The tree as read at `f369a4315`.

`.github/scripts/publish_release_note.py#create` (G1 of `frame/design.md`) and `.github/scripts/release_mark.py#main` (G2) make the three calls. `release_mark.py` reaches `publish_release_note.py` as `note` (G3). The cases fake `gh` in `tests/github/test_publish_release_note.py` (the tracker its `wire` builds) and in `tests/github/test_release_mark.py` (the hub its `wired` builds).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A temporary directory per call holding one file, written as UTF-8 with the note's own line ends and no translation of them, removed when the call returns | none found: the file is closed before `gh` opens it, and its bytes are the note's on every platform (G5) | chosen |
| `NamedTemporaryFile` left open while `gh` runs | on a Windows leg `gh` cannot open a file another process holds open, so the cases fail there (G5) | rejected |
| `--notes-file -` with the note on stdin | `lib/gitcmd.py#gh` takes no input today, so the change grows the runner every caller shares, and the issue's *Done when* asks for the file `gh` was given | rejected |
| The unit copied into each script | two copies of one fact, which `skills/core/SKILL.md` *The rule a mechanism is kept against* forbids, where `release_mark.py` already loads `publish_release_note.py` (G3) | rejected |
| The unit's name, and whether it is a context manager or a function taking the call | none found: either shape gives `gh` the same file | left to the build: only the two scripts and their cases call it, and no other program or later phase reads its shape |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2 | `uv run --no-project tests/run_tests.py tests/github/test_publish_release_note.py tests/github/test_release_mark.py -q`; S1, S2 and S3 by their cases, each shown red with the old `--notes` call in place, recorded in the phase record | 279a5647c |

## Overlap with the release

Milestone `release: 0.50.3` also holds #1822 (`.github/workflows/test.yml`), #1816 (`evals/scripts/noninferiority.py`), #1685 (`skills/implement/orchestration.md`), #1730 (`agentic pr-body` or the chain check) and #1598, which starts after #1730 merges and rewrites inline section cuts under `tests/behaviour`, `tests/skills` and `tests/text`. None changes `.github/scripts/publish_release_note.py`, `.github/scripts/release_mark.py` or their cases under `tests/github/`, so none meets this work, and it merges as it is cleared.

## Operational impact

None. The release workflow calls the same scripts with the same environment; no version moves here, since this repository moves `plugin.json` in a release chore of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | A note longer than the bound Linux sets on one argument fails both publish calls, a defect the issue reports, and the change removes the bound. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
