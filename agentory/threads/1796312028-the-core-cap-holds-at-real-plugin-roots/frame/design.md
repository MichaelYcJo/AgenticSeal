# Design: the core's cap held at a plugin root real installs reach

## Grounding

The tree as read at `cfe0d3498`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A check holds a gate only on a fact it reads exactly. The case reads the hook's output length at one root length, so that length decides what the case refuses (*Scope* item 1) |
| `CONTRIBUTING.md` *Proposing a new gate or skill* | The core's room is what `tests/lib/test_core.py#test_the_trees_core_stays_under_the_harness_cap` leaves at `lib/core.py#ROOT_ROOM`. The passage names the constant and states no value, so it stays as it is |

- **G1** (read, `lib/core.py#rendered` and `lib/core.py#whole`). The plugin root enters the hook's output once, in the header's path, so the output grows by one character for each character of root.
- **G2** (executed, `lib/core.py#whole` on the tree's core at `cfe0d3498`, the way the case builds it). The output is 9,548 characters at a root of 100 characters, 9,589 at 141 and 9,648 at 200, against `lib/core.py#CAP` of 10,000.
- **G3** (executed, `printf %s <root> | wc -c` on 2026-12-04). The plugin root under a Claude Code profile directory on the owner's machine is 141 characters (`<profile>/home/plugins/cache/agenticseal/agentic/0.50.1`). The default root under the same home, `~/.claude/plugins/cache/agenticseal/agentic/0.50.1`, is 58. #1813's body holds the reading that 0.50.0 printed no core at the 141-character root.

## Scope

In:

1. `lib/core.py#ROOT_ROOM` reads 200: the longest root known, 141 characters under a profile directory (G3), with 59 characters above it for a longer user name, profile directory or version. The comment above the constant names where the length comes from (S1).
2. The case reads the constant, so it refuses a core whose whole output reaches `CAP` at a root of 200 characters, which the old length let through (S2).

Out:

- Cutting the core. At 200 characters the tree's core prints with 352 characters to spare (G2), so nothing has to go.
- A case that pins the constant's value. The comment states the source; a second statement of the number would be a copy to keep in step.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given the tree's core at this branch, when the case builds the hook's output at a root of `ROOT_ROOM` characters, then the output is under `CAP` | `uv run --no-project tests/run_tests.py tests/lib/test_core.py -q` |
| S2 | Given a core grown so its output reaches `CAP` at 200 characters and stays under it at 100, when the case runs, then it fails naming the length and the cap | the case shown red with that core in place, recorded in the phase record |

## Data & interfaces

No handover: the constant is read by `lib/core.py` and by the case alone.

## Rule changes

- nothing
  why: the policy names the constant and states no value, and the change moves no rule.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | the change moves a value and removes no copy, reader or rule |

Framed 2026-12-04 by the session, before the build.
