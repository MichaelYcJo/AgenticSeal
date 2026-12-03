# Design: a release's note goes to gh as a file

## Grounding

The tree as read at `f369a4315`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source: the file the note is written to is made by one unit that both scripts call, not by a copy in each (*Scope* item 1) |

- **G1** (read, `.github/scripts/publish_release_note.py#create`). `gh release create` takes the note as the argument after `--notes`, through `lib/gitcmd.py#gh` with `check=True`.
- **G2** (read, `.github/scripts/release_mark.py#main`). Both `gh release edit` calls, one with the image and one without it, take the marked note as the argument after `--notes`, through `release_mark.py#gh`.
- **G3** (read, `.github/scripts/release_mark.py#note`). `release_mark.py` loads `publish_release_note.py` as its `note` module, so a unit of `publish_release_note.py` is one both scripts reach.
- **G4** (executed, `git grep -n -- '--notes'` outside `tests/` and `agentory/` at `f369a4315`). No document states that a note goes as an argument; `release_mark.py`'s docstring and `docs/releasing/release-checklist.md` already name `--notes-file` for the hand-drawn mark.
- **G5** (read, `.github/workflows/test.yml`). The suite runs on Windows legs, where a file opened for writing in text mode writes CRLF line ends and a `NamedTemporaryFile` left open cannot be opened by another process.

## Scope

In:

1. One unit of `publish_release_note.py` writes a note to a file in a temporary directory, as UTF-8 with the note's own line ends and no translation of them, and yields its path; `create` and both `gh release edit` calls of `release_mark.py` pass `--notes-file <path>` and no `--notes` (S1, S2).
2. The fakes of `tests/github/test_publish_release_note.py` and `tests/github/test_release_mark.py` that read the note from argv read it from the file `gh` was given, at the call, and assert no `--notes` argument stands (S1, S2, S3).

Out:

- `gh release view` and every other read of a note: they read `gh`'s output, which no argument bounds.
- A size check on the note: the file has no such bound, and `release_readings.py#place` keeps its own limit on the body.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a release note, when `publish_release_note.py` publishes it, then `gh release create` gets `--notes-file` naming a file whose text is the note, and no `--notes` | a case of `tests/github/test_publish_release_note.py` reading the file at the call |
| S2 | Given a published note, when `release_mark.py` marks it with the image and without it, then each `gh release edit` gets `--notes-file` naming a file whose text is the marked note, and no `--notes` | cases of `tests/github/test_release_mark.py` reading the file at the call, one for each call |
| S3 | Given a note longer than 131,072 bytes in UTF-8, when either script passes it, then no argument of the `gh` call is longer than the note's file path | a case with such a note, asserting each argument's length |

## Data & interfaces

No handover: the unit is read by the two scripts of this item alone.

## Rule changes

- nothing
  why: no document states how a note reaches `gh` (G4), and the change moves no rule.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the `--notes <body>` argument | `.github/scripts/publish_release_note.py#create`, `.github/scripts/release_mark.py#main` | the note goes in the file *Scope* item 1 writes |
| the cases' reading of the note from argv | `tests/github/test_publish_release_note.py#body_of` and the readers of `--notes` in `tests/github/test_release_mark.py` | they read the file `gh` was given (*Scope* item 2) |

Framed 2026-12-04 by the session, before the build.
