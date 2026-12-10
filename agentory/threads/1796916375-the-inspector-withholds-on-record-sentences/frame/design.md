# Design: the inspector is weighed against its record, and the path after a withheld verdict is cut (#1925)

## Grounding

The tree as read at `e01f5d52e`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The inspector's step stays only while what it caught outweighs what it costs, so *The reading of Asked 1* below decides *Scope* items 1 and 2 and the `chosen` row of `frame/plan.md` on keeping the step. The same section bars a script that guesses from words, which puts a script reading a count or a commit inside a record's sentence out of scope |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | The four rows keep what they protect. The row *No fix that no round reads* already gives a repair that is small by count to the inspector, so *Scope* item 3 changes the text that sends such a repair to a round and no row. The row *No inspection without the broad run* keeps its protection under *Scope* item 5, and its `Held by` cell names step 5 of `agents/inspector.md`, where H4 places the reading |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Judgment is spent where meaning is the question** | Whether an open row of `## Not verified` may stand is a judgment and stays the inspector's. That a row stands open is a fact `agentic unverified` reads exactly, so *Scope* item 6 has the orchestrator read it before the spawn |
| `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them* | The one test of a difference in a record: whether its reader, acting on it, would build, run, merge, settle or answer wrongly. *Scope* item 1 has the inspector cite the test and apply it to the records H1 lists, which are fewer than that rule's list |
| `docs/forms/the-inspection.md` *The inspection* | States when the inspector runs, that it reads the gate's record, and that it checks the parties against each other. *Scope* items 1, 4 and 5 change the three, by `## Rule changes` |
| `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator* | States that the gate runs with nothing else running and that the inspector is spawned after its record is committed. *Scope* item 5 changes it, by `## Rule changes` |

### The reading of Asked 1

This section is written to be posted on #1925 and #1922 as it stands.

**What was read.** Every verdict the inspector, and the sealer before it was renamed, wrote into a work item's `inspection.md` or `guarantee.md`, in two repositories' git history: the plugin's own, from 2026-10-17 to 2026-12-10, and Owlery's, from 2026-11-18 to 2026-12-10. Each `withheld` reason was read whole by the framer and sorted by what the reason names. The three re-measurement runs of 2026-12-10 were read from their transcripts.

| | The plugin | Owlery | Both |
|---|---|---|---|
| Work items with a verdict | 327 | 183 | 510 |
| Verdicts | 463 | 365 | 828 |
| `withheld` verdicts | 114 | 132 | 246 |
| Work items with one or more `withheld` | 95 | 96 | 191 |

(`executed`: the probe `test_tmp_verdicts.py` in the framer's scratch directory lists each `Verdict:` line of each version of the two files that `git log --all --diff-filter=AMR -- '*guarantee.md' '*inspection.md'` names, once for each work item, target and line.)

**What the 246 withheld verdicts were about** (`read`: each reason sorted once, by its first ground where it holds several):

| Kind | The plugin | Owlery | Both | Share |
|---|---|---|---|---|
| Records: a sentence of a record that another record or the tree contradicts, with no defect outside the records | 78 | 88 | 166 | 67% |
| A promise not shown: a `seen red` or a mutation claim that does not hold, a run on the real path not taken, an issue closed with a *Done when* item unmet, a changelog fragment missing | 25 | 21 | 46 | 19% |
| Code, a test or shipped text: the reason names a defect in a file outside the work item's records | 6 | 9 | 15 | 6% |
| A party skipped: a commit or a merge's resolution no round read, a route the diff outgrew | 2 | 6 | 8 | 3% |
| A run signal: a case failing in some runs, a merge that fails a case, a broad run older than HEAD | 1 | 6 | 7 | 3% |
| A script's refusal copied as the verdict | 2 | 2 | 4 | 2% |

**What followed each withheld verdict** (`executed`: the probes `test_tmp_after.py` and `test_tmp_after_gh.py` read, for each withheld block, the paths the branch's own commits changed up to the next block's target, with `git log --first-parent --no-merges --name-only` where the clone holds both commits and GitHub's compare where it does not; 240 of the 246 could be read, and the other six are a last block or a block the newest version of the file does not hold):

- In 198 of the 240, every commit before the next verdict touched the work item's records alone.
- In 42, a commit changed a path outside the records: 17 in the plugin and 25 in Owlery.

**Withholds that found a defect no round had found** (`read`, over those 42): in 27 the reason names a defect in a file outside the records, and the commits that followed changed that file. The rounds of each work item had ended before the inspection, so no round had found it.

| What the defect stood in | The plugin | Owlery |
|---|---|---|
| Product code | 6: the gate recorded no failing file on a failed run, a refusal let an empty answer through, the path drawing held commit ids the issue barred, a restore skipped a copy it could not open, a job name cut the Windows row from the release report, a command's exit code differed from the documents | 4: a refused block worded as another file's line, a queue step that ran after the close, a place drawn as a button the design calls not started, a check's docstrings stating the rule the fix replaced |
| A test: a case that pins nothing of the guard it names, or a helper that kept a removed form | 5 | 4 |
| Shipped text: a rule sentence, a document row or a comment | 2 | 5 |
| A case that failed once the base was merged | 1 | 0 |

Of the other 15, four in Owlery withheld on a route the diff had outgrown, and the rounds that followed read code no party had read. In 11 the commits changed a file the reason does not name, a merge of the base among them.

**How those 27 were found.** By re-running a `seen red` or a mutation claim, by reading the issue's *Done when* against the tree, by reading the close of a fix no round read, and by reading a run's result. None came from reading one record's sentence against another's.

**The 166 withholds on records.** No commit outside the records followed any of them. By the framer's reading, about 47 were located in the pull request body or `pr.md`, which the inspector has not read since #1888 and whose quote lines `agentic pr-body` now composes. About 25 of all 246 named a row of `gaps.md` `## Not verified` that stood open or was closed in the wrong form. Two named a `## Rule changes` operation the settle would have placed wrongly, and three a changelog fragment whose text the release note would have carried wrong. The rest named a count, a coordinate, a commit or a sentence of the frame, the closing memo or a phase record that no later step builds, runs, merges or settles by.

**The re-measurement runs of 2026-12-10** (`executed`: the probe `test_tmp_transcripts.py` reads each inspector transcript's first and last timestamp and each `Verdict:` line written to `inspection.md`):

| Run | Inspections | Wall clock | Result |
|---|---|---|---|
| owlery#1130 | 1 | 6.8 minutes | `cleared` |
| owlery#1133 | 2 | 16.5 and 8.6 minutes | `withheld` on two reasons, then `cleared` |
| owlery#1044 part 1 | 0 | | the run's transcripts hold no inspector |

The first reason on owlery#1133 was a run signal: a case failing in one run of two that the diff reaches. It was a real defect, which a person sees and which rounds 1 and 2 had cleared (#1925, the comment of 2026-12-11). The second was a frame `chosen` row that round 2 had written as a nit.

**What the step misses** (`read`, #1922 and #1925): on owlery#1044 the inspector withheld twice on a sentence about a mutation run and then cleared a build whose daemon cases no longer tested the wiring.

**What the reading decides.**

1. The step stays, and no invariant of `skills/core/SKILL.md` changes. Its withholds found 27 defects outside the records that no round had found, ten of them in product code, and four more routes that left code unread. Nine of the 27 were cases that pin nothing, which only a re-run by a party that did not write the case shows.
2. The step stops comparing the records' narrative. None of the 27 catches came from reading one record's sentence against another's or against HEAD, and 198 of the 240 withheld verdicts that could be followed changed the records alone. So the inspector compares with the tree and the issue only the records that leave the work item (H1), and reads every other record sentence as a claim that tells it what to re-run (the owner's direction of 2026-12-11, through the orchestrator's reading of this frame).
3. What a script reads exactly has mostly moved already: the body, the quote lines and a table a reader refuses. One reading is left, which is whether a row of `## Not verified` stands open.
4. The costly part is the path after the verdict. On owlery#1133 it took 62 minutes, of which the defect's own work was 25 to 30 (`read`, #1925's comment). A full round read an 18-line fix that the core's row already gives to the inspector, and the second inspection read the parties again.

### Facts the scope and the decisions stand on

| # | Fact | How it was shown |
|---|---|---|
| G1 | What produces the round after a small repair. `skills/code-review/gate-to-pull-request.md`, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, names two cases of the core's row: a repair to the records, which goes to the inspector, and a repair the row gives to a round. It does not name the third case of the row, a repair that is small by count. `skills/code-review/scripts/chain_check.py`'s records arm already passes commits after the last record's `target:` that are small by count, and step 4 of `agents/inspector.md` already reads such a commit that no finding names | `read`: the three files |
| G2 | What produces the whole second inspection. `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* narrows the claims a new audit re-runs and then says it "reads the parties again", and *Order of work* step 2 reads every record whole on every run | `read`: the file |
| G3 | What produces a withhold on a difference a round wrote as a nit. `agents/inspector.md` *Order of work* step 4 withholds where the frame's two files disagree or HEAD contradicts a sentence that says what the work does, in any section, while `agents/proofer.md` writes such a difference as a nit unless its reader would act wrongly. `agents/proofer.md` and `skills/code-review/orchestration.md`, the rule opening **A nit obtains no fix pass, no round and no spawn**, each state that the inspector withholds where the round does not | `read`: the three files |
| G4 | The broad gate runs in the branch's working tree, and `skills/verify/orchestration.md`, `docs/running/the-broad-gate.md`, `templates/setup/config.md` and the docstring of `skills/verify/scripts/broad_gate.py` each say it runs with nothing else running. A failed run writes no run block to `trail/gate.md` | `read`: the four files and `skills/verify/scripts/gate_file.py`; `executed`: `git grep -n -F 'nothing else running'` at `e01f5d52e` |
| G5 | The inspector re-runs a `seen red` in a clone under its scratch directory and works in the clone its prompt names, so its runs write no file of the branch's working tree | `read`: `agents/inspector.md` *Job* and *A `seen red` is re-run against the code before the change* |
| G6 | The broad gate's failure rate. It was not shown. The session transcripts of the framer's machine from 2026-11-28 to 2026-12-10 hold 169 calls of `agentic gate` with `--record`. 126 of them were started in the background, where the call's result holds no exit code. Of the 43 others one reads as failed, by the tool's error flag, which a call that sends its output to a log and prints its exit code does not set. A failed run writes no run block (G4), so the records hold no rate either. The run of owlery#1133 failed its first broad run on one case and passed its second. `frame/questions.md` Q1 holds the rate as a measurement | `executed`: the probe `test_tmp_gate_runs2.py` in the framer's scratch directory, over each transcript that `grep -rlE 'agentic gate[^"]*--record'` names; `read`: the first verdict of the owlery#1133 run |
| G7 | `agentic unverified` reads each `gaps.md` and prints the rows of `## Not verified` that stand open. Neither `skills/code-review/gate-to-pull-request.md` nor `skills/implement/orchestration.md` has the orchestrator run it before the inspector's spawn | `read`: `skills/verify/scripts/unverified_check.py`; `executed`: `git grep -n -F 'agentic unverified'` over the two files prints nothing at `e01f5d52e` |
| G8 | #1939's frame, read on 2026-12-11 on its own branch, gives the inspector's reading of a correction row as its handover H4, the row's form as H1, the reading rule as H2 and the parts of a frame rewritten in place as H3. It changes steps 2 and 4 of `agents/inspector.md` by H4's sentences alone and leaves each difference no correction row covers to this work | `read`: that frame's *Data & interfaces* and *Overlap with the release* |
| G9 | #1926's frame, read on 2026-12-11 on its own branch, gives `agentic red` and a two-line fenced form of a `seen red` claim that a script can run again. It merges in the release after this one | `read`: that frame's *Data & interfaces* |
| G10 | #1938's frame, read on 2026-12-11 on its own branch, changes neither `templates/records/sdd-inspection.md`, `agents/inspector.md` nor `skills/code-review/gate-to-pull-request.md`, leaves what `inspection.md` holds and the order of the tail to this work, and adds no rule on which commit holds `trail/gate.md`. Its handover H1 keeps the `confirms:` block and the lines `What holds: ` and `One subject: ` of a round record's `## Confirmations` | `read`: that frame's *Data & interfaces* and *Overlap with the release* |
| G11 | The search for each place that states what this work changes, run at `e01f5d52e` on the words `reads the parties again`, `read against itself`, `no broad run at HEAD`, `nothing else running`, `a fix nobody reviewed`, `A nit obtains no fix pass`, `re-runs only the claims`, `Read the gate`, `inspector withholds on a frame sentence`, `The parties` and `parties against each other`, prints places in `agents/inspector.md`, `agents/proofer.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md`, `skills/verify/orchestration.md`, `skills/verify/scripts/broad_gate.py`, `templates/setup/config.md`, `docs/running/the-broad-gate.md`, `docs/forms/the-inspection.md`, `docs/running/the-agent-set.md`, `docs/checks/the-pull-request-check.md`, `templates/records/sdd-inspection.md`, `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_review_axes.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py` and `tests/skills/test_chain_check.py`. `README.md` holds the words `The parties` as a heading of its own, which names the agents and stays. The places in `docs/checks/the-pull-request-check.md` and `tests/skills/test_chain_check.py` state the check's refusal of a fix that is not small, which this work leaves as it stands | `executed`: `git grep -n -F` for each, outside `agentory/threads` and `docs/experiments`; a sample, as contract rule 12 calls it |

## Scope

In:

1. **The inspector compares only the records that leave the work item.** `agents/inspector.md` *Order of work* step 4 takes the lead H1 gives and reads, against HEAD and the issue, the records H1 lists and no other. A sentence of one of them is a `withheld` reason where HEAD or the issue contradicts it and its reader, acting on it, would settle, merge, publish, run or answer wrongly, the test of `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them*, which the step cites. The inspector reads every other sentence of the records, in the frame's other sections, the phase records, the round records, `routing.md` *Why this way* and the prose of `gaps.md`, only as a claim that tells it what to re-run at step 3 or which *Done when* item to read against the tree. It compares none of them with each other or with HEAD, and writes no nit on one. This replaces the sentences of step 4 that set the design, the build, the last record and the changelog against each other, and those that read the frame against itself. Step 2 opens the issue, the diff and the records H1 lists whole, and opens another record for the claims step 3 samples and the closes step 4 confirms. Step 2 also opens the frame's other sections, where its *Scope* and its scenarios stand, and reads them against the issue alone, for whether the frame departs from it. What step 4 holds beside this stays: the frame departing from the issue's decisions or its *Done when*, an open row of `## Not verified`, a party that left no record, a frame missing under a `crafter` route, a route the diff has outgrown, read from the `Review` and `Implementation` rows of `routing.md` against the diff, and each close and each commit it reads in place of a round. `agents/proofer.md`, the sentence of that rule on the inspector's withholding, and `skills/code-review/orchestration.md`, the last sentences of the rule opening **A nit obtains no fix pass, no round and no spawn**, say that the inspector reads no record a nit stands in unless H1 lists it. `templates/records/sdd-inspection.md` takes the heading H1 gives. Acceptance rows A1 to A4.
2. **What the inspector re-runs and reads of a run stays.** Step 3's acts, the reading of the issue's *Done when* against the tree and the reading of `skills/verify/one-run-of-two.md` keep their text. Acceptance row A5.
3. **A repair after a withheld verdict that is small by count goes to the inspector.** `skills/code-review/gate-to-pull-request.md`, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, names the three cases the row *No fix that no round reads* gives: a repair to the records alone, and a repair that is small by count by `skills/implement/orchestration.md` *A small change*, each read by the inspector's next run with no round; and any other repair, which owes a verifying round. H5 gives what the orchestrator reads to tell a repair that is small by count from one that owes a round. The broad run a repair outside the records owes stays as that paragraph states it. Acceptance row A6.
4. **An inspection after an earlier verdict reads that verdict's reasons and what changed since.** In `agents/inspector.md`, the rule opening **The inspection covers HEAD, and a re-run audits what came after** and *Order of work* state the reading H2 gives, in place of reading the parties again. Acceptance rows A7 and A8.
5. **The broad run and the inspection start together.** `skills/code-review/gate-to-pull-request.md` has the orchestrator start `agentic gate --base <base> --record <item>` in the background once the preflight exits 0, and spawn the inspector at the same commit, as H3 states. In `agents/inspector.md` *Order of work*, the reading of the gate's record moves as H4 states, so steps 2 to 7 keep their numbers. `skills/core/SKILL.md`, the `Held by` cell of the row *No inspection without the broad run*, names step 5 in place of step 1, as H4 states, and the row changes in nothing else. `skills/verify/orchestration.md`, `templates/setup/config.md` and the docstring of `skills/verify/scripts/broad_gate.py` say that no other run of the suite and no build runs beside the gate, and that the inspector does. Acceptance rows A9 to A12.
6. **The orchestrator reads the open rows before the spawn.** `skills/code-review/gate-to-pull-request.md` has the orchestrator run `agentic unverified` over the work item before it starts the tail, and settle each row it prints as open as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* already states for a run on the real path. The command decides nothing: whether a row may stand open stays the inspector's judgment at step 4. Acceptance row A13.
7. **The cases.** Each acceptance row names the case that holds it. The eval case of A1, a record sentence outside H1 that HEAD contradicts and that does not withhold, stands in a directory of its own under `evals/behaviour/inspector/`.

Out:

- **Folding the inspection into the last round, or removing it.** `frame/plan.md` *Alternatives considered* holds both as `rejected` rows, on *The reading of Asked 1*.
- **A change to an invariant of `skills/core/SKILL.md`.** The reading supports none: each row's protection is one a counted catch stands behind, and the cost the issue names stands in texts below the table (G1 to G3). The file is no document of the policy root, so the `Held by` cell of item 5 is the build's edit and no operation of `## Rule changes`.
- **A script that re-runs a `seen red` claim.** It stands on `agentic red` and the claim's two-line form, which #1926 delivers in the release after this one (G9).
- **A script that reads a commit, a count or a coordinate inside a record's sentence.** Which run of characters is a commit or a count is guessed from words, which `skills/core/SKILL.md` *The rule a mechanism is kept against* bars from a gate.
- **The inspector's reading of a correction row.** #1939's H4 (G8).
- **A rule on which commit holds `trail/gate.md`.** Neither this work nor #1938 states one (G10): a commit costs seconds, and the check passes the gate's record and the inspection in one commit or in two.
- **A list of nits in `inspection.md`.** A difference outside H1's records is not read, and one inside them either withholds or is nothing its reader acts on, so no reader is left for such a list.
- **The proofer's first stage.** It stays as #1924 left it, as the issue states.
- **The measurement of the step's cost against what it catches after this change.** #1940, by the owner's decision of 2026-12-11 (`routing.md`).
- **`.claude-plugin/plugin.json`.** The version moves at the release.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 A record's narrative is not compared | Given a work item that would clear but for one sentence of `frame/design.md` *Grounding*, of a `chosen` row or of a phase record that HEAD contradicts, when the inspector runs, then the verdict is `cleared` and `inspection.md` names the sentence nowhere | a case reading `agents/inspector.md` in the tree; the eval case of *Scope* item 7, which starts the inspector, taken by the orchestrator |
| A2 An outgoing record withholds | Given the same but the sentence is a `## Rule changes` operation, a `## Removes` row, a row of the pact anchor table, a *Phases* row, a line of *Operational impact*, the row of *Judgments of the run* that grounds the pull request title's prefix, a row of `frame/questions.md`, a line of a keep file or a sentence of `changelog.md`, and its reader would settle, merge, publish or answer wrongly by it, then the verdict is `withheld` naming it. Given a row of `gaps.md` `## Not verified` that stands open or is closed by what did not close it, then the verdict is `withheld` as step 4 states today | a case reading `agents/inspector.md` in the tree; the existing cases on an open row, unchanged |
| A3 A route the diff outgrew withholds | Given `routing.md` rows that send a diff changing a hook straight to the pull request, then the verdict is `withheld`; given grounds of *Why this way* that miscount the files of a diff the route still fits, then the verdict is `cleared` | the same |
| A4 One list, one test | `agents/inspector.md` step 4 holds the list of H1 once and cites the proofer's rule by its heading for the test. `templates/records/sdd-inspection.md` holds the heading `## The outgoing records` and no `## The parties` | a case reading the three files in the tree |
| A5 A run signal still withholds | Given `trail/gate.md` with a line naming a file `failing in one run of two` that the diff reaches, then the verdict is `withheld` as today | the existing cases of `tests/behaviour/test_the_inspector_inspects.py`, unchanged |
| A6 A small repair owes no round | Given a `withheld` verdict and a repair whose commits are small by count, then `skills/code-review/gate-to-pull-request.md` sends it to the inspector's next run, and `chain_check.py`'s records arm passes it as it does today | a case reading the paragraph in the tree; the existing cases of `tests/skills/test_chain_check.py` on a small tail |
| A7 A second inspection is narrow | Given an `inspection.md` whose newest block reads `withheld`, when the inspector runs again, then it reads each reason of that block against HEAD, the gate's record, and what the branch's own commits changed from that block's target to HEAD, as H2 lists them, and re-runs the claims those commits touched, and opens no other record. It reads no commit of the base that a merge brought | a case reading `agents/inspector.md` in the tree |
| A8 A repair's own sentence is read | Given a repair that adds a sentence to a record H1 lists, and HEAD contradicts it so that its reader would act wrongly, then the second inspection withholds on it | the same |
| A9 The gate and the inspector start together | `skills/code-review/gate-to-pull-request.md` starts the gate in the background and spawns the inspector at the same commit | a case reading the section in the tree |
| A10 No run at the audited commit | Given the inspector reaches the reading whose lead is **Read the gate's record.** while `trail/gate.md` at the path its prompt names holds no run block at the audited commit, because the gate still runs or failed, then the verdict is `withheld reason: no broad run at HEAD`, the block names after it each reason the audit found, as H3 states, and the audit's rows stand in `inspection.md` | the existing cases on that reading, which follow it to step 5; a case on the new order |
| A11 The gate ends after the inspector | Given A10 and a gate that then passes at the same commit, when the inspector runs again, then it reads the gate's record and the reasons of the first audit's block, since only the closing records followed. The gate's record settles the reason `no broad run at HEAD`, each other reason of that block stands unless an answer below the block settles it, and the verdict is otherwise the first audit's | a case reading the rule of *Scope* item 4 in the tree |
| A12 The gate fails | Given a gate that fails at the audited commit, then no pull request opens, the repair follows *Scope* item 3, and the next inspection reads the repair's diff as A7 states | the same |
| A13 An open row is met before the spawn | `skills/code-review/gate-to-pull-request.md` names `agentic unverified` before the tail starts | a case reading the section in the tree |
| A14 An older record | Given an `inspection.md` an earlier release's inspector wrote, with `## The parties`, then `lib/fields.py` and `chain_check.py` read its verdict blocks as today | the existing cases of `tests/skills/test_chain_check.py`, unchanged, since no script reads either heading |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The outgoing records** are the records of a work item that a script, the settle or a person outside the run reads after the verdict: the parts of the frame #1939's H3 lists, which are `## Rule changes`, `## Removes` and the pact anchor table of `frame/design.md`, the rows of *Phases* and *Operational impact* of `frame/plan.md`, the rows of `frame/questions.md` and a keep file; the row of `frame/plan.md` *Judgments of the run* that grounds the pull request title's prefix, which `agentic pr-body` quotes in the body and which no round reads, since the orchestrator writes it after the last round; `changelog.md`, which becomes the release note; and the rows of `gaps.md` `## Not verified`, each read for whether it stands open and for what closed it. Step 4 of `agents/inspector.md` *Order of work* holds this list and takes the lead **The outgoing records against the tree and the issue.**, spelt so. In `templates/records/sdd-inspection.md` and each `inspection.md` written from it, the second table stands under `## The outgoing records`, one row for each record read, in place of `## The parties` | the inspector; the proofer's rule and the orchestrator's nit rule, which cite the step; the cases that find the step by its lead; a person who reads `inspection.md`; #1939, whose H4 adds its sentences to this step; `skills/commit-pr-convention/SKILL.md`, which states that the inspector reads the prefix row |
| H2 | **The reading of an inspection after an earlier verdict.** Where `inspection.md` holds a verdict block when the inspector starts, the run reads what this row lists and opens no other record. It reads each reason of the newest block against HEAD, with each other statement of the same fact, and reads the question of an `undecided` block, with the `Answered <date> by <who>:` line below it, as it reads a reason. It reads the gate's record, by the step **Read the gate's record.**, and each line of it that names a file `failing in one run of two`, as step 3 reads one. It lists the branch's own commits after `<target>`, the commit the newest block's `target:` line names, with `git log --no-merges --name-only <target>..HEAD ^<base>`, and reads each of them that touches a path outside the work item's directory as step 4 reads a close or a fix no round read. It reads against HEAD each sentence that `git diff <target>..HEAD`, narrowed to the work item's directory, adds or rewrites in a record H1 lists. It reads a merge of the base by its resolution, as the rule reads one today, and reads none of the base's commits the merge brings, since each passed its own inspection. It re-runs the claims whose coordinates the listed commits touched. Where only the closing records follow `<target>`, the branch holds nothing more to read, and each reason of the newest block stands unless the gate's record or an answer below the block settles it. A close that a `confirms:` line of the newest block names is named again on a line of the block the run appends, since `skills/code-review/scripts/chain_check.py` reads the newest block alone, and the run reads that close again only where a listed commit touched its fix or its record. A block stands on no audit, and the run after it audits as a first run does, in three cases: its verdict was written before an audit, as *Job* writes one for a base that resolves to no commit; it reads `no broad run at HEAD` and the tables of `inspection.md` show no audit for it, as an inspector of an earlier release wrote one at its first step; or its `target:` names a commit HEAD does not descend from. The verdict block the run appends names the audited commit (H4) | the inspector; the orchestrator, which spawns it with the prompt of a first inspection; `skills/code-review/scripts/chain_check.py`, which reads the `confirms:` lines of the newest block |
| H3 | **The tail's start.** After `agentic gate --preflight` exits 0 and `agentic pr-body <item> --records` accepts the records, the orchestrator starts the broad run in the background and spawns the inspector, both at one commit, the audited commit. The inspector's prompt names, beside what it names today, the path of `trail/gate.md` in the branch's working tree, where the gate writes. Where a prompt names no path, as the prompt of an orchestrator on an earlier release names none, the inspector opens the file in the work item's directory. The inspector reads that file at the reading H4 places, once, and waits for nothing: a file with no run block at the audited commit gives `Verdict: withheld reason: no broad run at HEAD`, and the block names after that reason each reason the audit found, so that the run H2 gives reads them. The orchestrator commits `trail/gate.md` once the gate has written it and `inspection.md` once the inspector has, in one commit or in two. Where the verdict is that one and the gate has passed at the audited commit, it spawns the inspector again, which reads as H2 states. Where the gate fails, the orchestrator spawns nothing more and commits `inspection.md` once the inspector returns, no pull request opens, and the repair takes the reader *Scope* item 3 gives it | the orchestrator; the inspector |
| H4 | **Where the gate's record is read.** In `agents/inspector.md` *Order of work*, step 1 names the audited commit, the clone's HEAD when the run starts, and reads no record. Step 5 opens with the reading of the gate's record, under the lead **Read the gate's record.**, spelt so, with the text step 1 holds today, read against the audited commit, before anything is written to `inspection.md`. There it also reads, as step 3 reads one, each line naming a file `failing in one run of two` that the gate's run added after step 3 read the file. Steps 2 to 7 keep their numbers, so each text that cites one by number stands. `skills/core/SKILL.md` cites the reading as step 5 of `agents/inspector.md`, for the reason the `chosen` row of `frame/plan.md` *Alternatives considered* on that cell gives, and each other text cites it by that lead | `skills/core/SKILL.md`; the cases of `tests/behaviour/test_the_inspector_inspects.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py`; #1939, which changes steps 2 and 4 of the file |
| H5 | **What tells a repair that is small by count from one that owes a round.** The orchestrator commits a repair outside the records and runs `agentic gate --preflight --base <base>`. Where a line of its output names the last round record in the words the chain check gives a tail that owes a verifying round, a round reads the repair. Where it prints no such line, as on a route that holds no round record, the inspector's next run reads the repair in place of a round | the orchestrator |

This work stands on #1939's handovers H3 and H4 (G8). H3 gives the parts of a frame that H1 above lists. Of H4, three sentences stay in step 4 as #1939 writes them: the frame is read as its correction rows correct it, a sentence a correction row corrects gives no `withheld` reason, and a correction row that disagrees with a part H3 lists is a `withheld` reason. H4's sentence that reads a correction row's statement against HEAD goes, and `## Removes` names it: a correction row is no record H1 lists.

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: It runs after the changelog fragment is written and the orchestrator's broad run has written `trail/gate.md`, on both routing answers, and before the pull request body is written; it reads that
    record and runs nothing broad, and its order of work is
    `agents/inspector.md`'s.
  to: It is spawned once the changelog fragment is written, beside the orchestrator's broad run, on both routing answers, and before the pull request body is written; before its verdict it reads the record that run writes to `trail/gate.md`, it runs nothing broad, and its order of work is
    `agents/inspector.md`'s.
- add
  file: docs/forms/the-inspection.md
  section: The inspection
  to: **The inspector compares with the tree and the issue only the records that leave the work item, and an inspection after an earlier verdict reads that verdict's reasons and what changed since.** Those records are the ones step 4 of `agents/inspector.md` lists: the parts of the frame a script or a human output reads, `changelog.md` and the rows of `gaps.md` `## Not verified`. Every other record sentence is a claim that tells the inspector what to re-run, and it compares none of them with another or with HEAD. Over two repositories' history to 2026-12-10, 166 of 246 withheld verdicts named a difference in the records that no change outside them followed, and 27 named a defect outside the records that no round had found, each found by a re-run, by the issue's *Done when* or by a run's result (#1925).
    check: tests/behaviour/test_the_inspector_inspects.py
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: **It checks a claim against the fact, and the parties against each other.**
  to: **It checks a claim against the fact, and the records that leave the work item against the tree and the issue.**
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: `## Claims re-run` or `## The parties` in `inspection.md`.
  to: `## Claims re-run` or `## The outgoing records` in `inspection.md`.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: the inspector's in `inspection.md` *The parties*.
  to: the inspector's in `inspection.md` *The outgoing records*.
- change
  file: docs/running/the-broad-gate.md
  section: One act, one owner, and the owner is the orchestrator
  from: gives it, with nothing else running,
    commits the record, and then spawns the inspector, which reads that record
    and runs nothing broad.
  to: gives it, with no other run of the suite and no build beside it,
    and spawns the inspector at the same commit, which reads that record before its verdict
    and runs nothing broad.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The comparison of the parties with each other, and of the frame with itself | `agents/inspector.md` *Order of work*, step 4: the lead "The parties against each other." and the sentences under it that set the design, the build, the proofer's last record and the changelog fragment against each other; the sentence opening "Where `frame/design.md` and `frame/plan.md` state one fact in two places that disagree"; #1939's clause "the row's statement is read against HEAD in its place, and a statement of the row that HEAD contradicts is a `withheld` reason naming the row"; and the sentence on a statement of the tree in a section dated to the framer's commit | *Scope* item 1 and H1 replace it. None of the 27 catches came from it, and of the 166 withholds on records none was followed by a change outside the records (*The reading of Asked 1*) |
| The table of the parties | `templates/records/sdd-inspection.md` *The parties* | `## The outgoing records` (H1) |
| The statement that the inspector withholds where a round writes a nit | `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them*, the sentence opening "That the inspector withholds on a frame sentence HEAD contradicts" | The sentence *Scope* item 1 writes in its place: the inspector reads no such sentence |
| The statement that a corrected nit gives the inspector no reason | `skills/code-review/orchestration.md`, the rule opening **A nit obtains no fix pass, no round and no spawn**, #1939's clause "and the sentence the row corrects gives the inspector no `withheld` reason" | The sentence *Scope* item 1 writes in that rule: no nit gives the inspector a `withheld` reason, since it reads only the records H1 lists |
| The second inspection's reading of every record again | `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after*, the clause "and reads the parties again" | H2 |
| The order gate, commit, then spawn | `skills/code-review/gate-to-pull-request.md`, the sentence opening "On exit 0 commit `trail/gate.md`" | H3 |
| The gate's record read as the inspector's first step | `agents/inspector.md` *Order of work*, step 1 | Step 5, under the same lead (H4) |
| The gate running with nothing else running | `skills/verify/orchestration.md`, `templates/setup/config.md`, `skills/verify/scripts/broad_gate.py` and `skills/code-review/gate-to-pull-request.md`, each sentence holding "nothing else running" | *Scope* item 5's sentence |
| The failed broad run's own sequence of repair, round, runs on the real path and broad run | `skills/code-review/gate-to-pull-request.md`, the paragraph on the broad run's exit 1, the sentence opening "Review a repair that the row *No fix that no round reads*" | The paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, which holds the same acts for each reader *Scope* item 3 names and which the paragraph on exit 1 cites (A12) |

No existing test is removed, moved to another level or narrowed. A case that pins a sentence a row above takes out is rewritten to pin the sentence that replaces it, in the same file. A removal the build made that no row above names stands in the phase record that made it, as `docs/running/the-agent-set.md` *What each party writes, and when* states.

Framed 2026-12-11 by framer, before the build.
