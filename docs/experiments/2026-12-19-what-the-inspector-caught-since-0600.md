# What did the inspector catch since 0.60.0 that no earlier party named, and at what cost?

Read on 2026-12-19 for #2033, over the verdicts committed in this repository
and in Owlery from the `v0.60.0` tag's commit (`2d5e721b4`, 2026-12-15 05:49
+0900) to 2026-12-19 16:28 +0900. The probe and its data stand in
`2026-12-19-what-the-inspector-caught-since-0600/`.

## Question

`skills/core/SKILL.md` *The rule a mechanism is kept against* keeps the
inspector's step only while what it caught outweighs what it costs. #1925
weighed the step on the verdicts up to 2026-12-10 and changed it in 0.59.0.
#1940's three runs of 0.59.0 then recorded no defect of code caught by it,
at 26 to 36 minutes and 10 to 18 % of each run's weight. No reading said what
the step caught after 0.60.0, which changed the gate and the records the
inspector reads, and only the records of the runs since then can say it.

## What it established

1. **Since 0.60.0 the inspector wrote 188 verdicts over 109 work items, and
   withheld 61 of them.** This repository: 32 verdicts over 21 work items, 9
   withheld. Owlery: 156 over 88, 52 withheld. None read `undecided`.
2. **Of the 88 grounds those withholds give, 9 name a defect of the code or
   its tests that no round record named (10 %).** 62 name a record or a
   step of the process (70 %), and 17 the broad gate or its timing (19 %).
   8 of the 61 withheld verdicts hold one of the 9.
   - Most of the 62 are a `gaps.md` row open or closed on a cell that does
     not show what closed it (26), and a frame cell not rewritten after a
     correction row (21).
   - The 17 are 9 gate failures, 4 files `failing in one run of two` and 4
     gate records read before the gate had written them.
3. **The 9, by what would have merged without them:**

   | Repository | Work item | What would have merged |
   |---|---|---|
   | AgenticSeal | 1797303088 | `templates/setup/config.md:533-534` stating a rule the change removed |
   | AgenticSeal | 1797320447 | `skills/code-review/scripts/run_path.py:1318-1319` drawing an empty lane in a pull request body's drawing |
   | Owlery | 1797310251 | a sentence of `role-bundle/agents/crafter.md:35-40` no case holds |
   | Owlery | 1797389208 | a `cut` of `scripts/slowdowns.mjs:282` no case holds |
   | Owlery | 1797364916 | `docs/architecture.md:337` and its Korean edition saying the opposite of `protocol-ledger.ts:60` |
   | Owlery | 1797483318 | a race in `test/watch-merge.test.ts:277-278` |
   | Owlery | 1797542336 | a case at `test/pr-check-records.test.ts:184` that passes at the base |
   | Owlery | 1797542336 | a case at `test/pr-check-records.test.ts:199` that writes `__pycache__` into the tree |
   | Owlery | 1797602918 | a race in `test/hand-push.test.ts:255-257` |

   One of the 9 is a defect of shipped code, the empty lane. Two are shipped
   text, and six are cases that hold nothing or fail by chance.
4. **Three withholds outside the 9 were followed by a change of the code.**
   Owlery 1797643241's probe confirmed a defect at `claude-status-line.ts:92`
   that the rounds had left `unverified` for the orchestrator. Owlery
   1797602923 named the cause of failures the gate had already reported.
   Owlery 1797234240's withhold sent the orchestrator to runs that two code
   fixes followed; that the runs caused them is not read.
5. **In the one run whose transcripts stand on disk, the inspector took 12.5
   to 57.0 minutes a run, 635.4 minutes over 20 runs.** That is Owlery's
   session of 2026-12-19, which wrote 34 verdicts, 13 withheld, with 1
   ground of the first kind, 12 of the second and 9 of the third. 369.4 of
   its 447.4 minutes of shell calls were calls that sleep or poll, 198.1 of
   them on a process or the gate. The inspector's share of the session's
   tokens was 11.8 % of output, 14.9 % of cache write and 10.9 % of cache
   read, against the crafter's 39 to 47 % and the proofer's 16 to 22 %.

## Method

- **Verdicts.** Every version of a work item's `inspection.md` in each
  repository's history, on every ref, read with `git log --all
  --diff-filter=AMR` and `git show`. A verdict block counts once, at the
  first commit that holds it, and only where that commit is on or after the
  bound. `probe.py <AgenticSeal clone> <Owlery clone>` writes
  `verdicts.tsv` and prints counts 1 and 2.
- **Kinds.** Each `withheld` reason was split into its grounds and each
  ground sorted by hand into one of three kinds in `kinds.tsv`: (a) a defect
  of the code or its tests that no round record of the work item named
  before the verdict; (b) a record or a step of the process; (c) the broad
  gate or its timing. The probe refuses a reason with no sort and a sort
  with no reason.
- **Cost.** `agentic cost` over the transcripts of the one run that has
  them, and the session's spawns read from its transcript.

## Results

| | AgenticSeal | Owlery | Both |
|---|---|---|---|
| Work items with a verdict | 21 | 88 | 109 |
| Verdicts | 32 | 156 | 188 |
| `cleared` | 23 | 104 | 127 |
| `withheld` | 9 | 52 | 61 |
| Grounds of the withholds | 12 | 76 | 88 |
| (a) a defect no round named | 2 | 7 | 9 |
| (b) a record or a step | 7 | 55 | 62 |
| (c) the gate or its timing | 3 | 14 | 17 |

## What it did not establish

- **The cost of the step in this repository and in Owlery before
  2026-12-19.** No transcript of those runs stands on disk, and the cost
  comments on the pull requests do not name the agent that spent it.
- **Whether a later party would have caught the 9.** The pull request's
  checks, a person's review and the next release's runs were not read, so
  "would have merged" means merged past every party of the run.
- **The sort is one reader's.** Splitting a reason into grounds and naming
  its kind are judgments, and "no round named it" was read against the
  round records alone.
- **Whether the 62 grounds of the second kind bought anything.** A withhold
  on a record costs a repair and an inspection, and no reading here says
  what a merged record of that kind would have cost its reader.
- **What the owner decides.** #2033 leaves the step's change to the owner,
  on this reading.
