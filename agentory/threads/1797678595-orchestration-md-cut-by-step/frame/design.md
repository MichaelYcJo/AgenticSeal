# Design: `skills/implement/orchestration.md` cut by the step that opens each part (#2032)

## Grounding

The tree as read at `111cd3fa6`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **A document is cut by who opens it and at which step** | The criterion of every move in *Scope*: a part moves where its opener or its step differs from the file's. Each new file opens by naming the party and the step, and the text that party works from at that step names the file (H1). Text no agent acts on goes to the code's docstring (*Scope* item 9) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A moved part leaves its old file in the commit that writes it into the new one, and each citation of it names the new home in that commit, so no heading stays behind as a pointer (`plan.md` *Alternatives considered*, A2 and A9) |
| `skills/implement/SKILL.md` *Document layout*, the `docs/` row | This work's subject is the skills' text and not the policy root, so each citation in a `docs/` document that a move makes wrong is an operation of `## Rule changes`, and the phase that moves the cited part writes it |
| `skills/settle/rule-changes.md` *Rule changes*, the paragraph opening **An operation on a document whose row in the index** | No document a `file:` below names has a `.ko.md` edition, so no operation carries a second one (G12) |

The rows below are the facts the *Scope* edges, the decisions and the
phases' order stand on. `<probe>` is a read-only script of the framer's
scratch directory; each row says what it did.

| # | Fact | Label, and what gave it |
|---|---|---|
| G1 | `skills/implement/orchestration.md` holds 15,195 words and 88,986 bytes, and `skills/code-review/orchestration.md` 8,903 words and 54,024 bytes | executed: `wc -w -c skills/implement/*.md skills/code-review/*.md` |
| G2 | What produces the cost the issue reports: the file a session is sent to before its first edit also holds the text of later steps and of single conditions. `lib/core.py#START` sends every session that receives a request to change code to `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, and `skills/implement/SKILL.md` has the orchestrator read the file before the first edit of a work item. The producer stands in the repository and is what the issue asks to change | read: `lib/core.py`, `skills/implement/SKILL.md` (its opening), and `skills/implement/orchestration.md` whole |
| G3 | The bytes of each section of `skills/implement/orchestration.md`, its heading line to the next heading: the opening 1,184; *Orchestrator: the order inside a ticket* 28,145; *The frame is read against the issue at the spawn* 6,222; *Orchestrator: what needs a person is asked in one batch, before the first edit* 5,955; *Orchestrator: how the work is routed* 541; *What the answer writes* 9,154; *A small change* 1,573; *Under agentic* 15,403; *Orchestrator: when a work item is required* 2,788; *Orchestrator: drain the rows before the broad run, and keep the records* 3,440; *Orchestrator: what the person is told during a run* 5,380; *Orchestrator: where a decision or a lesson is written* 9,201 | executed: an `awk` pass over the file that sums `length($0)+1` per heading |
| G4 | The same for `skills/code-review/orchestration.md`: the opening 1,456; *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* 12,149; *Orchestrator: the run ends with a verifying round* 15,517; *A regression is routed by comparing the fix with the frame* 2,903; *Orchestrator: the pull request opens once the work item is cleared* 21,195; *Orchestrator: verify the proofer's report before acting on it* 804 | executed: the same pass |
| G5 | The reading the issue's first *Asked* item asks for, as the two tables under this one give it: for each section or group of paragraphs, the step that reads it and the party | read: both files whole |
| G6 | `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads, in each tracked file outside the records, each citation written as a backticked `.md` path followed by text in italics, and fails where the cited file holds no heading and no bold lead of that text. A citation in a document of the policy root that a pending operation of `## Rule changes` corrects is named as excused. So a heading that leaves a file has each citation left behind listed by that case. A citation written as the paragraph opening a bold lead, of a heading that stays, is not read by it | read: that module's docstring and its `PATH_CITED`, `excuser` and `corrections` |
| G7 | The files that name each lead of a paragraph that moves from under a heading that stays, as the table *Where each moved lead is named* below lists them | executed: `<probe>`, which reads each file `git ls-files` lists outside `agentory/threads/`, joins a `.py` file's comment lines and adjacent literals, collapses whitespace, drops `*` and backticks, and counts the lead's opening words |
| G8 | The citations of the two files in the documents of the policy root, each read with the sentence around it. Those a move makes wrong are the operations of `## Rule changes`. The others hold as they stand, for the reason the table *Policy citations that hold* below gives each | executed: `<probe>`, which prints each match of the two paths with the text around it; read: each printed sentence |
| G9 | The tree's cases for a supporting file hold three things: the lead of each moved rule stands in the new file and not in the old; the new file opens, under its title, by naming its reader and the place that opens it; and the sending text names the file and the condition | read: `tests/text/test_a_moved_rule_leaves_its_definition.py`, the cases on `skills/code-review/merge-round.md`, `skills/code-review/file-length.md` and `skills/code-review/when-a-case-acts.md` |
| G10 | `tests/text/test_no_passage_is_pasted_into_a_second_file.py` names a pair of rule documents under `skills/`, `docs/`, `agents/` and `templates/` that share a run of consecutive words of the length `skills/settle/scripts/passages.py` holds. A moved paragraph left in its old file beside the new one is such a pair | read: that module's docstring |
| G11 | The docstring of `hooks/ask-under-automation.py` states the session's reading: the hook holds a session that has spawned one of the plugin's agents while another worktree of the clone holds a work item answered by the orchestrator whose run has not ended | read: `hooks/ask-under-automation.py`, its docstring |
| G12 | The documents the operations below name are `docs/running/the-agent-set.md`, `docs/running/the-run.md`, `docs/running/what-a-script-gates.md`, `docs/method/aicd.md`, `docs/releasing/issues-and-milestones.md`, `docs/releasing/branch-and-release.md`, `docs/checks/the-pull-request-check.md`, `docs/forms/the-inspection.md` and `docs/layout/the-record-layout.md`. Each is named on a row of `docs/README.md`, and none of those rows names a `.ko.md` edition | executed: `ls docs/*`; read: `docs/README.md` |
| G13 | Each `from` of `## Rule changes` stands once in its document, with runs of whitespace collapsed, and each `section` is a heading of that document | executed: `<probe>`, which counts each `from` in its file and lists the file's headings |
| G14 | These messages a person reads cite the section the merge paragraphs stand in: `skills/code-review/scripts/chain_check.py#MERGE_OWES` and the refusal of `skills/code-review/scripts/pr_merge.py` that opens "the base" and ends "gives a merge of the base". `tests/skills/test_chain_check.py` and `tests/skills/test_pr_merge.py` cite that section | read: both scripts; executed: `<probe>`, the listing of citations by heading |
| G15 | `skills/code-review/gate-to-pull-request.md` is opened at the moment step 2 of *Orchestrator: the order inside a ticket* gives for the runs on the real path, and it also holds the repairs an open pull request takes, so the orchestrator opens it again at each such repair | read: `skills/code-review/SKILL.md` (its opening), `skills/code-review/gate-to-pull-request.md` (its opening) |
| G16 | Cases pin facts in step 1 and in step 2 of *Orchestrator: the order inside a ticket* by reading the step's text, and other texts cite those steps by number | read: `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_the_inspector_inspects.py`; executed: `git grep -n -F 'step 2' tests` and `git grep -n -F 'step 1 of' tests` |
| G17 | `agents/inspector.md` *Order of work* step 4 sends the inspector to *Orchestrator: the order inside a ticket* for the parts of the frame rewritten in place, the paragraph opening **A name is not folded** and the row the orchestrator closes, to *The frame is read against the issue at the spawn*, and to *Under agentic* for the combination that does not stand and the paragraph opening **A route is raised when the work outgrows it**. `agents/crafter.md` has the crafter cite *Orchestrator: the order inside a ticket* in a `gaps.md` row for the section where the orchestrator takes a run | executed: `<probe>`, the contexts under `agents/`; read: each |
| G18 | The checks that read the whole tree are the `Fast checks` and `Broad gate` commands of `agentory/config.json`. `Document token ceiling` is read by `agentic fold` for a document of the policy root or of one of its groups, so no check holds the size of a file under `skills/`. No check line stands in either orchestration file | read: `agentory/config.json`, `templates/setup/config.md` (the key's row), `skills/settle/scripts/fold_check.py` (its docstring); executed: `git grep -n 'check:' -- skills/implement/orchestration.md skills/code-review/orchestration.md`, which prints nothing |
| G19 | `docs/running/the-agent-set.md` *What a spawn costs* states that a crafter cost 2.3 times a plain session given the same frame, with the experiment it cites, and the **Implementation** bullet of *Under agentic* states it again beside its citation of that section | read: both |
| G20 | A record keeps what it said when it was written: the cited-section module leaves the records out of what it reads, so a `gaps.md` row or a plan row of an earlier work item that cites a moved section's old home is refused by nothing | read: the docstring of `tests/behaviour/test_a_cited_section_stands_in_its_file.py` |

### Which step reads each part of `skills/implement/orchestration.md`

| Part | Read at | What this work does |
|---|---|---|
| The opening paragraphs | before the first edit | stay, rewritten (*Scope* item 8) |
| *Orchestrator: the order inside a ticket*, steps 1 to 3 | before the first edit, and at each place step 2 names | stay; the rules of the runs on the real path leave step 2 (*Scope* item 3) |
| The paragraphs opening **The orchestrator commits its records at the points**, **Before the frame is committed**, **Where a work item stands** and **A problem that recurs within a run** | at each point of the run | stay |
| The paragraphs from **A decision made after the frame is committed** to **A decision the framer rejects** | once a decision arises after the frame's commit | move (*Scope* item 2) |
| Inside the paragraph opening **The orchestrator writes its row before it sends a decision**, the sentences on what a row of *Judgments of the run* states of a commit and of a change | at each row, and each work item writes the prefix row | stay, under a lead of their own (H3) |
| *The frame is read against the issue at the spawn*, each paragraph but its last | once the framer hands the frame back; and where a finding or a `withheld` reason has a frame that departs from the issue as its cause | move (*Scope* item 1) |
| The paragraph opening **The spawn prompt is text an agent reads.** | at each spawn | stays, under *Orchestrator: the order inside a ticket* |
| *Orchestrator: what needs a person is asked in one batch, before the first edit*, *Orchestrator: how the work is routed*, *What the answer writes*, *Orchestrator: when a work item is required* | before the first edit | stay |
| *A small change* | at the routing, after a fix pass, and by the inspector | stays (`plan.md` *Alternatives considered*, A6) |
| *Under agentic* | where question 1 is answered `agentic`; by the inspector at step 4 | moves (*Scope* item 5) |
| *Orchestrator: drain the rows before the broad run, and keep the records* | once no round is to follow; before a round, for a row that leaves the work item's directory | moves (*Scope* item 3) |
| *Orchestrator: what the person is told during a run* | at each reply | stays |
| *Orchestrator: where a decision or a lesson is written*: its first paragraph, its table, and the paragraphs opening **Two parties read the row.** and **A lesson seen once**, and its last paragraph | before the batch, for the kept rows; at any step, for a lesson | stay |
| The paragraphs opening **A correction the person gives during a run**, **The correction is kept with one row and no question.**, **The person's answer to that reply is taken up when it comes.** and **Where no row can be written** | once the person gives a correction during a run | move (*Scope* item 4) |

### Which step reads each part of `skills/code-review/orchestration.md`

| Part | Read at | What this work does |
|---|---|---|
| The opening, *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, *Orchestrator: the run ends with a verifying round* with *A regression is routed by comparing the fix with the frame*, *Orchestrator: verify the proofer's report before acting on it* | at each phase, fix pass and round | stay |
| Of *Orchestrator: the pull request opens once the work item is cleared*: the paragraphs above the one opening **A conflict with the base is integrated**, and the paragraphs opening **A commit after the newest broad run**, **Where the work's risk is platform-specific** and **An orchestrator whose context has compacted** | from the build's last phase to the pull request | stay |
| The paragraphs opening **A conflict with the base is integrated**, **What a merge owes a round**, **A merge after the newest broad run**, **The stand-in counts only while** and **A merge after the inspector's verdict** | where the base is merged into the branch | move (*Scope* item 6) |
| The paragraphs opening **The pull request body's first part is**, **`agentic pr-body` composes the quotes of two kinds of row**, **Where `config.json`'s** and **Where a fix pass or a fold changes a sentence that `pr.md` quotes**, and the paragraph opening "What the work removes and what a deployer must not miss" | once `inspection.md` reading `cleared` is committed | move (*Scope* item 7) |

### Where each moved lead is named

The files G7's search printed for each lead that moves from under a heading
that stays, the file that holds the lead left out.

| Lead, by its opening words | Files |
|---|---|
| A decision made after the frame is committed | `docs/running/the-agent-set.md` (its own statement of the rule, no citation), `skills/code-review/orchestration.md`, `skills/implement/SKILL.md`, `skills/implement/fold-and-reframe.md`, `templates/records/sdd-plan.md`, `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py`, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py`, `tests/text/test_a_rule_reaches_the_copies_it_names.py`, `tests/text/test_review_axes.py`, `tests/text/test_the_rules_have_one_owner.py` |
| A framer answers a decision | `skills/code-review/orchestration.md`, `tests/text/test_review_axes.py`, `tests/text/test_the_rules_have_one_owner.py` |
| A name is not folded | `agents/inspector.md`, `skills/code-review/orchestration.md`, `skills/implement/SKILL.md`, `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`, `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_rules_have_one_owner.py` |
| A commit that changes a statement reaches | `skills/code-review/gate-to-pull-request.md`, `skills/implement/fix-pass.md`, `tests/text/test_the_rules_have_one_owner.py` |
| A fold is a fresh framer | `agentory/follow-up.md`, `tests/text/test_the_rules_have_one_owner.py` |
| The orchestrator writes its row before it sends | `docs/running/the-run.md`, `tests/text/test_the_rules_have_one_owner.py` |
| A decision the framer rejects | `tests/text/test_the_rules_have_one_owner.py` |
| A correction the person gives; The correction is kept with one row | `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py` |
| A conflict with the base is integrated | `skills/implement/SKILL.md` |
| The pull request body's first part is; Where a fix pass or a fold changes a sentence that | `tests/text/test_the_rules_have_one_owner.py` |

### Policy citations that hold

| Document and what it cites | Why it holds |
|---|---|
| `docs/running/the-broad-gate.md`, `docs/forms/the-inspection.md` and `docs/layout/the-record-layout.md`, each citing *Orchestrator: the order inside a ticket* for the place of the broad run or of `pr.md` | step 2 keeps each place (H2) |
| `docs/running/the-agent-set.md`, citing step 1 for where the orchestrator opens the contract, and the same section for the removal of the scratch directory | step 1 stays, and step 2 keeps the removal (H2) |
| `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md`, citing the paragraph opening **The orchestrator commits its records at the points** | the paragraph stays |
| `docs/running/the-run.md`, citing *Orchestrator: the order inside a ticket* for a decision folded into an issue's body and for a prevention home | both paragraphs stay |
| `docs/releasing/release-checklist.md` and `docs/running/the-run.md`, citing *Orchestrator: where a decision or a lesson is written* | the heading stays with its table, whose rows the two sentences cite |
| `docs/checks/the-pull-request-check.md` and `docs/running/the-agent-set.md`, citing *A small change* | the section stays |
| `docs/running/the-run.md`, citing *Orchestrator: the pull request opens once the work item is cleared* for a workflow run on the branch | the paragraph on a platform-specific risk stays |
| Each citation of *Orchestrator: the run ends with a verifying round*, of the rule opening **A round's findings go where their `kind:` line sends them**, of *Orchestrator: how the work is routed* and of *Orchestrator: what the person is told during a run* | the section stays |

## Scope

In scope, each item a move or an edit of text. A moved heading and a moved
lead keep their spelling, and H1 states each new file. Nothing in this work
changes what a party does at a step: each rule reads after the work as it
reads at the commit above, apart from the citations and the sentences the
items below name.

1. **The reading of the frame at the spawn.** The section *The frame is
   read against the issue at the spawn* leaves
   `skills/implement/orchestration.md` for
   `skills/implement/frame-reading.md`, apart from its paragraph opening
   **The spawn prompt is text an agent reads.**, which stays under
   *Orchestrator: the order inside a ticket*.
2. **A decision made after the frame.** The paragraphs of *Orchestrator: the
   order inside a ticket* that the first table under G5 names as moving
   leave for `skills/implement/decisions-after-the-frame.md`. The sentences
   H3 names stay, under the lead H3 gives.
3. **The runs on the real path and the drain.** The rules of step 2 on the
   orchestrator's runs on the real path leave for
   `skills/implement/before-the-preflight.md`: which runs are the
   orchestrator's and which rows stay open through the inspection, a
   promise a later act first applies, a fix a failing run causes, the row
   that records each run, and a run on a platform the orchestrator's
   machine lacks. The section *Orchestrator: drain the rows before the
   broad run, and keep the records* leaves for the same file. Step 2 keeps
   what H2 states.
4. **A correction the person gives.** The paragraphs on it that the first
   table under G5 names leave *Orchestrator: where a decision or a lesson is
   written* for `skills/implement/kept-corrections.md`.
5. **The route under `agentic`.** The section *Under agentic* leaves for
   `skills/implement/agentic-route.md`, whole.
6. **A merge of the base.** The paragraphs on it that the second table
   under G5 names leave `skills/code-review/orchestration.md` for
   `skills/code-review/merge-of-the-base.md`.
7. **The body's first part.** The paragraphs on `pr.md` and `pr.<lang>.md`
   that the second table under G5 names leave for
   `skills/code-review/pr-first-part.md`.
8. **What each old file says of itself and of the new files.** The opening
   of each orchestration file says what the file holds after the moves.
   For each new file, the text the orchestrator works from at the step
   that opens it names the file and the condition, as H1's last column
   places it.
9. **Text no party acts on, and a sentence stated twice.** The rows of
   `## Removes` that name a sentence: one states a hook's edge case that
   the hook's docstring holds, and the other a figure that the document it
   cites holds. A sentence that states again a rule of another file that
   it cites is cut down to the citation, as the issue's third *Asked* item
   asks: the rows of `## Removes` that name such a sentence, each
   with the case that reads it (`plan.md` *Alternatives considered*, A14
   and A22).
10. **Each place that cites, names or reads a moved part.** In a document
    of the policy root, the operations of `## Rule changes`. Outside it:
    each citation the case of G6 lists once a heading has left its file;
    each file of the table *Where each moved lead is named*; each citation
    of *Orchestrator: the order inside a ticket* or of *Orchestrator: the
    pull request opens once the work item is cleared* whose sentence cites
    what a moved paragraph states, in the files
    `git grep -l -F 'orchestration.md' -- . ':!agentory/threads'` lists; the
    messages of G14; and each case that reads a moved sentence, which
    reads it at its new home and asserts what it asserted. A citation
    inside a moved part that names its old neighbours as *above* or
    *below* names them by file. `agentory/follow-up.md` is such a place.
11. **The cases of the new files.** For each new file, cases of the kinds
    G9 names.
12. **The figures.** The work item's `changelog.md` holds what H4 states.

Out of scope:

- **A rule's wording.** No rule is rewritten, shortened or merged with
  another, apart from the sentences `## Removes` names, each of which goes
  and leaves its citation. The issue asks
  where each part stands, and a reworded rule is a change of what a party
  does that no round could tell from a move.
- **The sections the tables under G5 name as staying**, *A small change*
  among them (`plan.md` *Alternatives considered*, A6, A7, A13 and A14).
- **`skills/code-review/gate-to-pull-request.md`, `skills/implement/SKILL.md`
  and `skills/code-review/SKILL.md` as files to cut.** The issue names
  `skills/implement/orchestration.md` and
  `skills/code-review/orchestration.md`. Each of the three changes only where *Scope*
  item 10 reaches it.
- **A limit on a file's size.** `plan.md` *Alternatives considered*, A8.
- **The records of earlier work items**, which keep the citations they
  were written with (G20).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1, a moved rule stands once | Given the tree after the phase that moves a part, then each heading and each lead H1 names for a new file stands in that file and does not stand in the file it left | a case for each new file, reading both files in the tree (*Scope* item 11) |
| S2, a new file names its reader and its step | Then the paragraph under each new file's title opens with the words H1 gives, and names each condition of H1's *Opened* column | a case for each new file, reading the file in the tree |
| S3, the step's text names the file | Then the text H1's last column names, read in the tree, holds the new file's backticked path and the condition that opens it | a case for each new file |
| S4, no citation names an old home | When a heading has left its file, then no tracked file outside the records cites that heading in that file, and each citation in a document of the policy root reads as its operation's `to` | `tests/behaviour/test_a_cited_section_stands_in_its_file.py`; for a lead under a heading that stays, the builder's reading of each file *Scope* item 10 names, which the round reads against the table *Where each moved lead is named* |
| S5, the steps keep their numbers | Then *Orchestrator: the order inside a ticket* holds what H2 states | the cases that read step 1 and step 2 (G16), and a case that reads step 2 for the file of H1 row 3 |
| S6, a refusal names the new home | When `agentic pr-merge` refuses because the base's tip is not in HEAD, or the chain check names a merge that owes a round, then the message cites `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* | the cases of `tests/skills/test_pr_merge.py` and `tests/skills/test_chain_check.py` that read those messages |
| S7, an older record | Given a record of an earlier work item, or one a crafter of an older build wrote, that cites a moved part at its old home, then no check refuses it | G20; no case is added |
| S8, an interrupted build | Given a build stopped between two phases, then the tree at each phase's commit meets S1 and S4 for the parts that phase moved, and the parts of later phases stand where they stood | each phase's suites, `plan.md` *Phases* |
| S9, the pull request body gives the figures | Then the body's changelog section holds what H4 states | `bin/agentic pr-body <work-item-id> --records`, read for the figures |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The new files, as the table *The new files* below states each: its path, its `##` headings, the leads it holds, when it is opened and by whom, and the text that names it. The paragraph under each file's title opens with `The orchestrator opens this file`. A heading and a lead keep the spelling they have at the commit *Grounding* names | each later phase, whose citations name these paths and headings; the operations of `## Rule changes`; the cases of *Scope* item 11; a person who follows a citation |
| H2 | *Orchestrator: the order inside a ticket* keeps three numbered steps with the subjects they have: step 1 the branch, `routing.md`, the core and the contract; step 2 from the frame to the open pull request; step 3 the `Closes` and `Part of` lines. Step 2 keeps, in their order, the place of each act: the reading of the frame, the build, the rounds, the runs on the real path with the moment they are taken, the drain, the prefix row, the drawing of the user flow, `agentic pr-body <item> --records`, the commit, `agentic gate --preflight`, `agentic gate --record` with the inspector's spawn, `pr.md` once `inspection.md` reading `cleared` is committed, the body, the opening of the pull request, and the removal of the scratch directory | each text that cites step 1 or step 2 by number or cites the section for the place of an act (G16, the table *Policy citations that hold*); phases 2 to 4 |
| H3 | The sentences of the paragraph opening **The orchestrator writes its row before it sends a decision** that begin "A row of *Judgments of the run*, this one or any other the orchestrator writes" and end "and no inventory of it." stay in `skills/implement/orchestration.md` under *Orchestrator: the order inside a ticket*, as a paragraph whose lead is **A row the orchestrator writes names a judgment and gives no inventory of a change.** | the operation of `## Rule changes` on `docs/running/the-run.md` that cites the lead; each orchestrator, which writes the prefix row without opening the file of H1 row 2 |
| H4 | The work item's `changelog.md` gives, for `skills/implement/orchestration.md`, for `skills/code-review/orchestration.md` and for each new file of H1, its words and bytes at the commit *Grounding* names and at the last phase's commit, as `wc -w -c` prints them, a new file's first pair reading as absent. It also gives sums of bytes at each of those commits: of the files the orchestrator opens before its first edit among those files, under `agentic` and under another answer; and of the files a ticket that runs every step opens among them, which is each of them | the person who reads the pull request body, where `agentic pr-body` writes the fragment whole |

### The new files

| # | Path | `##` heading | Leads, by their opening words | Opened | Named by |
|---|---|---|---|---|---|
| 1 | `skills/implement/frame-reading.md` | *The frame is read against the issue at the spawn* | **Wherever a framer drew the frame**; **Each reading leaves one row**; **A defect found after the spawn** | by the orchestrator, where a framer drew the frame, once the framer hands it back and before the first crafter spawn or its own first edit of the build; and where a round's finding or the inspector's `withheld` reason has a frame that departs from the issue as its cause | step 2 of *Orchestrator: the order inside a ticket* |
| 2 | `skills/implement/decisions-after-the-frame.md` | *Orchestrator: a decision made after the frame is committed* | **A decision made after the frame is committed**, with the paragraph after it on the correction row's form; **A framer answers a decision**; **A name is not folded.**; **A commit that changes a statement reaches**; **A fold is a fresh framer's**; **The orchestrator writes its row before it sends a decision**, less the sentences of H3; **A decision the framer rejects** | by the orchestrator, once a decision is made after the frame's commit; and before it commits a change of its own to a statement the work item's records hold | *Orchestrator: the order inside a ticket*, in a paragraph that stands where the moved ones stood |
| 3 | `skills/implement/before-the-preflight.md` | *Orchestrator: the runs on the real path*; *Orchestrator: drain the rows before the broad run, and keep the records* | under the second heading, **A row whose destination stands outside**; **Every other row moves out**; **A row that first arises once no round is to follow** | by the orchestrator, once the last round leaves no finding open, or once the build's last phase has closed where no round runs; and before it spawns a round, where a hand-back names a leftover, or it defers a finding, whose row stands outside the work item's directory | step 2 of *Orchestrator: the order inside a ticket* |
| 4 | `skills/implement/kept-corrections.md` | *Orchestrator: a correction the person gives is kept* | **A correction the person gives during a run**; **The correction is kept with one row and no question.**; **The person's answer to that reply is taken up when it comes.**; **Where no row can be written** | by the orchestrator, once the person gives, during a run, a correction of an act the orchestrator or an agent takes | the fourth row of the table of *Orchestrator: where a decision or a lesson is written* |
| 5 | `skills/implement/agentic-route.md` | *Under agentic* | each lead of the section | by the orchestrator, where the person's answer to question 1 of `skills/implement/routing-question.md` is `agentic`, before it writes `routing.md`; and by a party that a text it works from sends to a paragraph of the file | `skills/implement/orchestration.md` *Orchestrator: how the work is routed*, beside its naming of `skills/implement/routing-question.md`; and `skills/implement/routing-question.md` *What each answer writes*, in the paragraph on the answer `agentic` |
| 6 | `skills/code-review/merge-of-the-base.md` | *Orchestrator: a merge of the base into the branch* | **A conflict with the base is integrated**; **What a merge owes a round**; **A merge after the newest broad run**; **The stand-in counts only while**; **A merge after the inspector's verdict** | by the orchestrator, before it merges the base into the work item's branch; and before it hands over or merges a pull request whose branch holds such a merge | *Orchestrator: the pull request opens once the work item is cleared* |
| 7 | `skills/code-review/pr-first-part.md` | *Orchestrator: the pull request body's first part* | **The pull request body's first part is**; **`agentic pr-body` composes the quotes of two kinds of row**, with the paragraph after it; **Where `config.json`'s**; **Where a fix pass or a fold changes a sentence that `pr.md` quotes** | by the orchestrator, once `inspection.md` reading `cleared` is committed and before it writes `pr.md`; and before it rewrites a quote of `pr.md` | step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, at the place of `pr.md`, and `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, where it has `pr.md` written |

## Rule changes

- change
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  from: The procedure is `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*,
  to: The procedure is `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn*,
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: before that spawn (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*), and is never a section of the record.
  to: before that spawn (`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*), and is never a section of the record.
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: The row's form, what sends a decision to a framer and the order are `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*,
  to: The row's form, what sends a decision to a framer and the order are `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*,
- change
  file: docs/running/the-run.md
  section: The run
  from: What a row states of a change is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*'s, in the paragraph opening **The orchestrator writes its row before it sends a decision**.
  to: What a row states of a change is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*'s, in the paragraph opening **A row the orchestrator writes names a judgment and gives no inventory of a change**.
- change
  file: docs/releasing/issues-and-milestones.md
  section: An issue is its body and its comments together
  from: How a decision is folded into the body, and how it stands in the frame once the item is framed, is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*.
  to: How a decision is folded into the body is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*'s, and how it stands in the frame once the item is framed is `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed*'s.
- change
  file: docs/method/aicd.md
  section: The principles
  from: writes its grounds into the commit (`skills/implement/orchestration.md` *Under agentic*).
  to: writes its grounds into the commit (`skills/implement/agentic-route.md` *Under agentic*).
- change
  file: docs/running/the-agent-set.md
  section: What a spawn costs
  from: a judgment the **Implementation** bullet of `skills/implement/orchestration.md` *Under agentic* has it read off the phases of the plan
  to: a judgment the **Implementation** bullet of `skills/implement/agentic-route.md` *Under agentic* has it read off the phases of the plan
- change
  file: docs/running/the-run.md
  section: The run
  from: the **Review** bullet of `skills/implement/orchestration.md` *Under agentic* says which items those are.
  to: the **Review** bullet of `skills/implement/agentic-route.md` *Under agentic* says which items those are.
- change
  file: docs/running/the-run.md
  section: The run
  from: it stops its one work item as `skills/implement/orchestration.md` *Under agentic* states (#1691, #2017).
  to: it stops its one work item as `skills/implement/agentic-route.md` *Under agentic* states (#1691, #2017).
- change
  file: docs/running/the-run.md
  section: The run
  from: waits on the person's look at the result (`skills/implement/orchestration.md` *Under agentic*).
  to: waits on the person's look at the result (`skills/implement/agentic-route.md` *Under agentic*).
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: and `agentic pr-merge` reads again before the squash (`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*).
  to: and `agentic pr-merge` reads again before the squash (`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch*).
- change
  file: docs/forms/the-inspection.md
  section: The three states
  from: which runs the command `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* states.
  to: which runs the command `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* states.
- change
  file: docs/releasing/branch-and-release.md
  section: Work accumulates on a release branch
  from: What the merge owes then is `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*'s:
  to: What the merge owes then is `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch*'s:
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: which runs it only once `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* holds at HEAD
  to: which runs it only once the read of the base's tip that `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* gives holds at HEAD
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: What `pr.md` and `pr.<lang>.md` hold is stated in `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, and neither holds a sentence of the orchestrator's own account.
  to: What `pr.md` and `pr.<lang>.md` hold is stated in `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part*, and neither holds a sentence of the orchestrator's own account.
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: and the quotes `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* lists, each with its coordinate,
  to: and the quotes `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part* lists, each with its coordinate,
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: what each holds is stated in `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, and neither holds a fact of its own.
  to: what each holds is stated in `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part*, and neither holds a fact of its own.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a line in the form `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* gives, against the file of the work item its path names;
  to: a line in the form `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part* gives, against the file of the work item its path names;
- change
  file: docs/layout/the-record-layout.md
  section: A change writes fragments, never a shared file
  from: one of the files cut from those for the step that opens them, `skills/code-review/file-length.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/merge-round.md`, `skills/code-review/when-a-case-acts.md`, `skills/implement/bootstrap.md`, `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`, `skills/implement/framing.md`, `skills/implement/merge-order.md`, `skills/implement/multi-repository.md`, `skills/implement/routing-question.md` and `skills/verify/one-run-of-two.md`,
  to: one of the files cut from those for the step that opens them, `skills/code-review/file-length.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/merge-of-the-base.md`, `skills/code-review/merge-round.md`, `skills/code-review/pr-first-part.md`, `skills/code-review/when-a-case-acts.md`, `skills/implement/agentic-route.md`, `skills/implement/before-the-preflight.md`, `skills/implement/bootstrap.md`, `skills/implement/decisions-after-the-frame.md`, `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`, `skills/implement/frame-reading.md`, `skills/implement/framing.md`, `skills/implement/kept-corrections.md`, `skills/implement/merge-order.md`, `skills/implement/multi-repository.md`, `skills/implement/routing-question.md` and `skills/verify/one-run-of-two.md`,

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The section on the reading of the frame, less its last paragraph | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* | `skills/implement/frame-reading.md`, under the same heading; the last paragraph stays in the file, under *Orchestrator: the order inside a ticket* |
| The paragraphs on a decision made after the frame, which H1 row 2 lists | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| The rules of step 2 on the runs on the real path, which *Scope* item 3 lists | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* |
| The section on the drain of the rows | `skills/implement/orchestration.md` *Orchestrator: drain the rows before the broad run, and keep the records* | `skills/implement/before-the-preflight.md`, under the same heading |
| The paragraphs on a correction the person gives, which H1 row 4 lists | `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written* | `skills/implement/kept-corrections.md` *Orchestrator: a correction the person gives is kept* |
| The section on the route under `agentic` | `skills/implement/orchestration.md` *Under agentic* | `skills/implement/agentic-route.md`, under the same heading |
| The paragraphs on a merge of the base, which H1 row 6 lists | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* | `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* |
| The paragraphs on `pr.md` and `pr.<lang>.md`, which H1 row 7 lists | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* | `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part* |
| The sentence that opens "The hook also holds a session that has spawned one of the plugin's agents" and ends at its citation of the hook's file | `skills/implement/orchestration.md` *What the answer writes*, the paragraph opening **While the `Automation` row does not read `no`** | Nothing needs to: the docstring of `hooks/ask-under-automation.py` states the session's reading (G11), and the orchestrator's act, the marker and its reason in each question, stays in the paragraph |
| The clause of the **Implementation** bullet from "one plain session built each diff" to the experiment's citation | `skills/implement/orchestration.md` *Under agentic*, the **Implementation** bullet | Nothing needs to: `docs/running/the-agent-set.md` *What a spawn costs*, which the bullet cites in the sentence before, states the figure and its source (G19). The section moves to `skills/implement/agentic-route.md` without the clause |

| In step 1, the words "rewrite no commit of the branch and its pushes are never forced", so the sentence says that the orchestrator's commits and pushes follow the section it cites | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | Nothing needs to: `skills/implement/SKILL.md` *A work item's branch is never rewritten, and a correction is a new commit* states the rule, and the citation stays. No case is narrowed: `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py` reads the citation in the file, which stands |
| The sentence that opens "It goes as every commit does", down to the citation of the rule on a commit's repository, which stays, so the paragraph says the commit goes as the section it cites states | `skills/implement/orchestration.md` *What the answer writes*, the paragraph opening **The orchestrator writes the file with the `Write` tool** | Nothing needs to: `skills/implement/SKILL.md` *A commit names its repository in the command that makes it* states the form of the command, and the paragraph opening **The orchestrator commits its records at the points** states that each work item's records take a commit of their own. No case is narrowed: `tests/behaviour/test_a_commit_names_its_repository.py` and `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py` read the paragraph's lead and its citations, which stand |
| The sentence from "Every work item keeps the records" to "holds them", down to its citation of the core's section, which stays after the paragraph's lead | `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **No route drops the inspection, the broad run or the records the checks read.** | Nothing needs to: `skills/core/SKILL.md` *Judgment is not licence to skip a party* states what each invariant holds, and the section moves to `skills/implement/agentic-route.md` without those words. This narrows a test: the case of `tests/behaviour/test_waiver_decided_at_start.py` on what no route drops read the words "`routing.md` among them" and "its pull request opens only on the broad run" in the paragraph. The behaviour it held is that the paragraph names what no route drops, cites the core for it, says what an item answered `stop before the pull request` owes, and places the decision on #1922. The same case holds it after the change, reading the lead, the citation and the sentences after it at the paragraph's new home |

A case that reads a moved sentence reads the same sentence at its new home
(*Scope* item 10), which removes, moves or narrows no test. The one test
narrowed is the one the last row names. Two cases that asserted where a
moved section stood assert its new place: the reading of the order section
in `tests/text/test_the_rules_have_one_owner.py` ends at *Orchestrator:
what needs a person is asked in one batch, before the first edit*, and the
case on *A small change* in `tests/behaviour/test_waiver_decided_at_start.py`
asserts the file it stands in.

Framed 2026-12-19 by framer, before the build.
