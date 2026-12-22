# Grounding: a long crafter hands over at a commit (#2114)

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A hook, a rule of the crafter and a step of the orchestrator stay only while what they catch outweighs what they cost. The measure shows a loss in priced tokens at the threshold it gives, so the first row of `frame/plan.md` *Alternatives considered* builds none of the three |
| `skills/implement/SKILL.md` *1. Read the documents that outrank the code first* | The ticket is a request and ranks below the core, so the frame may end the work at the measure the ticket itself puts first |
| `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes** | A pull request that adds a hook names what it removes and what that one caught against its cost. The measure gives the handover no catch to set against a hook's cost |
| `docs/experiments/README.md` | The document's name, its five sections and their order, in `frame/design.md` *Scope* item 1 and row S1 |
| `docs/README.md`, the sentence on `docs/experiments/` under its tables | The directory is no policy, so `frame/design.md` `## Rule changes` holds no row |
| `docs/running/the-run.md` *The run*, the paragraph opening **An act that leaves the machine waits for the person** | Whether the posting on the issue is the run's own write or waits for the person is the orchestrator's reading, in `frame/design.md` *Scope* item 2 |

## Facts

`<transcripts>` is the directory of the measuring machine that holds the harness's transcripts of this repository's sessions, as `<session-id>/subagents/agent-<id>.jsonl`. `<scratch>` is the framer's scratch directory of contract rule 17. `<items>` is the six work items' directory names: `1797893126-sentences-are-read-against-the-code`, `1797893127-a-fenced-heading-ends-no-section`, `1797893128-unverified-rows-are-blocks`, `1797893129-the-parity-set-goes`, `1797904837-the-deferred-last-phase-names-its-writer` and `1797904838-a-status-cell-keeps-the-tables-cells`.

**R1. The run of the measure.** `executed` on 2026-12-22: `python3 -I <scratch>/test_tmp_final.py <transcripts> 1797800000 <items>`, exit 0, output kept as `<scratch>/final.txt`. Each E statement of `frame/design.md` *Scope* is read off the tables below, which are that output. The totals agree with the 25 agents, 1,797 calls and 290.1 M tokens that #2113's measure posted on its issue.

Per crafter, in tokens. A call's number counts from 1.

| Item | Agent | Calls | First call | Call 10 | First `Edit` or `Write`: call, context, summed before, priced before | First commit: call, context | Largest | Context summed | Compaction: call, before, after, cache write | Fix pass from call |
|---|---|---|---|---|---|---|---|---|---|---|
| 1797893128 | a2636083 | 116 | 28,934 | 162,718 | none | 78, 99,445 | 363,584 | 23,054,237 | 68, 363,584, 83,562, 74,836 | none |
| 1797893129 | a7a7f19e | 30 | 28,909 | 161,222 | none | 19, 185,334 | 208,200 | 4,817,013 | none | none |
| 1797893129 | a8e0a3a9 | 34 | 29,057 | 144,523 | 31, 204,591, 4,375,506, 1,049,550 | 25, 189,490 | 207,304 | 5,200,767 | none | none |
| 1797904838 | aad58b1a | 56 | 29,637 | 109,587 | 15, 134,092, 1,195,819, 333,541 | 13, 121,875 | 276,359 | 9,354,088 | none | 44 |
| 1797893128 | ab557e2c | 74 | 29,018 | 139,166 | 10, 139,166, 808,086, 268,239 | 34, 245,557 | 361,033 | 15,897,217 | 63, 361,033, 89,917, 81,191 | 48 |
| 1797893127 | ad1168c6 | 32 | 28,988 | 126,336 | none | 19, 142,820 | 174,097 | 4,104,533 | none | none |
| 1797893126 | ad4c9f6d | 67 | 29,028 | 128,108 | 13, 140,556, 1,108,671, 327,125 | 19, 157,962 | 334,700 | 13,428,046 | none | 56 |
| 1797904837 | ae0ec9c5 | 37 | 29,826 | 96,717 | 11, 101,864, 653,271, 207,996 | 12, 106,824 | 197,636 | 4,553,978 | none | 28 |

A start is taken from a crafter whose first `Edit` or `Write` call comes before its first commit: ab557e2c, ad4c9f6d and ae0ec9c5.

Share of the context summed in calls above a threshold:

| Threshold, k tokens | Agents past it | Share, all 25 | Crafters past it | Crafters' calls above | Share, crafters |
|---|---|---|---|---|---|
| 150 | 23 | 70.5 % | 8 | 283 | 78.6 % |
| 175 | 20 | 57.5 % | 7 | 214 | 64.7 % |
| 200 | 14 | 44.0 % | 6 | 147 | 49.2 % |
| 225 | 10 | 33.5 % | 4 | 113 | 40.4 % |
| 250 | 10 | 26.1 % | 4 | 84 | 31.8 % |
| 300 | 6 | 10.9 % | 3 | 42 | 17.7 % |
| 350 | 2 | 2.0 % | 2 | 16 | 7.1 % |

The four simulations. Each cell holds the handovers with the crafters that hand over in brackets, the context summed saved, and the priced tokens saved.

| Threshold, k tokens | Next commit, median start | Next commit, lowest start | Two calls after the notice, median start | Two calls after the notice, lowest start |
|---|---|---|---|---|
| 175 | 9 (5), +1.50 M (+1.9 %), -1.54 M (-10.6 %) | 8 (5), +6.84 M (+8.5 %), -0.46 M (-3.1 %) | 17 (7), +3.53 M (+4.4 %), -2.83 M (-19.5 %) | 13 (7), +13.62 M (+16.9 %), -0.49 M (-3.4 %) |
| 200 | 7 (5), +1.55 M (+1.9 %), -1.16 M (-7.9 %) | 6 (5), +5.07 M (+6.3 %), -0.35 M (-2.4 %) | 12 (6), +3.74 M (+4.7 %), -1.88 M (-12.9 %) | 9 (6), +11.18 M (+13.9 %), -0.17 M (-1.1 %) |
| 225 | 4 (3), +2.78 M (+3.5 %), -0.47 M (-3.2 %) | 3 (3), +5.52 M (+6.9 %), +0.12 M (+0.9 %) | 7 (4), +6.40 M (+8.0 %), -0.67 M (-4.6 %) | 6 (4), +9.60 M (+11.9 %), +0.10 M (+0.7 %) |
| 250 | 3 (3), +2.61 M (+3.2 %), -0.30 M (-2.1 %) | 3 (3), +4.68 M (+5.8 %), +0.04 M (+0.3 %) | 4 (4), +5.50 M (+6.8 %), -0.20 M (-1.4 %) | 4 (4), +8.81 M (+11.0 %), +0.31 M (+2.1 %) |
| 275 | 2 (2), +0.19 M (+0.2 %), -0.36 M (-2.4 %) | 2 (2), +0.87 M (+1.1 %), -0.20 M (-1.4 %) | 3 (3), +4.48 M (+5.6 %), -0.11 M (-0.8 %) | 3 (3), +6.62 M (+8.2 %), +0.23 M (+1.6 %) |
| 300 | 1 (1), +0.05 M (+0.1 %), -0.18 M (-1.3 %) | 1 (1), +0.36 M (+0.4 %), -0.11 M (-0.7 %) | 3 (3), +3.61 M (+4.5 %), -0.20 M (-1.4 %) | 3 (3), +5.30 M (+6.6 %), +0.10 M (+0.7 %) |
| 325 | 1 (1), +0.05 M (+0.1 %), -0.18 M (-1.3 %) | 1 (1), +0.36 M (+0.4 %), -0.11 M (-0.7 %) | 3 (3), +2.23 M (+2.8 %), -0.34 M (-2.3 %) | 3 (3), +3.59 M (+4.5 %), -0.07 M (-0.5 %) |

This table and the paragraph below it are the framer's count, made before round 1's fix pass; that pass, at 1055f596f, counts a commit only as a `git commit` in a command that runs no `git init` and has the hand-back at the next commit fall at a call after the notice, and the experiment document's *Results* hold the counts it gives, which E2, E6, E7 and E9 of `frame/design.md` state. In the framer's count, at 250 k and the next commit, the calls left after the three handovers are 3, 38 and 14. The crafters' priced tokens are 14,554,791: cache write 4.29 M, cache read 7.70 M, output 2.57 M.

**R2. What produces the cost the issue reports.** The harness sends a crafter's whole history with every model call, and that part stands outside the repository. The run adds to it in two stretches that R1 measures. A crafter's context grows from about 29 k to 97 k to 163 k by its tenth call, on the reads its steps and its own judgment order, which `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit.md` took apart. It then grows through the build to its first commit and on to the largest figures of R1. The history is what the issue asks to cut, so `agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named* asks for no second row here.

**R3. The limits outside the repository that bound the threshold.** The harness compacted a crafter at 363,584 and at 361,033 tokens, read from the two `compact_boundary` lines of R1's transcripts under harness 2.1.354 with `claude-sonnet-5-6`. A threshold at or above that point never fires. Whether a setting moves that point for a subagent is `unverified`, and the owner answers it. The weights of M2 are the public price ratios, and how the owner's plan counts a cache read against its limit is `unverified`, which the owner answers in Q1 of `frame/questions.md`.

**R4. A hook's notice reaches a subagent.** `executed` on 2026-12-22: `python3 -I <scratch>/test_tmp_hookrecords.py <transcripts> 1797800000`, exit 0. Three `hook_additional_context` lines stand in two framers' transcripts, each from `PostToolUse:Edit` with the text `hooks/edit-leaves-copies.py` returns, rendered as a system reminder, written after the tool's result and before the next model call. The transcripts hold no hook's payload, so the two facts `frame/design.md` *Not established* names of a hook were not shown. No `claude -p` session was started for them, since the frame as written builds no hook.

**R5. What the tree holds for an experiment.** The documents of 2026-12-20 and 2026-12-21 under `docs/experiments/` each stand beside a directory of the same name that holds their `probe.py`, and `tests/docs/` holds a test file for each of the two probes. The suite's command is `bin/test tests/docs -q`.

**R6. The checks that read the new files.** The `Fast checks` key of `agentory/config.json` runs `uvx ruff check .` and `uvx ruff format --check .`, which read `probe.py`. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads each tracked `*.md` under `docs/`, the experiment documents among them, and names a pair of files that share a run of words. The framer's script is neither linted nor formatted.

**R7. `agentic cost` reads a run's token totals and each segment's largest context.** `skills/verify/scripts/session_cost.py` holds it. It simulates nothing and reads no commit, so the probe is not an extension of it.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The handover as the issue asks: a hook gives the notice at 250,000 tokens, the crafter ends at its next commit, and a fresh crafter takes the rest of the phase | The crafter the issue names made no commit before the harness compacted it, so the notice changes nothing for it. Two other handovers hand back to a crafter that first reads its way to 137 k | R1, as the probe counts at 1055f596f: 2.36 M tokens of context summed saved, 2.9 % of the crafters' and 0.8 % of the run's, for 0.17 M more priced tokens, with the orchestrator's extra turn and the lost knowledge uncounted. Offered in Q1 of `frame/questions.md` |
| The hand-back two calls after the notice, with the work in progress committed | A commit of unfinished work stands on the branch, and the fresh crafter has to judge code that fails its tests | R1, as the probe counts at 1055f596f: 5.09 M saved at 250,000 on the median start, 6.3 % of the crafters', for 0.30 M more priced tokens. It turns positive only on the lowest of the starts. Offered in Q1 |
| A threshold at or under 200,000 tokens | A crafter hands over again soon after a fresh start, which holds 137 k at its first edit | R1, as the probe counts at 1055f596f: six or more handovers and a priced loss of 7.6 % or more on the median start |
| The harness's compaction moved to a lower point for a crafter | The summary drops what the crafter needs, and nothing in the repository sets the point | R3: the point stands outside the repository, and no setting the plugin ships was shown to move it |
| Phases cut finer at the frame | A short phase pays a fresh crafter's start for nothing | The issue's *Asked* 3 keeps the cut as it is |
| The probe as an option of `agentic cost` | The command gains a simulation that one experiment reads | R7, and `agents/framer.md` *A new subject lives in a module of its own* |
