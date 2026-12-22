# Phase 1: 1797918003-three-pairs-of-policy-sentences-agree

## What this phase found

Places outside the frame's *Scope* that stated one of the three facts, rewritten (the `left to the build` row of `frame/plan.md` *Alternatives considered*, read by the first round's proofer):

- `skills/verify/SKILL.md`, the paragraph holding "No call reads the run's output", cites the core for what a model call pays.
- `docs/running/the-agent-set.md`, the paragraph opening **A section marked for one role**, said a preload is "paid once per spawn", which contradicts the core's sentence; it now cites the core.
- `docs/running/measuring-a-run.md`, the paragraph opening **A work item's reading holds its orchestrator**, cites the core.
- `skills/code-review/orchestration.md`, the file's opening paragraph, said "ending the run" of the rounds; it now says "ending the rounds".

Gaps of the frame, filled, for the orchestrator to fold:

- `docs/running/the-run.md`, the paragraph opening **A request's run starts in a fresh or a cleared session** (from #2118), stated the per-call payment. The frame's `## Rule changes` names that heading for the rounds' rule only. It now cites the core.
- The core's sentence speaks of a spawn, and the two paragraphs above on a session apply it to the orchestrator's session by saying "states for a spawn". Read by the proofer. Judged against `skills/core/SKILL.md`, whose paragraph opens on "a party".
- The models paragraph's lead is the short "**Each agent's model is stated here.**". A lead that named the orchestrator's citing texts made each citation a run of 15 or more shared words, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses.
- The batch sentence of `skills/implement/orchestration.md` asks for the yes only where the run would use such a model, since the framer on Fable is optional (`docs/running/the-agent-set.md`, the models paragraph).

The cases of *Scope* item 12 stand in `tests/text/test_the_rules_have_one_owner.py`, and `frame/keep-1.txt` gained the lines of the models paragraph and of those cases. The S1 case holds that each citing paragraph cites the core, and no case holds that it states no frequency of its own; phase 1's first search and a reader hold that.

The four new cases, seen red:

```
agentic red --from 7bc8b42bc --tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k 'held_byte or two_statements or agents_model or cites_the_models'" skills/core/SKILL.md docs/running/the-agent-set.md docs/running/the-run.md docs/running/measuring-a-run.md skills/agent-contract/SKILL.md skills/code-review/orchestration.md skills/verify/SKILL.md skills/implement/orchestration.md README.md README.ko.md
agentic red: red (exit 1 with the paths as 7bc8b42bc holds them, exit 0 at HEAD 65abb399e; 0 of 10 paths did not stand at 7bc8b42bc, and 0 files of HEAD's were taken out; 1.1s)
```

No unit adds behaviour and no case's assertion was removed or narrowed, so no `agentic mutate` run is owed. The heading and the check id are renames, proved by the plan's second search printing nothing, the cited-section test and `agentic rules --check`.

Account of the search for the facts the change removed or changed:

```
git grep --no-color -n -P 'every later turn|on every turn|whole earlier context|paid on every spawn|paid once per spawn|each of its calls|on each call|whole context again' -- . ':!agentory/threads' ':!docs/experiments'
git grep --no-color -n -P 'run ends with|run does not end|run ends there|ending the run|and its end' -- . ':!agentory/threads' ':!docs/experiments'
git grep --no-color -n -P 'Orchestrator: the run(?!s)|run-ends-with' -- . ':!agentory/threads' ':!docs/experiments'
git grep --no-color -n -P 'level of the agents' -- . ':!agentory/threads' ':!docs/experiments'
```

What the second search prints stands because each line speaks of the whole run or of a program's run, not of the rounds:

- `skills/code-review/scripts/pr_body.py`: "its ends trimmed" is about a string.
- `skills/implement/orchestration.md`, `tests/text/test_the_person_is_told_where_each_issue_stands.py`: a reply's status lines, the whole run.
- `skills/verify/scripts/coordinates.py`, `tests/run_tests.py`: a program's run.
- `skills/verify/scripts/session_cost.py`, `tests/text/test_a_segment_feeds_the_flow_log.py`: the reading taken when the whole run ends.
- `tests/behaviour/test_the_inspector_inspects.py`: the broad run.
- `tests/skills/test_pr_body.py`: a program's run.

Also read and left: `skills/code-review/orchestration.md` "pays its held context instead", and `docs/running/the-agent-set.md` on tool names added "to every call" and a listing "every spawn would pay for", which state what a context holds or who pays and give no frequency against the core's.

After the dispatched CI run at db34891c2 failed on the core's printed size, the core's sentence was shortened to "Every spawn pays for each held byte, read or printed, on each later model call." This departs from the two sentences `frame/design.md` *Scope* item 1 gives: the payment by each spawn that opens the same file now stands in "Every spawn" and "held", and a file and a command's output in "read or printed". The repair ran `tests/lib/test_core.py` whole, which the phase's own runs had not. The hook's output is 9,997 characters against the cap of 10,000, and it was 9,998 with the base's sentence.
