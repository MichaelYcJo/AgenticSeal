# Design: 1797857754-pact-signers-is-the-fifth-refusing-key

The tree as read at `49dd3153a`.

## Scope

1. **The head's lead.** `templates/setup/config.md`, the bold lead of the paragraph opening "An absent key is not an error", names `Pact signers` in the pact's own repository among the keys whose absence stops a command, beside the two language keys, `Mode` and `Broad gate`, and cites *Pact*; the paragraph's later "Beyond those four keys" counts the same keys. The paragraph is rewrapped to the file's limit.
2. **The case.** `tests/text/test_the_settings_have_a_front_door.py` gains a case that reads the lead's five exceptions and *Pact*'s "Absent or empty" sentence, seen red against the lead naming four; the docstring of the case on the head's other sentence counts five.

Out: *Pact* and the key's row in *Each key's choices* already say `agentic pact` refuses the pact at exit 2, and stay as they stand.

## User scenarios & acceptance *(mandatory)*

- **S1.** A person reading the head of the settings file learns that an absent `Pact signers` in the pact's own repository stops `agentic pact`, as *Pact* says. The case of *Scope* item 2 holds it.

## User flow

No flow changes: the change rewrites a sentence a person reads.

## Data & interfaces

No interface changes: no program reads the template's prose.

## Rule changes

The work changes no rule: the template's lead now counts the exception its *Pact* section already states.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the count "four" of the keys an absent value stops | `templates/setup/config.md`, the paragraph opening "An absent key is not an error" | the same sentence, which counts five |

Framed 2026-12-21 by the orchestrator, before the build.
