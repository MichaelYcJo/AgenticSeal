# Phase 2: 1797303088-a-base-failing-case-leaves-no-broad-run

## What this phase found

The frame held as its correction rows state it, and phase 1 left it as `trail/phases/phase-1.md` describes. Nothing departs from the frame.

- `skills/code-review/scripts/pr_body.py#_at_base` composes the section: the heading `AT_BASE`, two fixed lines (`FROM_AT_BASE` naming the record, `AT_BASE_SAYS` saying what named the files of each line) and the newest run block's `on-base:` and `on-base-by-hand:` lines copied from the record with their coordinates. It stands in `top` of `_unfolded`, after the changelog's section and before the fold, so it is never folded. A block with neither line, an absent record and a record with no run block add nothing. A record `lib/fields.py` refuses is refused by `_gate`, as before.
- Left to the build, taken: the heading `## Failing at the base`, the wording of the two fixed lines, and copying the lines from the record in place of composing a line of paths, so the body repeats the record's own spelling and the body arm's check of copied lines applies to them. The two fixed lines are in `FIXED`.
- `docs/forms/the-inspection.md` gained the operation of `## Rule changes` on its section *The inspection*, as the design states it (`check: tests/skills/test_pr_body.py`). `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* now says `pr.md` names none of the files and `agentic pr-body` composes them.
- Phase 3 needs: the body names the files through the lines of the block, so the inspector's step 5 and the orchestrator's texts can cite the section by its heading `AT_BASE`.
- The phase's *Verified by* cell names `bin/agentic pr-body <item> --records`. That command writes nothing and prints one line (`composes: ...`), so it does not name the file. I ran it, and ran `--body <file>` over the same work item, whose body holds the naming.

Seen red, against the code before the change:

```
bin/agentic red --from 3f5108b4 skills/code-review/scripts/pr_body.py --tests "bin/test tests/skills/test_pr_body.py -q -k at_base"
agentic red: red (exit 1 with the paths as 3f5108b4 holds them, exit 0 at HEAD f7649847; 0 of 1 paths did not stand at 3f5108b4, and 0 files of HEAD's were taken out; 1.7s)
```

Mutation over `_at_base` and its place in `_unfolded`:

```
bin/agentic mutate skills/code-review/scripts/pr_body.py --replace ... (5 pairs) --tests "bin/test tests/skills/test_pr_body.py -x -q -k at_base"
agentic mutate: 5 mutants, 4 red, 1 SURVIVED, 0 with no verdict (8.1s)
```

The survivor kept only the first of the two lines (`[:1]`): the case looked for the by-hand line anywhere below the heading, where the broad gate's copy also holds it. The case now compares the section's nine lines, and that mutant run again was red:

```
bin/agentic mutate skills/code-review/scripts/pr_body.py --replace 'if key in last ...][:1] ...' --tests "bin/test tests/skills/test_pr_body.py -x -q -k at_base"
1 failed, 2 passed in 0.60s
```

Run on the real path, over the work item of phase 1's first run (a scratch repository whose pytest command fails `tests/test_two.py` on the base too, a `frame/plan.md` holding only the prefix row, `pr.md` holding `Closes #1.`):

```
bin/agentic pr-body agentory/threads/1799000001-x --records
composes: the records of agentory/threads/1799000001-x give the part below `## From the records`
bin/agentic pr-body agentory/threads/1799000001-x --body <scratch>/body.md
wrote: <scratch>/body.md from agentory/threads/1799000001-x's `pr.md` and records
```

The body then holds, above `## What the work removes`, the section `## Failing at the base` and the line ``on-base: `tests/test_two.py` ``. `<scratch>` is the build's scratch directory.

Suites run once at the phase boundary: `bin/test tests/skills/test_pr_body.py tests/skills/test_pr_merge.py tests/skills/test_chain_check.py tests/text tests/behaviour -q` (2075 passed, 25 skipped), `uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check` (all 218 check lines hold).
