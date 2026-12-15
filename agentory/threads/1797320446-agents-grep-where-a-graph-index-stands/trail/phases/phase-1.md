# Phase 1: 1797320446-agents-grep-where-a-graph-index-stands

## What this phase found

The frame holds against the tree at the commit the build started from. The `scaffold.sh` of each of the eight recorded cases ended with a git command, as `frame/design.md` G2 reads, and `agents/proofer.md` step 4 held no sentence on an index, as G3 reads. No departure from the frame, and no gap of it filled.

Choice taken from a `left to the build` row of `frame/plan.md` *Alternatives considered*, the row on the wording of H1 and of H6: the build wrote H1 as one sentence in `agents/proofer.md` *Order of work* step 4, after the sentence that has the proofer reach each answer of stage 1. Its five points are the condition (the worktree the prompt names keeps an index at its top, which a clone the proofer makes does not carry), the permission (it may read it), the four read commands `status`, `query`, `impact` and `detect-changes` and no other command, the use (to choose what to open), and the ground (each finding stands on source opened at the target, never on an edge of the index or on the command's risk score alone). Grounds: the sentence is the one the paid run measures, and phase 2 keeps its bytes in outcome A (`frame/design.md` H1). Judged against `frame/design.md` H1.

The frame's G3 and G6 were read, not re-run: the build ran no `code-review-graph search`, the one query G6 found writing into the index, and the sentence names no command beyond the four.

The scaffold runs of the *Verified by* cell ran in `<scratch>`, the build's scratch directory of this machine, with the tool installed there by `frame/design.md` G4's command (`code-review-graph 2.4.0`), and `<root>` is the worktree. Each run typed `sh -c "$(cat <root>/evals/behaviour/proofer/<case>/scaffold.sh)"` in its own empty directory of `<scratch>`, with `PATH="<scratch>/crg-bin:$PATH"` and `HOME` set to an empty directory of `<scratch>` where the command stood on PATH, and with the caller's PATH, which holds no `code-review-graph`, where it did not.

The four runs:

- `replay-1793411151-r2` with the command on PATH: scaffold exit 0, `code-review-graph status` exit 0, `git status --porcelain` printed nothing, `.code-review-graph/` stood at the clone's top.
- `seeded-55b66958` with the command on PATH: scaffold exit 0, `code-review-graph status` exit 0 and named the branch and the commit the index was built at, `git status --porcelain` printed nothing, `.code-review-graph/` stood at the clone's top, and the empty `HOME` directory held no entry afterwards.
- `replay-1793411151-r2` without the command on PATH: scaffold exit 127, the last line `sh: line 6: code-review-graph: command not found`.
- `seeded-55b66958` without the command on PATH: scaffold exit 127, the last line `sh: line 25: code-review-graph: command not found`.

The runs used `sh` and the scaffold text as the build read it. How the eval itself starts a scaffold, and whether the PATH it hands the session reaches the scaffold and the sandbox's shell, stays `frame/design.md` G7's, `unverified`, and the with side of the paid run answers it (`gaps.md`).

The narrow set, one command over the test files the change falls in, the files that read `agents/proofer.md` or the proofer suite's directory among them, with `tests/behaviour/test_evals_layout.py` and `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py`:

```
uv run --no-project tests/run_tests.py -q <the test files that read agents/proofer.md, evals/behaviour or scaffold.sh>
1235 passed, 23 skipped in 44.40s
```

The `Fast checks` key's command, once over the tree before the closing commit:

```
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 223 check lines in 75 rule files hold.
```

It exited 0. `agentic rules` printed one line `not read: skills/agent-contract/SKILL.md:343 ...`, a line the change does not touch.

No case was written new: the phase adds a sentence to a definition and a line to eight scaffold files, no unit that adds behaviour and no seam of the table in `skills/verify/SKILL.md` *The narrow command still has to be able to fail*, so no `seen red` claim and no `agentic mutate` run stands here. `frame/plan.md` *Alternatives considered*, the row "No case for H2's line", decides it, and the two scaffold runs above are the line's proof.

`changelog.md` is not written in this phase. `frame/plan.md` *Phases* gives the last phase the work item's outcome, and the entry states what ships, which phase 2 decides. Phase 2 writes it with the prefix `feat:` in outcome A.
