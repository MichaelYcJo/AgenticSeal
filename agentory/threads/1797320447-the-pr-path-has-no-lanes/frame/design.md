# Design: the pull request's path drawn in lanes, and the flow its work gives a user (#1872)

## Grounding

The tree as read at `f0ad3b7a`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Nothing is kept beside the tree to stay in step with it, so no image rendered from the records is committed beside them (plan row A1). A script holds a gate only on a fact it reads exactly, so a step's lane comes from its kind (H1), no edge is drawn to a party the records do not name (plan row A4), and no script judges whether a frame owes a drawing (plan row A8). |
| `skills/core/SKILL.md` *Each agent judges its own target, independently of the others* | The builder draws the flow and the inspector checks it, so the party that checks drew nothing (*Scope* items 6 to 8). |
| `CONTRIBUTING.md` *Running the checks* | The gates are stdlib-only Python and import nothing the suite installs, so the renderer adds no runtime (G1, plan row A1). |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The body's comparison gains a section and the inspector gains a `withheld` reason, so `frame/plan.md` *Operational impact* answers each point and `## Removes` says why nothing goes. |
| `docs/forms/the-inspection.md` *The inspection*, the paragraph opening **Where a work item holds a round record** | The body's drawing holds no run of the gate, no inspection and no step in progress, so the closing records leave it as it was. The lanes keep that (*Scope* item 2, `frame/questions.md` Q2). |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the code and the agents' texts, so each change to `docs/` is an operation of `## Rule changes`, written by the build in this pull request. |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, the paragraph opening **A record a template starts carries no HTML comment** | The new record starts from a template that holds a heading, placeholders and nothing else (H2). |
| `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* | A pull request that waits on a person's look at the result is merged by no command, so Q1 leaves this pull request's merge to the owner. |

**G1. The plugin has no Node dependency (executed and read).** `git ls-files | grep -i -E 'package\.json|\.js$|\.mjs$|\.ts$|node'` at `f0ad3b7a` printed nothing. `CONTRIBUTING.md` *Running the checks* says the gates are stdlib-only Python, and `README.md` *Install* asks for `git` and Python alone.

**G2. What draws the column the issue reports (executed and read).** `skills/code-review/scripts/run_path.py` writes the Mermaid form as one `flowchart TD` block with one node per step and no `subgraph`, and `skills/code-review/scripts/pr_body.py` places that form in the body's section `## Path of the work item`. `python3 skills/code-review/scripts/run_path.py --mermaid agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run`, run in a `git clone --no-local` of the branch at `f0ad3b7a`, exited 0 and printed `flowchart TD`, eleven numbered nodes, two `gate` and two `inspection` nodes, and no `subgraph` line. The producer stands in the repository and is what the issue asks to change, so the work changes it as the issue asks.

**G3. The kinds of step the drawing holds (read).** The docstring of `skills/code-review/scripts/run_path.py` lists them: `routing`, `frame`, `question`, `judgment`, `frame changed`, `phase`, `round` with its decision `findings?`, `fix`, `gate`, `inspection` with its decision `cleared?`, and the node `end`. H1 places each of them in a lane.

**G4. The body's comparison reads the drawing as text (read).** The docstring of `skills/code-review/scripts/pr_body.py` states that `--check` composes the path's section as the write form does and refuses a body line that differs, and `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* states that the pull request's check compares through the same function. A Mermaid block in the body is therefore compared line by line with no new code. An image would be a file whose bytes the comparison would have to read.

**G5. This repository's pull request check runs the tree's own code (read).** `.github/workflows/hygiene.yml`, the step named `a declared review chain has the round record it claimed`, runs `skills/code-review/scripts/chain_check.py` from the checkout of the pull request. So this pull request's check composes its body with the branch's `pr_body.py`, and its body is composed with `<root>/bin/agentic pr-body`, `<root>` being the branch's worktree.

**G6. How GitHub lays out lanes was not shown (executed).** GitHub draws a `mermaid` block in the reader's browser, so no command shows the picture it draws. Installing a Mermaid renderer into the framer's scratch directory, to render a lane trial locally, was refused by the framer's environment. The look is `frame/questions.md` Q1.

**G7. A commit of the records alone after the last round owes no round (read).** The docstring of `skills/code-review/scripts/chain_check.py`'s records arm judges, after the last record's `target:`, only the commits that touch a path outside the work item's records. A commit that adds `user-flow.md` alone is read by the inspector.

**G8. `user-flow.md` is no closing record (read).** `skills/code-review/scripts/chain_check.py` names the closing records as `trail/gate.md`, `inspection.md`, `pr.md` and each `pr.<lang>.md`. A commit of `user-flow.md` after a `cleared` verdict therefore lapses the inspection, so the drawing is written before the inspector runs.

**G9. What refuses a copied line (read).** The docstring of `skills/code-review/scripts/pr_body.py` refuses a copied record's line that opens a fence no line of its record closes, that holds an issue-closing keyword outside a fence, or that equals the body's fixed heading line, and refuses any line of the work item's directory that names this machine's paths. H4 gives the new section's lines the same refusals.

**G10. The list under the drawing is already one short line a step (executed and read).** `gh issue view 1873` printed `CLOSED` on 2026-12-07 in milestone `release: 0.51.5`, and `skills/code-review/scripts/run_path.py`'s docstring, *What each step holds*, states the one-line list. The issue's second complaint is done.

**G11. A case holds the body's drawing still across a withheld verdict (read).** `tests/skills/test_run_path.py` *Test_section*, the case `test_accepts_the_same_placed_rows_after_the_gate_the_inspection_and_merges`, writes a `withheld` verdict block and asserts the section is unchanged. Drawing withheld inspections in the body would narrow it (Q2).

**G12. The repair after a withheld verdict names no party in a record a script reads (read).** `agents/inspector.md` step 4 and `skills/code-review/gate-to-pull-request.md` give a `withheld` verdict to the orchestrator's broad run, a fix pass or a fold, by what it names, and no field of `inspection.md` or `gaps.md` names which one answered.

**G13. An inspector eval case changes the suite (read and executed).** `evals/README.md` *The behaviour suite* refuses to compare two sides whose `evals/behaviour/<agent>/` trees differ, so a new inspector case needs a new baseline. `git grep -c 'flowchart\|Path of the work item' f0ad3b7a -- evals` printed nothing, so no case holds the drawing today.

**G14. The documents the operations change stand under the ceiling (executed and read).** `agentory/config.json` sets `Document token ceiling` to `25000`, and `tests/behaviour/test_this_repository_passes_its_own_checks.py` names a document past it without failing. `wc -c` at `f0ad3b7a` gave `docs/forms/the-inspection.md` 19180 bytes, `docs/layout/the-record-layout.md` 19315, `docs/running/the-agent-set.md` 24442 and `docs/checks/the-pull-request-check.md` 24590.

## Scope

In:

1. **Lanes.** The Mermaid form of `skills/code-review/scripts/run_path.py` draws the steps in lanes as H1 states, for `agentic path --mermaid` and for the body's section alike (S1 to S4).
2. **The body's section keeps its steps.** It still holds no run of the gate, no inspection and no step in progress, so S4 holds as it does today. Whether withheld inspections are drawn there is `frame/questions.md` Q2.
3. **The record of the flow.** `agentory/threads/<work-item-id>/user-flow.md` in the form H2 states, its template `templates/records/sdd-user-flow.md`, and its row in `skills/implement/SKILL.md` *3. The SDD file set*.
4. **The frame says whether the drawing is owed.** `templates/records/sdd-design.md` gains the section H3 states, and `agents/framer.md` *Job* names it in the bullet of `frame/design.md`.
5. **The body shows the flow.** `skills/code-review/scripts/pr_body.py` writes the section H4 states (S5 to S7).
6. **The orchestrator asks for the drawing.** `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* gains the step: where `frame/design.md` `## User flow` says the work changes a flow a user follows, once no round follows and before the inspector's spawn, the orchestrator resumes the crafter that built the last phase to write and commit `user-flow.md` from the code at HEAD, or writes it itself where `routing.md` answers `Implementation` with `the session` (S8). The same holds after an inspector's `withheld` verdict over the drawing.
7. **The builder draws it.** `agents/crafter.md` *Job* names `user-flow.md` among its writes and says when it writes it, as item 6 states.
8. **The inspector checks it.** `agents/inspector.md` step 4 adds `user-flow.md` to the outgoing records, and gives a `withheld` reason where `## User flow` owes a drawing and `user-flow.md` does not stand at HEAD, and where the drawing shows a step, a decision or an outcome that HEAD or the issue contradicts (S9, S10).
9. **The policy.** The operations of `## Rule changes`.
10. **The other texts that state the drawing's form or the body's sections.** The docstrings of `skills/code-review/scripts/run_path.py` and `skills/code-review/scripts/pr_body.py`, rewritten to H1 and H4. The rest of the search for those facts holds as it stands: `lib/mermaid_label.py`'s docstring says only that the body carries a fenced `mermaid` block, `skills/code-review/gate-to-pull-request.md` says the body holds the path's drawing at HEAD, and the `mermaid` block of `README.md` and `README.ko.md` draws the process and not a work item's path.
11. **This work item's own drawing.** This work changes the flow a person follows, so its `## User flow` below owes `user-flow.md`, which phase 3's runs on the real path write and show.

Out:

- **A renderer of the plugin's own, or archify.** `frame/plan.md` *Alternatives considered* row A1 and the rows under it give why. Q1 lets the owner send the path to a renderer of the plugin's own after looking at the lanes.
- **The list under the drawing.** #1873 made it one short line a step (G10).
- **The text form of `agentic path`.** A terminal shows no lanes, and the issue asks for none there.
- **A drawing made at the frame.** The issue does not ask for one: the frame's text states the intended flow, and the rounds read the code against it.
- **An eval case of the inspector withholding over the drawing.** It would change the inspector's suite (G13), so a run shows it (phase 3).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 Lanes in the body | Given a work item that holds a round record, when `agentic pr-body` composes its body, then the section `## Path of the work item` holds one `mermaid` block in the form H1 states, with the same steps, numbers, answers, edges back and list as before, and `agentic pr-body --check` of that body exits 0. | `tests/skills/test_run_path.py`, `tests/skills/test_pr_body.py`; the run of phase 1 on a work item of the tree |
| S2 Lanes in the command | Given any work item, when a person runs `agentic path --mermaid`, then the block is in the form H1 states, each run of the gate and each inspection stands in the lane of the parties that check, and the marked step keeps its mark. The text form is unchanged. | `tests/skills/test_run_path.py`; the run of phase 1 |
| S3 A pass and a refusal | Given a round answered `findings? yes` and one answered `no`, or an inspection answered `cleared? no` and one answered `yes`, when the drawing is drawn, then the decisions answered `yes` to `findings?` or `no` to `cleared?` carry one colour and the decisions answered otherwise carry another. | `tests/skills/test_run_path.py` |
| S4 The closing records leave the body's drawing | Given a work item whose body was composed after its `cleared` verdict, when a commit touches only `trail/gate.md` or `inspection.md`, or the base is merged in, or the pull request's check reads the merge ref, then the section is the same line for line, as today. | the existing cases of `tests/skills/test_run_path.py` *Test_section* and `tests/skills/test_pr_body.py`, run unchanged |
| S5 An older body | Given a body composed by a release before this work, when the check of this release reads it, then each line of the section that differs is refused naming the body's line and the drawing's, as any differing line is; where the newest gate record names another release than the one composing, `agentic pr-body` prints its line naming both. | `tests/skills/test_pr_body.py`; `frame/plan.md` *Operational impact* |
| S6 The flow in the body | Given `user-flow.md` in the work item's directory, when `agentic pr-body` composes the body, then the section H4 states holds every line of the file after its title, and `--check` refuses a body line of it that differs, naming it. Given no such file, the body holds no such section and no line naming its absence. | `tests/skills/test_pr_body.py`, with a work item whose `user-flow.md` is `templates/records/sdd-user-flow.md` as the tree holds it, filled |
| S7 A drawing that would break the body | Given `user-flow.md` holding a fence it never closes, an issue-closing keyword outside a fence, a line equal to the body's fixed heading line, or a path of this machine, when `agentic pr-body` composes the body or `--records` reads the records, then it refuses at that line of `user-flow.md`, as G9 gives for any copied record, and writes no body file. | `tests/skills/test_pr_body.py` |
| S8 The drawing after the last round | Given a frame whose `## User flow` owes the drawing, when the rounds end, then the builder commits `user-flow.md` alone, the chain check owes no round for that commit (G7), and the inspector reads it. A commit of it after a `cleared` verdict lapses the inspection (G8). | `skills/code-review/orchestration.md`, read; phase 3's run (a) |
| S9 The inspector withholds | Given a frame whose `## User flow` owes the drawing, when the inspector runs and `user-flow.md` does not stand at HEAD, or it draws a step, a decision or an outcome that HEAD or the issue contradicts, then the verdict is `withheld` with a reason naming `user-flow.md`. An interrupted builder that committed nothing leaves the first case. | phase 3's run (b) |
| S10 A frame that owes nothing | Given a frame whose `## User flow` says the work changes no flow a user follows, or a frame written before this work with no such section, when the inspector runs, then no reason names the absence of `user-flow.md`. A `user-flow.md` that stands there anyway is read against HEAD like any outgoing record. | `agents/inspector.md` step 4, read by the proofer |

## User flow

The work changes two flows. A person reviewing a pull request of a work item with rounds reads the path in lanes, and, where the frame owes it, a drawing of what the merged work gives a user. A run whose frame owes the drawing gains a step after its last round: the builder draws, then the inspector reads the drawing against the tree and the issue. This work item owes `user-flow.md`.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The lane form.** The Mermaid form is one fenced block opening "```mermaid", then `flowchart LR`, then three `subgraph` blocks, one per lane, declared in this order: the lane of the person and the orchestrator, holding `routing`, each `question` and each `judgment`; the lane of the parties that build, holding `frame`, each `frame changed`, each `phase` and each `fix`; the lane of the parties that check, holding each `round` with its `findings?` decision, each `gate` and each `inspection` with its `cleared?` decision. An `end` node stands in the lane of the decision it follows. Each node keeps the id, label and number it has today, and each edge, answer and edge back is drawn as today. A decision answered `yes` to `findings?` or `no` to `cleared?` is in one `classDef` class, and one answered otherwise in another; the marked step keeps its own. Each lane's title names its parties in ASCII, and every fixed character of the block is ASCII. | the person reading the body or the command's output; `agentic pr-body --check` and the pull request's check, which compose it with the same code; phase 2's build, whose section stands beside it |
| H2 | **`user-flow.md`.** The file is `agentory/threads/<work-item-id>/user-flow.md`. Its first line is `# User flow: <work item>`, as the design's title names the work item. After it stand the builder's lines: at least one fenced block opening "```mermaid" that holds a Mermaid `flowchart` of the steps a user takes through what the merged work gives, each node a step the user takes or a result the user sees, each decision with its answers on its edges, drawn from the code at HEAD; prose lines may stand beside the block. The template `templates/records/sdd-user-flow.md` holds the title line with its placeholder and an empty `mermaid` block with a placeholder node, and nothing else. | phase 2's `pr_body.py`, which copies every line after the first; phase 3's crafter, which writes it, and its inspector, which reads it |
| H3 | **`## User flow` in `frame/design.md`.** A level-2 section spelt `## User flow`, standing after `## User scenarios & acceptance`. It holds either one sentence saying the work changes no flow a user follows, or prose naming the user, the flow the work changes, and that the work owes `user-flow.md`. No script reads it. A design that holds no such section owes no drawing. | phase 3's texts: the orchestrator's step, the crafter and the inspector; the framer that writes it |
| H4 | **The body's section of the flow.** Where `user-flow.md` stands in the work item's directory, `agentic pr-body` writes a section of its own: its heading, one fixed line naming `user-flow.md` as the source, and every line of the file after its first, each copied whole. It stands after the section `## Path of the work item` where the body holds one, otherwise in the place that section would take, and before the fold. It is outside every fold and never folded. Each line of it meets the refusals G9 lists, at its line of `user-flow.md`. Where the file does not stand, no section and no line about it is written. `--check`, `--records` and the pull request's check compose it as the write form does. | the person reading the body; `agentic pr-body --check` and the pull request's check; phase 3, whose texts cite the section |

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: The flowchart holds each step's number and kind, the answers of the decisions and the edges back, and
  to: The flowchart draws the steps in lanes, one for each kind of party that took a step, time running left to right: the person and the orchestrator (the routing, each question and each judgment), the parties that build (the frame, each change of the frame, each phase and each fix), and the parties that check (each round with its decision). A reader sees that the parties that check built nothing, and that a round's findings go to the lane that fixed them. Each lane is a Mermaid `subgraph`, so GitHub draws the lanes from the body's text, the body's comparison reads them line by line, and the plugin needs no renderer and keeps no image beside the records (#1872). The flowchart holds each step's number and kind, the answers of the decisions, coloured for a pass or a refusal, and the edges back, and
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: and adds each run of the gate, each inspection and the step that has no record yet.
  to: and adds each run of the gate and each inspection, in the lane of the parties that check, and the step that has no record yet.
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: the parts of the frame a script or a human output reads, `changelog.md` and the rows of `gaps.md` `## Not verified`.
  to: the parts of the frame a script or a human output reads, `changelog.md`, `user-flow.md` and the rows of `gaps.md` `## Not verified`.
- add
  file: docs/forms/the-inspection.md
  section: The inspection
  to: **Where a work item's frame says the work changes a flow a user follows, its body draws that flow, as the builder drew it from the code after the last round and as the inspector read it against the tree and the issue.** The frame says so in `frame/design.md` `## User flow`, and a design without that section owes no drawing. The builder writes `user-flow.md` at the work item's top, from `templates/records/sdd-user-flow.md`, once no round follows and before the inspector runs. A reviewer then reads what the merged work gives a user from a drawing, where before the diff was the only source. The builder draws it and the inspector checks it, so the party that checks drew nothing (`docs/running/the-agent-set.md` *What each party writes, and when*). `agentic pr-body` copies every line of the file after its title into a section of its own, after the path's drawing and before the fold, outside every fold and never folded, and refuses a line of it where it refuses a line copied from any record. A work item with no such file has no such section. The drawing is Mermaid source, which GitHub draws from the body's text, so the body's comparison reads it line by line and no image stands beside the records (#1872).
    check: tests/skills/test_pr_body.py
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: `screenshots/` at HEAD, and, where the work item holds a round record, the flowchart of its path with what each step did listed under it.**
  to: `screenshots/` at HEAD, where the work item holds a round record, the flowchart of its path in lanes with what each step did listed under it, and each line after the title of the work item's `user-flow.md` where it stands.**
- add
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  to: | `user-flow.md` | which flow the merged work gives a user, drawn by the builder from the code after the last round where `frame/design.md` `## User flow` says the work changes one; `agentic pr-body` copies it into the pull request body |
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: (`gaps.md`, `changelog.md`, `inspection.md`, `pr.md`, and `pr.<lang>.md` where the two language keys differ) and `screenshots/`
  to: (`gaps.md`, `changelog.md`, `inspection.md`, `user-flow.md` where the frame owes it, `pr.md`, and `pr.<lang>.md` where the two language keys differ) and `screenshots/`
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: `pr.md` and `pr.<lang>.md` are read whole by `agentic pr-body` and by the pull request's reader.
  to: `pr.md` and `pr.<lang>.md` are read whole by `agentic pr-body` and by the pull request's reader. `user-flow.md` is read whole by `agentic pr-body`, by the inspector against the tree and the issue, and by the pull request's reader.
- add
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  to: **Where the frame says the work changes a flow a user follows, the party that builds draws that flow once the rounds end, and the inspector checks the drawing.** The drawing is `user-flow.md`, written from the code at HEAD after the last round, so it shows what the merged work gives a user and not what the frame intended. The inspector reads it against the tree and the issue and withholds where they disagree or where the frame owes it and it is missing. So the party that drew is not the party that checks, as with every other record a builder writes. A drawing at the frame is not asked for: the frame's text states the intended flow, and the rounds read the code against it (#1872).

## Removes

- nothing
  why: The work adds a lane form to an existing drawing, a section the body's existing comparison reads, and one `withheld` reason, and removes no mechanism. The candidate weighed was the frame's prose statement of the intended flow, which the drawing could stand in for. It stays: the rounds read the code against it before the drawing exists, and the drawing is made after the rounds from the final code, so each serves a different reader at a different step.

Framed 2026-12-15 by framer, before the build.
