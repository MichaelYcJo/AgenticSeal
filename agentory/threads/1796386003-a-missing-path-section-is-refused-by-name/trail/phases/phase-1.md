# Phase 1: 1796386003-a-missing-path-section-is-refused-by-name

## What this phase found

- **The suites pass with the section named once** (executed). `uv run --no-project tests/run_tests.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py -q` at `752b7649f` exited 0, 502 passed; `uvx ruff check` and `uvx ruff format --check` of the two changed files exited 0 (S1, S2).
- **Seen red** (executed, S1). With `skills/code-review/scripts/pr_body.py` set back to its text at `ec53adee2` in the working tree, `uv run --no-project tests/run_tests.py tests/skills/test_pr_body.py -q -k "wholly_missing or drawing_differs"` exited 1 with 2 failed, `test_names_a_wholly_missing_section_by_its_heading_and_no_drawn_line` and S15's `missing` parameter, each on the phrase `the whole section`; the file was restored before the commit.
- **What the refusal reads now** (executed, the probe of `frame/design.md` G3 over the same fixture at `752b7649f`). `refused: pr-body.md:32: lacks ``, a fixed line, then the whole section `## Path of the work item`, which `agentic pr-body` writes`, 130 characters in place of 1,981. The blank line above the section stays named, since it stands in the run outside the section's own lines.
- **S2 holds unchanged** (executed). S15's `edited` and `stale` parameters pass with their assertions as `478992229` holds them.
- **The phrase's words**, left to the build by `frame/plan.md`: the section is named by its heading and the command that writes it, `pr_body.py#_lacked` builds it, and `_run`'s docstring now says which run is named once.
