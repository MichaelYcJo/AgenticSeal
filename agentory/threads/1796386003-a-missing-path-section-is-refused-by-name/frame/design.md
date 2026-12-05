# Design: a body that lacks the whole drawn section is refused by the section's name

## Grounding

The tree as read at `478992229`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate only on a fact it reads exactly: the section is named from the pair `pr_body.py#_path` composes for its heading, never from the words of the body's lines (*Scope* item 1) |

- **G1** (read, `skills/code-review/scripts/pr_body.py#_check`). The body below `## From the records` is compared line by line with what the records give, through `difflib.SequenceMatcher`; a run the body lacks is one `insert` opcode, refused at the body's line where it belongs, naming each line of the run through `_source` joined by `_run`.
- **G2** (read, `skills/code-review/scripts/pr_body.py#_path`). The section's lines are composed as pairs: `(PATH_HEADING, None)`, `PATH_FROM`, the `<details>` opener and its summary, each line of `run_path.py#section` with the source `DRAWN`, and `FOLD_END`. The heading's pair is the one line whose text is `PATH_HEADING` and whose source is None.
- **G3** (executed, a probe in the scratch directory over the fixture `tests/skills/test_pr_body.py` builds for S15's `missing` case, at `478992229`). A body without the section is refused in one line of 1,981 characters: the blank line above the section, then each of the section's 30 lines, the heading through `</details>`, in a single `insert` run.
- **G4** (executed, `git grep -n -i "names every line\|each line it lacks"` outside `agentory/threads/` at `478992229`). No document states the refusal's form; only `pr_body.py#_run`'s docstring says a refusal names every line of the run.
- **G5** (read, `skills/code-review/scripts/chain_check.py`'s body arm and `pr_body.py#compared`). The pull request's check and `--check` refuse through the one `_check`, so one change reaches both.

## Scope

In:

1. In a run the body lacks that holds the section's heading pair (G2), the lines of the section, the heading through its `FOLD_END`, are named as one phrase: the whole section by its heading, written by `agentic pr-body`. The other lines of the run keep their names, and the refusal keeps the body's line where the run belongs (S1).
2. A case for S1 through `agentic pr-body --check`, and S15's `missing` case reading the new phrase (S1, S2).

Out:

- A run the body lacks that does not hold the heading, a drawn line among them: it is named line by line, as today (S2).
- A section the body holds where the records give none, the `delete` side: no work item reported it, and a body written by `agentic pr-body` holds a section only where the records give one.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a work item with a round record and a body that lacks the whole `## Path of the work item` section, when `agentic pr-body --check` reads it, then it exits 1 with a refusal at the body's line where the section belongs that names the section by its heading and names none of its drawn lines | a case of `tests/skills/test_pr_body.py`, shown red against `_check` as `478992229` holds it |
| S2 | Given a body whose section differs from the records in one drawn line, when `--check` reads it, then the refusal names that line and the line the records give there, as today | S15's `edited` case of `tests/skills/test_pr_body.py`, unchanged |

## Data & interfaces

No handover: the refusal's words are read by a person and copied as text by the inspector, and no program parses them (G5).

## Rule changes

- nothing
  why: no document states the refusal's form (G4); the docstring of `pr_body.py#_run` or `_check` is rewritten in place with the code.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the listing of each line of a wholly missing section | `skills/code-review/scripts/pr_body.py#_check` | the one phrase *Scope* item 1 names; the lines stand in the body `agentic pr-body` writes |
| S15's `missing` assertion on the first lines of the listing | `tests/skills/test_pr_body.py`, S15 | it reads the phrase (*Scope* item 2) |

Framed 2026-12-04 by the session, before the build.
