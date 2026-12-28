# Review round 2: 1798421236-a-long-wait-loses-the-agents-cache

```aicd
target: 1c6dc33fe, fixes 070eacf6b..1c6dc33fe
```

## Findings

### 1. An agent that thinks for minutes before a full run or wait can still lose its cache, and nobody with the right to has left the case out

```aicd
severity: must
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:368`, `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/frame/design.md:27`, `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/frame/questions.md:14`
evidence: executed `git grep -n -i -E "over a minute|two minutes|script first|long to write" -- skills/agent-contract tests/text agentory/threads/1798421236-a-long-wait-loses-the-agents-cache`; read `skills/agent-contract/SKILL.md:368`, `skills/agent-contract/SKILL.md:384`, `skills/agent-contract/SKILL.md:386`
reopens: round-1#1
```

Why it matters: 185f78996 closes the part of round 1's finding that a text can reach. Long text goes out before a long call, a run past 120 seconds goes to the background, and a foreground run leaves 180 seconds for writing. The close reads `fixed`, and its own answer says that the rest "is not closed here". That rest still gives the result the finding named. An agent that thinks for 125 seconds and then waits the whole 180 follows rule 25, and its next request comes after 305 seconds. So does one that thinks for 185 seconds and then runs a foreground call for 120.

The first *Done when* item asks that the text "has it wake before its cache expires", with no exception, and in this case it does not. The frame gives three reasons to pass the case, and by `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it* none of them does.

- **The cause is another than the issue's, and the item's words reach the case only as words that also cover it.** A case need not be named by the issue, and the harm is the one it describes: the conversation is written again after the agent's own wait or run.
- **No text can handle it.** The round agrees, as far as thinking goes. That is a reason to ask for the exception. It does not make the item met.
- **None was seen.** By `frame/grounding.md` F5 the longest writing before a recent wait, long text aside, was 32 seconds. So the case is rare, and nothing shows it cannot come.

The row reads `open`, the issue's body does not leave the case out, and the owner has not answered `frame/questions.md` Q1. The severity follows from the *Done when* item and not from the cost, which is one lost cache in a case nobody has seen.

What closes it is the owner's answer to Q1, and no fix pass is owed before it. If the owner leaves the case out, the text stands as built: Q1 and the row's *Decision* cell quote the answer. The figures favour that answer, since a one-hour cache costs more for every kind of agent (`frame/grounding.md` F7). If the owner wants the case covered, the change is the one below, in the frontmatter of `agents/framer.md`, `agents/crafter.md`, `agents/proofer.md` and `agents/inspector.md`. The frame then changes D2, the *Scope* item that puts the one-hour cache out and the first row of *Rule changes*, and `docs/running/the-agent-set.md:56` and `changelog.md` follow.

```yaml
experimental:
  cacheTtl: 1h   # NOT SHOWN TO WORK from a plugin's definition: frame/grounding.md F8
```

```aicd
verdict: fixed 081645db9
answer: The owner answered Q1 on 2026-12-28 with **Leave it out**, so the case is no longer one the first Done when item asks for. The question's Status cell, the case's Decision cell and the closing memo say so, and the item of the issue excepts the case in the owner's name. No shipped text changed. The finding's search, run again, prints the rows that name the case and none that calls it open
location: `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/frame/questions.md`, `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/frame/design.md`, `agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/gaps.md`
```

## Confirmations

```aicd
confirms: round-1#2
```
What holds: `skills/agent-contract/SKILL.md:389` sends a session's wait on its own run to the paragraph of `skills/verify/SKILL.md` that holds the 540 seconds and the waiting command, and its wait on an agent to *The handoff*. Both searches of the finding, run again, print no statement that names the old home. Taking the sentence's bound out fails `test_the_contract_states_each_part_of_the_bound`.

What matched: whether the fix does what the issue asks, in the cases the fix changes. A long text beside a long call, a run of two to three minutes, a run started in the background by a message that took long to write, a wait on the agent's own run and one on the gate all end before the cache does. Finding 1 is the case that is left.

What matched: whether what worked before still works. The waiting command, the killed run and the session's 540 seconds are unchanged, and `skills/verify/SKILL.md` holds 29,984 bytes, within the 30,000 one shell call shows. The statements that the frame's R4 marks `rewritten` hold the new bounds, and its search prints none with the old ones in the shipped texts.

What matched: whether the tests protect the fix. Eight breaks, one at a time, were each caught: both bounds, the `timeout`, the long text that is no script, the session's bound, the two sentences of `skills/verify/SKILL.md` and the gate record's bound on a wait.

Cases that drive another program: none in `tests/text/test_an_agents_wait_is_bounded.py` and `tests/behaviour/test_the_inspector_inspects.py`, whose changed cases read text of the tree.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the case of finding 1 is left out of the issue | `frame/questions.md` Q1 | the owner |
| Whether an agent follows the rule as the fix leaves it on a real eleven-minute run. The first run, on phase 1's text, is the orchestrator's account and shows nothing of the bound of 120 seconds | `gaps.md` row 1 | the orchestrator, whose second run is under way |
| The full suite, the repository-wide lint and the typecheck, `unverified` | `gaps.md` row 2 | the orchestrator |
| The new costs with the rule. The round checked that the shares of 81 and 90 and the threshold of 0.25 follow from the table of `frame/grounding.md` F7, and did not read the transcripts again | `docs/running/the-agent-set.md:45` | the repository owner, at the reading of the `agentory/follow-up.md` row |

## Probes

`<cases>` is `bin/test tests/text/test_an_agents_wait_is_bounded.py tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/text/test_broad_gate_rule.py tests/text/test_a_file_opened_whole_fits_one_shell_call.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`.

| Command | Result |
|---|---|
| `agentic mutate skills/agent-contract/SKILL.md --tests "<cases>"`: 120 seconds together as 180; a wait's 180 as 280; the `timeout` as 180000; the long text as a script alone; the session's bound taken out | red five times: `test_the_contract_states_each_part_of_the_bound` |
| `agentic mutate skills/verify/SKILL.md --tests "<cases>"`: the foreground limit as `<bound>`; "gives a wait" as "gives" | red twice: `test_the_waiting_command_takes_the_bound_from_the_contract` |
| `agentic mutate skills/code-review/gate-record.md --tests "<cases>"`: "bound on a wait" as "bound" | red: `test_step_5_reads_the_gate_record_and_runs_nothing` |
| The evidence searches of round 1's two findings, at 1c6dc33fe | the first prints the long-text item, its pin and the work item's own records; the second prints rule 25's last item, the records that say the session keeps 540 seconds, and in `docs/running/the-run.md` the paragraph on an agent's hand-back |
