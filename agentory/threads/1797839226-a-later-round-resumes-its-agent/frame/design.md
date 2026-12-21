# Design: a later round, fix pass or inspection resumes its agent below the threshold (#2082)

## Grounding

The tree as read at `a35a89a90`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Each agent judges its own target, independently of the others* | The independence the core asks is from the other parties' verdicts. A resumed proofer or inspector still reads the other parties' records as claims. What it must not carry across a resume is a verdict of its own, and *Scope* items 3 and 4 say so (A9, A12) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | One fact stands in one place. The threshold and the command that reads it stay in the fix pass's paragraph, and the new rule cites them (A1, A4). `## Removes` answers what the rule takes out |
| `agents/proofer.md` *Earlier rounds carry coordinates, never verdicts* | Its table already re-derives every verdict at every round. A resumed proofer's own context is held to the same table (*Scope* item 3) |
| `agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them* | A verifying round reads those records at its target, each to its end. A resumed proofer reaches the same reading from its context and the records' diff since its last target (A9) |
| `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* | A re-run already reads only the newest block's reasons and what changed since it. The rule holds for a resumed inspector as it stands, and *Scope* item 4 adds what its context carries |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the orchestrator's and the parties' texts under `skills/` and `agents/`, not the policy root. The rules it changes in the policy root are rows of `## Rule changes`, which the build writes in its own pull request |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A pull request that adds a rule names what it removes, or says why nothing can go. `## Removes` answers it |
| `skills/implement/merge-order.md` *Orchestrator: the order the work items of a release merge in* | `frame/plan.md` *Overlap with the release* states the order against #2069 |

**G1. Only the fix pass has a rule for resuming, and no text says when a proofer or an inspector is resumed** (`executed`). `git grep -l -i resum a35a89a90 -- skills agents docs README.md CONTRIBUTING.md templates ':!*.ko.md' ':!docs/experiments'` lists `agents/crafter.md`, `docs/layout/the-record-layout.md`, `docs/releasing/branch-and-release.md`, `docs/running/measuring-a-run.md`, `skills/code-review/SKILL.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md`, `skills/implement/SKILL.md`, `skills/implement/decisions-after-the-frame.md`, `skills/implement/fix-pass.md`, `skills/implement/frame-reading.md`, `skills/implement/orchestration.md`, `skills/implement/scripts/agentic.py`, `skills/verify/orchestration.md` and `skills/verify/scripts/session_cost.py`. Each of their lines was read. The resumes they state are the crafter's: for a fix pass and for the drawing `user-flow.md`, in `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* and *Orchestrator: the run ends with a verifying round*, and the crafter's own step 1 in `agents/crafter.md`. A framer is never resumed for a fold (`skills/implement/decisions-after-the-frame.md`). The other lines name a session that resumes a run, the meter's slices of a resumed file, or cite the fix pass's heading. No line names a proofer or an inspector.

**G2. The fix pass's threshold is 806,241 tokens of the implementer's largest per-turn context, read with `agentic cost --segments <the implementer's agent-*.jsonl>` from its `context` column** (read, `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **A fix pass resumes the implementer**). Its source is the phase 1 record of #945, in commit `5daa931ff` (`git show`, `executed`; `main` and `release/next` hold it): the largest context a fresh crafter reached in the 0.22.0 run, over 49 fresh spawns.

**G3. What the agents of milestone `release: 0.66.0` spent** (read: the per-agent tables in the comments on #2065, #2066, #2067 and #2068, printed by `gh issue view <N> --json comments` on 2026-12-21; each comment labels its figures `executed`). In cache-read tokens:

| Act | Fresh spawn | Resumed agent |
|---|---|---|
| A finding round, round 1 | 15,083,547 (#2065); 10,069,933 (#2066); 6,617,764 (#2068) | none ran resumed |
| A verifying round | 3,678,651 (#2065 round 2); 7,645,039 (#2066 round 2) | 5,923,820 for rounds 2 to 4 together (#2068); 15,431,187 for rounds 1 and 2 together (#2067) |
| A first inspection | 11,435,372; 12,255,105; 4,281,180; 3,912,367 | none ran resumed |
| A later inspection | 1,520,756 (#2065, second run) | 5,663,207 for the second and third runs together (#2068) |

The largest context of one turn of any proofer or inspector there was between 89,277 and 283,694 tokens, below the threshold of G2. Each fix pass the tables name ran in a resumed crafter. The samples are one or two runs of each kind, and their repairs differ in size.

**G4. What produces the cost difference** (read). A fresh agent pays its definition and the skills its list injects at every spawn (`docs/running/the-agent-set.md` *What a spawn costs*), then the reading its order of work gives: a proofer opens `skills/code-review/SKILL.md` (step 1) and reads each record whole at its target (step 6). A resumed agent pays its whole earlier context on every turn (`docs/running/measuring-a-run.md` *The unit is a segment, and a segment has its own transcript*). Neither is what the issue asks to change. What it asks to change is the case-by-case choice between them, and that choice is produced by the absence of a rule in G1. The issue's ask is the producer's change (`agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named*, its third item).

**G5. A resumed agent writes one transcript file, and the release posts a work item's cost reading by file** (read). `agentic cost --segments` answers per slice of a resumed file (commit `5daa931ff`, the line of its message on `--segments`). `skills/verify/scripts/session_cost.py`, the comment above `POSTED_NAME`, leaves out each transcript a comment already names on a `# <file name>` line. `skills/verify/orchestration.md` *Measure the run, and feed the flow log* has the run's reading posted when the work item's last segment hands back, and has the release post "a segment that ran after this comment". A slice run in a file that the comment already names is posted by neither.

**G6. Where the later acts start** (read). The verifying round: `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, the paragraph opening **Whether a round follows a fix pass is read off the chain check, not judged by eye**, where the orchestrator spawns it. The inspector's runs after its first: `skills/code-review/gate-to-pull-request.md`, in several paragraphs that say "spawn the inspector again", and `skills/code-review/merge-of-the-base.md`, after a merge of the base. Each of those runs passes the paragraph opening **Every spawn of the inspector follows the preflight** of `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*. A verifying round also starts at five more places, which round 1's finding 2 names and its fix pass cites the rule at.

**G7. Two sentences state that a verifying round costs close to a finding round** (read): the `Target` row of the table in `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, and `skills/implement/agentic-route.md`, the paragraph opening **An issue's parts may be routed as separate work items**. Each states the cost of a proofer that reads the frame and the inherited records afresh.

**G8. The policy root states the threshold's use once** (read): `docs/running/measuring-a-run.md` *The unit is a segment, and a segment has its own transcript* says the orchestrator reads the largest turn before it resumes an implementer for a fix pass. The file has no `.ko.md` edition (`ls docs/running`, `executed`).

**G9. A round's clone and scratch directory are named for its round** (read, `agents/proofer.md` *Rules*, the rule opening **The clone is named for the work item and the round**), so a resumed proofer's round makes its own.

**G10. `docs/running/the-run.md` *The run* says a verifying round "is spawned after the last fixes are committed"** (read). The sentence states when the round starts. The policy root outranks the skills (`skills/implement/SKILL.md`), so *Scope* item 8 writes into this sentence what the word means in each text of the plugin for a later round, fix pass or inspection.

**G11. Three test files pin the fix pass's section by its heading** (`executed`, `grep -rn` over `tests` for the heading's words): `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_review_axes.py` and `tests/text/test_close_blocks_reach_the_record_through_the_command.py`. The heading cited in `skills/implement/SKILL.md`, `skills/implement/fix-pass.md`, `skills/implement/frame-reading.md`, `skills/implement/decisions-after-the-frame.md`, `skills/code-review/SKILL.md` and `skills/code-review/orchestration.md` (G1's listing) stays, so each citation holds (A3).

**G12. `agents/crafter.md` step 1 already tells a crafter resumed into a fix pass not to open the skill parts again** (read). The proofer's rule of *Scope* item 3 takes the same course for the files of the plugin that its context holds.

## Scope

In:

1. **The rule.** `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gains a paragraph after the one opening **A fix pass resumes the implementer**. It states S1 and S2. It cites that paragraph's threshold and command and does not restate them. The section keeps its heading (A3). What the word "spawn" means in every other text for a verifying round, a fix pass or an inspection after the work item's first is stated once, in the policy root, by *Scope* item 8, and this paragraph cites it; a sentence that names such a start a spawn then says the rule and is not rewritten. This was decided after round 2, which found the word in seventeen more sentences of the tree, and placed in the policy root after round 3, which found that a definition in a skill cannot gloss the documents that outrank it; one definition replaces rewriting each, as `skills/core/SKILL.md` *The rule a mechanism is kept against* has a fact stand in one place.
2. **The steps that start the acts cite it.** In `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, the sentence where the orchestrator spawns a verifying round cites item 1's paragraph. `skills/code-review/gate-to-pull-request.md`, in the paragraph opening **Every spawn of the inspector follows the preflight**, says that each run of the inspector after the work item's first, by that file or by `skills/code-review/merge-of-the-base.md`, is a resume or a fresh spawn as item 1's paragraph gives (S3).
3. **The resumed proofer.** `agents/proofer.md` *Rules* gains a paragraph after the rule opening **A verifying round answers the closed findings**. It states S4. The order of `skills/code-review/SKILL.md` *Two stages, in order*, the code before the framer's account, binds a finding round, whose ground is a build held to its frame (`docs/running/the-agent-set.md`, #1924); a verifying round reviews the fix diff against the findings it answers, and a resumed proofer reads it with the frame in context, as *Two stages, in order* says where it states the order. The step 6 and *Rules* sentences of `agents/proofer.md` that have every round read each record whole say so of a finding round and a fresh verifying round, and the resumed proofer's paragraph gives what it reads. Decided by the orchestrator after round 6 (finding 2's option (a)).
4. **The resumed inspector.** `agents/inspector.md` *Rules*, the rule opening **The inspection covers HEAD, and a re-run audits what came after**, gains the sentence of S5.
5. **The cost statements.** The two sentences of G7 are rewritten in place, so the cost each states is that of a verifying round run by a fresh proofer (S6).
6. **The policy root.** The build writes the rules of the first two rows of `## Rule changes` into `docs/running/measuring-a-run.md` and `docs/forms/the-inspection.md`.
7. **The cases.** A case pins each of S1 to S6 in the file the tree holds. Each is seen red with its sentence deleted (contract rule 15).
8. **Phase 2: the definition in the policy root, and the count of segments.** Approved by the owner on 2026-12-21 after round 3 stopped the fixes. `docs/running/the-run.md` *The run*, at the sentence of G10, states that a sentence of the plugin that calls a verifying round, a fix pass or an inspection after the work item's first spawned, and neither calls it fresh nor sets it against a resume, means the start the paragraph of *Scope* item 1 gives, a resume or a fresh spawn; the last row of `## Rule changes` states it, and the build writes it. The sentence of *Scope* item 1 that defined the word cites that sentence instead. The row `Segments: count, minutes and tokens per kind` of `skills/verify/orchestration.md` takes its count from the rows of `agentic cost --work-item`, one per segment and one per slice of a resumed agent's transcript, and never from a count of the transcripts. A case pins each.

Out:

- **A framer's fold.** A fold stays a fresh framer's (G1). The issue names rounds, fix passes and inspections.
- **A threshold of its own for a proofer or an inspector.** The issue names the fix pass's threshold, and Done when 2's reading is where a number of their own would come from (A5).
- **The meter.** `skills/verify/scripts/session_cost.py` keeps naming a reading by file. S2 keeps the release's posting whole with a fresh spawn in its place (A13, A14).
- **A phase.** Each phase stays a fresh crafter, as the section's first paragraph states.
- **`agents/crafter.md`.** Its step 1 already serves a resumed fix pass (G12).
- **Done when 2.** It is a reading of the next milestone, which `routing.md` *Why this way* leaves outside this run, and `frame/plan.md` *Phases* names its party.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the resume | Given a work item's fix pass, verifying round or inspection after its first, when the orchestrator starts it, then item 1's paragraph has it resume one agent. For a fix pass that is the implementer, as the fix pass's paragraph names it. For a verifying round it is the proofer that wrote the round record the round answers. For an inspection it is the inspector that ran last for the work item. Each agent is one of the same work item, so two work items run side by side resume none of each other's. The resume holds only while that agent's largest per-turn context is below the threshold of G2, read with the same command on that agent's own transcript | a case reading the section in the tree |
| S2 the fresh spawns | The same paragraph names where a fresh spawn is owed. A finding round is a fresh proofer: the work item's first round, and the first round that reviews a new design, as *Orchestrator: the run ends with a verifying round* names that round. A context at or above the threshold takes a fresh spawn. So does an agent the harness can no longer resume, as on a new day or another machine. So does an act of any of the three after the work item's cost reading has been posted (G5). A new phase stays a fresh crafter | a case reading the section in the tree |
| S3 the steps cite the rule | The verifying round's spawn sentence and the paragraph opening **Every spawn of the inspector follows the preflight** each cite item 1's paragraph | a case reading the two files in the tree |
| S4 the resumed proofer | `agents/proofer.md` states what a proofer resumed for a verifying round does. It works in a clone at the new target, in the new round's scratch directory (G9). It reads again the record of the round before, first, then the issue, the fix diff with the code it calls, and each record a later step acts on that the range since its last target changed, as `git diff <its last target>..<target> -- agentory/threads/<item>/` shows it. It re-runs each closed finding's `evidence: executed` line. It does not open again the plugin's files its context holds. What its context read at an earlier target carries as the *Carried* column of *Earlier rounds carry coordinates, never verdicts* carries an earlier record. It reaches each verdict again at the new target, a close of a finding it raised and an axis it found clean among them, and it judges each record sentence it holds against the fix diff | a case reading the file in the tree |
| S5 the resumed inspector | `agents/inspector.md` says that a resumed inspector reads what the rule of the re-run gives, whether it was resumed or spawned fresh. What its context holds of the earlier audit tells it where to look, and no row of it is a result at HEAD | a case reading the file in the tree |
| S6 the cost statements | The two sentences of G7 state the cost of a verifying round run by a fresh proofer, and neither states it of every verifying round. `docs/running/measuring-a-run.md` states that the orchestrator reads the largest turn before each of the three resumes | a case reading the three files in the tree |

## User flow

The work changes no flow a user follows: which agent runs a later round or inspection is a choice inside the run.

## Data & interfaces

The work has no handover. It is two phases, the second approved by the owner after round 3 (*Scope* item 8), and their texts are read by the parties of the run as the results of *User scenarios & acceptance*.

## Rule changes

| Rule | Document |
|---|---|
| The orchestrator reads an agent's segments before it resumes an implementer for a fix pass, a proofer for a verifying round or an inspector for an inspection after the work item's first | `docs/running/measuring-a-run.md`, the heading *The unit is a segment, and a segment has its own transcript* |
| After a failed broad run, and where a run block of `trail/gate.md` appended after the verdict names a file the block the inspector read does not, the orchestrator starts the inspector again, by resume or a fresh spawn as the rule gives | `docs/forms/the-inspection.md`, the heading *The inspection* |
| A sentence of the plugin that calls a verifying round, a fix pass or an inspection after the work item's first spawned, and neither calls it fresh nor sets it against a resume, means the start the rule gives, a resume or a fresh spawn | `docs/running/the-run.md`, the heading *The run* |
| The rule that a round reads the change against the issue and the code before it opens the work item's frame binds a finding round, as `skills/code-review/SKILL.md` *Two stages, in order* states, and every round aims its breakage at the seams its diff touches | `docs/running/the-agent-set.md`, the heading *What each party writes, and when*, the paragraph opening **A finding round reads the change against the issue and the code** |

## Removes

- nothing
  why: The rule replaces a choice the orchestrator already made case by case, both ways in one milestone (G3), with no text for it (G1), so no sentence, check or case stood on it to remove. It adds no mechanism that a script holds. It extends the one threshold the fix pass already reads and adds no second number. The two cost sentences it changes (G7) are rewritten in place.

Framed 2026-12-21 by framer, before the build.
