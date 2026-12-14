# Phase 1: 1797253033-each-run-spends-most-of-its-time-repeating-test-runs

## What this phase found

The frame held as its *Judgments of the run* rows leave it; no correction row stands, and the build departs from it nowhere. No `left to the build` row fell to this phase. `Whether templates/records/sdd-inspection.md changes the placeholder of its Command cell` was left as it stands: step 3 of `agents/inspector.md` now says what the row names, the placeholder says "the command re-run", and a person reads the filled cell.

What the phase wrote. `agents/inspector.md` step 3 gains the sample's two halves and the rule: the sample holds the `seen red` claims, the mutation claims and each `executed` claim no broad run holds, and an `executed` claim that named test files or cases pass at the audited commit, where the `Broad gate` key's command runs their suite, is answered by the broad run of `trail/gate.md` (rows A1 to A5). The rule on a renamed or moved unit under **A `seen red` is re-run against the code before the change.** was rewritten in place to send its existing cases to that step, in place of "the sample re-runs that as an `executed` claim". `agents/proofer.md` *Rules*, after the paragraph opening **Runs are narrow, through the repository's runner.**, gains the round's rule: no run whose only question is whether the build's cases pass at the target, and the runs a round does take (rows A6 and A7). Design *Scope* item 3 is `tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py`, with one case for each of rows A1 to A7 and one for the renamed unit.

`seen red`: the seven cases of that file that pin a sentence failed before the edit of the two definitions, each on the assertion for its own sentence, and passed after it. Command: `bin/test tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py -q`, run with the file written and the definitions unedited; last line `7 failed, 1 passed in 3.42s`. The one that passed then was a case on `Broad gate` in the proofer's *Rules* that I took out as pinning nothing a reader acts on; the file holds the other eight cases and each was among the seven. After the edit the file passes.

No mutation claim: the phase adds no unit of code.

Sentence search (contract rule 19, a sample): `git grep -n -i -e 'sample re-run' -e 're-runs that' -e "inspector.*re-run"` outside `agentory/threads` and `tests` printed `README.md` line 196, "The inspector re-runs the claims", and the row of `agentic mutate` in `docs/running/what-a-script-gates.md`. The README sentence stays true, since the sample still re-runs claims, and the row belongs to phase 2. No other text states the inspector's sample.

Decision: no change to `README.md`. Grounds: its sentence names no claim the inspector now leaves to the broad run; judged against `skills/core/SKILL.md` *The rule a mechanism is kept against*, a fact has one source and the README links to none of it.

Decision: `changelog.md` is not written in this phase. Grounds: `agents/crafter.md` *Job* gives it to the last phase and to each fix pass, and row 2 of `frame/plan.md` *Phases* is the last. The orchestrator's spawn named it for this phase; the definition ranks above the prompt.

The runs of rows A1 and A6 on the real path are the later act of `frame/plan.md` *Phases*, row 2; before the merge the cases hold the rules by reading the two definitions.
