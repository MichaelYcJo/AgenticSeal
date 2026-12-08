# Closing memo: 1796769429-a-window-case-acts-before-its-state

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck at the phase's HEAD. The build ran `bin/test tests/text tests/behaviour -q` and the ruff check and format check of the file it changed, the narrow set of the phase's *Verified by* cell, and not the whole suite | the orchestrator, who takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The operation of `frame/design.md` `## Rule changes` against the policy root: phase 1 edits no file of `docs/`, so `docs/layout/the-record-layout.md` does not yet list `skills/code-review/when-a-case-acts.md` | the proofer of the round after the phase reads the operation before the merge; the settle after the release that carries this work writes it |
| That `skills/code-review/when-a-case-acts.md` reads as guidance with its reason and names no list of the calls a harness spells a wait or a press with (the issue's second *Done when* item): no case holds a meaning. Round 1 read the file against the item and its two findings are fixed in `daeb047f8`; the verifying round reads that fix | the proofer of the verifying round, and the inspector |
| That a proofer and an inspector given a diff that holds such a case open the file and find the case: no agent was spawned on such a diff, and none is owed by the frame (A13) | the proofer of the round after the phase reads the two sentences against the issue; no run on the real path is taken by the build |

## Not done

Nothing of *Scope* items 1 to 4 was left. The out-of-scope items of `frame/design.md` *Scope* were not built: the harness side stays with MichaelYcJo/owlery#970, and the crafter's own reading as it writes such a case has no second home.
