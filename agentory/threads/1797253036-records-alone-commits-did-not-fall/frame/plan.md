# Implementation Plan: a run's records reach the branch at the points where a committed tree is read, one commit at each (#1938)

## Technical context

The tree as read at `8dc9c7ad8`.

- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, *What the answer writes* and *The frame is read against the issue at the spawn*, where H1 stands and three of the orders it replaces stand. Design G1 and G6.
- `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* and *Orchestrator: the run ends with a verifying round*. Design G4 and G7.
- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*. Design G5.
- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* and *3. The SDD file set*; `skills/implement/fix-pass.md` *The narrow set, then the read of the range*; `skills/implement/framing.md` *Rules*; `agents/framer.md` *Never*. Design G10.
- The cases design G11 names, and `CONTRIBUTING.md` *Opening a pull request* for the suites. Design G12.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| One paragraph names the points where a committed tree is read, and each sentence that ordered a record's commit at its own step cites it | A point the paragraph does not name is met in a run, and the orchestrator commits there by the old habit or holds a record past a reader | chosen: design G1 and G3 show that each records-alone commit comes from a sentence that orders a commit at one step, and each such sentence is executed as one commit. The points are built from the readers of a committed tree (design *Scope* item 1), so a reader with no point is a defect a round can name |
| Keep a commit for each record's step, as the earlier work item of #1938 chose and #1941 closed on | The count stays at 11 to 14 commits of records alone a run (design G1). Each such commit is a turn that rereads the committer's context, so the turns the design merges weigh 0.17M to 0.24M and take 25 to 35 seconds a run (design G2) | rejected: the premise that keeps the structure, that a commit costs seconds, holds by minutes and is checked by design G2. The issue's *Asked* 2 asks for the commits, and the reopening reads them. `frame/questions.md` Q1 gives the person this alternative |
| Hold every record uncommitted until the preflight | A crafter builds to a correction row no commit holds, and a session that resumes after a crash finds no committed row (`skills/implement/SKILL.md` *Document layout*, the paragraph opening **A correction row is what the frame states.**). A close block's `fixed` verdict names a commit that does not exist | rejected |
| Each record rides in the code commit of the work it records, as the issue's words put it | A record written after the last round inside a code commit makes that commit owe a round, where a records-alone commit goes to the inspector (`skills/core/SKILL.md` *Judgment is not licence to skip a party*). A Status cell or a close block would name the commit that holds it, which no commit can | rejected |
| Fold each record into the commit before it by an amend | The branch is rewritten, and a commit that a record or a round already names leaves it | rejected: `skills/implement/SKILL.md` *A work item's branch is never rewritten, and a correction is a new commit* |
| A `PreToolUse` hook that refuses a records-alone commit outside a point | Whether a point has passed is a judgment that no line of the plugin's forms gives a script. The hook refuses a correct commit, such as the correction a close is about to name, and the turn it saves is the one it refuses | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against*, a script holds a gate only on a fact it reads exactly |
| An `agentic` command that commits a point's records in one call | The call is a turn like the `git commit` it replaces, which is the cost design G2 measures | rejected |
| The points stand in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, after its numbered steps | The section grows by one paragraph | chosen: the orchestrator reads that section at each step of a ticket, and a document of its own would be one more file opened on every run |
| `routing.md` rides in the work item's first commit, beside the frame where a framer draws one | A session that stops before the first commit leaves `routing.md` uncommitted. A session that resumes in the same worktree finds it there (design row A9) | chosen: design G6 shows that no reader reads it at a commit before then. It returns one commit on each of the three runs (design G1 row a) |
| Keep `routing.md`'s commit first | One commit a run, with no reader before the frame's commit | rejected: design G6 checks the premise that keeps it, and finds it false |
| A reading that proposes nothing has its row in the frame's commit, and the row names the frame as that commit holds it. A reading that proposes something has its row in the fold's commit, after the frame's commit it names | The row of a reading that proposed nothing names no hash | chosen: no script reads the row (`skills/implement/orchestration.md` *The frame is read against the issue at the spawn*). The frame the reading read is the one the row's own commit holds, which `git log` gives. It returns one commit on #1044 and on #1133 (design G1 row c) |
| `agentic pr-body --records` runs on the working tree before the commit that precedes the preflight | A record the preflight refuses still needs a repair commit of its own | chosen: design G5. A record that `agentic pr-body` refuses is repaired inside the one commit, where on #1044 the repair was a commit of its own (design G1 row i) |
| Keep the preflight before `agentic pr-body --records` | Each record `agentic pr-body` refuses costs a repair commit | rejected |
| The record of a round whose fix pass follows waits uncommitted for the pass, and reaches the branch with its closes | A session that resumes during the pass finds the round record uncommitted in the worktree, as it finds the closes today | chosen: design G4. The pass already leaves the record uncommitted, and appends to it (`skills/implement/fix-pass.md`) |
| A phase's Status cell, record, `gaps.md` and `changelog.md` in one commit after its runs, stated in `skills/implement/SKILL.md` *3. The SDD file set* | | chosen: every builder reads that file. On #1044 the crafter split one phase's close into two commits (design G1 row d) |
| State the phase's one commit in `agents/crafter.md` alone | The session that builds a phase reads `skills/implement/SKILL.md` and not the crafter's definition. The session built the phase on #1130 and #1133 | rejected |
| The framer commits nothing, and the orchestrator commits the frame | | chosen: on #1130 and #1133 the framer committed the frame because its spawn prompt asked (design G1 row b). Its commit could not hold `routing.md` or the reading's row, which are the orchestrator's |
| Each further place outside the policy root that states when a record is committed, beyond those design G10 lists | | left to the build: the search of design G10 is a sample. The round stands on what the build finds, and reads it in `trail/phases/phase-1.md` under `## What this phase found` |
| The wording of each changed sentence beyond H1's opening, and which test file holds each new case | | left to the build: no other person, program or later phase reads either. H1 states the words other places cite |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A run's records reach the branch at the points where a committed tree is read, in one commit at each point, and a phase's records reach it in one commit. Design *Scope* items 1 to 7; H1. | `bin/test tests/<file> -q` on each test module the phase touched, and `bin/test tests/text tests/behaviour -q`. Design rows A2 to A9 and A11 are held by cases that read the rule files in the tree. Row A10 is held by the same two suites, whose cases read records committed as before. Row A1, the reopening's promise that the commits of records alone fall on a real run, is a promise a later act first applies. Before the merge, the cases on H1 hold the rule. The later act is the next re-run of #1940's three issues on a release that carries this work. The party is the session that runs that measurement. | d7ea1b321 |

## Overlap with the release

Read on 2026-12-14. Each of the four items had committed its routing on its own branch, and its frame stood as an uncommitted draft in its worktree.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1969, the route of a change that removes tests | `skills/implement/orchestration.md`: its issue asks the route to read `## Removes` before the first round. Its draft names *Under agentic* and *Orchestrator: how the work is routed*. This work changes *What the answer writes* inside the second, step 2 of *Orchestrator: the order inside a ticket*, and *The frame is read against the issue at the spawn* | #1969 | The diff of #1969 is the smaller, and it is a fix. This work rebases its sentences over #1969's paragraphs inside a round it spends anyway |
| #1926, the crafter | `skills/implement/SKILL.md`: its draft names *2. Implement test-first, and let each rule name its test* and *3. The SDD file set*, and this work changes one paragraph of each. #1926 changes the crafter's records, and this work puts the phase's one commit in a sentence the crafter reads | this work | This work's diff is the smaller. #1926's frame and rounds then read the phase's one commit as this work leaves it |
| #1968, the test runs a party repeats | Its issue names the runs of the crafter, the proofer and the inspector, and the broad gate. These stand in `skills/implement/fix-pass.md` *The narrow set, then the read of the range* and `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, where this work changes one sentence and one paragraph | this work | This work's diff is the smaller, and the order of the tail it sets is what #1968's change of the runs reads |
| #1970, where policy edits are written | This work's `## Rule changes` holds two operations. #1970 weighs whether a work item writes its policy edits in its own pull request, which decides how those operations reach `docs/` | this work | Merged before #1970, this work's operations reach `docs/` at the settle under the rule in force. #1970's change then reads them as one more design it applies to |

This plan proposes the order #1969, then this work, then #1926, #1968 and #1970 in the order their own plans give.

## Operational impact

None for a deployer: no migration, no environment variable and no dependency. No form a script reads changes. A run under the changed rules makes fewer commits of records alone. A work item whose records were committed under the old rules is read as before (design row A10).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-14 | What did the reading of the frame against #1938 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading read the frame at `bdf9d120a` against #1938's body, its *Done when* and the reopening comment of 2026-12-14, which names the commits of records alone on #1940's three runs and asks the next framer to read which parties' records still stand in commits of their own. *Grounding* G1 reads that by party, and *Scope* with H1 changes the sentences that order those commits. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-14 | How is `frame/questions.md` Q1 answered while the run goes on? On its default, **Build the points**: the build goes ahead as the frame states it. The owner can reverse it by answering **Close on the cost** before the merge, which stops this work item and closes #1938 with *Grounding* G1 and G2 posted. | Under `agentic` a question the run meets goes on its row's default, and the batch of 2026-12-14 put #1938 in this release to be built. | `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **After the batch, no question for the person holds an `agentic` run** |
