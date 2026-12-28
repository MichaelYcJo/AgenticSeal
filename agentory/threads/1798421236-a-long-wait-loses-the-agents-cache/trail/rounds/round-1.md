# Review round 1: 1798421236-a-long-wait-loses-the-agents-cache

```aicd
target: 070eacf6b against origin/release/next
```

## Findings

### 1. An agent that writes for over two minutes and then runs a call to the bound still loses its cache

```aicd
severity: must
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:384`, `tests/text/test_an_agents_wait_is_bounded.py:43`, `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/frame/design.md:27`
evidence: executed `git grep -n -i -E "over a minute|two minutes|script first|long to write" -- skills/agent-contract tests/text agentory/threads/1798421236-a-long-wait-loses-the-agents-cache`; read `skills/agent-contract/SKILL.md:368`, `skills/agent-contract/SKILL.md:384`
```

Why it matters: the first *Done when* item of #2192 asks that the text an agent follows "has it wake before its cache expires". Rule 25 leaves 120 of the 300 seconds for writing the message. An agent that takes 125 seconds to write one and then runs a call for 180 follows every item of the rule, and its next request comes after 305 seconds. The cache can be gone by then, and the conversation is written again, which is the harm the issue describes.

This is the second row of `frame/design.md` *Cases left out*, which reads `open`. None of the three grounds that pass such a case holds: the issue's body does not leave it out, no answer of the owner's does, and the row is not deferred. By `skills/implement/frame-reading.md` *Each case left out is decided before the build* it could not be deferred, since the harm of the issue comes in it. That it was not seen in December (`frame/grounding.md` F5) says how rare it is, and is no ground for passing it.

The case has two parts.

- **Text the agent sends that is no script.** The row says no text can handle the case, but the last item but one of rule 25 handles the same thing for a script. It names only "a script you write and a run of it". A long edit, a test module or a record, sent beside a foreground run of up to 180 seconds, is outside its words. The snippet below covers it.
- **Long thinking before a short message.** No wording reaches this, since an agent does not see how long it has been writing. A lower bound narrows it, and the one-hour cache covers it at the cost in `frame/grounding.md` F7. If neither is taken, only the owner's answer leaves this part out, as a row of `frame/questions.md` or in `routing.md`. The snippet does not close this part.

The search is a sample, since a statement in other words escapes it. The fix also owes these statements: the case's pin at `tests/text/test_an_agents_wait_is_bounded.py:43`; in `frame/design.md` the row of *Cases left out*, S9 and H1 (h); `frame/plan.md` D4; and the last sentence of the first entry of `changelog.md`.

```markdown
- **Text you write at length, such as a script, an edit or a record, and a call
  that may last over a minute go out in two messages, the text first**, since
  the five minutes also run while you write a message.
```

```aicd
verdict: fixed 185f78996
answer: Rule 25 now ends the calls of a message within 120 seconds and a wait, alone, within 180; a run that may last longer goes in the background; a text written at length goes out before a call that may last over a minute. The wording is the frame's H1, not the round's paste-ready text, which is older. What only long thinking can bring is not closed here and is built for nowhere: it is `frame/questions.md` Q1, for the owner, and the second row of `frame/design.md` *Cases left out*. The pins in `tests/text/test_an_agents_wait_is_bounded.py` and `tests/behaviour/test_the_inspector_inspects.py` were seen red against 101270db9 (`agentic red`), and `agentic mutate` on the gate record's "bound on a wait" was caught. The evidence command prints rule 25 and the pin of its long-text item, the changelog entry, and frame lines of design.md, grounding.md and plan.md, which state H1 (h), the alternatives and the judgments as they stand. The phase record's sentences that speak of one bound ("the five minutes, the bound, the `timeout`", and "nothing beyond the bound") stand as of its commit; rule 25 now has two bounds. Cases that drive another program: none in `tests/text/test_an_agents_wait_is_bounded.py` and `tests/behaviour/test_the_inspector_inspects.py`, which read text of the tree.
```

### 2. Rule 25 sends a session that builds to a section that says nothing of waiting on its own run

```aicd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:387`, `tests/text/test_an_agents_wait_is_bounded.py:46`, `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/frame/design.md:51`
evidence: executed `git grep -n -E "session's (own )?waits|also where the session builds" -- skills docs tests agentory/threads/1798421236-a-long-wait-loses-the-agents-cache`, `grep -n -i -E "suite|test run|540|run of its own|exit" docs/running/the-run.md`; read `skills/verify/SKILL.md:284`, `skills/implement/SKILL.md:186`, `docs/running/the-run.md:235`
```

Why it matters: rule 25 ends with "A session's waits are `docs/running/the-run.md` *The handoff*'s, also where the session builds." A session that builds is bound by the contract's rules (`skills/implement/SKILL.md:186`), and what it waits on is a suite or a script of its own. *The handoff* holds only the wait on a spawned agent: the second search printed one line of that document, the paragraph on an agent's hand-back. The bound for the session's own run, 540 seconds, stands in the paragraph of `skills/verify/SKILL.md` that this same change rewrote. So the two texts name different homes for one fact, and the session that follows rule 25 finds no bound and no waiting command where it is sent.

The build follows H1 (g) word for word, so the defect is the frame's sentence too.

The first search printed the rule, the case's pin, and in the work item H1 (g), the *Scope* item on the session's own waits, `frame/grounding.md`'s policy row and `changelog.md`. The fix owes the first three. The *Scope* item and `changelog.md` say only that the session keeps 540 seconds, which holds. The search is a sample.

```markdown
- **The bound is an agent's.** A session waits on a run of its own, also where
  it builds, with the bound the same paragraph of `skills/verify/SKILL.md` gives
  the session, and on an agent as `docs/running/the-run.md` *The handoff* gives.
```

```aicd
verdict: fixed 185f78996
answer: Rule 25 now sends a session's wait on a run of its own to the paragraph of `skills/verify/SKILL.md` that holds the session's 540 seconds, and its wait on an agent to `docs/running/the-run.md` *The handoff* (frame H1 (g)); the pin follows. The first evidence command now prints the changelog entry and frame lines of design.md and grounding.md, which say the session keeps 540 seconds or that H1 (g) cites *The handoff* for a wait on an agent, both true; the second prints the one paragraph of the-run.md on an agent's hand-back, which is what rule 25 now cites it for.
```

## Confirmations

What matched: whether the change does what the issue asks. It does in these cases, read in the texts at the target: an agent waiting on its own background run, an inspector waiting on the gate's PID (`skills/code-review/gate-record.md:9`), several waits or runs in one message, a script and its run, a run that dies, and a run that outlasts its timeout. No text has an agent wake each minute (`skills/agent-contract/SKILL.md:382`). The resumed agent is decided with its grounds (`skills/code-review/orchestration.md:84`, `docs/running/the-agent-set.md:557`), and the later reading has a row in `agentory/follow-up.md`. Finding 1 is the case where it does not.

What matched: whether what worked before still works. The session keeps 540 seconds, the killed run and the next call keep their words in `skills/verify/SKILL.md:284`, and the list of fresh spawns is unchanged. Finding 2 is a wrong pointer beside a bound that still stands.

What matched: whether the tests protect the change. Each of eight breaks, one at a time over the contract's bound, the lone wait, the citation of the waiting paragraph, rule 10's pointer, the session's and the agent's `<bound>`, the resume sentence and the gate record's citation, was caught by a case that names the broken sentence.

Rule 25 says Claude Code runs the calls of a message one after another. On 2.1.358 two waiting loops of one message ran so, and two calls holding only `date` and `sleep` ran at the same time. The rule asks for the safe act either way, so this is no finding.

Cases that drive another program: none in `tests/text/test_an_agents_wait_is_bounded.py`, `tests/text/test_broad_gate_rule.py`, `tests/behaviour/test_the_inspector_inspects.py` and `tests/behaviour/test_release_hygiene.py`, whose changed cases and table read text of the tree.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an agent follows rule 25 on a real eleven-minute run (S1, S4, S9) | `gaps.md` row 1 | the orchestrator, whose run is under way |
| The full suite, the repository-wide lint and the typecheck, `unverified` | `gaps.md` row 2 | the orchestrator |
| The measured counts and costs. The round checked that the ratios and thresholds follow from the table of `frame/grounding.md` F7, and did not read the transcripts again | `docs/running/the-agent-set.md:36`, `docs/running/the-agent-set.md:557` | the repository owner, at the reading of the `agentory/follow-up.md` row |

## Probes

`<cases>` is `bin/test tests/text/test_an_agents_wait_is_bounded.py tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/text/test_broad_gate_rule.py tests/text/test_a_later_round_resumes_its_agent.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`.

| Command | Result |
|---|---|
| `agentic mutate skills/agent-contract/SKILL.md --tests "<cases>"`, rule 10's pointer deleted | red: `test_the_batching_rule_sends_a_long_call_to_the_bound` |
| the same call, "within 180 seconds" as 280; the lone-wait sentence deleted; the cited paragraph's opening changed | red three times: `test_the_contract_states_each_part_of_the_bound` |
| `agentic mutate skills/verify/SKILL.md --tests "<cases>"`, the session's 540 and rule 25's citation deleted; `<bound>` in the command as 540 | red twice: `test_the_waiting_command_takes_the_bound_from_the_contract` |
| `agentic mutate skills/code-review/orchestration.md --tests "<cases>"`, "is resumed too" as "is spawned fresh" | red: `test_an_agent_whose_cache_expired_is_still_resumed` |
| `agentic mutate skills/code-review/gate-record.md --tests "<cases>"`, rule 25's bound as 600,000 ms | red: `test_step_5_reads_the_gate_record_and_runs_nothing` |
| Four shell calls in one message on Claude Code 2.1.358: two waiting loops of ten seconds, then two that write a file and sleep four seconds, each printing `date +%s` at its start and end | each started in the second the one before it ended |
| Two shell calls in one message, each `date +%s; sleep 4; date +%s` | both started and both ended in the same second |
