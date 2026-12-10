# Design: a round record keeps what its reader acts on, a fix pass runs its own files, and each record names its reader (#1938)

## Grounding

The tree as read at `494b0fb56`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A rule is added only where what it returns outweighs what it costs. This work adds no rule on commits and none on reading by section: G3 and G5 measure their return in seconds and in under one per cent of a run. Whether the issue's asked parts on them are built is the owner's (*Scope* *Out*) |
| `skills/core/SKILL.md` *Each agent judges its own target, independently of the others* | No party writes a digest of another's record, and no script chooses what a party reads of one (`frame/plan.md` *Alternatives considered*) |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | No row of the table names a record this work reshapes: `chain_check.py` reads the `iadd` blocks and the two headings of a round record (G8), and this work changes prose outside them |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | "Any run followed by an edit was spent, not banked" is the ground of *Scope* item 2: the broad run follows every fix pass, and measures again each file of a suite its command runs (G15) |
| `skills/implement/SKILL.md` *Document layout* | The subject of this work is the plugin's texts, so the three documents of `docs/` change by `## Rule changes` |
| `docs/forms/the-round-record.md` *The round record* | The form of the record *Scope* item 1 narrows, and where its operation lands |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/* | The one table of a work item's files, where *Scope* item 3 adds who reads each |

### The reading of Asked 1

This section is written to be posted on #1938 as it stands. Each figure is `executed`: G1 by the three scripts the issue names, G2 to G7 by one probe, `test_tmp_measure.py` in the framer's scratch directory, which read the three re-measurement transcripts of 2026-12-10 that #1925's body names (owlery#1130, owlery#1133 and owlery#1044 part 1, the release branch carrying 0.56.0, Opus 5.5, headless), each run's clone, and the sample thread in this tree. The probe ran twice, because its first run classed a record read through a shell variable as another read. Two readings are not the probe's. The records and the plugin text among a segment's tool results in G5, and the reads of `inspection.md` in G7, are as `docs/experiments/2026-12-10-iadd-against-vanilla/records.py` classes a call (*Scope* item 4), run over the same transcripts; `trail/phases/phase-3.md` names the calls the probe classed otherwise. G5's token-turns are the probe's formula over the script's classing, by `test_tmp_carry.py` in the scratch directory of the framer's first fold. An output token is charged to what its turn wrote, in proportion to the characters of each call of the turn. A model minute is the time from the entry before a turn to the turn's last entry.

**G1. The whole runs** (`python3 skills/verify/scripts/session_cost.py <transcript>`, and `timeline.py` and `active.py` of `docs/experiments/2026-12-10-iadd-against-vanilla/`).

| Run | Wall clock | Output tokens | Cache write | Cache read | Segments |
|---|---|---|---|---|---|
| owlery#1130 | 63.3 min | 252,604 | 946,504 | 43,446,401 | framer, proofer, framer (fold), inspector |
| owlery#1133 | 162.7 min | 521,382 | 2,292,435 | 100,360,519 | framer, 3 proofers, 3 framers (folds), 2 inspectors |
| owlery#1044 part 1 | 115.4 min | 490,297 | 2,687,200 | 92,341,053 | framer, 2 crafters, proofer, 2 framers (folds) |

By `timeline.py`'s weights (output 5, cache write 1.25, cache read 0.1) owlery#1130 weighs 6.79M: 3.48M in the four agents and 3.31M in the session.

**G2. Where owlery#1130's minutes after the code went.** The last commit of the build is at 11:45:41 UTC and the run ends at 12:30:57, which is 45.3 minutes. The session's own calls in order (the probe's section F) give:

| What the session waited on or did | Minutes | The issue's span that holds it |
|---|---|---|
| the phase boundary's runs: the narrow run, 3.3, and the built-app layer, 2.4 | 5.7 | "phase close records", 8 |
| the proofer, round 1 | 7.3 | "review round 1", 8 |
| the framer's fold | 4.0 | "framer fold, fix pass, closes", 14 |
| the fix pass's runs: its narrow set and the built-app layer | 7.2 | the same span |
| the broad gate | 6.8 | "broad gate", 7 |
| the inspector | 6.9 | "inspector", 7 |
| the session's own turns and short commands, the record writes and the commits among them | 7.4 | spread over the spans |

Waiting on suites took 19.7 of the 45.3 minutes and waiting on agents 18.2. The span the issue calls "phase close records" held 43 seconds of record writing (`changelog.md` 9 s, `trail/phases/phase-1.md` 23 s, `gaps.md` and the Status cell 11 s) and 5.7 minutes of waiting on the phase boundary's runs. The fix pass's close blocks took 17 seconds, and its runs 7.2 minutes, and the broad gate then ran the same files 35 seconds after the closes were committed.

**G3. Output tokens and model minutes by what the turn wrote, every transcript of a run.**

| What the turn wrote | owlery#1130 | owlery#1133 | owlery#1044 |
|---|---|---|---|
| thinking | 99,345 (39.3%), 15.0 min | 216,074 (41.4%), 30.1 min | 203,796 (41.2%), 29.6 min |
| shell commands other than a commit | 56,319 (22.3%), 8.4 min | 159,079 (30.5%), 23.0 min | 115,880 (23.4%), 15.5 min |
| a record of the work item, by `Write` or `Edit` | 40,065 (15.9%), 5.3 min | 55,923 (10.7%), 7.4 min | 51,806 (10.5%), 6.5 min |
| code, tests and scratch files | 17,762 (7.0%), 2.3 min | 25,898 (5.0%), 2.9 min | 54,714 (11.1%), 5.9 min |
| an agent's hand-back | 17,924 (7.1%), 2.3 min | 26,155 (5.0%), 3.3 min | 32,466 (6.6%), 3.8 min |
| `git commit` calls, the code's among them | 10,774 (4.3%), 1.4 min | 14,602 (2.8%), 2.0 min | 13,432 (2.7%), 1.3 min |
| spawn prompts and messages to agents | 4,324 (1.7%), 0.5 min | 12,033 (2.3%), 1.6 min | 10,898 (2.2%), 1.2 min |

The records by file, in output tokens and model minutes:

| Record | owlery#1130 | owlery#1133 | owlery#1044 |
|---|---|---|---|
| `frame/design.md`, `frame/plan.md`, `frame/questions.md` | 20,232, 2.5 min | 24,982, 3.3 min | 26,043, 3.1 min |
| `trail/rounds/round-N.md` | 8,667, 1.2 min (one round) | 19,117, 2.6 min (three) | 9,176, 1.2 min (one) |
| `inspection.md` | 5,403, 0.7 min | 5,136, 0.7 min | none in the transcripts read |
| `trail/phases/phase-N.md` | 2,617, 0.4 min (the session's) | 3,991, 0.5 min (the session's) | 11,373, 1.5 min (two crafters) |
| `routing.md`, `gaps.md`, `changelog.md` | 3,145, 0.4 min | 2,697, 0.4 min | 5,214, 0.8 min |

**G4. Commits.** `git log --name-only <base>..HEAD` in each run's clone.

| Run | Commits | Touching the work item's records alone | Of those, by what they hold |
|---|---|---|---|
| owlery#1130 | 16 | 11 | routing; frame; the reading's row; the phase's close; round 1; the fold; the closes of the pass, one commit; two judgment rows; `trail/gate.md`; a repair of the prefix row; `inspection.md` |
| owlery#1133 | 23 | 17 | among them each pass's closes in one commit, `trail/gate.md` twice and `inspection.md` twice |
| owlery#1044 | 22 | 16 | among them two commits that record the read of a phase's range |

A commit call costs 350 to 1,400 output tokens and 3 to 11 seconds of model time (the probe's section F), and G3's row holds every commit call of a run. The close blocks of a fix pass already reach the branch in one commit in each run, as `docs/forms/the-round-record.md` states in the rule opening **Each finding's close block has one writer**. `trail/gate.md` is written by `agentic gate --record` (`read`, `skills/verify/scripts/gate_file.py`), and no turn of a session wrote it by `Write` or `Edit` in any of the runs.

**G5. What each reader read.** The characters of a segment's tool results, classed by the call that returned them.

| Segment | Tool results | The work item's records among them | Plugin text among them |
|---|---|---|---|
| owlery#1130 proofer | 256K | 56K (22%) | 22K |
| owlery#1130 inspector | 241K | 31K (13%) | 66K |
| owlery#1130 framer for the fold | 144K | 95K (66%) | 25K |
| owlery#1130 session | 483K | 80K (17%) | 237K |
| owlery#1133 proofers, rounds 1 to 3 | 307K, 240K, 312K | 22%, 33%, 32% | not split |
| owlery#1133 inspectors | 302K, 278K | 39%, 35% | not split |
| owlery#1044 crafters | 638K, 727K | 6%, 13% | not split |
| owlery#1044 proofer | 446K | 18% | not split |

Over owlery#1130 the records read come to 283K characters, about 71K tokens, and were carried for 2.19M token-turns. By G1's weights that is about 0.31M, 4.5% of the run, against about 0.20M, 3.0%, for the output tokens that wrote the records. So reading the records weighs about 1.5 times what writing them does, and writing costs the minutes: 5.3 model minutes, against a cache write for a read.

The sections the issue gives to the framer that folds alone, *Grounding*, *Technical context* and the `rejected` rows of *Alternatives considered*, in bytes at each run's HEAD:

| Run | Those sections | The two frame files |
|---|---|---|
| owlery#1130 | 11,454 | 38,086 |
| owlery#1133 | 19,809 | 51,873 |
| owlery#1044 | 21,721 | 52,127 |
| the sample thread | 14,185 | 39,144 |

That is 2.9K to 5.4K tokens for each party that reads the frame whole. Carried through a segment of 50 turns it weighs about 0.02M to 0.04M, under 0.6% of owlery#1130's weight for each reader, and it saves no call and no minute. #1926's frame measured the same for a crafter, and found that the sections a builder acts on cite rows of *Grounding* by number (`read`, that frame's *Scope*, on 2026-12-11).

**G6. The prose of a round record.** Bytes at each run's HEAD, by section and kind of paragraph.

| Record | Whole | `What matched:` lines | Of them, the three answers of stage 1 | `Why it matters:` | `iadd` blocks |
|---|---|---|---|---|---|
| owlery#1130 round 1 | 24,406 | 6,373 in 9 lines | 3,193 in 3 lines | 1,761 | 5,923 |
| owlery#1133 round 1 | 21,183 | 5,528 in 12 lines | 2,055 in 3 lines | 784 | 4,067 |
| owlery#1133 round 3 | 13,536 | 7,392 in 10 lines | 2,948 in 3 lines | none | none |
| owlery#1044 round 1 | 30,642 | 6,368 | not counted | 2,091 | 8,701 |
| the sample thread, round 1 | 26,810 | 3,418 | not counted | 3,364 | 5,853 |

The `What matched:` lines that answer no question of stage 1 restate a handover, a `chosen` row, a placement or a claim of the build and say that it matched. They are 13% to 33% of a record, about 800 to 1,500 output tokens and 7 to 13 seconds for the round that writes one, and each later reader of the record carries them.

**G7. `inspection.md` and a phase record.** `inspection.md` is 11,967 bytes on owlery#1130, 11,172 of them the two tables, and cost its writer 5,403 output tokens and 0.7 minutes. The session opened it in no call: its one call that names the file is the commit that carries it. On owlery#1133 the first inspector's record is 12,639 bytes, and the second inspector opened it in one call that also printed `trail/gate.md`, `routing.md` and `gaps.md`, 19,108 characters together. The phase record the session wrote on owlery#1130, 6,652 bytes, was read by the proofer, the framer for the fold and the inspector, each in a context of its own, and the inspector re-ran its `seen red` claims.

**What the reading says.**

1. **Writing records is not where the time after the code goes.** On owlery#1130 it is 5.3 of 64 minutes over the whole run, 2.5 of them the frame's, which the issue leaves as it is. Waiting on suites is 19.7 minutes and waiting on agents 18.2.
2. **Reading the records weighs more than writing them, and both are small.** Together they are under 8% of owlery#1130's weight. By the issue's own condition the order of *Asked* 3 and 4 changes by weight and stays by minutes, and neither moves the 64 minutes by more than about two. The script's classing reads fewer characters as records than the probe's did, for the session and for each inspector (`trail/phases/phase-3.md`). No item of *Scope* and no verdict of `frame/plan.md` *Alternatives considered* stands on the difference: each stands on the reading and the writing both being small, and on a ratio above one, which holds at 1.5.
3. **A commit costs seconds.** No rule on which commit a record rides in returns a minute.
4. **The ledgers below account for the whole wall clock of each run**, and say the same by count: the spawns and the blocking script runs decide a run's length, and a spawn's floor outweighs any one record.
5. **What produces the time after the code**, with the work item of the release that changes each:

| Producer | owlery#1130 | Changed by |
|---|---|---|
| the phase boundary's runs before the round | 5.7 min | #1926, whose frame narrows the set of a plan's last phase |
| the fix pass's runs, repeated by the broad gate | 7.2 min | this work, *Scope* item 2 |
| the broad gate, then the inspector, one after the other | 6.8 and 6.9 min | #1925 *Asked* 4 |
| a framer spawned to fold | 4.0 min | #1939 |
| the proofer's round | 7.3 min | kept: it found the defect that decided the blind reviews (#1922) |

Each producer stands in the plugin's own rules, so each is in the repository.

### The ledger of each run

This section is written to be posted on #1922 as it stands. Each figure is `executed`, by a second probe, `test_tmp_ledger.py` in the framer's scratch directory, over the same three transcripts. It ran four times: once as written, then with one row for each spawn in place of one for each poll, with no command text in a row, and with a polled wait joined into one row.

**How a ledger is cut.** The session's own timeline is cut into pieces that touch end to end, so the rows sum to the wall clock, and the time before the first turn is the row `not accounted for`. A turn runs from the entry before an assistant message to that message. What follows a turn runs to the entry before the next message: an agent, a script, a wait, or a short command. An agent, and a script or a wait of 30 seconds or more, is a row of its own. The pieces between two such rows are one row, the orchestrator's own span, and its last cell counts the turns in it by what each wrote and gives their minutes. A wait is charged to the agent at work during it, and otherwise to the script the nearest earlier command started.

**Limits.** owlery#1044 part 1 had not ended when it was read on 2026-12-11: its inspector was at work and its run directory held no end mark, so its ledger covers the 127.4 minutes to that read, and G1's 115.4 minutes was an earlier read of the same transcript. In that ledger four waits of 5.4 minutes together, each a poll on the crafter, are classed as script rows. A script's kind is read from the words of its command and its description, so `script: other` is a run whose words named no suite.

**What the three ledgers say.**

| | owlery#1130 | owlery#1133 | owlery#1044 part 1, to the read |
|---|---|---|---|
| Wall clock | 63.7 min | 162.9 min | 127.4 min |
| Agents | 4 spawns, 27.7 min, 43.5% | 9 spawns, 74.8 min, 45.9% | 6 spawns ended, 105.1 min, 82.5% |
| Scripts and waits that blocked the session | 6 runs, 20.9 min, 32.8% | 16 runs, 52.6 min, 32.3% | 5 rows, 14.4 min, 11.3% |
| The orchestrator's own spans | 11 spans, 224 steps, 15.1 min, 23.7% | 27 spans, 542 steps, 35.5 min, 21.8% | 16 spans, 138 steps, 7.8 min, 6.1% |
| Of those spans: commits | 15 turns, 1.8 min | 20 turns, 2.0 min | 9 turns, 0.9 min |
| Of those spans: record writes | 6 turns, 1.3 min | 5 turns, 1.3 min | 5 turns, 0.4 min |
| Of those spans: reads of plugin text or a record | 43 turns, 2.1 min | 87 turns, 6.2 min | 33 turns, 2.1 min |

1. **Three kinds hold the wall clock, and two of them are counted in single figures.** A spawn is 4 to 31 minutes and a blocking script a median of 2.8 minutes. A run's length follows the count of each: owlery#1133 has 9 spawns and 16 blocking runs against owlery#1130's 4 and 6, and is 2.6 times as long.
2. **A spawn pays a floor whatever it is spawned for.** Its first turn holds a median of 22.8K to 22.9K tokens before any call. Its turns that only read plugin text, the work item's records or the issue take a median of 1.2 to 2.1 minutes and return a median of 110K to 145K characters. Over a run those reading turns are 8.7, 12.7 and 14.6 minutes, which is 13.7%, 7.8% and 11.5% of the wall clock. So a spawn that is not made returns its span, and the sum of the floors is larger than any one record. The spawns a run can lose are the folds (1, 3 and 2 of them, median 4.0 to 4.3 minutes, #1939), a round or an inspection run again after a small fix (owlery#1133 rows 61 and 65, 21.8 minutes, #1925), and none of the first frame, the first round or the build.
3. **The same suites block the session several times.** On owlery#1130 the tests ran before the phase closed (rows 9 and 11), in the fix pass (row 17) and in the broad gate (row 19), 19.6 minutes together. On owlery#1133 nine test runs and four mutation runs took 36.9 minutes beside two gates of 14.9.
4. **The orchestrator's own steps are many and short, and no kind of them reaches 8% of a run.** Its commits and its record writes together are 3.1, 3.3 and 1.3 minutes. Its reads of plugin text or a record, most of them a rule opened again at the step that needs it, are 2.1, 6.2 and 2.1 minutes over 43, 87 and 33 turns, which no work item of the release changes.
5. **For this work's *Scope*.** By count as by size, the kind this work can cut is the blocking script run of a fix pass (*Scope* item 2). The records' share of a spawn's floor is G5's, and the sections a reader could leave unread are a few thousand tokens of a floor of 50K or more.

#### owlery#1130: wall clock 63.7 min, 11:27:16 to 12:30:58 UTC; the pieces sum to 63.7 min

**The ledger of owlery#1130.**

| # | Start (UTC) | Step | Minutes | What it held |
|---|---|---|---|---|
| 1 | 11:27:16 | not accounted for | 0.0 | before the first turn |
| 2 | 11:27:18 | the orchestrator's own span | 1.7 | reads plugin text or a record 17x 1.0; writes a spawn prompt or a message to an agent 1x 0.2; writes a record 1x 0.2; another command 4x 0.2; a short command 23x 0.1; commits 1x 0.1 |
| 3 | 11:29:01 | agent: framer, the frame | 9.7 | Frame issue #1130 |
| 4 | 11:38:43 | the orchestrator's own span | 2.9 | writes code, a test or a scratch file 4x 1.6; another command 7x 0.6; a short command 14x 0.4; writes a record 1x 0.3; reads plugin text or a record 3x 0.1 |
| 5 | 11:41:38 | script: tests or typecheck | 0.7 | Run new and neighbouring tests, then typecheck |
| 6 | 11:42:17 | the orchestrator's own span | 0.3 | reads plugin text or a record 1x 0.1; commits 1x 0.1; a short command 3x 0.1; writes code, a test or a scratch file 1x 0.1 |
| 7 | 11:42:35 | script: mutation run | 0.7 | Mutation-test the new module's units |
| 8 | 11:43:19 | the orchestrator's own span | 3.9 | a short command 27x 1.6; commits 4x 0.8; another command 13x 0.6; writes code, a test or a scratch file 3x 0.5; reads plugin text or a record 6x 0.3; writes a record 1x 0.2 |
| 9 | 11:47:13 | script: tests or typecheck | 3.3 | a wait on: Wait for the narrow run to finish |
| 10 | 11:50:28 | the orchestrator's own span | 0.6 | writes a record 1x 0.4; another command 3x 0.1 |
| 11 | 11:51:02 | script: tests or typecheck | 2.3 | a wait on: Wait for the app layer run to finish |
| 12 | 11:53:22 | the orchestrator's own span | 0.7 | a short command 3x 0.3; writes a record 1x 0.2; writes a spawn prompt or a message to an agent 1x 0.1 |
| 13 | 11:54:03 | agent: proofer, a round | 7.2 | Review round 1 of #1130 |
| 14 | 12:01:13 | the orchestrator's own span | 0.6 | commits 1x 0.2; writes a spawn prompt or a message to an agent 1x 0.2; reads plugin text or a record 1x 0.1; a short command 2x 0.1 |
| 15 | 12:01:47 | agent: framer, a fold | 4.0 | Fold round 1 decisions |
| 16 | 12:05:45 | the orchestrator's own span | 2.5 | a short command 15x 1.4; another command 4x 0.3; commits 3x 0.2; reads plugin text or a record 6x 0.2; writes code, a test or a scratch file 1x 0.2; writes a record 1x 0.1 |
| 17 | 12:08:14 | script: tests or typecheck | 7.2 | a wait on: Run the fix pass's narrow set and app layer |
| 18 | 12:15:24 | the orchestrator's own span | 1.0 | a short command 9x 0.3; writes code, a test or a scratch file 1x 0.3; commits 2x 0.2; reads plugin text or a record 5x 0.1 |
| 19 | 12:16:21 | script: broad gate | 6.8 | a wait on: Run the broad gate and record it |
| 20 | 12:23:08 | the orchestrator's own span | 0.6 | a short command 5x 0.2; commits 2x 0.2; reads plugin text or a record 3x 0.1; writes a spawn prompt or a message to an agent 1x 0.1 |
| 21 | 12:23:44 | agent: inspector | 6.8 | Inspect work item #1130 |
| 22 | 12:30:35 | the orchestrator's own span | 0.4 | a short command 2x 0.2; text or thinking only 1x 0.1; commits 1x 0.1 |
| | | **sum** | **63.7** | wall clock 63.7 |

**owlery#1130 by kind.**

| Kind | Count | Median minutes | Total minutes | Share of the run |
|---|---|---|---|---|
| script: tests or typecheck | 4 | 2.79 | 13.4 | 21.0% |
| agent: framer, the frame | 1 | 9.69 | 9.7 | 15.2% |
| agent: proofer, a round | 1 | 7.17 | 7.2 | 11.3% |
| agent: inspector | 1 | 6.85 | 6.8 | 10.8% |
| script: broad gate | 1 | 6.78 | 6.8 | 10.6% |
| the orchestrator: after a turn: a short command | 107 | 0.01 | 4.7 | 7.3% |
| agent: framer, a fold | 1 | 3.96 | 4.0 | 6.2% |
| the orchestrator: turn: writes code, a test or a scratch file | 10 | 0.21 | 2.7 | 4.2% |
| the orchestrator: turn: reads plugin text or a record | 43 | 0.04 | 2.1 | 3.2% |
| the orchestrator: turn: another command | 34 | 0.04 | 1.9 | 2.9% |
| the orchestrator: turn: commits | 15 | 0.09 | 1.8 | 2.8% |
| the orchestrator: turn: writes a record | 6 | 0.18 | 1.3 | 2.0% |
| script: mutation run | 1 | 0.73 | 0.7 | 1.1% |
| the orchestrator: turn: writes a spawn prompt or a message to an agent | 4 | 0.14 | 0.6 | 1.0% |
| the orchestrator: turn: text or thinking only | 5 | 0.02 | 0.2 | 0.3% |
| not accounted for | 1 | 0.03 | 0.0 | 0.1% |
| **sum** | | | **63.7** | 100.0% |

The orchestrator's own spans: 11, median 0.7 min, total 15.1 min.

**owlery#1130, what each spawn read before and beside its own work.**

| Spawn | Its own span, min | Turns | Context at its first turn, tokens | Turns that only read plugin text, the records or the issue | Their minutes | Characters they returned | Peak context, tokens |
|---|---|---|---|---|---|---|---|
| agent: framer, a fold: Fold round 1 decisions | 3.9 | 18 | 23,094 | 11 | 1.4 | 140,969 | 106,748 |
| agent: proofer, a round: Review round 1 of #1130 | 7.2 | 49 | 21,508 | 18 | 2.0 | 95,977 | 162,736 |
| agent: inspector: Inspect work item #1130 | 6.8 | 47 | 22,501 | 22 | 2.0 | 99,661 | 153,606 |
| agent: framer, the frame: Frame issue #1130 | 9.7 | 60 | 23,145 | 24 | 3.3 | 145,376 | 207,707 |

4 spawns; reading turns median 2.0 min, total 8.7 min; context at the first turn median 22,798 tokens, total 90,248; characters the reading turns returned median 120,315, total 481,983.

#### owlery#1133: wall clock 162.9 min, 12:31:00 to 15:13:57 UTC; the pieces sum to 162.9 min

**The ledger of owlery#1133.**

| # | Start (UTC) | Step | Minutes | What it held |
|---|---|---|---|---|
| 1 | 12:31:00 | not accounted for | 0.0 | before the first turn |
| 2 | 12:31:02 | the orchestrator's own span | 1.8 | reads plugin text or a record 14x 0.8; another command 7x 0.4; writes a spawn prompt or a message to an agent 1x 0.3; a short command 23x 0.2; writes a record 1x 0.1; commits 1x 0.1 |
| 3 | 12:32:53 | agent: framer, the frame | 10.2 | Frame issue #1133 work item |
| 4 | 12:43:03 | the orchestrator's own span | 4.0 | another command 27x 2.2; writes code, a test or a scratch file 5x 0.7; a short command 37x 0.6; writes a record 1x 0.3; reads plugin text or a record 5x 0.2 |
| 5 | 12:47:06 | script: tests or typecheck | 0.6 | Run the daemon branch cases against the old code |
| 6 | 12:47:44 | the orchestrator's own span | 0.1 | another command 1x 0.1 |
| 7 | 12:47:51 | script: tests or typecheck | 4.6 | See the rename case red against the old code |
| 8 | 12:52:28 | the orchestrator's own span | 4.0 | another command 27x 2.3; a short command 31x 1.1; reads plugin text or a record 2x 0.2; writes code, a test or a scratch file 2x 0.2; commits 1x 0.1 |
| 9 | 12:56:26 | script: mutation run | 4.5 | Mutate the naming order, form sentence and store mark |
| 10 | 13:00:54 | the orchestrator's own span | 0.8 | a short command 2x 0.5; reads plugin text or a record 2x 0.2; another command 1x 0.1 |
| 11 | 13:01:40 | script: mutation run | 2.2 | Mutate the creation, rename and read in the daemon |
| 12 | 13:03:51 | the orchestrator's own span | 4.9 | a short command 41x 1.6; another command 25x 1.5; writes a record 3x 0.9; reads plugin text or a record 11x 0.6; commits 3x 0.2 |
| 13 | 13:08:47 | script: tests or typecheck | 1.0 | a wait on: Wait for the screenshot run to end |
| 14 | 13:09:47 | the orchestrator's own span | 0.5 | reads plugin text or a record 1x 0.2; writes a spawn prompt or a message to an agent 1x 0.1; another command 2x 0.1; a short command 4x 0.1; commits 1x 0.1 |
| 15 | 13:10:18 | agent: proofer, a round | 9.1 | Review round 1 of #1133 |
| 16 | 13:19:25 | the orchestrator's own span | 0.8 | reads plugin text or a record 3x 0.3; writes a spawn prompt or a message to an agent 1x 0.2; commits 1x 0.2; another command 1x 0.1; a short command 5x 0.1 |
| 17 | 13:20:12 | agent: framer, a fold | 4.1 | Fold round-1#1 into #1133's frame |
| 18 | 13:24:16 | the orchestrator's own span | 3.4 | a short command 18x 1.6; another command 8x 0.8; reads plugin text or a record 8x 0.6; commits 2x 0.2; writes code, a test or a scratch file 1x 0.2 |
| 19 | 13:27:42 | script: other | 0.8 | Read the fix range's record hunks |
| 20 | 13:28:33 | the orchestrator's own span | 2.1 | another command 11x 0.6; reads plugin text or a record 10x 0.6; a short command 24x 0.4; writes a spawn prompt or a message to an agent 1x 0.2; writes code, a test or a scratch file 1x 0.2; text or thinking only 1x 0.1; commits 1x 0.1 |
| 21 | 13:30:37 | agent: proofer, a round | 1.9 | Round 2 verifying review #1133 (waited on while it ran in the background or was resumed) |
| 22 | 13:32:31 | the orchestrator's own span | 0.8 | a short command 2x 0.7; another command 2x 0.1 |
| 23 | 13:33:22 | agent: proofer, a round | 4.4 | Round 2 verifying review #1133 (waited on while it ran in the background or was resumed) |
| 24 | 13:37:48 | the orchestrator's own span | 1.7 | reads plugin text or a record 11x 0.7; a short command 15x 0.6; another command 3x 0.2; commits 2x 0.2 |
| 25 | 13:39:29 | script: broad gate | 12.3 | a wait on: Wait up to nine minutes for the broad gate |
| 26 | 13:51:47 | the orchestrator's own span | 0.4 | writes a spawn prompt or a message to an agent 1x 0.1; commits 1x 0.1; reads plugin text or a record 2x 0.1 |
| 27 | 13:52:11 | agent: inspector | 16.5 | Final inspection of #1133 |
| 28 | 14:08:44 | the orchestrator's own span | 1.6 | another command 7x 0.8; a short command 8x 0.5; writes a spawn prompt or a message to an agent 1x 0.2; reads plugin text or a record 1x 0.1 |
| 29 | 14:10:18 | agent: framer, a fold | 1.2 | Correct plan.md:25 sentence #1133 |
| 30 | 14:11:28 | the orchestrator's own span | 0.4 | reads plugin text or a record 3x 0.2; commits 1x 0.1 |
| 31 | 14:11:52 | script: tests or typecheck | 2.8 | a wait on: Wait up to nine minutes for the load comparison |
| 32 | 14:14:38 | the orchestrator's own span | 0.6 | another command 6x 0.4; reads plugin text or a record 1x 0.1 |
| 33 | 14:15:14 | script: tests or typecheck | 4.2 | a wait on: Wait up to nine minutes for the base batches |
| 34 | 14:19:26 | the orchestrator's own span | 1.6 | another command 5x 0.9; reads plugin text or a record 1x 0.3; writes a spawn prompt or a message to an agent 1x 0.2; a short command 6x 0.1 |
| 35 | 14:21:01 | agent: framer, a fold | 5.6 | Fold H3 sentence layout fix #1133 |
| 36 | 14:26:38 | the orchestrator's own span | 1.1 | reads plugin text or a record 5x 0.5; another command 4x 0.4; commits 1x 0.1; a short command 9x 0.1 |
| 37 | 14:27:46 | script: tests or typecheck | 0.6 | Run the unit and built-app form files |
| 38 | 14:28:22 | the orchestrator's own span | 0.2 | reads plugin text or a record 2x 0.1 |
| 39 | 14:28:33 | script: mutation run | 1.4 | Run the mutant with the environment set outside |
| 40 | 14:29:58 | the orchestrator's own span | 0.1 | reads plugin text or a record 1x 0.1 |
| 41 | 14:30:06 | script: mutation run | 2.4 | Run the old-sentence mutant against the form file |
| 42 | 14:32:30 | the orchestrator's own span | 0.1 | another command 1x 0.1 |
| 43 | 14:32:37 | script: tests or typecheck | 3.7 | Show the field-move assertion red on the old sentence |
| 44 | 14:36:18 | the orchestrator's own span | 0.6 | a short command 4x 0.4; another command 5x 0.2 |
| 45 | 14:36:55 | script: tests or typecheck | 2.5 | Run the screenshot pass |
| 46 | 14:39:25 | the orchestrator's own span | 1.8 | a short command 5x 1.4; another command 5x 0.4; commits 1x 0.1 |
| 47 | 14:41:15 | script: tests or typecheck | 6.4 | Run the narrow set with the paths split |
| 48 | 14:47:37 | the orchestrator's own span | 0.5 | writes a spawn prompt or a message to an agent 1x 0.3; reads plugin text or a record 1x 0.1; a short command 1x 0.1 |
| 49 | 14:48:05 | agent: proofer, a round | 13.2 | Round 3 verifying review #1133 |
| 50 | 15:01:16 | the orchestrator's own span | 0.8 | a short command 2x 0.5; commits 2x 0.2; reads plugin text or a record 1x 0.1 |
| 51 | 15:02:04 | script: broad gate | 2.6 | a wait on: Run the broad gate again and record it; Wait up to nine minutes for th |
| 52 | 15:04:40 | the orchestrator's own span | 0.4 | writes a spawn prompt or a message to an agent 1x 0.2; commits 1x 0.1 |
| 53 | 15:05:04 | agent: inspector | 8.6 | Re-inspection of #1133 |
| 54 | 15:13:39 | the orchestrator's own span | 0.3 | text or thinking only 1x 0.1; commits 1x 0.1 |
| | | **sum** | **162.9** | wall clock 162.9 |

**owlery#1133 by kind.**

| Kind | Count | Median minutes | Total minutes | Share of the run |
|---|---|---|---|---|
| agent: proofer, a round | 3 | 9.11 | 28.6 | 17.6% |
| script: tests or typecheck | 9 | 2.78 | 26.4 | 16.2% |
| agent: inspector | 2 | 12.56 | 25.1 | 15.4% |
| script: broad gate | 2 | 7.45 | 14.9 | 9.1% |
| the orchestrator: turn: another command | 152 | 0.06 | 12.0 | 7.3% |
| agent: framer, a fold | 3 | 4.07 | 10.9 | 6.7% |
| the orchestrator: after a turn: a short command | 258 | 0.00 | 10.6 | 6.5% |
| script: mutation run | 4 | 2.29 | 10.5 | 6.4% |
| agent: framer, the frame | 1 | 10.17 | 10.2 | 6.2% |
| the orchestrator: turn: reads plugin text or a record | 87 | 0.06 | 6.2 | 3.8% |
| the orchestrator: turn: commits | 20 | 0.10 | 2.0 | 1.3% |
| the orchestrator: turn: writes a spawn prompt or a message to an agent | 9 | 0.21 | 1.9 | 1.2% |
| the orchestrator: turn: writes code, a test or a scratch file | 9 | 0.14 | 1.3 | 0.8% |
| the orchestrator: turn: writes a record | 5 | 0.22 | 1.3 | 0.8% |
| script: other | 1 | 0.84 | 0.8 | 0.5% |
| the orchestrator: turn: text or thinking only | 2 | 0.10 | 0.2 | 0.1% |
| not accounted for | 1 | 0.03 | 0.0 | 0.0% |
| **sum** | | | **162.9** | 100.0% |

The orchestrator's own spans: 27, median 0.8 min, total 35.5 min.

**owlery#1133, what each spawn read before and beside its own work.**

| Spawn | Its own span, min | Turns | Context at its first turn, tokens | Turns that only read plugin text, the records or the issue | Their minutes | Characters they returned | Peak context, tokens |
|---|---|---|---|---|---|---|---|
| agent: inspector: Re-inspection of #1133 | 8.6 | 52 | 22,920 | 21 | 3.0 | 144,487 | 180,533 |
| agent: proofer, a round: Round 3 verifying review #1133 | 8.9 | 54 | 22,339 | 17 | 1.2 | 143,243 | 178,705 |
| agent: proofer, a round: Round 2 verifying review #1133 | 7.7 | 38 | 22,053 | 10 | 1.1 | 76,334 | 156,264 |
| agent: proofer, a round: Review round 1 of #1133 | 9.1 | 53 | 21,561 | 18 | 1.8 | 159,738 | 194,658 |
| agent: framer, a fold: Correct plan.md:25 sentence #1133 | 1.1 | 11 | 22,900 | 8 | 0.6 | 56,644 | 52,714 |
| agent: framer, the frame: Frame issue #1133 work item | 10.2 | 49 | 23,354 | 17 | 0.9 | 106,133 | 195,316 |
| agent: framer, a fold: Fold round-1#1 into #1133's frame | 4.1 | 20 | 23,378 | 9 | 1.2 | 53,682 | 99,327 |
| agent: framer, a fold: Fold H3 sentence layout fix #1133 | 5.6 | 32 | 23,304 | 12 | 1.0 | 110,121 | 120,726 |
| agent: inspector: Final inspection of #1133 | 10.2 | 64 | 22,663 | 21 | 2.0 | 157,600 | 187,188 |

9 spawns; reading turns median 1.2 min, total 12.7 min; context at the first turn median 22,900 tokens, total 204,472; characters the reading turns returned median 110,121, total 1,007,982.

#### owlery#1044 part 1: wall clock 127.4 min, 13:31:28 to 15:38:50 UTC; the pieces sum to 127.4 min

**The ledger of owlery#1044 part 1.**

| # | Start (UTC) | Step | Minutes | What it held |
|---|---|---|---|---|
| 1 | 13:31:28 | not accounted for | 0.0 | before the first turn |
| 2 | 13:31:30 | the orchestrator's own span | 1.5 | reads plugin text or a record 11x 0.6; writes a spawn prompt or a message to an agent 1x 0.4; a short command 15x 0.2; another command 2x 0.2; writes a record 1x 0.1; commits 1x 0.1 |
| 3 | 13:33:01 | agent: framer, the frame | 13.8 | Frame #1044 part 1 route split |
| 4 | 13:46:51 | the orchestrator's own span | 1.0 | reads plugin text or a record 6x 0.5; a short command 9x 0.2; writes a record 1x 0.2; writes a spawn prompt or a message to an agent 1x 0.1; commits 1x 0.1 |
| 5 | 13:47:54 | agent: crafter, a phase | 17.5 | Build phase 1 route-answers |
| 6 | 14:05:25 | the orchestrator's own span | 0.6 | another command 4x 0.3; writes a spawn prompt or a message to an agent 1x 0.1; text or thinking only 1x 0.1; a short command 5x 0.1 |
| 7 | 14:05:59 | agent: crafter, a phase | 0.9 | Build phase 1 route-answers (waited on while it ran in the background or was resumed) |
| 8 | 14:06:55 | the orchestrator's own span | 0.0 |  |
| 9 | 14:06:58 | script: tests or typecheck | 1.9 | a wait on: Wait another minute and check crafter progress |
| 10 | 14:08:52 | the orchestrator's own span | 0.0 |  |
| 11 | 14:08:54 | agent: crafter, a phase | 0.9 | Build phase 1 route-answers (waited on while it ran in the background or was resumed) |
| 12 | 14:09:50 | the orchestrator's own span | 0.1 | another command 1x 0.1 |
| 13 | 14:09:53 | script: tests or typecheck | 1.7 | a wait on: Wait a minute and check run results |
| 14 | 14:11:34 | the orchestrator's own span | 0.1 | another command 1x 0.1 |
| 15 | 14:11:37 | script: other | 0.9 | a wait on: Wait a minute for the crafter |
| 16 | 14:12:33 | the orchestrator's own span | 0.0 |  |
| 17 | 14:12:36 | script: tests or typecheck | 0.9 | a wait on: Wait a minute for the crafter |
| 18 | 14:13:32 | the orchestrator's own span | 0.0 |  |
| 19 | 14:13:34 | agent: crafter, a phase | 5.5 | Build phase 1 route-answers (waited on while it ran in the background or was resumed) |
| 20 | 14:19:05 | the orchestrator's own span | 0.7 | a short command 5x 0.3; reads plugin text or a record 3x 0.2; commits 1x 0.1; writes a record 1x 0.1 |
| 21 | 14:19:44 | agent: framer, a fold | 4.1 | Fold chosen-row decision #1044 |
| 22 | 14:23:53 | the orchestrator's own span | 0.3 | writes a spawn prompt or a message to an agent 1x 0.3; reads plugin text or a record 1x 0.1 |
| 23 | 14:24:13 | agent: crafter, a phase | 19.0 | Build phase 2 route-commit-try |
| 24 | 14:43:14 | the orchestrator's own span | 0.3 | writes a spawn prompt or a message to an agent 1x 0.2; reads plugin text or a record 1x 0.1 |
| 25 | 14:43:35 | agent: proofer, a round | 31.1 | Review round 1 of #1044 |
| 26 | 15:14:38 | the orchestrator's own span | 0.7 | a short command 4x 0.2; reads plugin text or a record 2x 0.2; commits 1x 0.2; another command 1x 0.1 |
| 27 | 15:15:21 | agent: framer, a fold | 4.5 | Fold round-1 finding 1 into frame |
| 28 | 15:19:49 | the orchestrator's own span | 0.4 | writes a spawn prompt or a message to an agent 1x 0.2; another command 2x 0.1; reads plugin text or a record 1x 0.1 |
| 29 | 15:20:12 | agent: crafter, a phase | 7.7 | Build phase 2 route-commit-try (waited on while it ran in the background or was resumed) |
| 30 | 15:27:54 | the orchestrator's own span | 0.8 | commits 2x 0.3; reads plugin text or a record 4x 0.2; a short command 6x 0.2; another command 1x 0.1 |
| 31 | 15:28:42 | script: broad gate | 9.0 | a wait on: Wait up to nine minutes for the broad gate |
| 32 | 15:37:44 | the orchestrator's own span | 1.1 | a short command 12x 0.4; commits 3x 0.2; writes a spawn prompt or a message to an agent 1x 0.2; another command 3x 0.1; reads plugin text or a record 4x 0.1; writes a record 2x 0.1 |
| | | **sum** | **127.4** | wall clock 127.4 |

**owlery#1044 part 1 by kind.**

| Kind | Count | Median minutes | Total minutes | Share of the run |
|---|---|---|---|---|
| agent: crafter, a phase | 2 | 25.80 | 51.6 | 40.5% |
| agent: proofer, a round | 1 | 31.06 | 31.1 | 24.4% |
| agent: framer, the frame | 1 | 13.83 | 13.8 | 10.9% |
| script: broad gate | 1 | 9.04 | 9.0 | 7.1% |
| agent: framer, a fold | 2 | 4.30 | 8.6 | 6.8% |
| script: tests or typecheck | 3 | 1.68 | 4.5 | 3.5% |
| the orchestrator: turn: reads plugin text or a record | 33 | 0.05 | 2.1 | 1.7% |
| the orchestrator: after a turn: a short command | 61 | 0.01 | 1.6 | 1.2% |
| the orchestrator: turn: writes a spawn prompt or a message to an agent | 9 | 0.16 | 1.5 | 1.1% |
| the orchestrator: turn: another command | 20 | 0.05 | 1.1 | 0.9% |
| script: other | 1 | 0.93 | 0.9 | 0.7% |
| the orchestrator: turn: commits | 9 | 0.08 | 0.9 | 0.7% |
| the orchestrator: turn: writes a record | 5 | 0.09 | 0.4 | 0.4% |
| the orchestrator: turn: text or thinking only | 1 | 0.10 | 0.1 | 0.1% |
| not accounted for | 1 | 0.03 | 0.0 | 0.0% |
| **sum** | | | **127.4** | 100.0% |

The orchestrator's own spans: 16, median 0.4 min, total 7.8 min.

**owlery#1044 part 1, what each spawn read before and beside its own work.**

| Spawn | Its own span, min | Turns | Context at its first turn, tokens | Turns that only read plugin text, the records or the issue | Their minutes | Characters they returned | Peak context, tokens |
|---|---|---|---|---|---|---|---|
| agent: crafter, a phase: Build phase 1 route-answers | 23.2 | 140 | 19,874 | 23 | 2.4 | 155,353 | 356,192 |
| agent: framer, a fold: Fold chosen-row decision #1044 | 4.1 | 25 | 23,277 | 5 | 0.9 | 47,577 | 107,152 |
| agent: framer, a fold: Fold round-1 finding 1 into frame | 4.4 | 22 | 23,117 | 7 | 2.1 | 73,413 | 126,403 |
| agent: proofer, a round: Review round 1 of #1044 | 21.3 | 77 | 21,906 | 15 | 1.7 | 145,234 | 276,463 |
| agent: framer, the frame: Frame #1044 part 1 route split | 13.8 | 70 | 23,989 | 29 | 3.6 | 180,853 | 267,723 |
| agent: inspector: Inspect #1044 work item | 3.3 | 36 | 22,877 | 15 | 1.0 | 66,684 | 137,609 |
| agent: crafter, a phase: Build phase 2 route-commit-try | 20.0 | 127 | 20,439 | 35 | 3.0 | 160,098 | 359,423 |

7 spawns; reading turns median 2.1 min, total 14.6 min; context at the first turn median 22,877 tokens, total 155,479; characters the reading turns returned median 145,234, total 829,212.

### The tree

- G8. `executed`, `git grep -n -F -c 'What matched' -- . ':!agentory/threads'` at `494b0fb56`: the words stand in `skills/code-review/SKILL.md`, `templates/records/sdd-round.md` and `tests/text/test_review_axes.py`, and in no script. `chain_check.py` reads of a round record its `iadd` blocks, `## Findings` and each `### <n>.` heading (`read`, `skills/code-review/SKILL.md` *The record*).
- G9. `read`: stage 1 of `skills/code-review/SKILL.md` *Two stages, in order* asks three questions and gives a yes one `What matched:` line, and *Probes and regression tests* gives a diff with no seam one such line. `skills/code-review/SKILL.md` *The record* also gives a line to "what matched with nothing earlier to name", and `agents/proofer.md`, the rule opening **The implementer's account is a claim**, has the round "say in the record what was claimed and what you found". Those two sentences produce the other lines of G6.
- G10. `executed`, `git grep -n -F -e 'drawn over the paths' -e 'Review rounds 1..n' -- . ':!agentory/threads'` at `494b0fb56`: the row stands in `skills/verify/SKILL.md`, and `skills/implement/fix-pass.md` *The narrow set, then the read of the range* and `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* cite it by its name. `git grep -n -i -e 'narrow set' -e 'Review rounds 1' -- tests` prints no case that holds the row's set.
- G11. `read`, `agents/inspector.md` step 4: a phase record is owed where `routing.md` answers `Implementation` with `crafter`. `read`, `agents/framer.md` *A frame states the plan and leaves the code to the build*: a `left to the build` row that names a reader names the phase record as where that reader reads what the build took, whoever builds.
- G12. `read`, `CONTRIBUTING.md` *Opening a pull request*: the suites are `bin/test tests/<file> -q` on each module a change touched and `bin/test tests/text tests/behaviour -q`, which hold the tree-wide files.
- G13. `read` on 2026-12-11, the frame of #1939 on its own branch: its H1 and H2 make a row of *Judgments of the run* that opens `Which frame statement this corrects:` the frame's statement, read first by the crafter, the proofer and the inspector; its H3 lists the parts of a frame still rewritten in place; its *Scope* leaves to #1938 whether a script lists those rows.
- G14. `unverified`: how often a fix pass's run of the test files that read a changed path, or of the tree-wide files, failed where the files the pass changed passed. No record of the plugin holds it. #1940's runs answer it (`frame/questions.md` Q2).
- G15. `read`, `templates/setup/config.md` *Broad gate*: the broad run runs the one command line of the `Broad gate` key of `agentory/config.json`, and no sentence there has that command run every suite. `read`, `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*: a suite is a command the repository runs test files with, "a unit runner, a built-app or end-to-end runner, an eval harness", and a test file belongs to the suite whose command runs it. So a repository can keep a suite out of the key's command, and a file of that suite has no run after a fix pass but the pass's own. `executed`, `cat agentory/config.json` at `834db66da`: this repository's key runs `tests/run_tests.py`, the suite its tree-wide files belong to (G12).

## Scope

In:

1. **A round writes a `What matched:` line for an answer of stage 1, and for nothing else.** `skills/code-review/SKILL.md` *The record* keeps under `## Confirmations` each `confirms:` block with its `What holds:` prose, each `One subject:` line, one `What matched:` line for each question of stage 1 the round answered yes, the one line of a diff that touches no seam, and the line `skills/legacy-parity/SKILL.md` *Parity review* has a round in a migration write for each item of the original's surface it walked, which the next round of the migration opens. A claim of the frame, of the build or of a record that the round found to hold takes no line: the round's findings, its nits, its `## Not judged` rows and its `## Probes` rows are its account of stage 2. `agents/proofer.md`, the rule opening **The implementer's account is a claim**, has the round write what was claimed and what it found where the two differ. `templates/records/sdd-round.md` follows (H1). Acceptance rows A1 to A3.
2. **A fix pass runs the files its fixes changed, and the broad run reads the rest of each suite its command runs.** In `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the *Review rounds 1..n* row's set becomes the cases the fixes added or changed and each test file the fixes changed, under the command of each suite that owns one. A test file that reads a path a fix changed, and a tree-wide test file, is the broad run's where the `Broad gate` key's command runs its suite, since that run follows every fix pass before the pull request. Where that command does not run its suite, the file has no later run (G15), so it stays in the fix pass's set and runs under its own suite. `skills/implement/fix-pass.md` *The narrow set, then the read of the range* cites the row as it does today and keeps the run on the real path of each promise whose run covers a path the fixes changed. Acceptance rows A4 and A5.
3. **The document that lists a work item's files says who reads each in another context, and what that reader acts on.** `## Rule changes` adds the paragraph that says so to `docs/layout/the-record-layout.md`. Acceptance row A6.
4. **A script reads a run's transcripts for what the records cost.** `docs/experiments/2026-12-10-iadd-against-vanilla/records.py` is the module of this subject (H2). It gives #1940 the figures of G3 to G6 for the runs after this release, by the method this reading used. Acceptance row A7.
5. **The cases.** Each acceptance row names what holds it.

Out:

Three parts the issue asks for are not built by this work and are not dropped by it: the issue's *Asked* 2, the session's part of its *Asked* 3 and its *Asked* 4, the first, third and fourth items below. They moved to #1941, where the owner decides whether each is built or closed on the measurement. This frame's measurement of each is the ground it hands that decision, and no ground for dropping what the issue asks. So this work's pull request reads `Part of #1938` and closes no issue.

- **A rule on which commit carries a record, the issue's *Asked* 2.** Moved to #1941. G4: a fix pass's closes already ride in one commit, the gate already writes its own record, and a commit costs seconds. Whether `trail/gate.md` rides with `inspection.md` also follows from the order of the tail, which is #1925's (`frame/plan.md` *Overlap with the release*).
- **`inspection.md` and what the inspector reads.** They are #1925's. G7 is this work's measurement of them.
- **A phase record, for a crafter or for the session.** The crafter's part is #1926's, whose frame narrows what a phase record holds for every builder. The session's part of the issue's *Asked* 3, a phase memo written only where the build departs from the plan, moved to #1941. This work adds no rule for a phase the session builds; G7 and G11 show three readers in other contexts (`frame/plan.md` *Alternatives considered*).
- **Reading the frame by section in `agents/proofer.md` step 6, `agents/inspector.md` step 2 and `agents/crafter.md` step 2, the issue's *Asked* 4.** Moved to #1941. G5 measures it (`frame/plan.md` *Alternatives considered*).
- **A script that lists the correction rows of #1939.** G13: the rows open with fixed words, which `grep -F` finds.
- **The `Why it matters:` grounds of a finding and its paste-ready fix.** A fix pass acts on both (`skills/implement/fix-pass.md` *A paste-ready fix is read before it is applied*).
- **`frame/design.md` *Grounding*, and what a resumed run reads.** The issue puts both out of scope.
- **The row the reading of the frame at the spawn leaves.** It is a row of *Judgments of the run*, which the issue keeps, and the settle counts it (`skills/implement/orchestration.md` *The frame is read against the issue at the spawn*).
- **`.claude-plugin/plugin.json`.** The version moves at the release.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A yes of stage 1 | Given the skill and the template in the tree, then stage 1 gives a yes one `What matched:` line, and the template's line names a question of stage 1 and no claim of the frame or the build | a case of `tests/text` reading `skills/code-review/SKILL.md` and `templates/records/sdd-round.md` in the tree |
| A2. A claim that holds | Given the same files and `agents/proofer.md`, then *The record* says a claim found to hold takes no line, and the rule on the implementer's account asks for the claim and the finding where they differ | a case of `tests/text` reading the three files |
| A3. An older record | Given a round record that holds `What matched:` lines of any kind, as each record written before this work does, when `chain_check.py` and `agentic pr-body` read it, then both read it as today, since the lines are prose outside every block | the existing cases of `tests/skills/test_chain_check.py` and `tests/skills/test_pr_body.py`, unchanged |
| A4. A fix pass's set | Given `skills/verify/SKILL.md` in the tree, then the *Review rounds 1..n* row names the cases the fixes added or changed and the test files the fixes changed, it gives the files that read a changed path and the tree-wide files to the broad run where the `Broad gate` key's command runs their suite, and keeps them in the fix pass's set where it does not | a case of `tests/text` reading the row in the tree |
| A5. A fix the wider files catch | Given a fix that breaks a test file it did not change, of a suite the `Broad gate` key's command runs, when the pass closes, then the broad run fails on that file and names it, and the fix it causes is read as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states of a fix a failing run causes. Given such a file of a suite that command does not run, where the file reads a path the fix changed or is tree-wide, then the fix pass runs it under its own suite and fails on it | the rule as it stands, `read`, with row A4's case for the second half; how often the first half happens is G14's |
| A6. A record's reader | Given the settled `docs/layout/the-record-layout.md`, then each file of a work item's directory is named with who reads it in another context and what that reader acts on | before the merge, the round reading the operation of `## Rule changes`; the settle of the release applies it |
| A7. A run's records, measured | Given a run's transcript and its clone, when `records.py` runs, then it prints H2's tables; given a transcript with no subagent directory or a clone it cannot read, then it prints the tables it can and names the one it left out | a case that runs the script over a fixture transcript, and the run over a real transcript that the phase's *Verified by* cell names |
| A8. The reading is posted | The section *The reading of Asked 1* stands on #1938 | the orchestrator posts it, since no agent posts |
| A9. owlery#1130 again | The run reaches `cleared` in clearly less than 64 minutes with no rise in what blind reviewers find | #1940, after the release's work items and #1926 have merged |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | In `templates/records/sdd-round.md`, under `## Confirmations`, the line that opens `What matched: ` holds a placeholder that names a question of stage 1 the round answered yes and what the round ran or read for it, with the words `stage 1` in it. The lines `What holds: ` and `One subject: ` and the `confirms:` block stay as they are | the proofer; `tests/text/test_review_axes.py#test_an_answer_of_stage_one_leaves_a_trace`, which reads the line for `stage 1`; #1925, where it decides what the inspector takes from a round record |
| H2 | `python3 docs/experiments/2026-12-10-iadd-against-vanilla/records.py <transcript.jsonl> [--clone <dir> --base <commit>]` prints, as Markdown tables: for each segment and for the run, output tokens and model minutes by what the turn wrote, the work item's records by file among it; for each segment, the characters of its tool results that are the work item's records; with `--clone`, each commit of `<base>..HEAD` with whether it touches the records alone, and the records at HEAD in bytes by section. It writes nothing. Exit 0 where it printed, 2 where the transcript cannot be read | the session that runs #1940, and its report |

## Rule changes

- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: A claim of the frame or the build that matched, with no earlier finding to name, is prose under `## Confirmations` and holds no block.
  to: A question of stage 1 that the round answered yes is one `What matched:` line under `## Confirmations` and holds no block, the yes of a diff that touches no seam among them. An item of the original's surface that a round in a migration walked is the line `skills/legacy-parity/SKILL.md` *Parity review* gives it, and a file the change grew past the guide that holds one subject is the `One subject:` line `skills/code-review/file-length.md` gives it. A claim of the frame, of the build or of a record that the round found to hold takes no line.
- add
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  to: **Each file is read in a context other than its writer's, by a reader that acts on a part of it.** `routing.md` is read by every agent the run spawns, by `lib/routing.py` at the pull request and by a session that resumes the run, for the rows of its table and for *Why this way* where the orchestrator chose them. The frame's files and the keep files are read by the builder, the round, the inspector, `agentic pr-body`, `agentic path` and the settle, for the sections that `agents/proofer.md` lists in the rule opening **A round reads the records a later step acts on**; the framer that answers a later decision reads the rest. `trail/phases/phase-N.md` is read by the next phase's builder, a session that resumes the run, the round and the inspector, for each departure from the frame, each choice taken from a `left to the build` row, what the next phase needs and each claim that a case was seen red. `trail/rounds/round-N.md` is read by the fix pass, the next round, `chain_check.py`, `agentic pr-body` and the inspector, for its `iadd` blocks, each finding's grounds and paste-ready fix, and the rows of `## Nits`, `## Not judged` and `## Probes`. `gaps.md` is read by the orchestrator, the inspector and `lib/gaps.py`, for the rows of `## Not verified`. `changelog.md` is read whole by `agentic pr-body`, the release note and the round. `trail/gate.md` is read by the inspector and `chain_check.py`, for its last run block and each line naming a file `failing in one run of two`. `inspection.md` is read by the orchestrator, `chain_check.py` and the stamp for its newest verdict block, and by an inspector that runs again for the claims and their commands. `pr.md` and `pr.<lang>.md` are read whole by `agentic pr-body` and by the pull request's reader.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The rule that what matched "with nothing earlier to name" stands as a `What matched:` line | `skills/code-review/SKILL.md` *The record* | It goes for every claim of the frame, of the build or of a record. The lines *Scope* item 1 lists stay. G6: those lines are 13% to 33% of a record and no party builds, runs, merges, settles or answers by one. The round's check of each claim stays, and a claim that does not hold is a finding or a nit |
| The sentence that a round says in the record what was claimed and what it found, for a claim that holds | `agents/proofer.md` *Rules* | Narrowed to a claim that differs from what the round found. The reading of every claim stays in the same rule |
| The words that admit a claim of the frame or the build | `templates/records/sdd-round.md` *Confirmations* | H1 |
| From a fix pass's set, the test files that read a path a fix changed and the tree-wide test files, each where the `Broad gate` key's command runs its suite | `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | The broad run reads them after every fix pass. A file of a suite that command does not run stays in the set (*Scope* item 2). G2: the pass's runs took 7.2 minutes and the broad gate ran the same files 35 seconds after the closes. What those files caught in a fix pass is not recorded anywhere (G14), and a break they would have caught fails the broad run in their place (A5) |

Framed 2026-12-11 by framer, before the build.
