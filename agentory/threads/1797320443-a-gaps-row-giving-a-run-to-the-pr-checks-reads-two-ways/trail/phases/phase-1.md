# Phase 1: 1797320443-a-gaps-row-giving-a-run-to-the-pr-checks-reads-two-ways

## What this phase found

The frame held as written: its coordinates matched the tree at `f0ad3b7a`, and the correction rows of *Judgments of the run* hold none. No gap of the frame was filled and nothing in `routing.md` was contradicted.

One departure from a handover's words, forced by an existing case. H2 says the person answers "where `agentic pr-body` quotes the row". `test_the_inspector_reads_no_body_and_withholds_on_none` bars the string `agentic pr-body` from the inspector's definition (#1888), so step 4 says "where the pull request body quotes the row". The meaning is the handover's. The proofer reads this against `frame/design.md` H2 and `agents/inspector.md` step 4.

Choices taken from the two `left to the build` rows of `frame/plan.md` *Alternatives considered*, judged against `frame/design.md` H1 to H3 and G8:

- **Where H3 stands in step 4.** It is a fourth kind, written as a sentence after the broad run's row, and the count sentence reads `except four kinds`. H1's reach is in the paragraph's opening, which now reads "The rows of `gaps.md` `## Not verified` are the orchestrator's account of the runs it took and of what stays open". H2 rewrites the first kind's sentence in place.
- **The orchestrator's two texts.** `skills/code-review/gate-to-pull-request.md` adds the pull request's checks row beside the broad run's row and says `agentic pr-wait` reads its answer once the pull request opens. Step 2 of `skills/implement/orchestration.md` keeps the phrase "handed back `unverified`" (G7) and adds that a run on a platform this machine lacks that the checks of the work item's own pull request take stays open too.
- **Further places stating step 4's kinds.** `git grep -n -i -E "except three kinds|three kinds|except the broad run's row|neither exception|either exception|names a person for a run" -- . ':!agentory/threads'` printed no other place that states step 4's kinds or has the orchestrator close the rows. A sample, as G7 is. The existing case now reads `except four kinds`, and its docstring and comment name the four.

The new case is `tests/behaviour/test_the_inspector_inspects.py` `TestDefinition`'s `test_an_open_row_giving_a_run_to_the_pull_requests_checks_has_one_reading`. It reads the three files in the tree.

The change adds no unit with behaviour and touches no seam: it changes agent-read text and a case that reads it, so `agentic mutate` has nothing to break and was not run.

The case seen red against the text before the change, `agentic red` writing the three text files as `f0ad3b7a` holds them:

```
agentic red --from f0ad3b7a --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -k has_one_reading" agents/inspector.md skills/code-review/gate-to-pull-request.md skills/implement/orchestration.md
agentic red: red (exit 1 with the paths as f0ad3b7a holds them, exit 0 at HEAD ccc85e13; 0 of 3 paths did not stand at f0ad3b7a, and 0 files of HEAD's were taken out; 2 failed in 0.57s)
```

Both cases failed there: the new one, and the existing one on `step 4 no longer says 'except four kinds'`.

Each guard of the new case on its own: a script in the scratch directory removed one sentence of its file at a time (14 of step 4, 2 of the gate text, 2 of step 2), ran the case, and restored the file. Each run exited 1 and its failing line named that sentence, for example `step 4 no longer says 'commits nothing to it after the verdict'`. A first pass showed `gives no withheld reason here` also matches the broad run's row, so the fact reads `and gives no withheld reason here`.

Suites, run in this worktree at the commit after the build:

```
bin/test tests/text tests/behaviour -q
1440 passed, 24 skipped, 1 warning
```

Before `gaps.md` was written the run held one failure, `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which wants that file; it passes after. The `Fast checks` key's command, run once over the tree: `uvx ruff check .` exit 0, `uvx ruff format --check .` exit 0, `bin/agentic layout --check tests` exit 0, `bin/agentic rules --check` exit 0.

The broad gate is not run (contract rule 2); its row stands in `gaps.md` for the orchestrator.
