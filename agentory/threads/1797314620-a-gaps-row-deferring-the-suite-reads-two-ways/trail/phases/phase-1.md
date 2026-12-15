# Phase 1: 1797314620-a-gaps-row-deferring-the-suite-reads-two-ways

## What this phase found

The frame held as written: its coordinates matched the tree, and no `chosen` row or handover needed a change. No gap of the frame was filled, no departure was made, and nothing in `routing.md` or in a frame line the build does not write contradicts HEAD.

Choices taken from the two `left to the build` rows of `frame/plan.md` *Alternatives considered*, judged against `frame/design.md` H1 and G8:

- **Where the broad run's row stands in step 4.** It is a third kind of open row, written as a sentence after the second kind's closing sentence, and the sentence that counts the kinds reads `except three kinds`. The second kind's paragraph (`Read what the cell and the row mean`, then the sentence on a row that names another act) stays directly after the second kind, so it still reads as that kind's.
- **The words of the two orchestrator texts.** `skills/code-review/gate-to-pull-request.md` takes the broad run's row out of the rows the orchestrator closes before the preflight, naming `agents/inspector.md` step 4. `skills/implement/orchestration.md` step 2 keeps the phrase "handed back `unverified`" and adds the exception after it.
- **Further places stating step 4's kinds or the orchestrator's closing of its rows.** None found beyond G8's: `git grep -n -i -E "two kinds|three kinds|two exceptions"` outside `agentory/threads` prints no other statement of the step's count. The docstring and a comment of `tests/behaviour/test_the_inspector_inspects.py` that named the kinds now name the third.

The new case is `tests/behaviour/test_the_inspector_inspects.py` `TestDefinition`'s `test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading`. It reads the three files in the tree.

The change adds no unit with behaviour and touches no seam: it changes agent-read text and a case that reads it, so `agentic mutate` has nothing to break and was not run.

A case shown red against the text before the change, with `agentic red` writing the three text files as `16eade50` holds them:

```
agentic red --from 16eade50 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -k broad_gate_to_the_broad_run" agents/inspector.md skills/code-review/gate-to-pull-request.md skills/implement/orchestration.md
agentic red: red (exit 1 with the paths as 16eade50 holds them, exit 0 at HEAD b4ae4cc6; 0 of 3 paths did not stand at 16eade50, and 0 files of HEAD's were taken out; 2.6s)
```

The failing line named `step 4 no longer says 'except three kinds'`, the first guard of the case. The two orchestrator assertions come after it in the same case, so the red run read the step 4 guard and not them.

Suites, run in this worktree at the phase's last commit:

```
bin/test tests/text tests/behaviour -q
1439 passed, 24 skipped, 1 warning in 19.74s
```

The first run of that command, before `gaps.md` stood, printed `1 failed, 1438 passed`, the one being `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks the first phase for the closing memo. The `Fast checks` key's command (`uvx ruff check .`, `uvx ruff format --check .`, `bin/agentic layout --check tests`, `bin/agentic rules --check`) exited 0; `agentic rules` printed `all 223 check lines in 75 rule files hold` and, as a note it does not fail on, a not-read line at `skills/agent-contract/SKILL.md:343`, a file this phase does not change.

The *Verified by* cell's run on the real path is the case above, which reads `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md` and `skills/implement/orchestration.md` in the tree with no copy. Whether step 4's words admit one reading is the proofer's to read at the round.
