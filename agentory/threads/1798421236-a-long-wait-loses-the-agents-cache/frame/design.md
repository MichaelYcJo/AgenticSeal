# Design: 1798421236-a-long-wait-loses-the-agents-cache

The tree as read at `7b2e27795006e1fff630ff7d9cb573dc9def82b6`.

## Scope

In:

1. **The contract bounds an agent's wait, once.** `skills/agent-contract/SKILL.md` gains rule 25, which states H1. Its rule 10, which asks for as few messages as possible, says in one sentence that a call that waits or runs long is rule 25's. The results are S1 to S4.
2. **The paragraph on a run in the background takes its bound from there.** The paragraph of `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* opening **A suite's command runs to its exit code in one call.** states H2, and the file's opening, which lists who opens which part, says that contract rule 25 sends each agent to that paragraph. The file stays within 30,000 bytes: it holds 29,693 at the commit read and 29,899 as phase 1 left it, and past that size `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` asks it for a table of its parts. The result is S2.
3. **The inspector's wait on the gate takes the same bound.** `skills/code-review/gate-record.md` cites contract rule 25 for its bound on a wait and keeps the paragraph of item 2 for the next call. The result is S3.
4. **An agent whose cache has expired is still resumed.** The paragraph of `skills/code-review/orchestration.md` opening **A verifying round and an inspection after the work item's first each resume one agent.** says so in one sentence that holds no figure, and names `docs/running/the-agent-set.md` *What a spawn costs* for the grounds. Its list of fresh spawns stays as it is. The result is S5.
5. **The grounds stand in the policy root**, as the rows of *Rule changes* give them.
6. **The later reading has a home.** `agentory/follow-up.md` gains the row H3. The result is S6.

Out:

- **The session's own waits.** `docs/running/the-run.md` *The handoff* and `hooks/wait-for-spawned-agents.py` keep their 540 seconds. The issue is about the agents.
- **The one-hour cache Claude Code offers for an agent, a hook, and a line in `agentic cost` that counts expired caches.** `frame/plan.md` D2, D3 and D7 weigh them.
- **Any text that asks an agent to run fewer tests or to read less.** H1 bounds how long one message's calls run, and not what they run.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out | What handling it would take | Decision |
|---|---|---|---|---|---|
| "The session's own cache lasted an hour in these runs, so this issue is about the agents" | A session whose own cache lasts five minutes, as Claude Code documents for an API key, a cloud provider and a subscription that draws on usage credits, waits up to 540 seconds on a background agent or on a run | Its next call writes its whole conversation again, as it does at the base | The issue names the agents. No session of that kind was measured | The `Stop` hook reading the split of the session's cache writes from its transcript and choosing its bound by it, with cases for each split, and `docs/running/the-run.md` *The handoff* stating two bounds | deferred 2026-12-28, nothing owed: the issue limits itself to the agents, whose cache is the one that lasts five minutes in its runs. The session waits as it does at the base, so nothing that worked there stops working, and no *Done when* item covers a session's wait. |
| "has it wake before its cache expires" | The model thinks for more than three minutes before a message, and a foreground run of that message then lasts nearly its whole bound; or it thinks for more than two minutes before a wait, and the wait lasts its whole bound. What an agent can see of a long message, the text it sends, is handled in S9 | The cache expires once, and the next call writes the conversation again | The cause is another one than the issue's. The issue speaks of "an agent that waits more than five minutes on a test run", and here no run and no wait takes more than three of the five minutes: the thinking takes the rest, and thinking alone loses the cache once it nears five. The quoted words of *Done when* reach the case only as words that also cover it. No text can handle it, since an agent does not see how long it has been thinking. None was seen: of the messages of December that thought for more than three minutes, each ran calls of about a second or less, and the longest writing before a recent wait of a minute or more, long text aside, was 32 seconds (`frame/grounding.md` F5) | For a wait, a command that counts from the end of the last call and not from its own start, which `frame/grounding.md` *Alternatives dropped* weighs. For a foreground run, a one-hour cache alone, at the cost `frame/grounding.md` F7 gives | left out by the owner on 2026-12-28, **Leave it out** in answer to Q1 of `frame/questions.md`; *Done when* 1 of #2192 excepts the case in the owner's name |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 an agent waits on a long run of its own | Given any of the four agents and a run longer than ten minutes, when it waits for the run, then the calls of each message end within rule 25's bounds, no request after the first writes the conversation again, and it makes about one call for each three minutes of the run and not one a minute. A model request that stalls can still put more than five minutes between two requests, which no text of the plugin reaches, and it lost no cache in December (`frame/grounding.md` F12) | a case that reads each part of H1 in the contract in the tree; the orchestrator's run on the real path, `frame/plan.md` *Phases* |
| S2 the form it copies agrees | Given the contract and `skills/verify/SKILL.md`, when an agent types the waiting command of the paragraph, then the bound it puts in is rule 25's for a wait, and a session puts in 540 | a case that reads H2 in the file in the tree, and the case of `tests/text/test_broad_gate_rule.py` on that paragraph |
| S3 the inspector waits on the gate | Given a prompt that names the gate's PID, when the inspector waits, then each wait ends at the PID's end or at rule 25's bound on a wait, and it takes another while the PID stands | the case of `tests/behaviour/test_the_inspector_inspects.py` on the gate's record |
| S4 several calls in one message | Given an agent with two or more waits or long runs to make, when it sends them, then each wait is the only call of its message, and the calls of any other message end within their bound together, whether Claude Code runs them at the same time or not | the case of S1, which holds this part of H1; the same run on the real path |
| S5 a round or an inspection after a long gap | Given a proofer or an inspector that handed back more than five minutes ago, when a verifying round or a later inspection is owed, then the orchestrator resumes it, except in the cases the paragraph already lists | a case that reads the sentence of *Scope* item 4, and the cases of `tests/text/test_a_later_round_resumes_its_agent.py`, which stay |
| S6 the reading of a later run | Given the first runs with the release that carries this work, when the owner reads their agents' transcripts, then the row says what to count, against which figures, and what each result calls for | a case is not owed: the round reads the row against H3 |
| S7 a run that dies, or that the agent misjudged | Given a run in the background that is killed, when the agent waits, then the wait ends because the PID is gone, before the bound. Given a foreground run that turns out longer than its timeout, then Claude Code moves it to the background, where it goes on, and the agent has its turn back within the bound of a foreground run | the paragraph's own words on a killed run, which stay; `frame/grounding.md` F6 for the second |
| S8 another cache lifetime | Given an agent whose cache lasts an hour because the user set it so, when it follows H1, then it wakes each three minutes and pays only for reading its cache | no case is owed: rule 25 reads no setting, so the agent does the same |
| S9 a message that takes long to write | Given an agent that writes a long text, such as a script, an edit or a record, and has a call to make that may last over a minute, when it sends them, then the text goes out in one message and the call in a later one. Given a message that starts a run in the background, then the message ends at once however long it took to write. Given a message that took up to three minutes to write for another reason, when its foreground runs take their whole bound, then the next request still finds the cache, and so it does after a wait whose message took up to two minutes | the case of S1, which holds H1 (a), (d) and (h) |
| S10 a session that builds waits on its own run | Given a session that builds and so follows the contract, when it waits on a suite or a script of its own, then rule 25 sends it to the paragraph of `skills/verify/SKILL.md`, where it finds the waiting command and its 540 seconds. When it waits on an agent, then rule 25 sends it to `docs/running/the-run.md` *The handoff* | the case of S1, which holds H1 (g), and the case of S2, which holds the session's 540 |

## User flow

The work changes no flow a user follows: it changes how an agent waits.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Contract rule 25 has these parts. (a) The calls of one message end within 120 seconds together, except a wait, which goes out alone and ends within 180. (b) The reason: Claude Code keeps an agent's conversation in a cache for five minutes from one model request to the next, and a request after that pays 25 times as much for the whole conversation. (c) Claude Code may run the calls of a message one after another, and it answers them together, so their lengths count as a sum: a call that waits is the only call of its message. (d) A run that may last over the 120 seconds goes in the background, so the message that starts it ends at once, in the form of the paragraph of `skills/verify/SKILL.md` opening **A suite's command runs to its exit code in one call.**, which an agent opens before its first such run. The rule states no part of that form. (e) A foreground run that is no wait carries a `timeout` of at most 120000. (f) A wait runs until its run ends or until the 180 seconds, and no shorter wait is taken to look at the run. (g) The bounds are an agent's. A session waits on a run of its own, also where it builds, with the bound that the paragraph of (d) gives the session, and on an agent as `docs/running/the-run.md` *The handoff* gives. (h) The five minutes also run while the agent writes a message, so a text it writes at length, such as a script, an edit or a record, and a call that may last over a minute go out in two messages, the text first. The rule holds no figure of cost but the one of (b), and names `docs/running/the-agent-set.md` for the grounds | the framer, the crafter, the proofer and the inspector, before their first tool call; the orchestrator, which opens the contract |
| H2 | In the paragraph, the waiting command writes its limit as `<bound>`, so its test reads `[ "$i" -ge <bound> ]`. The paragraph says that `<bound>` is, for an agent, the seconds contract rule 25 gives a wait, by citation and with no number, and 540 for the session, below the 600,000 ms that one call may run. A run goes in the background where it may last longer than rule 25 lets an agent's run take in the foreground, by citation and with no number, or longer than 540 seconds for the session. The rest of the paragraph stays: the PID file, the exit-code file, the three ends of a wait, the call's timeout above the bound, the next call, and the ban on reading the output before the run has ended | the crafter, the framer, the proofer and the inspector, through rule 25; the orchestrator |
| H3 | One row in the table of `agentory/follow-up.md` *Schedulable items with nowhere else to go*, answered by the repository owner. It asks whether the agents of the first runs with the release that carries #2192 still lose their cache on their own waits. What is counted is a model request more than 300 seconds after the same agent's previous one, not opened by a message of the orchestrator, whose `cache_read_input_tokens` is under half of what the previous request read and wrote together. A stalled model request is not counted against the rule: a request counts only where the calls of the message before it ran longer than rule 25's bound for them, that of a wait or that of any other call, from the end of that message to its last result. Any other lost cache is named apart with its cause, one after long thinking among them, which is the second row of *Cases left out*. The figures it is held against are those of `frame/grounding.md` F7, where every counted request was of that kind: 104 in 81 inspectors and 149 in 61 crafters that did not run on Sonnet. More than 0.25 for each inspector, or for each such crafter, sends the rule to the weighing of `skills/core/SKILL.md` *The rule a mechanism is kept against*, beginning with `experimental:` `cacheTtl: 1h` in that agent's definition, which costs less than the rule from there on. The row also asks for the wakes: more than one call a minute while an agent waits sends it there too. The reading and its cost are posted on #2192 | the repository owner |

## Rule changes

| Rule | Document |
|---|---|
| An agent ends the calls of one message within contract rule 25's bounds, because its cache lasts five minutes in Claude Code. The grounds hold the measured lifetime and what an expired cache cost, each with its date and Claude Code's version, that most losses came from several waits in one message, why no hook and no one-hour cache stands in place of the rule, and why a foreground run has a lower bound than a wait: the message that carries it can take long to write, and a wait's is one short command. The costs with the rule and with a one-hour cache are those of `frame/grounding.md` F7. They say that the lifetime is Claude Code's, that the split of cache writes in an agent's transcript shows which lifetime it had, and that a changed lifetime changes contract rule 25 and no other rule. They repeat neither bound's number | `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* |
| A proofer or an inspector is resumed for its later round or inspection also after its cache has expired. The grounds hold the measured cost and minutes of the resumed and the fresh ones, dated, and what a fresh one no longer knows | `docs/running/the-agent-set.md` *What a spawn costs* |

## Statements of a rewritten fact

### R1 how long one waiting call may run

*Scope* items 1 to 3 change this fact for an agent, and leave it for the session.

```
git grep -n -P '600,?000(?! documents)|(?<![\d,:|])540(?![\d|,:])|harness lets one call run|gives the bound and' -- agents skills docs/running hooks tests/text tests/behaviour tests/hooks
```

| Statement | The build |
|---|---|
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, "A run that lasts longer than the harness lets one call run" | `rewritten`: H2 |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, "The party waits with a foreground call whose command ends at the first of three", which holds the bound and the command | `rewritten`: H2 |
| `skills/code-review/gate-record.md` *code-review, the record of the gate's run*, "Take foreground shell calls that each end once", which holds the bound and the citation | `rewritten`: *Scope* item 3 |
| `tests/behaviour/test_the_inspector_inspects.py`, "foreground shell calls that each end once" | `rewritten`: to the new words of `skills/code-review/gate-record.md` |
| `tests/text/test_broad_gate_rule.py`, "below the 600,000 ms that one call may run" | `stands`: H2 keeps that ceiling for the session |
| `tests/text/test_broad_gate_rule.py`, "The example a party copies ends at each of the three", with the command under it | `rewritten`: the command holds `<bound>` |
| `docs/running/the-run.md` *The handoff*, "Where nobody attends the session, the orchestrator ends no turn" | `stands`: the session's wait |
| `hooks/wait-for-spawned-agents.py`, "BOUND = 540" | `stands`: the session's wait |
| `hooks/wait-for-spawned-agents.py`, "wait inside it with this one foreground Bash call" | `stands`: the session's wait |
| `tests/hooks/test_wait_for_spawned_agents.py`, each of the lines the search prints there | `stands`: they hold the hook's text |
| `tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py`, "which ends at the hand-back or after 540 seconds" | `stands`: the session's wait |

### R2 which calls go out in one message

*Scope* item 1 excepts a call that waits or runs long.

```
git grep -n -E '(in|is|as) one message' -- agents skills docs/running tests
```

| Statement | The build |
|---|---|
| `skills/agent-contract/SKILL.md` *10 Batch independent reads and runs*, "Open every file a coordinate names in one message" | `rewritten`: the section gains the sentence of *Scope* item 1, and the sentences there stay |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "Commands that wait on no other's output go out in one message" | `stands`: the paragraph is about printing rule files, which end at once |
| `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn*, "Each reading goes to the framer in one message" | `stands`: a message between two parties |
| `skills/implement/framing.md` *Rules*, "The files your spawn prompt names go out in one message" | `stands`: reads that end at once |
| `skills/implement/framing.md` *Rules*, "The exchange of proposals is one message each way" | `stands`: a message between two parties |
| `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py`, "Turn 1 reads the installed skill whole" | `stands`: a fixture |
| `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, each of the lines the search prints there | `stands`: they hold the sentences of the core, of rule 10 and of `skills/implement/framing.md`, which stay |

### R3 who opens the paragraph on a run in the background

H1 (d) sends each agent there, and *Scope* item 2 has the file's opening say so.

```
git grep -n -E 'The (crafter|proofer|framer|inspector) (opens two sections|is sent)|crafter and the inspector do not open' -- . ':!agentory/threads'
git grep -n -E 'opens the sections this file names' -- agents skills
```

| Statement | The build |
|---|---|
| `skills/verify/SKILL.md` *The Inspection Test*, "The crafter opens two sections of this file at steps 5 and 7" | `rewritten`: the opening gains what *Scope* item 2 gives |
| `skills/verify/SKILL.md` *The Inspection Test*, "The framer is sent to the same section for a keep file" | `stands`: the reason it gives still sends the framer there |
| `skills/verify/SKILL.md` *The Inspection Test*, "The proofer is sent from `skills/code-review/SKILL.md`" | `stands`: it says where that file sends the proofer |
| `skills/verify/SKILL.md` *The Inspection Test*, "The orchestrator reads this file with `skills/verify/orchestration.md`" | `stands`: it speaks of the other file |
| `agents/crafter.md` *Order of work*, "Of that file a build opens the sections this file names" | `stands`: the paragraph is in a section the step names |

### R4 what contract rule 25 says, as phase 1 built it

H1, H2, H3 and *Scope* item 3 change it after round 1: findings 1 and 2 of `trail/rounds/round-1.md`. The fix pass owes each `rewritten` row. R1 to R3 describe the tree before phase 1.

```
git grep -n -E "rule 25|180 seconds|180000|<bound>|script first|The handoff\*'s, also|1\.6 times as much|and 154 simulated|about 75 of 100|and 79 for that" -- agents skills docs agentory/follow-up.md tests/text tests/behaviour
git grep -n -E "180 seconds|rule 25's bound" -- agentory/threads/1798421236-a-long-wait-loses-the-agents-cache/changelog.md
```

| Statement | The build |
|---|---|
| `skills/agent-contract/SKILL.md` *25 End the calls of each message within the life of your cache*, "The calls of one message end within 180 seconds together", with each item under it | `rewritten`: H1 (a) and (c) to (h). The item on a wait's length says which bound it means |
| `skills/agent-contract/SKILL.md` *10 Batch independent reads and runs*, "A call that waits or runs long is rule 25's" | `stands`: both kinds are that rule's |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, "A run that may last longer than" and the sentence on what `<bound>` is | `rewritten`: H2, within the bytes of *Scope* item 2 |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the waiting command | `stands`: H2 keeps it |
| `skills/verify/SKILL.md` *The Inspection Test*, "Contract rule 25 sends each agent to the paragraph there" | `stands`: H1 (d) |
| `skills/code-review/gate-record.md` *code-review, the record of the gate's run*, "or at contract rule 25's bound" | `rewritten`: *Scope* item 3 |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, "Contract rule 25 bounds what the calls of one message take" | `rewritten`: the first row of *Rule changes* and the costs and shares of `frame/grounding.md` F7 |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, "No hook holds the rule" | `rewritten`: the shares of F7. That a changed lifetime changes contract rule 25 and no other rule stays |
| `agentory/follow-up.md`, "Whether the agents of the first runs with the release that carries #2192 still lose their cache" | `rewritten`: H3 |
| `tests/text/test_an_agents_wait_is_bounded.py`, each pin of H1 (a), (c), (d), (e), (g) and (h) and of H2's two sentences on `<bound>` | `rewritten`: to the new words. The pins of what stays, and the file's docstring, stay |
| `tests/behaviour/test_the_inspector_inspects.py`, "contract rule 25's bound, and take another while the PID stands" | `rewritten`: to the new words of `skills/code-review/gate-record.md` |
| `tests/text/test_broad_gate_rule.py`, the waiting command | `stands`: H2 keeps it |
| `tests/behaviour/test_release_hygiene.py`, "named in the grounds of contract rule 25" | `stands`: the grounds still name that build |
| `changelog.md` of the work item, "An agent now ends the calls of each message within 180 seconds" | `rewritten`: both bounds; that a long text goes out before a call that may last over a minute; and what is left, as the second row of *Cases left out* gives it |
| `changelog.md` of the work item, *Process changes*, "An agent ends the calls of each message within contract rule 25's bound" | `rewritten`: "bounds" |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The ten-minute bound for an agent's wait | `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | contract rule 25 holds the agent's bounds. The paragraph keeps the ceiling for the session alone |
| The second statement of that bound | `skills/code-review/gate-record.md` *code-review, the record of the gate's run* | a citation of contract rule 25 |

No other rule or mechanism can go for the new rule: none bounds the time between an agent's calls. Rule 10 bounds nothing, and the `Stop` hook reaches the session alone.

Framed 2026-12-28 by framer, before the build.
