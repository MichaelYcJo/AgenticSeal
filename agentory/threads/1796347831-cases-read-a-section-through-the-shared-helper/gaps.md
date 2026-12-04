# Closing memo: 1796347831-cases-read-a-section-through-the-shared-helper

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the ruff lint, the ruff format check and the full suite over the tree, at the phase's last commit. The phase ran `uvx ruff check tests`, `uvx ruff format tests` and `bin/test tests/test_conftest.py tests/text -q` only. | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |

## Not done

- `changelog.md` is not written in this phase. The builder of the last phase writes it, and phases 2 and 3 follow this one.
- Phases 2 and 3, `frame/design.md` *Scope* items 3 to 5 and the parts of item 6 under `tests/behaviour/`, `tests/skills/` and `tests/github/`, are the later crafters'. This phase touched no file under those directories.
- The class of hand cuts of a section was listed over `tests/text/` by `frame/design.md` G3's method and the frame's *Scope* item 2, and by the search of the plan's *Verified by* cell. A construct no spelling of that search or of G3 reaches, such as a loop that compares a line with a heading held in a name, was not searched beyond what `git grep -E 'index\("#|split\("#|find\("#'` over `tests/text` printed, which was nothing.
