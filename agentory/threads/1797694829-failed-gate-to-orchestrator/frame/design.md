# Design: a failed broad gate reaches the orchestrator, not an inspection (#2041)

## Grounding

The tree as read at `4512b5580`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No inspection without the broad run* | The inspector clears only a tree with a broad run recorded at HEAD, and step 5 of `agents/inspector.md` holds that by reading `trail/gate.md`. The work leaves that reading in place, and keeps its `no broad run at HEAD` verdict for a spawn no gate ran beside (H3), so no `cleared` is written without a run at the audited commit and the row stays as it reads. *Scope*, out |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process* | Verification serves the value "by buying time and stability", so a tail's minutes are a cost the core names. The same section has the session wait on a script's exit code. The order is chosen on both: the orchestrator answers the gate's exit code, and the tail keeps its overlap. `frame/plan.md` *Alternatives considered*, the first and second rows |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A mechanism stays only while its catches outweigh its cost, and a change removes in the same commit what stood on the old fact. `## Removes` names what goes, the plan's *Alternatives considered* weighs the inspector's wait on what it caught and costs, and the plan has one phase |
| `skills/verify/orchestration.md` *The broad gate* | The gate exits 0 and appends a run block on a run that passed and on a run that failed only in files the base fails, that read `failing in one run of two`, or that the orchestrator named by hand. On every other failed run it exits 1 and appends no run block. H1 and H2 stand on this (G8) |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the paragraph opening **A suite's command runs to its exit code in one call.** | A run longer than one call goes in the background with a PID file and an exit-code file, and the party that started it waits on them. The orchestrator reads the gate's exit code from `gate.exit`, and H2 stands on that file. *Scope*, out |
| `docs/forms/the-inspection.md` *The inspection* | It says the inspector is spawned beside the broad run, waits for it and reads its record. It does not say what follows a run that records nothing. `## Rule changes` adds that. `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator* states the start and the wait, which stay, and names no verdict |
| `skills/implement/SKILL.md` *Document layout* | `docs/` is the policy root. This work's subject is the text of skills and of an agent definition, so the build writes the operations of `## Rule changes` into `docs/` in this work item's own pull request |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The work changes what the party that reads the gate's record does after a failed run, so `## Removes` names what goes with what it caught, and `frame/plan.md` *Operational impact* names the failure direction, the prompt budget and the platforms not tested |

**G1. What produces the symptom (read).** The text of the plugin, in this repository. `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* has the orchestrator start the gate in the background and spawn the inspector at the same commit, and its paragraph opening **On the broad run's exit 1 spawn nothing more.** has the inspector that was spawned beside the failed run return `withheld reason: no broad run at HEAD`. Step 5 of `agents/inspector.md` *Order of work* gives that verdict to a record with no run block at the audited commit. A gate that exits 1 appends no run block (G8), so each failed gate ends in that verdict. The issue asks to change this text, so the work changes the producer, as the issue asks.

**G2. Asked 2: which of the reads of `trail/gate.md` before the gate wrote it predate the wait on the gate's PID (executed).** `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/kinds.tsv` sorts four grounds as `no-run-at-head`. The wait entered `agents/inspector.md` in `ecdc82ad7` (pull request #1995, committed 2026-12-15 13:57 +0900), and `v0.60.1` is the first tag that holds it. Each verdict below was read with `git log --all --diff-filter=AMR -- '<item>/inspection.md'` and `git show <commit>:<item>/inspection.md`, in this repository and in a clone of Owlery.

| Verdict of `kinds.tsv` | What the verdict says, and when | Before the wait |
|---|---|---|
| this repository, `1797303091` | "`trail/gate.md` did not exist when step 5 read it". The work item's squash, `a64479f1b`, is dated 2026-12-15 12:42 +0900 | yes: counted closed |
| this repository, `1797303095` | "`trail/gate.md` did not exist when step 5 read it". The work item's squash, `709147d90`, is dated 2026-12-15 13:10 +0900 | yes: counted closed |
| this repository, `1797320445` | "`trail/gate.md` of the work item is absent after the gate's run PID 22244 ended". Its `inspection.md` row says `kill -0 22244` failed before the read. The squash, `6defa8c41`, is dated 2026-12-16 09:35 +0900. `kinds.tsv` notes that the gate had failed on `docs/README.md` | no. The inspector waited, and the gate had failed |
| Owlery, `1797643238` | "after the orchestrator's broad run ended, `trail/gate.md` stands neither in the work item's directory nor at any commit". Its row says the run's end was waited on, and then 575 seconds more. The verdict's commit is dated 2026-12-19 16:28 +0900 | no. The inspector waited, and the run had ended with no record |

Neither of the two later verdicts is an early read. What let each happen is G1: a gate's run that ends without a run block still reaches the inspector spawned beside it. Both belong to the class Asked 1 names, and *Scope* items 1 and 2 close it.

**G3. How many verdicts restate a gate that ended with no run block (read).** `kinds.tsv` holds 9 grounds sorted `gate-failed` and the two later grounds of G2. They stand in 10 work items of the 109 the reading counts: `1797320445` in this repository, and in Owlery `1797310251`, `1797483327`, `1797602918`, `1797602919`, `1797602923`, `1797602924`, `1797643238`, `1797643241` and `1797646415`. Seven of those verdicts were written in the Owlery session of 2026-12-19, which wrote 34 verdicts over 20 inspector runs (`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md` *What it established*, item 5).

**G4. Asked 3: what the inspector's wait on the gate cost in that session (executed).** `<transcripts>` is the directory of that session's subagent transcripts on the measuring machine, and `<scratch>` the framer's scratch directory for this work item. `python3 -I <scratch>/test_tmp_inspector_wait.py <transcripts>` read the 20 transcripts whose `meta.json` names `agentic:inspector`.

- A shell call counts as a wait on the gate where it ran 20 seconds or more and names `kill -0` or one of the gate's scratch files. 71 such calls took 187.9 minutes. The issue's 198.1 minutes is the reading's own sort of "a process or the gate", made with `agentic cost`. The other sleeping calls took 170.6 minutes here, against the reading's 171.3.
- The model turns that issued those 71 calls took 10,861,973 cache-read tokens of the 20 runs' 180,227,419 (6.0 %), 47,702 cache-write tokens of 5,430,253 (0.9 %) and 22,975 output tokens of 870,321 (2.6 %). The 20 runs took 1,361 turns.
- One inspector run averaged 9.0 million cache-read tokens, 271,513 cache-write tokens and 43,516 output tokens. The reading gives 635.4 minutes over the 20 runs, 31.8 a run.

So the wait is 6 % of the inspector's cache-read tokens, 543,099 a run on average. The gate runs for those minutes whoever waits, and what the wait buys is the overlap of G5.

**G5. Asked 3: what a spawn after the gate's end costs in wall time (executed and read).** Beside the gate, a tail lasts as long as the longer of the gate's run and the audit. After the gate, it lasts their sum. The difference is the shorter of the two.

- Read: the frame of #1983 at `v0.60.1`, `agentory/threads/1797303089-the-inspector-withholds-before-the-gate-ends/frame/design.md` G1 and its `frame/plan.md` *Alternatives considered*, second row. In the three Owlery tails it timed, the gate ended first, and a spawn after the gate would have added the gate's whole run: 13.2, 5.9 and 5.7 minutes. In this repository, four tails of milestone `release: 0.60.0` that ran the inspector after the gate took 9.6 to 12.8 minutes from the audited commit to the commit of both records.
- Executed: `python3 -I <scratch>/test_tmp_gate_overlap.py <transcript>`, `<transcript>` being the main transcript of the session of G4. It paired 5 inspector spawns with the command that started their gate; the session's other 16 inspector prompts had no such command within 10 minutes before them. For those 5, the audit's minutes outside the wait were 15.6 to 83.4, and a spawn after the gate would have added 13.1, 17.3, 33.9, 35.8 and 82.4 minutes. That session ran the gates of several work items at once, and the gates took 16.3 to 94.3 minutes.

**G6. The places that state what follows a failed gate beside the inspector (executed).** `git grep -n -I -F "no broad run at HEAD" -- . ':!agentory/threads' ':!docs/experiments'` and `git grep -n -I -E "gate\.pid|gate\.exit|gate's PID|names no PID|kill -0|spawn nothing more|start together" -- . ':!agentory/threads' ':!docs/experiments'`, both at `4512b5580`. Outside `tests/`, the lines stand in `agents/inspector.md` and in `skills/code-review/gate-to-pull-request.md`, in the places *Scope* items 1 and 2 name. In `tests/` they stand in `tests/behaviour/test_the_inspector_inspects.py` and `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`. No document of the policy root holds the verdict's words. The search is a sample under contract rule 12: it finds the spellings it names. These places hold as they stand:

- The statements that the gate and the inspector start together and that the inspector waits on the gate's PID, in `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md`, `skills/implement/orchestration.md`, `skills/verify/orchestration.md`, the documents of the policy root and the scripts' texts: the start and the wait stay.
- `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after*: it reads a `no broad run at HEAD` block that stands in `inspection.md`, which H3 and an earlier release's inspector still write.
- `skills/verify/orchestration.md` *The broad gate*: what the orchestrator does at each word beside a failing file names no verdict.

**G7. Step 5 gives one verdict to every record with no run block, whoever started the run (read).** `agents/inspector.md` *Order of work*, step 5, the bullet opening **Absent, a commit that does not resolve**: "A file that holds no run block at the audited commit, as after a run that failed and was recorded over no file the base fails, after a run that was stopped, or where your prompt named no PID, is such a record." The step tells a gate that ran beside the spawn from none by whether the prompt names a PID, and writes to `inspection.md` only after the read. So an inspector that hands back at that point has written nothing.

**G8. The gate's exit code says whether a run block was appended (read).** `skills/verify/orchestration.md` *The broad gate* and the docstring of `skills/verify/scripts/broad_gate.py`: exit 0 on a run that passed and on a failed run the gate records, each of which appends a run block; exit 1 on any other failed run, which appends none; exit 2 where nothing ran.

**G9. A re-run after `no broad run at HEAD` keeps the first audit (read).** `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after*: a `no broad run at HEAD` reason stands on the audit whose rows the file holds, and the next run reads that block's reasons and the commits since. The frame of #1925 at `v0.59.0`, `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/frame/plan.md` *Alternatives considered*, chose the side-by-side start on that premise: "a failed gate costs the reading of the repair's diff and not a second whole audit". An inspector that is stopped, or that hands back with no verdict, leaves no block, so the spawn after it audits whole.

**G10. The checks that read the whole tree (read).** The `Fast checks` and `Broad gate` keys of `agentory/config.json`: `ruff`, `agentic layout --check tests`, `agentic rules --check` and the suite. `Document token ceiling` reads 25,000. `agents/inspector.md` is 30,582 bytes and `skills/code-review/gate-to-pull-request.md` 30,845 bytes at this commit (`wc -c`, executed), about 7,700 tokens each at four bytes a token, and the work changes a few sentences of each.

**G11. Structural assumptions (read, except where labelled).**

- `agentic pr-body` copies `frame/plan.md` *Operational impact* whole into the pull request body, above the fold: `skills/code-review/gate-to-pull-request.md`, the paragraph opening **The orchestrator writes the pull request body once `inspection.md` reading `cleared` is committed**. A8 stands on it.
- In this repository an agent is spawned from the installed plugin's copy, the last release's (`CLAUDE.md` *The core*). The promise's run on the real path therefore needs a session whose plugin directory is a clone of the branch, which is the orchestrator's to start.

**G12. What each order costs a work item (computed from G3 to G5).** Each is set against the order as it stands.

| Order | Minutes of the tail, each work item | Tokens of the inspector, each work item |
|---|---|---|
| Side by side, no verdict on a failed gate (`frame/plan.md` *Alternatives considered*, first row) | none added: the spawn after a repair runs beside the gate's next run | at most a whole audit on 10 work items of 109: about 0.83 million cache-read, 24,900 cache-write and 4,000 output tokens on average, less the narrow re-run it replaces, which was not measured |
| The gate first (the same table, second row) | the shorter of the gate's run and the audit on every tail: 5.7 to 13.2 minutes in the tails #1983 timed (G5) | 543,099 cache-read tokens fewer, the wait of G4, and no inspection on a failed gate |

**Not shown.** Whether the inspector's re-runs, made while the suite runs, cause gate failures or `failing in one run of two` lines. The frame of #1925 named that load as "the risk no read settles". No probe of a subagent can run two tails to compare. It is `unverified`, and `frame/questions.md` Q1 names who answers it.

## Scope

In:

1. **What the orchestrator does where the gate beside the inspector records no run**, in `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **On the broad run's exit 1 spawn nothing more.** and each other sentence of the section that expects a verdict from the inspector spawned beside such a run. The orchestrator acts on the gate's exit code as H2 states: it stops the inspector's spawn where the spawn still runs, expects no verdict block for that run and commits none, answers the failure as the section and `skills/verify/orchestration.md` *The broad gate* already state for each word beside a failing file, and takes the order again from the preflight, with the gate and a new spawn side by side (A1, A2). The start of the gate and the spawn, the PID in the prompt, and the answer to a `no broad run at HEAD` verdict that stands in `inspection.md` stay (A4, A5).
2. **What the inspector does where the gate beside it records no run**, in `agents/inspector.md` *Order of work*, step 5: the bullet opening **Absent, a commit that does not resolve**, and the sentences of the step it stands on. Where the prompt named the gate's PID, the PID has ended and the record holds no run block that the bullet opening **At the audited commit** accepts, the inspector writes nothing and hands back as H1 states. Where the prompt named no PID, the step keeps the verdict of H3.
3. **The cases.** Each case that pins a sentence items 1 and 2 change is rewritten to the new sentence, and `## Removes` names each case that loses an assertion. New cases read the files in the tree and hold A1, A2 and A4.

Out:

- **The side-by-side start and the inspector's wait on the gate's PID.** Both stay, and `frame/plan.md` *Operational impact* says why, with what the wait costs.
- **The inspector's other steps and rules**, *The inspection covers HEAD, and a re-run audits what came after* among them. #2043 rewrites the definition after this item and #2042 merge.
- **The four grounds sorted `one-of-two`.** Whether the diff reaches a file the gate read `failing in one run of two` is a judgment of meaning, `skills/verify/one-run-of-two.md` gives it to the inspector, and the gate's exit code does not answer it.
- **The core's row *No inspection without the broad run*** and the broad gate arm of `chain_check.py`. Both hold as they read.
- **What `agentic gate` does**, the files `gate.pid`, `gate.exit` and `gate.log`, and the commit of `trail/gate.md` with `inspection.md`.
- **The inspector's 170.6 minutes of sleeping calls that are not on the gate** (G4). They wait on its own re-runs, which the issue does not ask about.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A gate fails while the inspector audits | Given the gate and the inspector started at one commit. When `gate.exit` holds a number other than 0 and the spawn still runs. Then the orchestrator stops the spawn, `inspection.md` gains no verdict block, and the orchestrator answers the failure and takes the order again from the preflight | a case that reads `skills/code-review/gate-to-pull-request.md` in the tree; and the run on the real path of `frame/plan.md` *Phases*, phase 1 |
| A2. A gate fails once the inspector waits on it | Given the same, and the inspector already at step 5. When the PID ends and the record holds no run block at the audited commit. Then the inspector writes nothing to `inspection.md`, queues no stamp and hands back as H1 states, whether or not the stop reaches it first | a case that reads step 5 of `agents/inspector.md` in the tree; and the same run on the real path |
| A3. A gate that never reports | When the gate's process is gone with no `gate.exit`, as after a kill, or `gate.exit` holds 2. Then the orchestrator acts as in A1. A session that resumes and finds neither a verdict block nor a run block at HEAD takes the order from the preflight | a case that reads `skills/code-review/gate-to-pull-request.md` in the tree |
| A4. An inspector no gate ran beside | Given a spawn whose prompt names no PID, where `trail/gate.md` holds no run block at the audited commit. Then the inspector writes the verdict of H3 with the audit's rows standing, as today | the existing assertions on that verdict in `tests/behaviour/test_the_inspector_inspects.py`, kept |
| A5. An inspector of an earlier release | Given an inspector that writes `withheld reason: no broad run at HEAD` beside a failed gate, as the installed release's does. Then the orchestrator commits the block and answers it as the section states today, and the next inspector reads it as *The inspection covers HEAD, and a re-run audits what came after* states | read: the sentences of *Scope* item 1 that stay; the existing cases on the re-run rule, unchanged |
| A6. A gate records its run and the inspector returns no verdict | Given `gate.exit` holds 0 and a hand-back of H1, as where the inspector opened another path than the one the gate wrote. Then the orchestrator spawns the inspector again, naming no PID, and H3 answers a record that is still absent | a case that reads `skills/code-review/gate-to-pull-request.md` in the tree |
| A7. Two work items in one session | Given two work items whose tails overlap. Then each orchestrator's act is on its own work item's `gate.exit` and its own inspector's spawn | read: the paths of H2 stand under `<scratchpad>/<work-item-id>/`, as today |
| A8. The pull request body states the wait's cost | Then the body holds, above the fold, what the wait costs, why it stays, and what a failed gate costs before and after | `agentic pr-body <item> --records` on the working tree exits 0 and its output holds the text of `frame/plan.md` *Operational impact* |

## User flow

The work changes no flow a user follows: it changes what the orchestrator and the inspector do after a failed gate inside a run, and a person types nothing new.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Where the inspector's prompt named the gate's PID, that PID has ended, and `trail/gate.md` holds no run block at the audited commit or at a commit that only paths under the work item's directory follow, the inspector writes nothing to `inspection.md`, runs no `agentic stamp`, and hands back a report that says the gate's run ended with no run recorded at the audited commit, naming that commit. It opens no file of the gate's run but `trail/gate.md`, as today | the orchestrator, in *Scope* item 1, which decides nothing on the report's words; #2043's rewrite of `agents/inspector.md` |
| H2 | The orchestrator decides on the gate's exit code alone. Where `gate.exit` holds a number other than 0, or the gate's process is gone and no `gate.exit` stands, it stops the inspector spawned beside that run where the spawn still runs, before it repairs anything, and it expects no verdict block for that run. Where `gate.exit` holds 0, it waits for the inspector's verdict as today | the orchestrator; the inspector, whose hand-back of H1 is what the orchestrator finds where the stop came late; #2043 |
| H3 | Where the prompt named no PID and `trail/gate.md` holds no run block at the audited commit, step 5 of `agents/inspector.md` still writes `Verdict: withheld reason: no broad run at HEAD`, in that spelling, after the audit and with its rows standing | the orchestrator, in the sentences of *Scope* item 1 that stay; the row *No inspection without the broad run* of `skills/core/SKILL.md`; #2043 |

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: before its verdict it waits for that run to end and reads the
    record the run writes to `trail/gate.md`, it runs nothing broad, and its order of work is
    `agents/inspector.md`'s.
  to: before its verdict it waits for that run to end and reads the
    record the run writes to `trail/gate.md`, it runs nothing broad, and its order of work is
    `agents/inspector.md`'s. Where that run ends with no run recorded at the audited commit,
    the inspector writes no verdict: the gate's exit code has told the orchestrator, which
    answers the failure and spawns the inspector again beside the next run.
    check: tests/behaviour/test_the_inspector_inspects.py

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The rule that an inspector spawned beside a failed run returns `no broad run at HEAD` and the orchestrator commits that verdict once it returns | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **On the broad run's exit 1 spawn nothing more.** | H1 and H2 replace it. The paragraph's other sentences, on what the orchestrator does at each word beside a failing file, stay |
| The rule that a record with no run block gets the verdict `no broad run at HEAD` where a gate ran beside the spawn | `agents/inspector.md` *Order of work*, step 5, the bullet opening **Absent, a commit that does not resolve** | H1 replaces it for a spawn whose prompt named a PID, and H3 keeps it for one whose prompt named none. What the rule caught there is what the gate's exit code had already told the orchestrator: the 9 grounds sorted `gate-failed` and the two later grounds of G2 |
| The assertion that step 5 gives `no broad run at HEAD` to a record with no run block "as while the gate failed or was stopped" | `tests/behaviour/test_the_inspector_inspects.py#test_step_5_reads_the_gate_record_and_runs_nothing` | The behaviour it held is that the inspector writes no `cleared` over a run that never happened. The case of *Scope* item 3 that holds A2 and A4 holds it after the change: no verdict at all beside a failed gate, and H3 with no gate beside. The case's other assertions stay |
| The assertions on the verdict of an inspector spawned beside a failed run and on its commit | `tests/behaviour/test_the_inspector_inspects.py#test_a_record_with_no_run_yet_is_read_again_after_the_gate` | The behaviour they held is that a failed gate opens no pull request and its repair is read. The case of *Scope* item 3 that holds A1 holds it: the orchestrator's stop, and the order taken again from the preflight. The assertions on the re-run rule and on the answer to H3 stay |

Framed 2026-12-20 by framer, before the build.
