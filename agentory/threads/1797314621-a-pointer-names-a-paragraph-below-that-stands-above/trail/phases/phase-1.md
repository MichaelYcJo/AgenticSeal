# Phase 1: 1797314621-a-pointer-names-a-paragraph-below-that-stands-above

## What this phase found

The frame held: the sentence and the paragraph it means stood where `frame/design.md` *Grounding* says, and no `left to the build` row or gap of the frame arose.

S1, read at HEAD in `templates/setup/config.md` *What the gate reads when a test fails*. The pointer, now: "files named by hand, which the paragraph above opening **A run that failed only in files that fail at the base is recorded** states." The paragraph it names stands above the sentence and opens: "**A run that failed only in files that fail at the base is recorded, and passes the gate's exit.**" It states the `failing on base too` and `on-base-by-hand` reading the sentence refers to.

Scope item 2, the other pointers by direction, listed by `grep -n -i 'above\|below' templates/setup/config.md` (a listing of every line holding either word, wider than the design's command) and read: the lines that point to a section by name (*Mode*, *There is no default*, *Broad gate*, *What the gate reads when a test fails*, *Small change*) point to a section standing where they say, and the two that point to "the table below" (the lines opening "shell, and each form in the table below" and "failed that the other run's record holds passing, as the table below reads") each have a table below them. "except the one described below" in the paragraph opening "Under `--record`" points to the exception stated further down. None needed a change.

Case: no case reads the pointer's words (frame `Technical context`), so none is added. Seen red does not apply to a rewritten sentence of a template; the narrow set was run at the commit.

```
uv run --no-project tests/run_tests.py -q tests/behaviour/test_docs_line_wrap.py tests/text/test_a_run_that_failed_only_at_the_base_is_read.py
65 passed in 12.54s
```

The `Fast checks` command, run once over the tree, exited 0. `agentic rules --check` printed one line, "not read: skills/agent-contract/SKILL.md:343 ... `check:` opens like a check line and is not one", a file this phase does not touch, followed by "all 223 check lines in 75 rule files hold."; named here and not chased.
