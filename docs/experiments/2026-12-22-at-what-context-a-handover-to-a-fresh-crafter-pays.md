# At what context does it pay to hand a long crafter's phase to a fresh one?

Measured on 2026-12-22 for #2114, over the subagents of the six work items of
issues #2095, #2076, #2090, #2038, #2097 and #2101: 25 agents, eight of them
crafters on `claude-sonnet-5-6` under harness 2.1.354. The probe stands in
`2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py`.

## Question

A crafter that keeps one phase to its close pays for its whole history at
every later call. From what size of context would it be cheaper to stop at a
commit and let a new crafter, which starts empty, carry on? The answer turns
on what a new crafter's start costs against what a handover sheds over the
calls left, and both are numbers of real transcripts that no reading of the
agent definitions holds.

## What it established

1. **The crafters are a little over a quarter of the context.** The 25 agents
   made 1,797 model calls and summed 290,127,361 tokens of context. The eight
   crafters made 446 of the calls and summed 80,409,879 tokens, 27.7 %.
2. **A crafter is dear from its first edit.** Its first call held 28,909 to
   29,826 tokens and its tenth 96,717 to 162,718, median 133,637. In four
   crafters an `Edit` or `Write` call came before the first commit, at the
   10th to 15th call: they held 101,864 to 140,556 tokens then and had summed
   653,271 to 1,195,819 before it. The medians of the four, taken figure by
   figure, are the start the simulation takes: 136,629 tokens of context,
   958,378 summed and 297,682 priced. The lowest start is 101,864, 653,271 and
   207,996. The other four show no such call before their first commit, so the
   probe reads no first edit for them.
3. **Much of a crafter's cost is in calls with a long history.** The largest
   context of a crafter ran from 174,097 to 363,584 tokens. Calls above
   200,000 held 49.2 % of the crafters' context summed, from six crafters;
   above 250,000, 31.8 % from four; above 300,000, 17.7 % from three.
4. **The harness already cuts a history that grows too long.** It compacted the
   two crafters that reached 363,584 and 361,033 tokens. They went on at
   83,562 and 89,917 tokens, and the first call after wrote 74,836 and 81,191
   tokens to the cache. It compacted no other crafter.
5. **A commit can come later than the growth.** Seven crafters made their first
   commit at their 12th to 34th call, at 106,824 to 245,557 tokens. The
   crafter of #2038's phase 1, which the issue's title names, made its first
   commit at its 78th call, after the compaction at its 68th, so a hand-back at
   the next commit would not have reached it before the harness did.
6. **Handing back at the next commit saves little and costs money.** On the
   median start it saves most at 250,000 tokens: 2.36 M tokens of context
   summed, 2.9 % of the crafters' and 0.8 % of the run's, against 2.23 M at
   225,000. The priced tokens grow by 0.17 M, 1.2 %, at 250,000 and by 0.58 M,
   4.0 %, at 225,000. On the lowest start it saves 5.41 M at 225,000 and 4.15 M
   at 250,000 and also 0.11 M and 0.13 M priced. At 250,000 two crafters hand
   over.
7. **Handing back two calls after a notice, with unfinished work committed,
   saves more context and still costs money.** On the median start it saves
   5.40 M at 225,000 and 5.09 M at 250,000, 6.7 % and 6.3 % of the crafters'
   context summed, and loses 0.87 M and 0.30 M priced, 6.0 % and 2.1 %. On the
   lowest start it saves 9.60 M and 8.81 M and gains 0.10 M and 0.31 M priced,
   0.7 % and 2.1 %.
8. **A new start is written to the cache again.** The crafters' 14.55 M priced
   tokens are 53 % cache read, 29 % cache write and 18 % output. A saving in
   context summed is mostly a saving of cache reads, the cheapest kind, and the
   fresh crafter's start is paid as writes and output, which is why the sign
   turns.
9. **The threshold is 250,000 tokens.** On the median start, with the
   hand-back at the next commit, the context summed saved peaks there and the
   priced loss is smallest there. With the hand-back two calls after the notice
   the saving peaks at 225,000, and the priced loss at 250,000 is smaller than
   at 225,000. On the lowest start the priced result turns into a loss under
   225,000; its saving in context summed keeps growing down to 175,000 with the
   hand-back two calls after the notice, and with the hand-back at the next
   commit it reads 5.41 M at 225,000, 5.26 M at 200,000 and 7.22 M at 175,000.
   On the median start a threshold under 200,000 would have the new crafter
   hand over again soon, since it holds 136,629 tokens at its first edit.
10. **A hook can reach a subagent.** The context that the plugin's
    `PostToolUse` hook `hooks/edit-leaves-copies.py` returned stands three
    times in two framers' transcripts, under harness 2.1.353 and 2.1.354, as a
    system reminder between the tool's result and the next model call. This was
    read in the transcripts and is no output of the probe.

**The issue's first two asks are answered as measured and not built.** The
threshold above is the number the issue asked for. A hook, a list in the
hand-back and a step of the orchestrator that starts a fresh crafter are not
built on it: at 250,000 tokens the hand-back the issue asks saves 2.9 % of the
crafters' context summed and costs 1.2 % more in priced tokens, and it does not
reach the crafter the title names. Whether to build it anyway was put to the
owner, and the work ends at this measure by the default of that question.

## Method

The probe was run at the top of the clone, with this command line:

```
python3 -I docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py <transcripts> 1797893000 \
  1797893126-sentences-are-read-against-the-code 1797893127-a-fenced-heading-ends-no-section \
  1797893128-unverified-rows-are-blocks 1797893129-the-parity-set-goes \
  1797904837-the-deferred-last-phase-names-its-writer 1797904838-a-status-cell-keeps-the-tables-cells
```

Put for `<transcripts>` this project's session directory, which Claude Code
keeps under `~/.claude/projects/`. The number after it is the oldest file
modification time the probe takes, in epoch seconds. A transcript is taken where the `.meta.json` beside it
names an `agentic:` agent and the first 600 characters of its first prompt hold
a work item's directory name after its number; of a transcript that stands
under two sessions, the largest is read. The probe writes nothing, so nothing
needs restoring. It ends 2 where an argument is missing or the time is no
number, and 1 where a work item has no transcript or no crafter is found.

- **One call per message.** Claude Code writes one line for each content block
  and each repeats the usage, so a call is counted once for each `message.id`.
  Its context is its input, cache-write and cache-read tokens together.
- **Priced tokens** weigh each kind against an input token: input 1, cache write
  1.25, cache read 0.1, output 5.
- **The notice and the hand-back.** The simulation gives the notice at the first
  call whose simulated context is above the threshold. The hand-back falls at
  the first later call that holds a commit while the context is still above the
  threshold, or, in the second pair of tables, two calls after the notice. No
  hand-back falls at a crafter's last call. A call holds a commit where one of
  its shell commands runs `git commit`, with or without options before
  `commit`, and the same command runs no `git init`, as a probe's repository is
  made.
- **The fresh crafter** adds the start's context summed and priced tokens once.
  Each later call holds the start's context plus what the run's context grew
  since the hand-back, and never less than the smaller of the start and the
  run's own context. The priced saving is the context shed, at the weight of a
  cache read.
- **At a compaction** of the run the simulated crafter follows the run's context
  again and the notice is withdrawn, which favours the handover.

## Results

### Where the context lies

| Above, thousands of tokens | Agents past it | Their calls above | Share of all context | Crafters past it | Their calls above | Share of theirs |
|---|---|---|---|---|---|---|
| 150 | 23 | 937 | 70.5 % | 8 | 283 | 78.6 % |
| 200 | 14 | 495 | 44.0 % | 6 | 147 | 49.2 % |
| 250 | 10 | 261 | 26.1 % | 4 | 84 | 31.8 % |
| 300 | 6 | 97 | 10.9 % | 3 | 42 | 17.7 % |

### The simulation, by threshold

Each cell is the context summed saved, then the priced tokens saved. A minus is
a loss.

| Threshold, thousands | Next commit, median start | Next commit, lowest start | Two calls after the notice, median start | Two calls after the notice, lowest start |
|---|---|---|---|---|
| 175 | +1.24 M, -1.49 M | +7.22 M, -0.28 M | +1.36 M, -3.30 M | +13.62 M, -0.49 M |
| 200 | +1.05 M, -1.11 M | +5.26 M, -0.19 M | +2.99 M, -1.92 M | +11.18 M, -0.17 M |
| 225 | +2.23 M, -0.58 M | +5.41 M, +0.11 M | +5.40 M, -0.87 M | +9.60 M, +0.10 M |
| 250 | +2.36 M, -0.17 M | +4.15 M, +0.13 M | +5.09 M, -0.30 M | +8.81 M, +0.31 M |
| 275 | -0.09 M, -0.41 M | +0.87 M, -0.20 M | +4.14 M, -0.19 M | +6.62 M, +0.23 M |
| 300 | -0.09 M, -0.21 M | +0.36 M, -0.11 M | +3.24 M, -0.28 M | +5.30 M, +0.10 M |
| 325 | -0.09 M, -0.21 M | +0.36 M, -0.11 M | +1.84 M, -0.42 M | +3.59 M, -0.07 M |

No simulated hand-back at the next commit brought the crafters' largest context
under the 364,000 tokens the run reached.

## What it did not establish

- **What a crafter taking over mid-phase holds at its first edit.** The
  simulation takes the start of a crafter that began a phase, from three.
- **What the handover costs beyond tokens of the crafters.** The orchestrator
  reads one more hand-back and writes one more spawn, and the new crafter loses
  what the first one knew.
- **How the owner's plan prices a cache read.** The weights above are the public
  price ratios.
- **The hook's payload.** Whether a payload inside a subagent names that
  subagent's transcript, and whether that transcript holds the last call's usage
  when a `PostToolUse` hook runs, were not observed. Item 10 shows only that the
  notice arrives.
- **Which repository a commit is in.** A `git commit` counts whatever
  repository it writes, unless the same command runs `git init`. Two calls of
  one crafter commit in a clone under its scratch directory and count. Its
  largest context is 208,200 tokens, so they can be hand-back points only at
  thresholds of 200,000 and under.
- **Other work items.** The sample is eight crafters of one repository, and the
  figures move if those transcripts do.
