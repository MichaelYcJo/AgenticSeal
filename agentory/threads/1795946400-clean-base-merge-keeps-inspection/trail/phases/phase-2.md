# Phase 2: 1795946400-clean-base-merge-keeps-inspection

## What this phase found

**The frame holds against the tree at `c4ed8bdd`.** The paragraphs of design G6 and G7 stood in `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* as they say, the sentence of *Scope* item 4 stood in `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the re-run sentence of *Scope* item 5 in `agents/inspector.md`, and the clause of G10 in `agentory/follow-up.md`.

**Written** (read at review against design D2): G7's paragraph treats a merge of more than two parents as one whose command does not run; G6's paragraph is rewritten in place to owe `agentic pr-body --base <base>` after every merge past the verdict and the inspector only where the command names a path other than the work item's `trail/gate.md` and `inspection.md`, or cannot read the merge; the gate-to-pull-request paragraph runs `agentic pr-body --base <base>` after a merge that owes no inspector; the inspector's re-run sentence names a merge whose resolution changed a path other than those two; the follow-up row's last clause names the inspection this work drops.

**`git grep` on "inspector again" and on "merge" beside "lapse" or "inspect"** over `docs`, `skills` and `agents` found no other statement of the old rule outside the policy root, whose statements the design's three rule changes send to the settle. That grep is a sample (contract rule 12).

**No unit of code changes in this phase**, so no `agentic mutate` run is owed.

**Verified by** (executed, at the tree this phase commits): `bin/test tests/skills/test_chain_check.py tests/skills/test_agentic.py tests/test_censuses.py tests/github/test_release_mark.py tests/text tests/behaviour -q` passed.
