# Design: the definitions trimmed against the measured run (#1748, #1756)

## Grounding

The tree as read at `cbebc186c`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **A document is cut by who opens it and at which step** | A party pays for each byte of each file it opens, so a second statement of a rule is counted against the texts one agent has opened by the step it acts on the rule. The first `chosen` row of `frame/plan.md` *Alternatives considered* stands on it. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A change removes in the same commit what stood on the old fact, a test pin among it, and less text means nothing said twice and not fewer lines. *Scope* item 4 and the `chosen` row on the pins stand on it. |
| `docs/running/the-agent-set.md` *What each party writes, and when*, the paragraph opening **A build phase leaves a record, the way a review round does.** | A removal this frame does not name is written in the phase record that made it. *Scope* item 5 stands on it. |
| `evals/README.md` *The behaviour suite — `behaviour/<agent>/`* | `compare` refuses a pair of sides whose trees of `evals/behaviour/<agent>/` differ, and its three pass rules judge the shape and reach graders pooled, while the truth graders judge nothing. H2 and Q1 of `frame/questions.md` stand on it. |

The facts the plan stands on:

- **G1, the preloads against `v0.45.0`** (executed, at `cbebc186c`, with the `agents/` and `skills/` trees of `v0.45.0` extracted under the framer's scratch directory by `git archive v0.45.0 agents skills`): `python3 .github/scripts/release_report.py --against v0.45.0 --at <the extracted tree> --root <the worktree>` printed `preload framer` 48,200 and 48,200, `preload inspector` 40,266 and 41,380, and `preload proofer` 40,811 and 40,811. The proofer's and the framer's preloads are what they were at `v0.45.0`, and the inspector's is 1,114 bytes larger.
- **G2, where the inspector's 1,114 bytes came from** (executed, `git log --oneline v0.45.0..cbebc186c -- agents/inspector.md`): one commit, `a40bc4c78` (#1752), which added to step 3 the read of the lines of `trail/gate.md` that name a file `failing in one run of two`. That text states a rule the definition did not hold before, and the framer's read found no second statement of it.
- **G3, what a preload is** (read, `evals/scripts/noninferiority.py`, the units that read a side's preload): the definition under `agents/` and the `SKILL.md` of each skill its `skills:` list names. The three definitions list `core` and `agent-contract`, whose two files are what they were at `v0.45.0` (executed, `git diff --quiet v0.45.0 cbebc186c -- skills/core/SKILL.md skills/agent-contract/SKILL.md` exited 0).
- **G4, the texts each agent has opened beside its preload** (read, each definition's *Order of work*). The proofer opens `skills/code-review/SKILL.md` at step 1 of every round and `templates/records/sdd-round.md` at step 7. The inspector opens `templates/records/sdd-inspection.md` at step 5, and no step of its definition opens another rule text for every run. The framer opens three sections of `skills/implement/SKILL.md` at step 3 and its three templates.
- **G5, a citation of a heading or a bold lead is held, and a citation of a step number is not** (read, the module docstring of `tests/behaviour/test_a_cited_section_stands_in_its_file.py`): the module reads a backticked path followed by a section in italics, and refuses one whose section is no heading and no bold rule lead of that file. It reads no citation of a step by its number, and files cite the definitions' steps by number, as `docs/forms/the-inspection.md` *The inspection* cites `agents/inspector.md` step 3. H1 stands on it.
- **G6, cases pin words of the three definitions** (executed, `git grep -l -E 'agents/(proofer|inspector|framer)\.md' -- tests` at `cbebc186c`, then read at the places named here). The listing names files under `tests/text/`, `tests/behaviour/` and `tests/skills/`. Four of the pins hold a repetition in place on a recorded ground, and the sentences they hold stay:
  - `tests/behaviour/test_waiver_decided_at_start.py` holds every definition's sentence on `AskUserQuestion` to one spelling, so the framer's *Never* bullet on asking a person stays beside the rule **You ask nobody anything.**;
  - the same file holds the words `picked from the index` in `agents/framer.md`, so that clause of **A design states its rule changes.** stays;
  - `tests/text/test_the_rules_have_one_owner.py` holds the proofer's sentence on what comes due once a round leaves nothing open, which the proofer writes into its hand-back;
  - `tests/behaviour/test_the_inspector_inspects.py` holds the first sentence of the inspector's rule **The inspection covers HEAD, and a re-run audits what came after.**, on the ground of #969 round 1 finding 1, an inspector that kept an earlier verdict over a record it had not read.
- **G7, the sentences on how a notice is weighed stand in one file** (executed, `git grep -n -F 'git grep -F' -- docs skills lib templates CONTRIBUTING.md` at `cbebc186c` printed nothing). `agents/proofer.md` step 7 and its rule **A file the change grew past the guide is read for its subjects.** each say which lines of the round records `skills/core/SKILL.md` *The rule a mechanism is kept against* weighs a notice by. No agent acts on either sentence, and no other file states either fact.
- **G8, two graders fell between two sides with no cause in the definition** (read, `agentory/threads/1796136898-proofer-growth-measured-on-one-model/evals/proofer-phase-2.md` *Graders*): from the `v0.44.0` side to the `v0.45.0` side, each of two runs, `truth-1` of `replay-1793411151-r2` went from 1 to 0 and `shape-findings` of `seeded-55b66958` from 2 to 1, while `compare` printed `Verdict: pass`. Q1 stands on it.
- **G9, the eval cases of the inspector hold no fix after the last round** (read, the module docstring of `evals/scripts/rule_cases.py`): its inspector cases are one to clear, one with an untrue pull request body, one with a false `seen red`, one with no broad run recorded and one with a code commit after the broad run. No case holds a records-only fix or a pass small by count. The verdict of the row on moving a rule in `frame/plan.md` *Alternatives considered* stands on it.
- **G10, the table of `skills/implement/SKILL.md` *3. The SDD file set* holds no row for `changelog.md`** (read). Row R4 of `## Removes` keeps that record's clause for this reason.
- **G11, the words rows R11 to R16 name are fewer bytes than G1's 1,114** (executed, a probe script under the framer's scratch directory that measured each span in `agents/inspector.md` at `cbebc186c` with runs of whitespace collapsed): the spans sum to under 900 bytes. Q2 of `frame/questions.md` stands on it.

## Scope

In:

1. `agents/proofer.md` loses the sentences and clauses of rows R1, R2 and R4 to R10 of `## Removes`, and each rule a row names stands at the coordinate that row gives.
2. `agents/inspector.md` loses those of rows R11 to R16.
3. `agents/framer.md` loses those of rows R17 to R19.
4. Each case under `tests/` that pins words a row removes is repointed, in the commit that removes them, to the statement the row names as standing, as the `chosen` row on the pins of `frame/plan.md` *Alternatives considered* states.
5. The build reads each of the three definitions whole once more by the test of the first `chosen` row. A further sentence that passes that test may go, and the phase record names it with the statement that still holds its rule. A row of `## Removes` whose rule the build finds standing nowhere the row says is not cut, and the phase record names it.
6. The answer #1756 asks for, one line for each row of its table. The pull request names each, and `pr.md` quotes this item:

   | Row of #1756 | Answer |
   |---|---|
   | *Rules*: "A file the change grew past the guide is read for its subjects." | Stayed. The rule stands in no other text the proofer opens, and its last sentence is one of the two G7 names. |
   | *Rules*: "**A refusal of the `File length` key is a `must` finding, …**" | Stayed. The rule stands in no other text the proofer opens. |
   | *Rules*: "A round reads where the diff put each subject the frame placed." | Its last sentence went (R10). The rest stayed, standing in no other text the proofer opens. |
   | *Order of work*, the steps | Went: the two sentences of step 3 that point at rules below it (R1), and the two sentences of step 7 that `skills/code-review/SKILL.md` *The record* states (R2). The `kind:` line of step 7 stayed, as #1756 asks. |
   | *Rules*: the paragraph on which records a round reads, and the list below it | Went: the party named beside each record (R4) and the two closing sentences on who reads a sentence first (R5). The list of the records and the rule on a finding stayed. |
   | *Rules*: the leads **A round reads the records a later step acts on, …**, **The implementer's account is a claim.** and **A round after a merge of the base …** | Stayed. Other files cite the first lead (H1), and what 0.44.1 added under the other two states where a finding is located and what a merge round holds against the merged tree, which no other sentence states. The verifying round's second statement of the records read went (R6). |
7. Each sentence of a shipped text outside the three definitions that cites a section of a definition for a statement a row of `## Removes`, or a cut *Scope* item 5 added, took out of that section is rewritten in place to name where the statement stands (`round-1#1`). The fix pass that closes that finding builds it. The places are these, listed by the finding's first `evidence:` command and each citation it printed read against the cuts, which the framer ran again at `b7620dd32` (executed). The list is whole for a citation spelt `agents/<name>.md` and a sample for one that names a definition in other words:
   - `skills/implement/orchestration.md` *What the answer writes*, the paragraph under **The declaration has one more row, and nobody is asked about it.**: it cites the framer's `## Job` for where the framer runs (R17), and names instead *Orchestrator: when a work item is required* and *Under agentic* of its own file;
   - `skills/implement/routing-question.md` *Orchestrator: why the routing question is asked once, at the start*: it cites the framer's `## Job` for a missing `routing.md` being reported and not written (R18), and names instead step 1 of `agents/framer.md` *Order of work* and its *Never*;
   - `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the bullet on an `acted-on record` finding: it cites the proofer's rule on the records for the party that keeps each record (R4), and cites that rule instead for the list of the records, with the keeper of each named by the rest of the same bullet.

   No sentence goes: each is rewritten in place, so the fix adds no row to `## Removes`. A case under `tests/` that pins the words of one of them is repointed as *Scope* item 4 has it.

Out:

- `skills/core/SKILL.md` and `skills/agent-contract/SKILL.md`. Each is part of every agent's preload (G3), and the issue names the three definitions.
- `agents/crafter.md` and `agents/tracer.md`, which the issue does not name.
- The frontmatter of the three definitions. The session that spawns an agent reads the `description:`, and the `skills:` list is the preload.
- Every file under `evals/behaviour/` (H2).
- Moving a rule out of a definition into a file one step opens. The row on it in `frame/plan.md` *Alternatives considered* says why.
- The two sentences of G7. Each states a fact no other file states, so neither is a second statement, and writing them into a document instead is a move.
- The sentences of G6 that a case holds in place on a recorded ground.
- A rule or a check that holds a definition to a size. The issue leaves how a shorter text is shown to read no worse to #1555.
- The plugin version, which this repository moves in a release chore of its own.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the preloads are smaller | Given the built tree and the `agents/` and `skills/` trees of `v0.45.0` extracted beside it, when `.github/scripts/release_report.py --against v0.45.0` prints its table, then the `preload proofer` row and the `preload framer` row each read fewer bytes now than at `v0.45.0`. The `preload inspector` row reads fewer bytes than G1's 41,380, and Q2 of `frame/questions.md` holds the case where it does not read fewer than at `v0.45.0` | the command of G1, run by the build at the phase's commit |
| S2 no rule is lost | Given a row of `## Removes`, when a reader opens the coordinate its last cell names, then the rule the removed words stated stands there, in a text G4 or G3 shows the same agent has opened | the round's read of each row against the diff, and the cases *Scope* item 4 repoints |
| S3 every citation still resolves | Given a file that cites a heading, a bold lead or a step number of one of the three definitions, when its reader opens the definition, then that heading, lead or step stands there (H1) | `tests/behaviour/test_a_cited_section_stands_in_its_file.py` for a heading and a lead; the round's read of the diff for a step number |
| S8 a citation of what a section says | Given a sentence of a shipped text outside the three definitions that cites a definition's section for a statement, when its reader opens the section it names, then the statement stands there (*Scope* item 7) | the round that verifies the fix of `round-1#1`, by the finding's first `evidence:` command run at its target and each citation of a section the diff changed read against the diff |
| S4 no grader is lower | Given the side recorded at `v0.45.0` for an agent and a side run on the built tree over the same suite, on Sonnet 5.5 with `--runs 2` and `--max-cost-usd 45`, when `compare` writes its record, then no grader passes fewer runs on the built side, read as Q1 of `frame/questions.md` has it | the orchestrator's runs named in `frame/plan.md` *Phases* |
| S5 #1756 is answered | Given the pull request, when its reader looks for each row of #1756's table, then the body names what went or why the row stayed | `pr.md`'s quote of *Scope* item 6 |
| S6 a cut the build cannot keep | Given a row of `## Removes` whose rule the build finds in no text the agent has opened, when the phase closes, then the words stand as they stood and the phase record names the row | the phase record, read by the round |
| S7 an older build | Given a repository with an earlier release of the plugin installed, when an agent is spawned there, then it reads that release's definition whole. Nothing of this work reads or writes across releases, and nothing of it holds state a concurrent or interrupted run could leave half written | read: the change is to text files, the three definitions and the skill files of *Scope* item 7 |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Each `## ` heading, each bold lead that opens a paragraph or a step, and each step's number under `## Order of work`, in `agents/proofer.md`, `agents/inspector.md` and `agents/framer.md`, stands in the built tree as it stands at `cbebc186c`: no heading and no lead is reworded or removed, and no step is added, removed or renumbered. | Each file of the tree that cites one of them, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` (G5) |
| H2 | The diff of this work changes no path under `evals/behaviour/`. | `evals/scripts/noninferiority.py compare`, which refuses with exit 2 a pair of sides whose trees of `evals/behaviour/<agent>/` differ, when the orchestrator compares a built side with the side recorded at `v0.45.0` |

## Rule changes

- nothing
  why: the work removes second statements from three agent definitions and repoints the citations of *Scope* item 7 in three skill files, none of which is a document of the policy root, and every heading, lead and step number a policy document cites stands as it stood (H1).

## Removes

Each row names words of a definition by the section they stand in and their opening words. The last cell names the statement that still holds the rule. The wording of a sentence a row merges is the build's.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| R1. The two sentences opening "A record a later step acts on is read for what its reader will do with it" and "A phase record, `gaps.md` `## Not done`" | `agents/proofer.md` *Order of work*, step 3 | Each points at a rule the same file states under *Rules*: **A round reads the records a later step acts on, for what their reader will do with them.**, **The implementer's account is a claim.** and **Earlier rounds carry coordinates, never verdicts.** That a close block's `answer:` is read as a claim stands in `skills/code-review/SKILL.md` *Earlier rounds*, the paragraph opening **A close is confirmed only where the fix covered its class.** |
| R2. The sentences "Write no close block: the fix pass appends it." and "A field stands inside an `iadd` block and nowhere else." | `agents/proofer.md` *Order of work*, step 7 | `skills/code-review/SKILL.md` *The record*, its opening paragraph and its bullet opening "Each finding's section holds one finding block". The step keeps each line a finding's block holds, `kind:` among them, which `tests/skills/test_chain_check.py` reads there. |
| R4. The words "each with the party that keeps it current", and beside each record of the list the clause that names who keeps it, except the clause of `changelog.md` | `agents/proofer.md` *Rules*, **A round reads the records a later step acts on, for what their reader will do with them.** | The sentence of the same paragraph opening "Who writes each record is", which names the two sections that own those facts. The proofer acts on which records it reads and on none of their keepers. The clause of `changelog.md` stays (G10), and so does the clause that `pr.md` is read against the contribution guide and the pull request template, which is a rule of the read. |
| R5. The two sentences opening "This read makes a round the first reader" and "A sentence a fix pass writes after the last round" | `agents/proofer.md` *Rules*, the same paragraph | `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No fix that no round reads*, and `agents/inspector.md` *Order of work* step 4. The inspector acts on them, and the proofer on neither. |
| R6. The clause "the read of the records a later step acts on, by the rule above, stands beside that bound" | `agents/proofer.md` *Rules*, **A verifying round answers the closed findings.** | The sentence opening "A finding round and a verifying round alike read these records" of the rule on the records. The verifying round's bound keeps its words "for the code you review". |
| R7. The clause "Open what an earlier round names instead of searching again" | `agents/proofer.md` *Rules*, **Earlier rounds carry coordinates, never verdicts.** | `skills/code-review/SKILL.md` *Earlier rounds*, its first paragraph. |
| R8. The bullet "Fix the code under review." | `agents/proofer.md` *Never* | `agents/proofer.md` *Job*, "You review and never fix". |
| R9. Of the third bullet, the part on an emoji, a mark quoted from the code and a summary block | `agents/proofer.md` *Never* | `skills/code-review/SKILL.md` *The record*, the bullet opening "The record is written in words". The part on a real absolute path or host stays, which that bullet does not state. |
| R10. The sentence opening "The finding's `kind:` is the one" | `agents/proofer.md` *Rules*, **A round reads where the diff put each subject the frame placed.** | `skills/code-review/SKILL.md` *The record*, the bullet on `kind:`, which gives every finding its value. |
| R11. Three repeats about the stamp: in step 6 the words that the values file is the one write beside `inspection.md` and that the inspector draws nothing; in the first bullet of *Never* the sentence that the values file stands outside the tree; in the last bullet of *Never* the words that the inspector queues the stamp once from its `cleared` | `agents/inspector.md` *Order of work*, step 6, and *Never* | Each fact stands once: *Job* names the two writes, step 6 says once and where `cleared` was written, where the values file is written and that the `Stop` hook draws, and the last bullet of *Never* bars drawing a stamp. |
| R12. The words that say again what `<base>` is, from "and `<base>` the commit the opening resolved" to "report names" | `agents/inspector.md` *Order of work*, step 2 | `agents/inspector.md` *Job*, "every `<base>` below is the commit it prints, never the ref". |
| R13. The sentence "That rule also says how a frame section dated to the framer's commit reads." | `agents/inspector.md` *Order of work*, step 4 | The same step's sentence opening "A statement of the tree in a section dated to the framer's commit". |
| R14. The bullet opening "Take a party's account as a fact" | `agents/inspector.md` *Never* | `agents/inspector.md` *Job*, "never an agent's word and never the summary in the prompt that spawned you", `skills/agent-contract/SKILL.md` rule 5, and steps 3 and 4, which read each party's claim against the tree. |
| R15. The clause "and appends its own verdict block below the earlier ones, which stay as they were" | `agents/inspector.md` *Rules*, **The inspection covers HEAD, and a re-run audits what came after.** | `agents/inspector.md` *Order of work* step 5, "append one verdict block below every block an earlier run left" and "Edit no earlier block". |
| R16. The sentence opening "Bind the result to a tree state" | `agents/inspector.md` *Rules*, **Name the command before you run it, and show the check can fail.** | Step 5's `target:` line, which names the audited commit, and `skills/agent-contract/SKILL.md` rule 4 for a claim that was not run. |
| R17. The sentence opening "You run where the ladder" | `agents/framer.md` *Job* | The `description:` of the same file's frontmatter, which the spawning session reads, and the two sections of `skills/implement/orchestration.md` the sentence cites. A framer that reads it is already spawned and acts on none of it. |
| R18. The clause "`routing.md` is not one of your writes: a missing one is a thing to report, never a thing to write" | `agents/framer.md` *Job* | Step 1 of *Order of work*, which has a missing `routing.md` reported, and the last bullet of *Never*, which bars writing it. The sentence keeps "a write not named here is a write you do not make". |
| R19. The sentence opening "The units inside those files" | `agents/framer.md` *Order of work*, step 6 | The first row of the second column of the table in *Job*, "Outside a handover and a decision, the names and arguments of functions, and the code's internal structure". |

Framed 2026-12-02 by framer, before the build.
