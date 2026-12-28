# Inspection: 1798421236-a-long-wait-loses-the-agents-cache

`<cases>` is `bin/test tests/text/test_an_agents_wait_is_bounded.py tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`. The runs were made in two clones of the audited commit, and `git status --porcelain` printed nothing in either after them.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new cases fail against the code before the change | `trail/phases/phase-1.md`, `seen red` | `git restore --source=e39eeb3cd -- skills/agent-contract/SKILL.md skills/verify/SKILL.md skills/code-review/orchestration.md skills/code-review/gate-record.md`, then `bin/test tests/text/test_an_agents_wait_is_bounded.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_broad_gate_rule.py tests/behaviour/test_release_hygiene.py -q -p no:xdist` | holds: 6 failed, 111 passed. The four new cases failed, and so did the changed cases on the gate's record and on the waiting command |
| The pins the fix pass changed fail against 101270db9 | `trail/rounds/round-1.md`, the `answer:` of finding 1 | `git restore --source=101270db9 -- skills/agent-contract/SKILL.md skills/verify/SKILL.md skills/code-review/gate-record.md`, then `<cases>` without `-x` | holds: 3 failed, 61 passed, each on the sentence the fix changed |
| A break of the gate record's citation of rule 25 is caught | `trail/phases/phase-1.md`, the seam; `trail/rounds/round-1.md`, the `answer:` of finding 1 | `agentic mutate skills/code-review/gate-record.md --replace "contract rule 25's bound" "a bound of its own" --replace "bound on a wait" "bound" --tests "<cases>"` | holds: 2 of 2 red, in `test_step_5_reads_the_gate_record_and_runs_nothing` |
| A break of each part of rule 25, and of rule 10's pointer to it, is caught | `trail/rounds/round-2.md` and `trail/rounds/round-1.md`, *Probes* | `agentic mutate skills/agent-contract/SKILL.md --tests "<cases>"`, with 120 seconds as 180, a wait's 180 as 280, the `timeout` as 180000, the long text as a script alone, the lone-wait sentence and rule 10's pointer taken out | holds: 6 of 6 red, each in the case that pins the sentence |
| A break of the two bounds in the waiting paragraph is caught | `trail/rounds/round-1.md` and `trail/rounds/round-2.md`, *Probes* | `agentic mutate skills/verify/SKILL.md --replace "-ge <bound> ]" "-ge 540 ]" --replace "rule 25 gives a wait" "rule 25 gives" --tests "<cases>"` | holds: 2 of 2 red, in `test_the_waiting_command_takes_the_bound_from_the_contract` |
| A break of the resume sentence is caught | `trail/rounds/round-1.md`, *Probes* | `agentic mutate skills/code-review/orchestration.md --replace "is resumed too, for" "is spawned fresh, for" --tests "<cases>"` | holds: red, in `test_an_agent_whose_cache_expired_is_still_resumed` |
| Without its row the hygiene case refuses Claude Code's build in the grounds | `trail/phases/phase-1.md`, *Gaps filled* | `agentic mutate tests/behaviour/test_release_hygiene.py`, with the row's 2.1.358 as 2.1.359 | holds: red, naming `docs/running/the-agent-set.md:39` |
| On the real path an agent kept its cache through a run of eleven minutes | `gaps.md` row 1 | a script that prints each request of the run's transcripts with its cache reads, cache writes and calls | holds: four waits bounded at 175 seconds, each alone in its message, the last ended by the run after 115; no other message's calls took over 18 seconds; no request after the first wrote more than 5,839 tokens, and each read the whole conversation before it; USD 0.67 |
| An agent's cache lasts five minutes | `docs/running/the-agent-set.md`, the grounds of contract rule 25 | a script over the agents' transcripts of December 2026 on this machine, 3,256 of them | holds within the script's coarser timing: 270 to 300 seconds apart kept 72 and lost 3, two of the three at 299 or more; 300 to 330 kept 22 and lost 43; past 330 none kept. The only one-hour writes it found were in 8 agents, one each, and in the 4 of them opened it was the session's own message copied to the transcript's start |
| A request after the cache has expired pays 25 times as much | `skills/agent-contract/SKILL.md` rule 25 | the token counts of the run on the real path, priced by hand and set against the cost Claude Code gave for it | holds: USD 0.20 for a million tokens read and 5.00 for a million written for five minutes, with 8.00 for an hour's write, 4.00 for input and 20.00 for output, give the run's USD 0.6651 |
| The finding's search prints no text that still calls the case open | `trail/rounds/round-2.md`, the `answer:` of finding 1 | `git grep -n -i -E "over a minute\|two minutes\|script first\|long to write" -- skills/agent-contract tests/text agentory/threads/1798421236-a-long-wait-loses-the-agents-cache`, and a second search for `open` in the work item's records | holds: only the two round records say it, each of the commit it read. `frame/questions.md` Q1, the case's *Decision* cell in `frame/design.md` and `gaps.md` *Not done* give the owner's answer, which the session's transcript holds as a person's message of 2026-12-28 at 14:28 KST, below the question and its recommendation |
| The ten-minute bound of an agent's wait, and its second statement, are gone | `frame/design.md` *Removes* | `git grep -n -i -E "600,?000\|ten minutes\|10 minutes\|foreground\|run_in_background" -- agents skills docs/running docs/forms templates hooks` | holds: `skills/verify/SKILL.md` keeps 600,000 ms as the ceiling over the session's 540 seconds, `skills/code-review/gate-record.md` cites rule 25, and the other lines speak of the session. The search is a sample |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Done when* 1: an agent that waits on its own run or on the gate wakes before its cache expires, and not every minute; one case is left out by the owner | `skills/agent-contract/SKILL.md` rule 25, `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, `skills/code-review/gate-record.md:9` | holds: a wait goes out alone and ends within 180 seconds, any other message's calls within 120 together, a longer run goes to the background, and no shorter wait is taken to look at the run. What can still lose the cache by the agent's own waiting is the case the item leaves out |
| *Done when* 2: the resumed agent is decided one way or the other, with its grounds | `skills/code-review/orchestration.md`, the paragraph on who is resumed; `docs/running/the-agent-set.md` *What a spawn costs* | holds: an agent whose cache has expired is resumed, and the grounds give both costs, their dates and what a fresh agent does not know |
| *Done when* 3: a later run is read for the caches that expired and their cost | `agentory/follow-up.md:55`, `gaps.md` rows 1 and 3 | holds as far as a change can before its release: the row names what is counted, the figures it is held against, what each result calls for and that the reading goes on #2192. The branch's own run on the real path was read, and lost no cache |
| What to weigh: a wait near five minutes, clear of a wake each minute; the issue is about the agents | rule 25's last item, `skills/verify/SKILL.md:292` | holds: about one wake each three minutes, and the session keeps 540 seconds |
| What to weigh: a fresh agent against a resumed one whose cache has expired | `docs/running/the-agent-set.md` *What a spawn costs* | holds: weighed by cost, by minutes and by what the fresh one loses |
| What to weigh: the five minutes are Claude Code's and may change | `docs/running/the-agent-set.md`, the grounds of contract rule 25 | holds: it says whose the lifetime is, how a transcript shows it, and that a change of it changes rule 25 alone |
| No agent is asked to run fewer tests or to read less | the diff outside the work item's directory | holds: the texts bound how long a message's calls take, and not what they run or read |
| The release note | `changelog.md` against HEAD and the issue | holds: the bounds, the cost, the long text before a long call, the session's 540 seconds, the resumed agent and the loss that stays possible are as HEAD and the issue give them |

## Notes

No note.

```aicd
target: 6cf570abf192fc3df6dc59e00aea5f92f2cb46ee against e39eeb3cd196cbefee8ead297a684ae5344667e7
Verdict: cleared
```
