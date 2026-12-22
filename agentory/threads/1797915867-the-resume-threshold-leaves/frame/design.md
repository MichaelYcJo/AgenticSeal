# Design: the resume threshold leaves

The tree as read at `23f3c6bc7`.

## Scope

Issue #2117 removes the resume threshold of 806,241 tokens and the read of an agent's largest context that the orchestrator takes before it resumes the agent, by `skills/core/SKILL.md` *The rule a mechanism is kept against*: across the 25 agents of the 0.68.0 and 0.68.1 runs the largest context was 363,584 tokens, and the read ran before none of the 20 resumes (the issue's *What is wrong*, `read`).

1. `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **A fix pass resumes the implementer**: a fix pass resumes the implementer, and is a fresh `crafter` spawn only in the cases its next paragraph names, the implementer's session no longer existing and the work item's cost reading posted. The threshold, the `agentic cost --segments` read before the pass, the `context` column and the sentence on a compaction leave.
2. The same section, the paragraph opening **A verifying round and an inspection after the work item's first each resume one agent**: the act resumes its agent with no threshold and no read before it. The bullet *An agent whose largest context is at the threshold or above it* leaves the list of fresh spawns; the other bullets and the closing sentence on a new phase stay.
3. The same section, the paragraph opening **Where `routing.md` answers `Implementation` with `the session`, the orchestrator makes each fix pass itself**: its sentence naming the implementer's resume threshold names the resume and the fresh spawn alone.
4. `docs/running/measuring-a-run.md`, the paragraph opening **A segment's reading carries the largest context any one of its turns read**: the column stays a measurement of the run, and the sentence saying the orchestrator reads it before a resume leaves, so the paragraph and *It is measured, and it gates nothing* say one thing with item 1.
5. The pins that held the removed sentences are rewritten to hold the sentences that stand after items 1 to 4, and a code comment that gives the column the resume's purpose says what the column is for once the read is gone (*Removes*).
6. No sentence of the tree outside the dated records states the threshold or the read before a resume: the work items' records under `agentory/threads/`, `CHANGELOG.md`'s released entries and the dated experiment documents under `docs/experiments/` are history and stay as written.

Out of scope: `agentic cost --segments` and its `context` column stay, since `docs/running/measuring-a-run.md` and a run's cost reading use them. A threshold for a crafter's context within one phase is #2114's, measured for its own purpose, and this work states none.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A fix pass after round 1 | Given a crafter that built the last phase and whose session still exists, when round 1 leaves a finding open, then the orchestrator resumes that crafter for the fix pass, and no text has it run a command before the resume | the rewritten pins of `tests/text/test_the_rules_have_one_owner.py` and `tests/text/test_a_later_round_resumes_its_agent.py` read the section in the tree |
| A verifying round | Given the proofer that wrote round 1's record, when the verifying round follows the fix pass, then the orchestrator resumes that proofer, and a fresh proofer is owed only in the bullets that stay | the same pins |
| The two documents agree | Given `docs/running/measuring-a-run.md` and the orchestration section, when a reader looks for what reads the largest context, then `docs/running/measuring-a-run.md` says the column is measured and gates nothing, and the orchestration section states no read of it before a resume | a case reading both files in the tree |
| No sentence states the removed fact | Given the tree after the change, when `git grep` searches for `806,241` and for the read before a resume, then it prints no line outside the dated records Scope item 6 names | the search of *Done when* 1, run at HEAD |

## User flow

The work changes no flow a user follows: it changes what the orchestrator does between a round and the resume of an agent.

## Data & interfaces

The work has no handover: one phase builds it, and no program reads what it writes.

## Rule changes

| Rule | Document |
|---|---|
| A fix pass, a verifying round and an inspection after the work item's first resume their agent with no context threshold and no read of the agent's context before the resume | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* |
| The largest context of a segment is a measurement of the run and the orchestrator reads it before no resume | `docs/running/measuring-a-run.md` *The unit is a segment, and a segment has its own transcript*, the paragraph opening **A segment's reading carries the largest context** |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the threshold of 806,241 tokens, the `agentic cost --segments` read before a fix pass, its `context` column and the sentence on a compaction | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* | nothing: no agent came near the threshold and the read was never made (issue #2117) |
| the read before a verifying round or a later inspection, and the bullet *An agent whose largest context is at the threshold or above it* | the same section | nothing, for the same reason |
| the sentence that has the orchestrator read the largest context before a resume | `docs/running/measuring-a-run.md` *The unit is a segment, and a segment has its own transcript* | nothing: the paragraph keeps the measurement |
| the pin of the command and the `context` column in the fix pass's section | `tests/text/test_the_rules_have_one_owner.py#test_the_fix_pass_reads_the_implementers_context_before_it_resumes` | the case keeps the pins of the sentences that stay; the command and column it pinned leave with the read |
| the pins of the threshold in the later-round rule and of its bullet | `tests/text/test_a_later_round_resumes_its_agent.py#test_the_rule_names_who_is_resumed_and_under_which_threshold`, `tests/text/test_a_later_round_resumes_its_agent.py#test_the_rule_names_each_fresh_spawn` | the cases keep the pins of the sentences that stay |

Framed 2026-12-22 by the orchestrator, before the build.
