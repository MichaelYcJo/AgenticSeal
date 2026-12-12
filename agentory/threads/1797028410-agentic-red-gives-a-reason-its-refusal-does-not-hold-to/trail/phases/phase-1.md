# Phase 1: 1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to

## What this phase found

**Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.** The frame holds. The orchestrator built the phase itself, as `routing.md` answers `Implementation` with `the session`. The refusal of HEAD's entry in `skills/verify/scripts/revert_check.py#planned` now reads "... a file HEAD tracks or a directory holding one, and the run writes over no entry of HEAD's: ...". The comment above it and the module's docstring state no reason clause of this refusal, so neither changed.

**Seen red, contract rule 15.**
- The pin: `bin/agentic red --from 062b9a343 --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist -k under_a_named_path" skills/verify/scripts/revert_check.py` printed `agentic red: red (exit 1 with the paths as 062b9a343 holds them, exit 0 at HEAD 59f6a112b; ...)`.
- The new case, `test_refuses_a_name_the_file_system_gives_no_answer_for`, passed at `062b9a343` too, since the refusal it holds was already there. So it is shown red by `bin/agentic mutate skills/verify/scripts/revert_check.py --replace "        except FileNotFoundError:" "        except OSError:" --tests "bin/test tests/skills/test_revert_check.py -q -p no:xdist"`, the mutation of `_in_the_way`'s `except` that #1948's round 3 found surviving. At `59f6a112b` it printed `red: the cases failed against the mutation (exit 1)`, and the new case was the one that failed.

**The phase's suites.** `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist` printed `71 passed` before the format fix. After it, `bin/test tests/skills/test_revert_check.py -q -p no:xdist` printed `60 passed`. `uvx ruff check` and `uvx ruff format --check` of the two files passed.

**The change is small** by `skills/implement/orchestration.md` *A small change*: `git diff --numstat 062b9a343 59f6a112b` printed `2 2 skills/verify/scripts/revert_check.py` and `25 0 tests/skills/test_revert_check.py`. That is one file outside the tests and four lines. A case fails with the change taken out. The refusal keeps its exit code and its `agentic red: refused` opening, and no program parses its reason.
