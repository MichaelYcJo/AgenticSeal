# Design: agentic red's refusal of HEAD's entry gives a reason it holds to, and a case holds the refusal of a name the file system gives no answer for (#1952)

## Grounding

The tree as read at `d288799e9`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The change rewrites one refusal's text in place and adds two cases. It adds no mechanism, so `## Removes` names nothing |

**G1. The refusal of HEAD's entry.** `read`: `skills/verify/scripts/revert_check.py#planned`, the `if shadowed:` refusal. It says what stands in the way is HEAD's own, "which the write would replace and the put-back remove", and ends "Nothing in the work tree needs to move". The comment above it says that whether the put-back would leave HEAD's entry standing "turns on links and spellings no list closes". #1948's round 3 ran worlds (a) and (d) through the module of `5b0e6fa18`, where the run still reached the put-back. In (a) the put-back wrote HEAD's file back; in (d) it removed what the link points at and left the link standing (round 3 record, `## Probes`, row 3). The run refuses before any write, so in every world it refuses, the run writes over no entry of HEAD's.

**G2. The refusal of a name the file system gives no answer for.** `read`: `skills/verify/scripts/revert_check.py#_in_the_way` lets an `OSError` other than `FileNotFoundError` out of `os.lstat`, and `planned` turns it into a refusal opening "the file system gives no answer for". `executed` by round 3: `agentic mutate` with `except FileNotFoundError:` at `_in_the_way`'s indent replaced by `except OSError:` printed `SURVIVED` over the whole of `tests/skills/test_revert_check.py` (`## Probes`, row 6).

**G3. Where the cases stand.** `read`: `tests/skills/test_revert_check.py` *Test_planned*. Its fixture `world` holds `old_only.py` at the base and not at HEAD, and its helper `clean` reads an empty status. `test_refuses_heads_file_in_the_way_under_a_named_path` asserts on "is HEAD's own" and "(at pkg/util)" alone, so no case pins the reason clause.

**G4. The policy root states neither refusal's text.** `executed`: `git grep -n -e "put-back remove" -e "no answer for" -- docs` prints nothing. The module's docstring lists both refusals and states no reason clause of the first. So the change writes no `## Rule changes` operation.

## Scope

In:

1. **The reason of the refusal of HEAD's entry** in `skills/verify/scripts/revert_check.py#planned` says that the run writes over no entry of HEAD's, in place of "which the write would replace and the put-back remove". S1.
2. **A pin of that reason** in `test_refuses_heads_file_in_the_way_under_a_named_path`. S1.
3. **A case of the refusal of a name the file system gives no answer for** in *Test_planned*, round 3's case of finding 2. S2.

Out:

- **What `agentic red` refuses and when.** Both refusals keep their condition, their exit code and their last line's opening. Only the first one's reason clause changes.
- **The put-back.** `#_put_back` stays as it is; the change states nothing new of it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 HEAD's entry in the way | Given HEAD's file `pkg/util` where the commit's `pkg/util/__init__.py` needs a directory, when `agentic red` runs on `pkg`, then it refuses at exit 2, saying that what stands there is HEAD's own, that the run writes over no entry of HEAD's, and that nothing in the work tree needs to move | the pin of *Scope* item 2, seen red against the old reason |
| S2 a name with no answer | Given `os.lstat` raising `PermissionError` for the name of a file the commit holds and HEAD does not, when `planned` reads the name, then it refuses naming the file and the error, and nothing is written | the case of *Scope* item 3, red against the mutation of G2 |

## Data & interfaces

The work has no handover.

## Rule changes

- nothing
  why: the policy root states neither refusal's text (G4)

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | the change rewrites one clause and adds cases |

Framed 2026-12-12 by the session, before the build.
