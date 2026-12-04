# Closing memo: 1796347831-cases-read-a-section-through-the-shared-helper

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the ruff lint, the ruff format check and the full suite over the tree, at the last commit of the phase that built it. Phase 1 ran `uvx ruff check tests`, `uvx ruff format tests` and `bin/test tests/test_conftest.py tests/text -q` only; phase 2 ran `uvx ruff check tests/behaviour`, `uvx ruff format tests/behaviour` and `bin/test tests/behaviour -q` only; phase 3 ran `uvx ruff check tests/skills tests/github`, `uvx ruff format` over its five modules and `bin/test` over the five modules its *Verified by* cell names only. | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |

## Not done

- The class of hand cuts of a section was listed over `tests/text/` by `frame/design.md` G3's method and the frame's *Scope* item 2, and by the search of the plan's *Verified by* cell. A construct no spelling of that search or of G3 reaches, such as a loop that compares a line with a heading held in a name, was not searched beyond what `git grep -E 'index\("#|split\("#|find\("#'` over `tests/text` printed, which was nothing.
- Phase 2 listed the hand cuts over `tests/behaviour/` by `frame/design.md` G3's method as it stood in *Scope* item 3, and by the search of the plan's *Verified by* cell and a second `git grep` over the spellings `index("#`, `find("\n#`, `split("\n##`, `\n##` and `startswith("#`, which is a sample over those spellings. It found one member the frame does not list, `network_passage` in `tests/behaviour/test_chain_hooks_hardening.py`, left as it is (`trail/phases/phase-2.md`). A construct no spelling reaches, such as a loop that compares a line with a heading held in a name, was not searched.
- Phase 3 listed the cuts of `tests/skills/` and `tests/github/` by `frame/design.md` *Scope* item 4, and by the search of the plan's *Verified by* cell, which printed 2 lines in `tests/skills/test_chain_check.py` at the phase's start and none at its close, and a second `git grep` over the spellings `index`, `find`, `split` and `partition` of `"#`, `\n##`, `(?=^#` and `startswith("#`, which is a sample over those spellings. The round record's cut was found by reading the file for a split at a constant that holds a heading, which no spelling search names (`trail/phases/phase-3.md`). A construct no spelling reaches, such as a loop that compares a line with a heading held in a name, was not searched beyond that read.
- `network_passage` of `tests/behaviour/test_chain_hooks_hardening.py` stays as it is, as in phase 2; phase 3's record gives the reading the proofer weighs.
