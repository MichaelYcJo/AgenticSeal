# Design: a long crafter hands over at a commit (#2114)

The tree as read at `23f3c6bc7`.

## Scope

The work ends at the measure the issue asks for first. The measure gives a threshold of 250,000 tokens, and at that threshold a hand-back at the next commit would have saved 2.9 % of the crafters' context summed and cost 1.2 % more in priced tokens (E6 below). The hook, the hand-back's list and the orchestrator's step are not built on that result, by the first row of `frame/plan.md` *Alternatives considered*. Q1 of `frame/questions.md` puts that choice to the owner.

In:

1. **The measure is kept where the repository keeps what it measured.** `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md` holds it in the form `docs/experiments/README.md` gives, and `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py` holds the probe. The probe is the framer's script `test_tmp_final.py`, whose path the handoff names. It already takes the transcripts' directory, the oldest modification time it reads and the work items' directory names as arguments. The build changes it only as far as the tree's checks and rows S2 to S5 ask. The document states E1 to E10 below with the figures its own run of the probe prints, the command line of that run, the method M1 to M5 below, the list *Not established* below, and that the issue's *Asked* 1 and 2 were answered as measured and not built, with the ground this section opens with.
2. **The posting of the threshold on the issue is the orchestrator's.** The issue's *Done when* 1 asks for the threshold and its measure on #2114. An agent posts nothing, so the build does not post. The orchestrator posts from the document of item 1, or leaves the posting for the person as `docs/running/the-run.md` *The run* has it leave an act that leaves the machine.

What the measure established on 2026-12-22, over the 25 agents of the six work items #2095, #2076, #2090, #2038, #2097 and #2101, eight of them crafters on `claude-sonnet-5-6` under harness 2.1.354:

- **E1.** The 25 agents made 1,797 model calls and their context summed to 290,127,361 tokens. The eight crafters made 446 of the calls and 80,409,879 of the tokens, 27.7 %.
- **E2.** A crafter's first call held 28,909 to 29,826 tokens and its tenth held 96,717 to 162,718, with a median of 133,637. Four crafters made an `Edit` or `Write` call before their first commit, at their 10th to 15th call. They held 101,864 to 140,556 tokens at that call and had summed 653,271 to 1,195,819 before it. Their median is the simulation's median start: 136,629 tokens of context, 958,378 summed and 297,682 priced. The lowest start is 101,864, 653,271 and 207,996. The other four crafters made no `Edit` or `Write` call before their first commit, so the probe reads no first edit for them; how they changed files the probe does not read. A commit is a `git commit` behind optional git options in a command that runs no `git init`, as the document's *Method* states.
- **E3.** The largest context of a crafter ran from 174,097 to 363,584 tokens. Calls above 200,000 tokens held 49.2 % of the crafters' context summed and six crafters made such calls. Calls above 250,000 held 31.8 % from four crafters, and calls above 300,000 held 17.7 % from three.
- **E4.** The harness compacted the two crafters that reached 363,584 and 361,033 tokens. Each went on at 83,562 and 89,917 tokens, and the first call after wrote 74,836 and 81,191 tokens to the cache. No other crafter was compacted.
- **E5.** Seven crafters made their first commit at their 12th to 34th call, at a context of 106,824 to 245,557 tokens. The crafter of #2038's phase 1, the one the issue's title names, made its first commit at its 78th call, after the harness had compacted it at its 68th. A hand-back at the next commit would not have reached that crafter before the compaction.
- **E6.** A hand-back at the next commit, which falls at a call after the notice, simulated on the median start saves 2.23 M at 225,000 and 2.36 M at 250,000 tokens of context summed, 2.8 % and 2.9 % of the crafters' and 0.8 % of the run's, so it saves most at 250,000. In priced tokens it loses 0.58 M and 0.17 M, 4.0 % and 1.2 %. On the lowest start it saves 5.41 M and 4.15 M and gains 0.11 M and 0.13 M priced. Two crafters hand over at 250,000.
- **E7.** A hand-back two calls after the notice, which commits work in progress, saves 5.40 M at 225,000 and 5.09 M at 250,000 on the median start, 6.7 % and 6.3 % of the crafters' context summed, and loses 0.87 M and 0.30 M priced, 6.0 % and 2.1 %. On the lowest start it saves 9.60 M and 8.81 M and gains 0.10 M and 0.31 M priced, 0.7 % and 2.1 %.
- **E8.** The crafters' 14.55 M priced tokens are 53 % cache read, 29 % cache write and 18 % output. A fresh crafter writes its start to the cache again, which is why a saving in context summed turns into a loss in priced tokens.
- **E9.** The threshold of the measure is 250,000 tokens. On the median start the saving in context summed under the hand-back at the next commit peaks at 250,000 and under the hand-back two calls after the notice at 225,000, and the priced loss under the hand-back at the next commit is smallest at 250,000, while under the hand-back two calls after the notice it is smaller at 275,000, 0.19 M against 0.30 M. On the lowest start the saving under the hand-back two calls after the notice keeps growing down to 175,000, and under the hand-back at the next commit it is 5.41 M at 225,000, 5.26 M at 200,000 and 7.22 M at 175,000; the priced results at each threshold are the document's *Results*. On the median start a threshold under 200,000 has a crafter hand over again soon after a fresh start, which holds 136,629 tokens at its first edit.
- **E10.** A hook can put a notice in front of a subagent. The context that the plugin's `PostToolUse` hook `hooks/edit-leaves-copies.py` returned stands three times in two framers' transcripts, under harness 2.1.353 and 2.1.354, as a system reminder between the tool's result and the next model call.

The method the document states:

- **M1.** A model call is counted once for each `message.id`, and its context is its input, cache-write and cache-read tokens together.
- **M2.** Priced tokens weigh a call's tokens against an input token: input 1, cache write 1.25, cache read 0.1, output 5.
- **M3.** The simulation gives the notice at the first call whose simulated context is above the threshold. The hand-back falls at the first later call that holds a `git commit` while the context is still above the threshold, or, in the second pair of tables, two calls after the notice. No hand-back falls at a crafter's last call.
- **M4.** The fresh crafter adds the start's context summed and priced tokens once. Each later call holds the start's context plus what the run's context grew since the hand-back, and never less than the smaller of the start and the run's own context. The priced saving is the context shed, at the weight of a cache read.
- **M5.** At a compaction of the run the simulated crafter follows the run's context again and the notice is withdrawn, which favours the handover.

*Not established*, which the document lists under the README's last section:

- What a fresh crafter that takes over in the middle of a phase holds at its first edit. The simulation takes the start of a phase's crafter, from four crafters.
- What the handover costs the orchestrator, which reads one more hand-back and writes one more spawn, and what the fresh crafter loses of what the first one knew.
- How the owner's plan prices a cache read. M2's weights are the public price ratios.
- Whether a hook's payload inside a subagent names that subagent's transcript, and whether the transcript holds the last call's usage when a `PostToolUse` hook runs. E10 shows only that the notice arrives.
- Whether the figures hold for other work items. The sample is eight crafters of one repository.

Out:

- **The hook, the hand-back's list of reads and the orchestrator's step that starts a fresh crafter**, the issue's *Asked* 1 and 2 and *Done when* 2. No file under `hooks/`, no change to `hooks/hooks.json`, `agents/crafter.md` or `skills/code-review/orchestration.md`. The first row of `frame/plan.md` *Alternatives considered* holds the reason.
- **The issue's *Done when* 3.** It reads the crafters' context after a release that carries the handover. With no handover built there is no effect to read, and E1 to E5 stay as the figures a later reading compares with.
- **The size of a phase.** The issue's *Asked* 3 keeps the frame's cut as it is.
- **The context of framers, proofers and inspectors.** The issue names the crafter.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the measure | The document of *Scope* item 1 holds the sections `docs/experiments/README.md` names, in its order, and states E1 to E10, M1 to M5, the list *Not established* and the answer to the issue's *Asked* 1 and 2. The probe run from its place in the tree over the transcripts of the measure prints the totals of E1 | a case that reads the document in the tree for the README's sections; the build's run of the probe |
| S2 a call is counted once | Given a transcript whose model call stands on several lines with one `message.id`, the probe counts one call and takes its context as M1 states. A line that is no JSON is passed over | a case through the probe's command line over a transcript the case writes |
| S3 the hand-back falls where M3 and M5 say | Given a crafter's transcript whose context passes a threshold and that then commits with calls left, the table of the hand-back at the next commit counts one handover at that threshold. Given one whose first commit comes after a compaction brought its context under the threshold, it counts none | a case through the probe's command line over transcripts the case writes |
| S4 no transcript, or no argument | Given a directory where no transcript names one of the work items, or a command line without the arguments, the probe says which, prints no table and ends non-zero | a case through the probe's command line |
| S5 the probe names no machine | The probe's source holds no absolute path of one machine, and reads no transcript but under the directory it was given | a case over the probe's source |

## User flow

The work changes no flow a user follows: it adds a dated experiment document and its probe.

## Data & interfaces

The work has no handover: one phase builds it, and no program reads what it writes.

## Rule changes

The work changes no rule.

## Removes

The work removes no unit, sentence or case of the tree.

Framed 2026-12-22 by framer, before the build.
