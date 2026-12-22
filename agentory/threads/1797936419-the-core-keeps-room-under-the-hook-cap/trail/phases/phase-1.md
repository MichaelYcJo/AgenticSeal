# Phase 1: 1797936419-the-core-keeps-room-under-the-hook-cap

## What this phase found

No departure from the frame and no gap. One measured figure differs from the frame's: the room under the cap is 278 characters, where `frame/plan.md` *Alternatives considered* and `frame/questions.md` Q1 give 277.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- Step 5's wording adds "keeps costing more than it returns" as a third condition beside "recurs" and "kept costing rounds". It adds one sentence for writing a source and one for the owner's command, which "may read, rewrite and write the same way outside a settle", the three acts the core's removed text gave it.
- The new case is `test_step_5_states_how_the_guidance_improves_from_the_judgments` in `tests/text/test_settle_reads_before_it_removes.py`, which already reads the settle's steps.
- No further statement of R1's fact was found beyond the lines in the account below. Its reader is the proofer.

The new case was seen red against the two files as they stood, and against the settle's file alone as it stood, so its step 5 assertions fail on their own:

```
agentic red --from 384330c70 --tests "bin/test tests/text/test_settle_reads_before_it_removes.py -q -k how_the_guidance" skills/core/SKILL.md skills/settle/SKILL.md
agentic red: red (exit 1 with the paths as 384330c70 holds them, exit 0 at HEAD c832b06f1; 0 of 2 paths did not stand at 384330c70, and 0 files of HEAD's were taken out; 3.3s)
agentic red --from 384330c70 --tests "bin/test tests/text/test_settle_reads_before_it_removes.py -q -k how_the_guidance" skills/settle/SKILL.md
agentic red: red (exit 1 with the paths as 384330c70 holds them, exit 0 at HEAD c832b06f1; 0 of 1 paths did not stand at 384330c70, and 0 files of HEAD's were taken out; 3.7s)
```

The change adds no unit of code and touches no seam, so it owes no mutation run.

S1 and S4 and *Done when* 2 were run on the real path at c832b06f1. A script in the builder's scratch directory took `core.whole` at a root of `lib/core.py#ROOT_ROOM` characters, then ran `hooks/core-start.py` with a payload whose `cwd` is `<root>`, the worktree, once from the tree with `CLAUDE_PLUGIN_ROOT` set to `<root>` and once from `<installed>`, the installed 0.69.0 plugin's root:

```
python3 <scratch>/test_tmp_measure.py
S1 length 9722 room under cap 278
tree hook root chars 58 output chars 9580 first: AICD core from <root>/skills/core/SKILL.md, plugin 0.69.0.
installed hook root chars 146 output chars 9738 first: AICD core from <root>/skills/core/SKILL.md, plugin 0.69.0.
```

The suites of the *Verified by* cell and the `Fast checks` command ran over the tree of c832b06f1 and the records of this commit:

```
bin/test tests/lib/test_core.py tests/hooks/test_core_start.py -q
36 passed in 2.39s
bin/test tests/skills/test_settle.py tests/skills/test_payload_meter.py -q
250 passed in 11.73s
bin/test tests/text tests/behaviour -q
2353 passed, 31 skipped, 1 warning in 24.95s
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 242 check lines in 81 rule files hold.
```

### The search for the changed facts

The facts are R1, and the two things step 5 gained that it did not state before: a section rewritten where a kind costs more than it returns, and a source written where none stood.

```
git grep -n -i -E 'guidance improves|improves from the|kind of judgment|cost and caught|judgment had|command run by the owner' -- . ':!agentory/threads'
git grep -n -i -E 'kind of route|a source where|write a source|writes a source|step 5 (rewrites|writes|of the settle)|step 5 (reads|has)|recurring kind|kept costing|costing more than|costs? and (what it )?caught|rewrites (the|a) (section|guidance)' -- . ':!agentory/threads'
git grep -n 'A judgment stands on a' -- . ':!agentory/threads'
```

Lines left standing that the frame's R1 table does not name:

- `skills/settle/scripts/settle.py`, "it rewrites a section where a kind recurs across releases": it gives a condition step 5 keeps.
- `skills/settle/SKILL.md` *The settling session's procedure*, "Where one kind of route keeps": it is about routes, not about this method.
- `docs/method/aicd.md`, "A judgment stands on a source document": it states the principle the core keeps.
- `skills/implement/orchestration.md`, the table row on a decision about the work item: it cites the core for the recording, which stays.
- `agents/inspector.md`, `docs/forms/the-inspection.md`, `skills/code-review/gate-to-pull-request.md`, `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py` and `docs/experiments/2026-12-14-iadd-after-the-record-and-party-changes.md`: each line printed is about another step 5 or another cost.

The R1 rows marked `stands` were read against what the phase wrote. Step 8 of the settle's procedure lists "each rule step 5 writes by hand" among the facts it searches, which covers a source step 5 writes.
