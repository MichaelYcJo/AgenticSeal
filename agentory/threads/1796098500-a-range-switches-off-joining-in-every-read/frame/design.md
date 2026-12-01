# Design: 1796098500-a-range-switches-off-joining-in-every-read

## Grounding

The tree as read at `8560441a`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/scripts/range_read.py`, its docstring's *Edge cases*, the bullet opening "Each git command is built by `lib/gitcmd.py#argv`" | the command says it switches off what a configuration would put into its prints, and today names the `-W` print as the one place git's joining of nearby hunks is left on; this work removes that exception, so the bullet's last sentences change with the call |
| `skills/implement/fix-pass.md` *The narrow set, then the read of the range* | a builder reads `agentic range`'s file as the change and its units; an unchanged unit printed inside a changed one's hunk is text the builder reads as changed |

G1: the `-W` call at `range_read.py` passes `--inter-hunk-context=0`, as its two `-U0` calls do, so each changed unit's `-W` hunk holds that unit alone whatever `diff.interHunkContext` a person or a CI machine sets.

## Scope

In:

1. `skills/implement/scripts/range_read.py`: the `-W` call passes `--inter-hunk-context=0`; the docstring's *Edge cases* bullet says the joining is switched off in the `-U0` prints and in the `-W` print, and drops the two sentences on what a configured `diff.interHunkContext` does to the `-W` print.
2. `tests/skills/test_range_read.py`: one case under `HOSTILE`, a non-`.md` path holding three units with a change in the first and the third, holding that the second, unchanged unit's lines do not print; seen red with the script as it stands at `8560441a`. The comment above `HOSTILE` drops its exception for the `-W` print.
3. The work item's `changelog.md`.

Out: the 40-line bound and the cut (#1705); every other option of the command's git calls.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given a repository whose configuration sets `diff.interHunkContext` to 20, and a range that changes the first and the third of three functions of nine lines in one path that is not `.md`, when `agentic range` writes its file, then no line of the second function prints, git's function label after a hunk's `@@` aside, and the two changed functions print as two hunks | the case of *Scope* item 2, seen red without the flag |
| S2 | Given the same range under no such configuration, when `agentic range` writes its file, then the file is what it was before this work | the module's existing cases, unchanged and green |

## Data & interfaces

None: the file `agentic range` writes keeps its shape; only what a configured joining added to it goes.

## Rule changes

- nothing
  why: the statement that changes is the script's own docstring, and no policy document under `docs/` states the joining (`git grep -n -e interHunkContext -e inter-hunk -e 'joining of nearby hunks' -- . ':!agentory/threads'` at `8560441a` printed only the script and its test module)

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the docstring's exception for the `-W` print | `skills/implement/scripts/range_read.py`, its docstring's *Edge cases* | the call no longer leaves the joining on, so the exception is false and goes |
| the test comment's exception for the `-W` print | `tests/skills/test_range_read.py`, the comment above `HOSTILE` | the same |

Framed 2026-12-01 by the session, before the build.
