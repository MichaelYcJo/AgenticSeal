# Grounding: 1798421236-a-long-wait-loses-the-agents-cache

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* | A rule true of every agent stands in the contract, takes the number after the highest used, which is 24, and its grounds stand in that document: *Scope* items 1 and 5 |
| `docs/running/the-run.md` *The handoff* | The session's waits and their bound, which H1 (g) cites for a wait on an agent and the work leaves |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | One statement of the bound, cited elsewhere, and a mechanism only for what it would catch: `frame/plan.md` D1 to D3 and D7 |

## Facts

The probes below are scripts of the framer's that read transcripts of Claude Code, `<projects>` being the directory where Claude Code keeps them on the owner's machine. Each cost is at the list prices of Opus 5.6 per million tokens: 0.20 for a cache read, 5 for a five-minute write, 8 for a one-hour write, 20 for output. "Recent" means agents of this plugin whose transcripts were last written from 2026-12-23 to 2026-12-28, in every repository of the machine, under Claude Code 2.1.358 for the latest. An own wait is a gap the agent's own calls made, and a resume gap one that a message of the orchestrator ended.

- **F1. Where the producer stands.** What produces the cost is a gap of more than five minutes between two model requests of an agent. The lifetime is Claude Code's. The length of the gap is the agent's, and the tree allows it: `skills/verify/SKILL.md` and `skills/code-review/gate-record.md` let one call run for up to ten minutes. No text an agent holds says that a gap costs anything. The issue asks to change this producer.
- **F2. The lifetime.** `executed`, `python3 test_tmp_ttl.py` over 2,948 agents of December 2026. Every cache write of an agent was a five-minute one. Between requests 270 to 299 seconds apart the cache was kept 71 times of 71, and between requests 300 to 329 seconds apart it was lost 40 times of 68, and 138 of 143 in the next half minute.
- **F3. The three runs of the issue.** `executed`, `python3 test_tmp_gaps.py` and `python3 test_tmp_waits.py`. The inspectors lost their cache on seven own waits, each a message with calls of 300 to 600 seconds, most of them with a `timeout` of 590 seconds or more: a loop over a flaky case, `agentic mutate`, and a loop that waited for a file. The proofers lost it on no own wait. Four of the five resumes that followed a round or an inspection by more than five minutes were proofers', after 18, 22, 22 and 39 minutes, and one was an inspector's, after 14.
- **F4. Most losses come from several calls in one message.** `executed`, `python3 test_tmp_over.py` and `python3 test_tmp_msgs.py`, recent. No call that went out alone with a `timeout` of 240 seconds or less, or with none, took more than 300 seconds. 267 messages of several calls did, and 246 of them held two or more waiting loops. The loops shown ran one after another, about 178 seconds each, and the next model request followed the last. So a bound on one call alone would have left most of the losses.
- **F5. How long a message takes to write.** `executed`, `python3 test_tmp_gen.py`, recent, 1,925 messages whose calls ran a minute or longer: median 6 to 10 seconds, 95 of 100 within 33 seconds, and 25 over 55 seconds, some of them stalled requests (F12). `executed`, `python3 test_tmp_long.py`, all of December: 22 messages of 4,000 output tokens or more took over 55 seconds to write and then ran calls for a minute or longer. The longest took 132 seconds and held 56,148 characters of script, the next 102 and 30,981, and the next 97, one of them with 8,277. A bound of 180 seconds leaves 120 for writing, and one of 120 leaves 180. The limit outside the repository is the five minutes of F2. `executed`, `python3 test_tmp_write2.py`, all of December, stalled requests aside: 27 messages took more than three minutes to write. Eight of them held calls of under 2,000 characters, so the time went into thinking, and their calls ended within about a second. The others were each one `Write` of a long text, which ends at once. `executed`, `python3 test_tmp_cut.py`, recent: of 1,363 messages with a wait that ran a minute or longer, the longest writing was 102 seconds, and 32 where the calls held under 2,000 characters.
- **F6. What a timeout does.** `executed`, `python3 test_tmp_timeout.py`, recent. In 140 results Claude Code says that the command did not complete within its timeout, was moved to the background, and is running now.
- **F7. What each design would have cost.** `executed`, `python3 test_tmp_cut2.py`, recent, up to 10:27 KST on 2026-12-28: the cost of cache reads and writes in USD, and own waits that lost the cache. The three columns of the rule count each request a bound adds, also where no cache was lost: a wait past its bound costs one more for each bound, and another run past its bound costs its start and its waits. They assume that every agent follows the rule, so they are the most it can save. The one-hour column is simulated from the same requests.

  | Agent | Agents | Own waits lost | Resumes lost | As it was | With the rule: a run 120, a wait 180 | Both 180 | Both 120 | With a one-hour cache |
  |---|---|---|---|---|---|---|---|---|
  | crafter, not Sonnet | 61 | 149 | 53 | 556 | 409 | 405 | 440 | 424 |
  | crafter, Sonnet, at the prices of Opus | 34 | 1 | 13 | 88 | 88 | 88 | 88 | 96 |
  | framer | 60 | 14 | 1 | 152 | 138 | 137 | 140 | 188 |
  | inspector | 81 | 104 | 22 | 245 | 161 | 160 | 171 | 177 |
  | proofer | 84 | 13 | 84 | 328 | 325 | 325 | 329 | 332 |

  In each own wait that lost the cache, the calls of the message ran for more than 180 seconds. A bound of 240 for both would have cost about USD 33 less over the five rows than the rule. The one-hour cache costs less than the rule only where agents follow the rule in fewer than about 81 of 100 cases for the inspector and 90 for the crafter that is not Sonnet, which is about a quarter of a lost cache for each agent of either kind.
- **F8. A one-hour cache is Claude Code's to give.** Claude Code's documentation, read on 2026-12-28 at `https://code.claude.com/docs/en/prompt-caching` and `https://code.claude.com/docs/en/sub-agents`: an agent's definition takes `cacheTtl` under the field `experimental`, from version 2.1.248 on. A user's setting or environment variable outranks it, and Claude Code ignores `1h` there while a subscription draws on usage credits. The fields it says a plugin's agent may not set do not name this one. `unverified` that it works from a plugin's definition: the framer may start no agent, and no decision of the frame stands on it. The owner answers it if H3's reading calls for the field. The same page gives the main conversation one hour on a subscription within its included usage, and five minutes otherwise.
- **F9. A resumed agent against a fresh one.** `executed`, `python3 test_tmp_era.py`, December 2026, the median of each group. A slice of fewer than three calls is not counted. A fresh later round or inspection is told by the words of its spawn's description, a sample. The last column of cost leaves out what own waits lost, which the rule answers.

  | Later round or inspection | Period | Number | USD | USD without own waits | Minutes |
  |---|---|---|---|---|---|
  | proofer, resumed, cache expired | 12-22 to 12-28 | 107 | 2.23 | 2.19 | 4.7 |
  | proofer, fresh | 12-10 to 12-21 | 215 | 2.65 | 2.56 | 7.5 |
  | proofer, fresh | 12-01 to 12-09 | 135 | 2.76 | 2.75 | 6.4 |
  | inspector, resumed, cache expired | 12-22 to 12-28 | 40 | 2.32 | 1.57 | 6.4 |
  | inspector, resumed, cache expired | 12-10 to 12-21 | 19 | 1.85 | 1.85 | 2.3 |
  | inspector, fresh | 12-10 to 12-21 | 101 | 1.25 | 1.25 | 4.4 |
  | inspector, fresh | 12-01 to 12-09 | 64 | 1.84 | 1.84 | 4.1 |

  A resume within the cache's life cost 0.48 to 0.78. The periods differ in the plugin's version and in the work, since later rounds were mostly fresh before 0.67.0 and resumed after it, so a difference of some tenths shows nothing.
- **F10. What a fresh agent would lack.** `agents/proofer.md` has a resumed proofer reopen no file of the plugin it holds and judge the record sentences it holds against the fix, where a fresh one reads each record whole. `skills/code-review/later-inspection.md` has a resumed inspector take each read and run again at HEAD as a fresh one does, and its context tells it where to look. No measurement shows which of the two finds more.
- **F11. Who opens the paragraph on a run in the background.** `agents/crafter.md` and `agents/framer.md` lead to it. `agents/proofer.md`, `skills/code-review/SKILL.md` and `agents/inspector.md` do not, and the inspector meets it only as a citation in `skills/code-review/gate-record.md`, for its wait on the gate. The contract reaches all four before their first call.
- **F12. A stalled model request loses no cache.** `executed`, `python3 test_tmp_stall.py`, all of December. 89 messages of under 4,000 output tokens took over 55 seconds to write and had more than 300 seconds to the next request, up to 52 minutes. The next request read the cache in all 89. In the 30 longest of them the first record of the answer came at the end of the wait, so the five minutes seem to run from the request that was answered and not from the first try, which is inferred.

- **F13. Calls of one message run one after another or at the same time.** Two waiting loops of one message ran one after another under Claude Code 2.1.358, and two calls that held only `date` and `sleep` ran at the same time (`trail/rounds/round-1.md` *Probes*). What decides it was not shown. An agent cannot count on either, and a sum is safe in both.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Lower the bound in `skills/verify/SKILL.md` and leave the contract alone | The inspector and the proofer, who are not sent there for their own runs, wait ten minutes as before | F11: the inspector's own runs are where the issue's cost arose |
| State the bound for one call | An agent sends three waits of 178 seconds in one message, and the cache expires | F4: 246 of 267 such messages |
| A bound of 240 seconds | A message that took over a minute to write, and then ran to the bound, loses its cache | The orchestrator decided that case as built. The saving is in F7 |
| 180 seconds for every call, as phase 1 built it | A message that took 125 seconds to write and then ran a call to the bound loses its cache | Round 1 found it. The lower bound for a run that is no wait costs USD 6 more over the five rows of F7, and leaves three minutes for writing |
| 120 seconds for every call, a wait among them | An agent wakes each two minutes, and pays for its context each time | F7: USD 49 more over the five rows, and dearer than a one-hour cache for the crafter. It would leave a wait three minutes for thinking, where 32 seconds was the most seen (F5) |
| No item on a long text, since a run of 120 seconds leaves three minutes | An agent writes a frame for over three minutes and starts a run of two in the same message | F5: such texts are written. The item costs one request where both meet, and leaves only what an agent cannot see |
| A waiting command that counts from the end of the last call, by a time that each call leaves in a file | Each call that comes before a wait has to leave the time. Where one does not, the wait ends at once or runs too long | It would close the wait's part of the second row of `frame/design.md` *Cases left out*. No recent wait came near it (F5), the command every party copies would grow, and `skills/verify/SKILL.md` has no room for it |
| A one-hour cache, to close what that row leaves | Every write costs 1.6 times as much, for a case not seen | F7, as the two rows on `cacheTtl` below give |
| A `PreToolUse` hook that caps the `timeout` of an agent's shell call | Each call of the message is under the cap, and together they pass it | The hook sees one call and not its message, so it misses most losses (F4), and it starts a process at each shell call of every session. The rule's (e) reaches the calls it would catch |
| `experimental:` `cacheTtl: 1h` in every definition | Every agent pays 1.6 times for each write, also one that never waits | F7: dearer than the rule for each agent, and dearer than no change at all for the framer, the proofer and the Sonnet crafter |
| The same field for the inspector alone | The inspector pays more for each write once it waits as the rule says | F7: 177 against 161. It is ahead only where the rule is followed too seldom, which H3 reads |
| A fresh proofer or inspector once the cache has expired | The proofer costs more and takes longer. The inspector may cost some tenths less, or not | F9 and F10: no saving is shown for the proofer, none beyond doubt for the inspector, and each loses what it knows. A round saved weighs more than a cheaper read |
| Wake a finished agent now and then to keep its cache | Each wake is a call of the agent and one of the session, for a round that may not come | An agent that handed back has ended, and the calls buy no work |
| A row in `agentic cost` for expired caches | The command grows a reader, its cases and its documents for one reading | H3 states the count in full, and the reading is taken once |
