# Design: 1797253036-records-alone-commits-did-not-fall

## Grounding

The tree as read at `8dc9c7ad8`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the rows *No fix that no round reads* and *No pull request without a cleared inspection* | A commit after the last round that touches the work item's records alone goes to the inspector, and a commit that also touches code owes a round. So the commit of a point after the last round holds records alone, and no record rides in a code commit (*Scope* item 1; `frame/plan.md` *Alternatives considered*) |
| `skills/implement/SKILL.md` *Document layout*, the paragraph opening **A correction row is what the frame states.** | A decision reaches a later reader through its committed correction row. So a correction row is committed before the spawn or the resume that reads it, and that commit is a point (*Scope* item 1) |
| `skills/implement/SKILL.md` *A work item's branch is never rewritten, and a correction is a new commit* | No record is folded into an earlier commit by an amend (`frame/plan.md` *Alternatives considered*) |
| `skills/implement/SKILL.md` *Document layout*, the root table's `docs/` row | `docs/` is the policy root, and this work's subject is the plugin's run, not the policy root. So the two policy sentences this work changes stand in `## Rule changes`, and `skills/`, `agents/` and `tests/` are edited in place (*Scope* items 2 to 6) |
| `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes** | The rule this work adds names each rule it replaces, with what that rule caught against what it cost (`## Removes`) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **A rule is guidance for a judgment, not a sequence to execute.** | One paragraph states when the orchestrator commits, and each step's sentence cites it. A sentence of the form "commits X before Y" at every step is executed as one commit per step, which G1 shows (*Scope* item 1) |

**G1. Which records still stand in commits of their own on #1940's three runs** (`executed`). The three IADD runs of #1940 under plugin 0.59.0, run on 2026-12-14, stand on the measuring machine. `<runs>` is the directory that holds them, and `<run>` is one of `iadd1130`, `iadd1044` or `iadd1133`. The list is `git -C <runs>/<run>/owlery log --reverse --name-only $(cat <runs>/<run>/base)..HEAD`. A commit counts as records alone where every file it changes is under `agentory/`. Which party made each commit is read from the transcripts, by the probe `<scratch>/test_tmp_commits.py`. `<scratch>` is this framer's scratch directory for the work item.

| What the commit held, and the sentence or the prompt that placed it | Party | owlery#1130 | owlery#1044 part 1 | owlery#1133 |
|---|---|---|---|---|
| a. `routing.md` alone: `skills/implement/orchestration.md` *What the answer writes*, "writes the file with the `Write` tool, then commits it" | orchestrator | 1 | 1 | 1 |
| b. the first frame. No sentence names who commits a first frame. The spawn prompts of owlery#1130 and #1133 asked the framer to commit it, and the orchestrator committed it on #1044 | framer, framer, orchestrator | 1 | 1 | 1 |
| c. the reading of the frame against the issue: the framer's fold of the agreed proposals, on its prompt's ask, and the orchestrator's row, by `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, the paragraph opening **Each reading leaves one row** | framer and orchestrator | 2 | 1 | 1 |
| d. a phase's close: the Status cell, the phase record, `gaps.md` and `changelog.md`. On #1044 the crafter of phase 2 committed the Status cell, `gaps.md` and `changelog.md`, then the phase record twelve minutes later | the session, the crafter, the session | 1 | 3 | 1 |
| e. a correction row before a later phase's spawn: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed** | orchestrator | 0 | 1 | 0 |
| f. a round's record before its fix pass: `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, "Once the orchestrator has committed a round's record, and before it obtains that round's fix pass" | orchestrator | 1 | 1 | 0 |
| g. a correction that a close block names `fixed` | orchestrator | 1 | 0 | 0 |
| h. a fix pass's close blocks, with the round record as the pass left it: `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, "That commit holds `trail/rounds/round-N.md` alone." | orchestrator | 1 | 1 | 1 |
| i. between the last round and the preflight, each in a commit of its own: a round record, the close of a run on the real path in `gaps.md`, a close, a row of *Judgments of the run* such as the prefix row, a question row or a fold, a line of `changelog.md`, and the repair of a record `agentic pr-body --records` refused. Step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* and the sentences each act stands on | orchestrator | 4 | 3 | 4 |
| j. `trail/gate.md` and `inspection.md`: `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, "in one commit or in two" | orchestrator | 2 | 1 | 2 |
| Commits of records alone, of all commits | | 14 of 19 | 13 of 23 | 11 of 16 |

The proofer and the inspector made none of them: `agents/proofer.md` *Never* withholds the commit of its record, and no inspector transcript holds a commit (`read`, and `executed` by the probe). On #1133 the row i count holds the second preflight's commit of round 2's record. On #1044 it holds the repair of the prefix row that `agentic pr-body --records` refused.

**G2. What those commits cost** (`executed`). The probes `<scratch>/test_tmp_commits.py`, `<scratch>/test_tmp_merged.py` and `<scratch>/test_tmp_runweight.py` read every transcript of each run, the session's and each agent's. A run's weight uses `docs/experiments/2026-12-10-iadd-against-vanilla/timeline.py`'s weights: output 5, cache write 1.25, cache read 0.1, each API message once. A records-alone commit call waited 0.1 to 2.2 seconds on git. The turn that issued it took 1.2 to 10 seconds of model time and read the committer's whole context from the cache, 120K to 410K tokens. One such turn weighs 14K to 51K. The commits this design merges into another commit (*User scenarios & acceptance* row A1) cost:

| Run | Commits merged | Their turns' weight | The run's weight | Their seconds |
|---|---|---|---|---|
| owlery#1130 | 7 | 0.24M | 8.32M (2.8%) | 30 |
| owlery#1044 part 1 | 7 | 0.19M | 18.98M (1.0%) | 35 |
| owlery#1133 | 5 | 0.17M | 12.91M (1.3%) | 25 |

Two of the nineteen calls printed no commit hash. Their weight was taken from the same probe's line for that call: the gate's record on #1130 and a judgment row on #1044.

**G3. What produces the symptom** (`read`). The reopening comment of 2026-12-14 (#1938, issuecomment-7699599152) reports that the records-alone commits did not fall. The earlier work item of #1938 added no rule on which commit carries a record: its `frame/plan.md` *Alternatives considered*, the row opening "Add no rule on which commit carries a record", in `agentory/threads/1796916374-a-run-spends-most-of-its-time-after-the-code/`. It left *Asked* 2 to #1941, which the owner closed on 2026-12-11 on the measurement that a commit costs seconds (read by `gh issue view 1941`). So the count did not fall because nothing changed it. Each commit of G1 is produced by a sentence of the plugin's texts, or by a spawn prompt where no sentence places the commit. Every one of those sentences stands in this repository, and *Asked* 2 of the issue asks to change what they produce. So this frame changes the sentences.

**G4. The read whether a round follows a pass needs no commit of the round record** (structural, `read`). `skills/code-review/scripts/chain_check.py` states in its usage that `--worktree` reads the records from the working tree in place of HEAD. The orchestrator's read before a fix pass and after it runs with `--worktree` (`skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*).

**G5. `agentic pr-body --records` reads the working tree** (structural, `read`). `skills/code-review/scripts/pr_body.py` opens each record file under the work item's directory from disk. So it can run before the commit that precedes the preflight, and the repair of a record it refuses can ride in that commit. `agentic gate --preflight` reads HEAD, so it runs after that commit.

**G6. No reader reads `routing.md` at a commit before the frame's commit** (structural, `read`). The `PreToolUse` hook finds a work item's declaration by reading the files under the records root of each worktree (`lib/routing.py`, `lib/worktree_runs.py`). The framer reads it in the worktree. The routing check reads it at the pull request (`docs/checks/the-routing-check.md` *At the pull request*).

**G7. No check, script or drawing reads which commit carries a record** (structural, `read`). `skills/code-review/scripts/chain_check.py`'s records arm reads the commits a record names, its `target:` line and each `fixed` verdict. It also reads whether each commit after the last record touches the work item's records alone (`skills/core/SKILL.md` *Judgment is not licence to skip a party*). `skills/code-review/scripts/run_path.py` places each step at the commit its record names, and never at the commit that carried the record. So a run whose records ride in fewer commits passes the same checks and draws the same path.

**G8. A commit carries one work item** (`read`). Each commit carries one `IADD-Routing` trailer naming its work item (`docs/checks/the-routing-check.md` *At the pull request*), and `skills/implement/orchestration.md` *What the answer writes* commits each work item's `routing.md` in a command of its own. So a point's commit holds one work item's records, and two items of one run reach their points in separate commits.

**G9. The policy in force on the sentences this work changes** (`executed`). `awk` over `## Rule changes` of each design under `agentory/threads/` at `8dc9c7ad8` shows that three unsettled designs change `docs/forms/the-round-record.md` *The round record*. None of them quotes the sentence opening "commits it, once for the whole pass". No unsettled design changes `docs/checks/the-routing-check.md`. The unsettled design of `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/` changes `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator*. Its new text no longer says that the record is committed before the inspector is spawned, so this work owes no operation there. Neither document has a `.ko.md` edition (`ls docs/checks docs/forms`).

**G10. Other places that state when a record is committed** (`executed`). The search, from the top level at `8dc9c7ad8`:

```
git grep -n -E "commit of its own|commits? (it|them|the record|the round record|the rows?|that file)[^.]{0,40}(alone|before|once)|in one commit or in two|records commit|holds \`trail/rounds/round-N.md\` alone|commits it before|then commits it|once it has committed the record|has committed a round's record|commits the record, and then" -- '*.md' ':!agentory/threads' ':!CHANGELOG*' ':!*.ko.md'
```

Each line it prints is accounted for here:

- *Scope* item 2 changes these lines: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2; its *The frame is read against the issue at the spawn*, the paragraph opening **Each reading leaves one row**; its *What the answer writes*, the paragraph opening **The orchestrator writes the file with the `Write` tool, then commits it.**; `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraphs opening **A nit obtains no fix pass, no round and no spawn.** and **The fix pass then finds what the fixes left standing.**; its *Orchestrator: the run ends with a verifying round*, the paragraph opening **A chain of findings that reaches its third finding stops the fixes**; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the sentence opening **Commit `trail/gate.md` once the gate has written it**; `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraph opening **A statement HEAD contradicts is fixed where the builder writes it**; and `skills/implement/fix-pass.md` *The narrow set, then the read of the range*.
- `docs/forms/the-round-record.md` *The round record*, the paragraph opening **Each finding's close block has one writer**, is changed by `## Rule changes`.
- `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator* holds, as G9 says.
- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **On the broad run's exit 1 spawn nothing more.**, holds. A failing run that writes its lines into `trail/gate.md` with no run block has that file committed alone before anything else, so no later party's commit carries it. The next spawn reads it, so that commit is a point of H1.
- The same section's paragraph opening **The stamp is drawn at the end of the turn** holds. The gate's record is committed before the push, which H1's point after the inspection keeps.
- The same section's paragraph opening **The orchestrator runs `agentic pr-wait <N> --once`**, and `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, hold. They speak of a pull request's commits and of the version's commit, and of no record of a work item.
- `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* holds. `pr.md` and `pr.<lang>.md` are the closing records, committed after the verdict.
- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A commit that changes a statement reaches every statement of the fact.**, holds. It cites the text that gives a commit, and orders none.
- `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written*, the paragraph opening **The correction is kept with one row and no question.**, holds. A person's correction row is committed before the next spawn or resume and before the inspector's spawn, which are points of H1.
- `skills/commit-pr-convention/SKILL.md` *Commit messages* holds. It gives `chore:` to a commit of records alone, which the points still make.
- `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the invariants' table, holds. It excepts the closing records.
- `skills/implement/SKILL.md` *Document layout*, the paragraph opening **A record that says what the tree held names the commit that held it**, holds. It names the commit the framer read, and orders no commit.

Reading the files whole found sentences the search did not print. They are `skills/implement/orchestration.md` *What the answer writes*, the paragraph opening **The orchestrator writes the answer down before the first edit**; `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the bold sentence opening **On the hand-back that leaves no finding open for a fold**; its *Orchestrator: the run ends with a verifying round*, the paragraph opening **Whether a round follows a fix pass is read off the chain check**; and `skills/implement/framing.md` *Rules*, the item **A commit the work item's own branch does not hold.** All of them are *Scope* item 2's. The search is a sample (`frame/plan.md` *Alternatives considered*, the row opening "Each further place outside the policy root").

**G11. The cases that quote a sentence this work changes** (`executed`, `git grep` over `tests/` for the phrases of G10). `tests/behaviour/test_the_inspector_inspects.py` quotes "in one commit or in two" and the order "**Run `agentic gate --preflight --base <base>`, and on its exit 0 run `agentic pr-body <item> --records`". `tests/text/test_a_frame_names_what_the_build_fills.py` quotes "you run it before you commit the frame". `tests/skills/test_broad_gate.py` commits `trail/gate.md` alone in a case's setup. That case reads the gate's arm and no rule's text, so it holds.

**G12. The suites and the limits** (`read`). `CONTRIBUTING.md` *Opening a pull request* names `bin/test tests/<file> -q` on each module a change touched, and `bin/test tests/text tests/behaviour -q`. `agentory/config.json`'s `Document token ceiling` reads only documents of the policy root (`templates/setup/config.md`), and the config holds no `File length` key. So no check of the tree limits the length of the skill files this work grows.

## Scope

**In:**

1. One paragraph states where the orchestrator commits the records it writes: H1, in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, after its numbered steps. It names each point where a committed tree is read, and what the commit at each holds, as rows A2 to A9 and A11 give them. It also states that the records written between two points wait uncommitted in the worktree. A point is built from the readers of a committed tree, the first method of contract rule 12: a spawn of a crafter or a proofer, and a resume; a record that names a commit, which follows that commit; a script that reads HEAD, which is the preflight, the gate and the push; and the end of a run or its hand-over. A framer's spawn is no point, since a fold's framer reads the rows uncommitted.
2. Each sentence that orders a record's commit at its own step is rewritten so that it writes the record and cites H1. The places are those G10 gives to this item. The order of row A5 also changes the paragraph opening **Run `agentic gate --preflight`** of `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*. In `skills/implement/framing.md` the words "before you commit the frame" become "before you hand the frame back".
3. The builder commits a phase's records in one commit after the phase's runs: the Status cell, the phase record, and `gaps.md` and `changelog.md` as the phase leaves them (row A7). The sentence stands in `skills/implement/SKILL.md` *3. The SDD file set*, the paragraph opening **`plan.md`'s Phases table is the task list**, which every builder reads.
4. The framer commits nothing, and the frame's commit is the orchestrator's (row A2). This is a line of `agents/framer.md` *Never*.
5. The cases of G11 that quote a changed sentence quote the new one. New cases hold H1's opening words, each point of rows A2 to A9 and A11 as the files state it, and the phase's one commit.
6. `## Rule changes` below changes the two policy sentences that state a record's commit at its own step.
7. `changelog.md` holds the change for the release note.

**Out:**

- *Asked* 3 and *Asked* 4 of the issue: a session's phase memo written only on a departure, and each party reading only the sections it acts on. The owner closed them at #1941 on 2026-12-11, and the reopening of 2026-12-14 names the commits alone.
- Which commit carries code, and the commits `agentic mutate` asks for. They hold code, and this work changes only where records are committed.
- The failure path of the broad gate, whose lines are committed alone before anything else (G10). That commit is a point.
- `pr.md` and `pr.<lang>.md`, already one commit after the verdict.
- A hook, a check or a command that holds the points (`frame/plan.md` *Alternatives considered*).
- The minutes of test runs (#1968), the route of a change that removes tests (#1969), where policy edits are written (#1970) and the crafter's own rules (#1926), each its own issue of the release.
- `docs/running/the-broad-gate.md`, for the reason G9 gives.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 Fewer records commits | Given #1940's three runs, when their commits are placed at H1's points, then 7, 6 and 6 commits of records alone stand, of 14, 13 and 11. Each one left holds what one point gives. The merged nineteen are the ones G2 costs | a case reading H1 in the tree; on the real path, the next re-run of #1940's three issues on a release carrying this work, a later act (`frame/plan.md` *Phases*) |
| A2 The work item's first commit | Given a work item routed with a framer, when the framer hands the frame back, then the orchestrator commits `routing.md` with the frame in one commit. Where no framer draws a frame, `routing.md` rides in the work item's first commit. No commit holds `routing.md` alone, and the framer commits nothing | a case reading `skills/implement/orchestration.md` *What the answer writes*, H1 and `agents/framer.md` *Never* |
| A3 The reading's row | Given the reading of the frame against the issue, when it proposes nothing, then its row rides in the frame's commit and names the frame as that commit holds it. When it proposes something, then the frame's commit precedes the proposals, and the fold and the row ride in one commit before the build, the row naming the frame's commit | a case reading the paragraph opening **Each reading leaves one row** |
| A4 A round and its pass | Given a round with findings and a fix pass, when the round returns, then its record waits uncommitted while the pass appends its closes. It reaches the branch once, with the closes and every record written since the last point, at the point after the pass: a verifying round's spawn, or the commit before the preflight. A correction that a close names `fixed` is committed before that close is appended | cases reading `skills/code-review/orchestration.md` and `docs/forms/the-round-record.md`'s operation in this design |
| A5 Before the preflight | Given the last round has ended, when the orchestrator has closed the runs on the real path, drained the rows and written the prefix row, then it runs `agentic pr-body <item> --records` on the working tree and repairs what it refuses. It then commits every record written since the last point in one commit, and runs `agentic gate --preflight` at that commit. A record the preflight refuses is repaired in a commit of its own | a case reading step 2 of *Orchestrator: the order inside a ticket* and the paragraph opening **Run `agentic pr-body`** of `skills/code-review/gate-to-pull-request.md` |
| A6 The gate and the inspection | Given the gate and the inspector ran at one commit, when both have written, then `trail/gate.md` and `inspection.md` reach the branch in one commit. A failing run's lines in `trail/gate.md` are still committed alone, before anything else | a case reading `skills/code-review/gate-to-pull-request.md` |
| A7 A phase's records | Given a builder closing a phase, when the phase's runs have ended, then the Status cell, the phase record, and `gaps.md` and `changelog.md` as the phase leaves them reach the branch in one commit | a case reading `skills/implement/SKILL.md` *3. The SDD file set* |
| A8 A spawn reads committed records | Given correction rows, rewrites or repairs written since the last point, when the orchestrator spawns a crafter or a proofer, or resumes one, then they are committed first in one commit. The record of a round whose pass is being spawned is the exception, by row A4 | a case reading H1 |
| A9 Interruption | Given a run stops between two points, when a session resumes it in the same worktree, then the records written since the last point stand uncommitted there, and the session commits them at its next point. Before a hand-over to another session or machine, and at the run's end, the orchestrator commits what stands uncommitted | a case reading H1 |
| A10 Older records | Given a work item whose records were committed under the old rules, when `chain_check.py`, `agentic pr-body` or `agentic path` reads it, then each reads it as before, since none reads which commit carried a record (G7) | the suites of `frame/plan.md` *Phases*, unchanged in what they read |
| A11 Several work items in one run | Given two work items in progress in one session, when both reach a point, then each item's records reach the branch in its own commit with its own trailer (G8) | a case reading H1 |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The paragraph of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* that holds the points opens with the bold sentence **The orchestrator commits its records at the points where a committed tree is read, in one commit at each point.** Each other place cites it as "the paragraph opening **The orchestrator commits its records at the points where a committed tree is read**" | the settling session, which writes the `to` of both operations of `## Rule changes` citing those words; the rewritten sentences of *Scope* item 2; the case that holds the paragraph |

## Rule changes

- change
  file: docs/checks/the-routing-check.md
  section: The routing check
  from: The
    declaration is written before the first edit because the orchestrator
    writes and commits `routing.md` before it edits anything else
    (`skills/implement/orchestration.md` *Orchestrator: the order inside a
    ticket*), and no check stands between a session and its first edit.
  to: The
    declaration is written before the first edit because the orchestrator
    writes `routing.md` before it edits anything else and commits it in
    the work item's first commit (`skills/implement/orchestration.md`
    *Orchestrator: the order inside a ticket*, the paragraph opening **The
    orchestrator commits its records at the points**). No check stands
    between a session and its first edit.
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: commits it, once for the whole pass, before it reads whether a round follows the pass, as `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* states, since that round can read only what a commit holds.
  to: commits it, once for the whole pass, at the point that follows the pass, which the paragraph opening **The orchestrator commits its records at the points** of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* names: before a verifying round's spawn, since that round can read only what a commit holds, and otherwise in the commit before the preflight.
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: and the orchestrator writes and commits the close block of every finding it closes at that step together.
  to: and the orchestrator writes the close block of every finding it closes at that step, and those blocks reach the branch together at the next point.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The order that commits `routing.md` alone before anything else | `skills/implement/orchestration.md` *What the answer writes*, "then commits it" | H1: `routing.md` rides in the work item's first commit. It caught nothing: no reader reads it at a commit before that (G6). It cost one commit a run (G1 row a) |
| The order that commits a reading's row on its own before the build | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, the paragraph opening **Each reading leaves one row**, "commits it before the first crafter spawn" | H1 and row A3. No script reads the row (that paragraph), and it cost one commit a run (G1 row c) |
| The commit of a round's record before its fix pass, and the sentence that keeps the pass's round record alone in its commit | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, "Once the orchestrator has committed a round's record, and before it obtains that round's fix pass"; *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, "That commit holds `trail/rounds/round-N.md` alone." | H1 and row A4. The read is taken on the working tree (G4), and no check reads which commit carries the record (G7). It cost one or two commits a round (G1 rows f and h) |
| "In a commit of its own" for a correction or a repair that a builder's hand-back names | `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*; `skills/implement/fix-pass.md` *The narrow set, then the read of the range*; `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* | H1: the commit before the spawn that reads it, or before the close that names it (rows A4 and A8). It caught nothing: the spawn and the close still read the correction committed. It cost a commit apart from the other records of the same point (G1 rows e and g) |
| The choice of two commits for the gate's record and the inspection | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, "in one commit or in two" | Row A6. The second commit caught nothing, and it cost one commit on owlery#1130 (G1 row j) |
| The order that runs `agentic gate --preflight` before `agentic pr-body --records` | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **Run `agentic gate --preflight`** | Row A5. The preflight still reads the committed records before the gate. A record `agentic pr-body` refuses is repaired before the one commit, where it cost a commit of its own on owlery#1044 (G1 row i, G5) |
| The commit of the `agentic unverified` repair at its own step | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, "on 1 it repairs the section the output names and commits it" | Row A5: the repair waits for the one commit before the preflight. It caught nothing: `agentic unverified` reads the files and not HEAD. It cost a commit of records alone before that one (round 1 finding 1) |
| The commit before `agentic pr-body --records` on the repair after a `withheld` verdict | the same section, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, "commit what it changed in the records, run `agentic pr-body <item> --records`" | Row A5: the check runs on the working tree first and the repair is one commit. It caught nothing the check did not, and it cost a second commit where the check refused a record (round 1 finding 2) |
| The commit of a person's correction row before each spawn or resume | `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written*, "commits the row before its next spawn or resume of that work item" | H1: the row rides in the next point's commit. It caught nothing: a framer reads the row uncommitted. It cost a commit of its own where the next spawn was a framer's (round 1 finding 2) |
| The commit of a verifying round's record before the runs on the real path, on the repair after a `withheld` verdict | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, "once that round's record is committed take the runs on the real path" | Row A5: the record rides in the one commit before the preflight, after the runs and `agentic pr-body --records`. It caught nothing: the runs read the working tree. It cost a commit of records alone on each such repair (round 2 finding 2) |
| The removal of a person's correction row in a commit of its own | `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written*, the paragraph opening **The person's answer to that reply is taken up when it comes.**, "removes the row in a new commit" | H1: the removal reaches the branch at the next point, as the row did. It caught nothing: no reader reads the row's absence at a commit before that point. It cost a commit of records alone (round 2 finding 3) |
| The commit of the stop's close blocks at that step | `skills/code-review/orchestration.md`, the paragraph opening **A chain of findings that reaches its third finding stops the fixes**, "commits the close blocks of that step together" | H1: the blocks reach the branch at the next point, the commit before the preflight. It caught nothing: the gate reads them from that commit. It cost a commit of records alone where a chain stopped (round 2 finding 3) |
| The commit of the framer's route's close blocks in one commit of their own | `skills/code-review/orchestration.md` *The framer's route*, the row *The record*, "commits every such block in one commit" | H1: the blocks wait for the commit before the redesign's `crafter` spawn, the next point; a framer's spawn is no point. It caught nothing: the framer reads the blocks uncommitted. It cost a commit of records alone on each such route (round 2 finding 3) |

Framed 2026-12-14 by framer, before the build.
