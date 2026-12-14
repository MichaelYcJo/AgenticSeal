# Design: policy documents state the old rule until the settle (#1970)

## Grounding

The tree as read at `9bfa03acd`. The settles were read on the history of `origin/main` at `059c1e4fa`. `<scratch>` is the framer's scratch directory of contract rule 17, outside the repository, and `<root>` is the repository's top.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/SKILL.md` *Document layout* | The `docs/` row holds the rule the issue weighs again: a work item whose subject is the code states its rule changes for the settle. It is the rule's one home, and *Scope* item 1 rewrites it in place |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | "Before a fix adapts to an existing structure, ask whether the structure should change" is why `frame/plan.md` *Alternatives considered* weighs D1 against D2 to D4. "In the same commit removes what stood on the old fact" is why *Scope* items 2 and 4 name each other text that states the settle as the writer (G10) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | "What a script answers exactly stays a script" and "a script holds a gate only on a fact it reads exactly" are the grounds of rows D6 and D8 of `frame/plan.md` *Alternatives considered* |
| `skills/settle/rule-changes.md` *Rule changes* | The grammar of an operation is not changed. An operation on a document with a `.ko.md` edition carries one on that edition, which `## Rule changes` below does for `docs/layout/one-root-by-lifetime.md`. A framer who changes text another pending design's `from` quotes says which of the two it means (G9) |
| `docs/README.md` | The index each `file:` of `## Rule changes` is picked from |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The work adds a rule, which is a mechanism, and changes no gate. `## Removes` names what goes and why the mechanisms that stood on the old rule stay |
| `agents/inspector.md` *Order of work* step 4 | The inspector already reads `## Rule changes` against the tree as an outgoing record, so the work adds no reader for an operation a build did not write (row A1 of *User scenarios & acceptance*) |

**G1. The issue stands as filed.** executed: `gh issue view 1970 --json body,comments` on 2026-12-14 gives the body the orchestrator read and no comment.

**G2. What produces the symptom is the rule the issue asks to change.** The symptom is a merged tree whose policy documents state the rule the merged code no longer follows. read: `skills/implement/SKILL.md` *Document layout* has a work item whose subject is the code state its rule changes in `## Rule changes` "for the settle", and `skills/settle/SKILL.md` *When it runs* has the settle run when the owner calls it. Both stand in the repository, and the issue's *Asked* 2 asks to weigh that rule, so the frame changes the producer as the issue asks.

**G3. The two blind reviews IADD lost named the policy documents, and the frame of that run held the edits.** read, on the machine of #1940's run on 2026-12-14: both reviews of owlery#1133 against the lean process name `docs/product.md` and `docs/design.md`, with their Korean editions, as still stating the naming rule the issue changes, and one of them says the next work would judge by the old rule. executed, in the clone of Owlery that run built in: the work item's `frame/design.md` `## Rule changes` holds six `change` operations on those four documents, and `git diff --stat` of the branch outside `agentory/` lists 15 files under `apps/desktop/` and none under `docs/`. In two of the six operations the `to` opens with its own `from` and adds sentences after it, the shape row A8 of *User scenarios & acceptance* and row D8 of `frame/plan.md` *Alternatives considered* stand on.

**G4. The reading of *Asked* 1.** executed: `python3 <scratch>/test_tmp_settle_overlap.py <root> <scratch>/clone 059c1e4fa`, a probe that reads `git` history and parses each design with `skills/settle/scripts/rule_changes.py` from a `git clone --no-local` of this worktree. The reading is the block under *The reading of Asked 1* below, which the orchestrator posts as it stands.

**G5. `agentic pr-body` copies `## Removes` and *Operational impact* into the body and no `## Rule changes`.** read: `skills/code-review/scripts/pr_body.py` names those two sections as the frame sections it copies. Row D3 of `frame/plan.md` *Alternatives considered* stands on it.

**G6. No check refuses a pull request that edits the policy root.** read: the lines of `skills/code-review/scripts/chain_check.py` that name the policy root read a design's operations, and none reads the diff of the policy root. read: the pull request that introduced `## Rule changes`, #999, says "Nothing gates the rule yet". *Scope* item 5 stands on it.

**G7. `agentic settle --draft` writes again an operation the policy root already holds.** This is a structural assumption of *Scope* item 3. executed: in `<scratch>/clone` at `9bfa03acd`, `bin/agentic settle --draft --released-at HEAD` printed `placed 39 of 40 operations in docs/` and one `not placed` line, and `git diff --stat` read 94 insertions and 80 deletions in 13 files. The same command run again over that result printed 27 `not placed` lines, wrote the other 13 operations a second time, and `git diff --stat` read 126 insertions. read: `skills/settle/draft.md` *What `--draft` writes* says a second run writes every operation again and that no guard stops it.

**G8. The dry run reads a design that is not released where `--released-at` names a ref that holds it, and it already prints whether each `to` is in its section.** This is a structural assumption of the phases' runs on the real path. executed: in `<scratch>/clone`, `bin/agentic settle --released-at HEAD` exits 0, lists the designs under `agentory/threads/` at `HEAD` in groups, and ends each operation's line with `to found` or `to not found`, and with `from found` or `from not found` where the operation has a `from`.

**G9. Thirteen designs under `agentory/threads/` at `9bfa03acd` hold operations no build wrote, 40 operations in all.** executed: a count of the lines opening `- add`, `- change` or `- remove` under each `frame/design.md`'s `## Rule changes`. Each was built under the rule G2 names, so the settle writes them, and the reader, the groups and the draft must go on reading such a design. Two of them name a section this work's operations name. `1796827007-rule-change-from-matches-a-line-start` quotes one sentence of `docs/checks/the-fold.md` *The fold, and what tells it from a deletion*, the sentence opening "Within a group the latest design", and `## Rule changes` below quotes three other sentences of that paragraph and leaves that one as it stands. `1797112445-an-owners-correction-stays-in-one-machines-memory` quotes the sentence of `docs/releasing/release-checklist.md` *Settle what earlier releases left behind* that opens "Before `agentic settle --apply`", and the operation below quotes another.

**G10. The other places that state the settle as the writer of a design's operations.** executed: `git grep -n -I -E "policy in force|unsettled|not yet settled|for the settle|until the settle|at the settle|settle writes|settle after|settling session writes|pending design|side by side do not" -- . ':!agentory/threads' ':!tests' ':!docs/experiments' ':!evals'` at `9bfa03acd`, with `git grep -n -I "Rule changes"` over `agents`, `skills`, `docs`, `templates`, `lib`, `README.md` and `CONTRIBUTING.md`. The search is a sample, since the fact has no one spelling. Each line it printed that states who writes an operation into the policy root, or when, is named in *Scope* items 1 to 4 or in `## Rule changes`. These printed lines hold as they stand:

- `agents/framer.md` *A design states its rule changes*, `agents/proofer.md` *Rules* and `agents/inspector.md` *Order of work* step 4: the framer still writes the operations, and the round and the inspector still read them.
- `skills/implement/framing.md` *Order of work* step 3 and the item **Another place that states, cites or reads what the work changes** of its checklist: a framer still reads the unsettled designs' operations on a document, and a place in the policy root still changes only through an operation.
- `skills/implement/orchestration.md`, the two table rows that send a decision and a lesson to `## Rule changes`: the operation is still where each is stated.
- `skills/settle/rule-changes.md` *A rule has one shape*, its paragraph on a pending `remove`, with `skills/settle/scripts/rules.py` and `skills/settle/scripts/rule_changes.py` where they read a pending `remove`: a check line is excused while no build has written the `remove` that takes its section out, which stays true of a design of G9 until its settle.
- `docs/running/what-a-script-gates.md` *The checks*, the row of `agentic settle`: its last cell says the settling session writes the latest decision, which it still does where a section does not state it. Four designs of G9 hold operations on that section, so this work quotes none of it.
- `docs/README.md`, its opening paragraph: a design still states the correction in `## Rule changes`.
- Every other printed line is about another act of the settle: the removal of the directories, the changelog fragment, the named directories, the judgments and the open rows.

**G11. A `to` that stands in both a design and a policy document is no copy to any check.** read: `tests/text/test_no_passage_is_pasted_into_a_second_file.py` leaves out everything under `agentory/`, and `skills/settle/scripts/rule_changes.py`, where it counts the copies an operation makes, skips the operation's own file.

**G12. The builder reaches the rule's home.** read: `agents/crafter.md` *Order of work* sends the crafter to `skills/implement/SKILL.md` *Document layout* and to *2. Implement test-first, and let each rule name its test*.

**G13. The checks of the tree that hold a phase's commit.** read: `agentory/config.json` `Broad gate` runs `uvx ruff check .`, `uvx ruff format --check .` and the suite under `tests/`. `tests/behaviour/test_docs_line_wrap.py` holds the hand-wrapped documents to 88 display columns, so the build wraps each `to` it writes, and the reader compares a `to` with runs of whitespace collapsed (`skills/settle/rule-changes.md` *Rule changes*). `tests/behaviour/test_a_cited_section_stands_in_its_file.py` holds each cited heading, and this work renames no heading. `agentory/config.json` holds no `File length` key, and `Document token ceiling` is a report.

**G14. Where the rule came from.** read: issue #953 gives the owner's model of 2026-10-16, "a spec is read by agents; `docs/` is read by people", and its reason for stopping edits of `docs/` in a pull request, that "one rule lives in two places". Pull request #999 built it, and #1035 gave the writing of each section to the settling session. Neither measured how often two work items change one text, which G4 now does.

**G15. The release's other work items had no frame committed when this frame was drawn.** executed, 2026-12-14: on each of the four branches the spawn names, `git log 99a5f12ed..<branch>` lists one commit and `git ls-tree -r` lists no file under a `frame/` directory. Their issues were read with `gh issue view`.

**G16. Each operation of `## Rule changes` below parses and is placed once in the tree's documents.** executed: `python3 <scratch>/test_tmp_ops_place.py <scratch>/clone <root> <this design>` read the section with `rule_changes.py#parse`, which gave no error and no line not read, and placed the 13 operations in order with `rule_changes.py#apply_op` over the documents of `9bfa03acd`, in memory, each `from` found once in its section.

### The reading of Asked 1

**How often a released work item's `## Rule changes` named a section that another work item of the same release also named, read from the 19 settles in the history of `origin/main` at `059c1e4fa` (2026-10-25 to 2026-12-09).**

A settle is a commit whose subject opens `chore: settle` or `chore: released specs sat` and that deletes a design. Each design was read at the settle's parent commit with the plugin's own reader. A work item's release is the lowest `vX.Y.Z` tag that holds the first commit adding a file in its directory. Two places are one section where one heading holds the other, as the settle groups them.

| | Work items |
|---|---|
| Designs the 19 settles removed | 402 |
| Of them, designs with one operation or more | 159 |
| Named a policy file that another work item of the same settle named | 135 of 159 |
| Named a section that another work item of the same settle named | 116 of 159 |
| Named a policy file that another work item of the same release named | 85 of 159 |
| **Named a section that another work item of the same release named** | **67 of 159 (42%)** |
| The same, where the two work items were also open at one time | 32 of 159 (20%) |

Two work items count as open at one time where the span from each one's id, which is the second it was routed at, to its first commit on the history overlaps the other's.

A shared section is not yet a conflict. For each two work items of one release that named one policy file, the probe wrote each one's operations into the file as it stood before the settle, as `agentic settle --draft` places them, and merged the two results with `git merge-file`. A row is one pair of work items at one file.

| What the merge of the two edits gives | Pairs of one release | Of them, open at one time |
|---|---|---|
| Merges with no conflict | 103 | 37 |
| **Conflicts** | **18** | **7** |
| One edit quotes the text the other wrote, so it was framed after the other merged | 7 | 3 |
| Not judged: a `from` was not in the file as the settle found it | 22 | 6 |
| All | 150 | 53 |

- The 7 conflicts between work items open at one time are 5 pairs of work items, 10 of the 159, in releases v0.22.3, v0.36.0, v0.45.0, v0.52.0 and v0.54.0. Four of the five pairs conflict in `docs/running/what-a-script-gates.md`.
- The other 11 conflicts are between a work item and one routed after it had merged. Written in its own pull request, the later one would have been cut from a branch that already held the earlier edit.
- So written with each change, the policy edits of 159 work items over 59 releases would have met a conflict to resolve at a merge of the base in 5 pairs of work items. The 6 rows not judged among the work items open at one time could add to that.
- From a work item's first commit on the history to the settle that wrote its operations, the policy documents stated the old rule for a median of 1.2 days, 7.4 days at the ninetieth percentile and 17.4 days at the longest. This repository settles after most releases. A repository whose owner calls the settle less often waits longer.

What the reading does not establish:

- The probe places a `to` without wrapping the paragraph again. A builder that wraps the paragraph changes more lines, so it can conflict where the probe's edit merges.
- The file each pair was merged over is the file at the settle's parent, not at the commit each work item was cut from.
- The 22 rows not judged hold an operation whose `from` another change had already reworded.
- The probe file is `test_tmp_settle_overlap.py` in the framer's scratch directory, and `python3 test_tmp_settle_overlap.py <repository> <a clone of it> 059c1e4fa` runs it again.

## Scope

In scope:

1. **The rule, in its one home.** `skills/implement/SKILL.md` *Document layout*, the `docs/` row, is rewritten in place to state rows A1 to A5 of *User scenarios & acceptance*. The same file's *3. The SDD file set*, the `frame/design.md` row, stops saying the settle writes the rule changes, and its *2. Implement test-first, and let each rule name its test* says, where it says a rule's check line is written in the `to` of its operation, that the builder writes that operation into the policy document with the change.
2. **The settle's texts.** `skills/settle/SKILL.md`, in its `description`, its opening paragraphs and steps 4 and 8 of *The settling session's procedure*, states row A6. `skills/settle/rule-changes.md` *Rule changes* states, in its sentences on a pending design's `from` and in its paragraph on a `.ko.md` edition, who writes an operation and when, as rows A1 and A4 give it. `skills/settle/draft.md` *What `--draft` writes* states rows A7 to A11.
3. **The draft.** `agentic settle --draft` (`skills/settle/scripts/settle.py`) does not write again an operation the policy root already holds, as rows A7 to A11 and H1 state.
4. **Each other text outside the policy root that names the settle as the writer of a design's operations** (G10) is rewritten in place to row A1 or A6:
   - `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path*, with the clause `## Removes` names;
   - `skills/implement/fix-pass.md` *A paste-ready fix is read before it is applied*, the sentence on the text a design's `## Rule changes` writes at a later settle;
   - `skills/code-review/merge-round.md`, the sentence that says the settle writes only the sections the released designs name;
   - `templates/setup/agentory-README.md` and its copy `agentory/README.md`, the sentence on what the settle writes into `docs/`;
   - `templates/setup/config.md` and `skills/config/SKILL.md`, the `Policy root` rows, which name the settle as the one that writes the root;
   - `skills/code-review/scripts/chain_check.py`, the refusal's message for a check line inside a `to` (row A12) and each comment and docstring that names the settle as the writer of a `to`;
   - `skills/settle/scripts/rules.py` and `skills/settle/scripts/rule_changes.py`, each docstring that says a `to` waits for the settle, and `skills/settle/scripts/settle.py`, its module docstring and the dry run's sentence that the settling session writes each section.
5. **This work item's own operations.** The build writes each operation of `## Rule changes` below into `docs/` in this pull request (row A13, and row D5 of `frame/plan.md` *Alternatives considered*).
6. **The cases** that hold rows A1 to A13, and each existing case that pins a sentence items 1 to 4 rewrite.

Out of scope:

- **A check that reads whether each `to` stands in the tree.** Row D6 of `frame/plan.md` *Alternatives considered* gives the grounds.
- **A section of the pull request body that shows the operations.** Row D3 there.
- **Removing `## Rule changes`, its reader, the settle's groups, the `same text:` line, the notice of pins and copies, the reading of a check line inside a `to`, or the excuse of a pending `remove`.** G9's designs still state their rules only as operations, and rows D4 and D9 there give the rest.
- **Writing the 40 operations of G9.** They belong to released work items, and the next settle writes them, as row A5 of *User scenarios & acceptance* states.
- **Owlery's policy documents.** The six operations of G3 stand in a clone made for a measurement. That repository's own work items and its settle write its documents.
- **Posting the reading of *Asked* 1.** A framer posts nothing. The orchestrator posts the block under *The reading of Asked 1*.
- **The rule for a work item whose subject is the policy root.** It edits the root directly today and is not changed.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The build writes the operations | Given a work item whose subject is the code and whose design holds an operation. Then *Document layout* says that its build writes each operation into the policy root in the work item's own pull request, each `to` as the design states it, that the build is not finished while one does not stand there, and that a round reads an operation the diff does not hold as a departure from the frame | a case that reads `skills/implement/SKILL.md` in the tree |
| A2. The policy in force | Then *Document layout* defines the policy in force as the policy root as the tree holds it, with each operation of an unsettled design that the root does not hold. `agents/framer.md` keeps citing the term there | the same case; `tests/behaviour/test_waiver_decided_at_start.py` |
| A3. Two work items of one release change one section | Given two work items open at one time whose operations name one section. Then *Document layout* says each writes its operations in its own pull request, that the one merging later merges the release branch and keeps in the section what each `to` adds, and that the two meet in their plans' *Overlap with the release* | the same case |
| A4. A document with a Korean edition | Then `skills/settle/rule-changes.md` says the build writes the edition's operation with the English one, and gives as the reason that a build writes only the operations its design states | a case that reads `skills/settle/rule-changes.md` in the tree |
| A5. An operation no build wrote | Given a design built before this rule, or a build that ended with an operation unwritten and merged. Then the texts say the settle writes it, as it wrote every operation before. The dry run prints it as it does today | a case that reads `skills/settle/SKILL.md`; the existing cases of `tests/skills/test_settle.py` |
| A6. The settle reads before it writes | Then step 4 of `skills/settle/SKILL.md` *The settling session's procedure* says that for each group the settling session reads the operations, the section as it stands and the code, leaves a section that states the group's latest decision as the code bears it out, and writes the section where an operation was not written or the code has moved past the decision | a case that reads `skills/settle/SKILL.md` in the tree |
| A7. The draft leaves a written `add` or `change` alone | Given a released `add` or `change` whose `to` is in its section, by the reading the dry run prints as `to found`, taken over the text as the operations before it in the draft's order left it. When `agentic settle --draft` runs. Then it writes nothing for that operation, prints H1's line for it, and the document's bytes are what they would be without the operation | a case in `tests/skills/` that drives `settle.py --draft` over a built repository |
| A8. A `change` whose `to` holds its `from` | Given such a `change` already written, so that both its `from` and its `to` are found. Then the draft treats it as row A7 does and does not add the `to` a second time | the same module, a case of its own |
| A9. A `remove` whose text is gone, and a place that is not there | Given a `remove` whose `from` is not in its section. Then the draft prints `not placed` with its reason, as today. An operation that names a `section` whose document or heading is not there, or whose heading stands twice, is `not placed` as today, whatever its `to`. And `skills/settle/draft.md` says the script cannot tell a `remove` a build wrote from one whose text another change reworded | the same module; a case that reads `skills/settle/draft.md` |
| A10. An `add` with no `section` | Given the document it names exists. Where the document holds the `to`, the draft treats it as row A7 does. Where it does not, the draft prints `not placed` as today | the same module |
| A11. The draft's count, and a second run | Then the line that counts the operations placed also gives the number already written, as a number of its own. A second `--draft` over the first one's result writes again no `add` and no `change` whose `to` the first run left standing. An `add` whose `to` a later operation of the first run rewrote is written again, so `skills/settle/draft.md` keeps its warning and its two commands for that case, and stops saying that a second run writes every operation again | the same module; a case that reads `skills/settle/draft.md`; the run of phase 1's *Verified by* cell |
| A12. The refusal of a check line inside a `to` | When `chain_check.py` refuses such a line. Then its message says the build writes the `to` into the file, and no longer that the settle does | the case of `tests/skills/test_chain_check.py` that pins the message |
| A13. This work's own operations stand in `docs/` | When the pull request opens. Then each `to` of `## Rule changes` below is in its section of the tree | `bin/agentic settle --released-at HEAD`, whose line for each of this design's operations ends `to found` |
| A14. A design with no operation | Given a design whose `## Rule changes` is the no-change block, or a work item with no design. Then the build writes nothing into the policy root, and the draft and the dry run read it as today | the existing cases of `tests/skills/test_settle.py` |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The line `agentic settle --draft` prints for an operation the policy root already holds: `already written`, two spaces, the operation's kind, two spaces, the work item's id, two spaces, the design's coordinate as `<records root>/threads/<id>/frame/design.md:<line>`. These are the fields and separators of the `not placed` line, with its reason left off | the settling session at step 4 of `skills/settle/SKILL.md` *The settling session's procedure*; phase 2, whose text of that step names the line |

## Rule changes

- change
  file: docs/checks/the-fold.md
  section: The fold, and what tells it from a deletion
  from: **The settle writes each section as the latest decision the released designs state for it, checked against the code.**
  to: **The settle reads each section against the operations the released designs state for it and against the code, and writes it only where it does not state the latest decision the code bears out.** A work item's build writes its design's operations into the policy root in the work item's own pull request (`skills/implement/SKILL.md` *Document layout*), so a section the settle meets holds each `to` a build wrote, and the settling session confirms it against the code. An operation no build wrote, as in a design built before builds wrote them, is the settling session's to write.
- change
  file: docs/checks/the-fold.md
  section: The fold, and what tells it from a deletion
  from: The settling session writes the section; an operation's `from` locates the text its design's framer read, and a `from` that no longer matches is history, not a refusal.
  to: Where the section does not state that decision, the settling session writes it; an operation's `from` locates the text its design's framer read, and a `from` that no longer matches is history, not a refusal: the build that wrote the operation took it out.
- change
  file: docs/checks/the-fold.md
  section: The fold, and what tells it from a deletion
  from: Run with `--draft`, it first writes every released operation into the policy root in merge order, a superseded one among them, where the operation's design places it, and names each one it could not place with the reason.
  to: Run with `--draft`, it first writes every released operation the policy root does not hold yet into the policy root in merge order, a superseded one among them, where the operation's design places it, names each `add` and `change` whose `to` the root already holds, and names each one it could not place with the reason.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: The settle writes each `to` into the policy root as it stands. Where that root is `docs`, `agentic rules --check` first reads the line there, and a line refused there has no pull request left to fix it in.
  to: The build writes each `to` into the policy root as it stands, where `agentic rules --check` reads the line. The check reads the line in the design, so a line that reader refuses is refused at the operation that states it, and its correction is the frame's and not a second edit of the policy root.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: A `from` is read for no check line, since the settle writes none into the policy root.
  to: A `from` is read for no check line, since nothing writes a `from` into the policy root.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: **For each operation of a design whose `## Rule changes` the check parses, the check names the test pins and the copies the settle will make, each as a notice at the operation's line in the design, and refuses nothing for them.**
  to: **For each operation of a design whose `## Rule changes` the check parses, the check names the test pins and the copies the operation will make, each as a notice at the operation's line in the design, and refuses nothing for them.**
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: A pin is a string constant of at least four words in a Python file under `tests/`, read through `ast` with its docstrings left out, that a `from` holds, or the section a `remove` with no `from` takes out, and that the `to` does not hold.
  to: A pin is a string constant of at least four words in a Python file under `tests/`, read through `ast` with its docstrings left out, that a `from` holds, or the section a `remove` with no `from` takes out, and that the `to` does not hold. The section a `remove` takes out is read from the working tree, and from the merge base with the base branch where the build has already taken it out there.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: A design's operations reach the policy root only at the settle, so without the notice a pin and a copy meet the suite first there, after the pull request that could answer them has merged.
  to: The build writes a design's operations into the policy root in the work item's own pull request, so a pin and a copy meet the suite there. A narrow run reads the files of the slice it touched, so without the notice a pin in a file outside that slice meets the suite first at the broad run, after the rounds.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: A pin of a rule's wording and a copy another file keeps after the settle are findings, and the settle repoints a pin of a fact.
  to: A pin of a rule's wording and a copy another file keeps once the operation is written are findings, and the build repoints a pin of a fact.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: A pin the reader cannot list, such as a literal built at run time, meets the suite at the settle's broad run.
  to: A pin the reader cannot list, such as a literal built at run time, meets the suite at the work item's broad run.
- change
  file: docs/layout/one-root-by-lifetime.md
  section: The root and its lifetimes
  from: a work item's directory, `agentory/threads/<id>/`, lives until the settle writes its design's sections and removes it;
  to: a work item's directory, `agentory/threads/<id>/`, lives until the settle after its release removes it;
- change
  file: docs/layout/one-root-by-lifetime.ko.md
  section: 루트와 그 안의 수명
  from: 작업 항목의 디렉터리 `agentory/threads/<id>/` 는 settle 이 그 설계의 절을 쓰고 디렉터리를 지울 때까지 삽니다.
  to: 작업 항목의 디렉터리 `agentory/threads/<id>/` 는 릴리스 뒤의 settle 이 디렉터리를 지울 때까지 삽니다.
- change
  file: docs/method/iadd.md
  section: The names
  from: the step after a release that writes the released work items' decisions into the policy root, decides every open row of their records, and removes their directories (`skills/settle/SKILL.md`)
  to: the step after a release that reads the released work items' rule changes against the policy root and the code, writes each section that does not state the latest decision, decides every open row of their records, and removes their directories (`skills/settle/SKILL.md`)
- change
  file: docs/releasing/release-checklist.md
  section: Settle what earlier releases left behind
  from: Between the first and the second, the session writes each section as its group's latest decision, checked against the code, writes each decision the person marked promote into its section, and closes each open row with what closed it, asking nobody about either.
  to: Between the first and the second, the session reads each group's section against its operations and the code, writes the section where it does not state the group's latest decision, writes each decision the person marked promote into its section, and closes each open row with what closed it, asking nobody about any of them.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The reason given for keeping a rule change for the settle, "so that work items running side by side do not each rewrite the same section", with the rule it grounds | `skills/implement/SKILL.md` *Document layout* | It can go. G4 measured what it guards against: 5 pairs of work items open at one time, 10 of 159 work items over 59 releases, whose edits of one policy file conflict. Row A3 of *User scenarios & acceptance* says what such a pair does. What the rule cost is G3: the merged tree states the old rule, and both blind reviews IADD lost in #1940 named it |
| The clause that lets a rule stand before the merge only as an operation of the design's `## Rule changes`, held by the round that reads that operation | `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* | It can go. A build writes the operation into the rule's file before the pull request, so the reading that holds the rule before the merge is the case that reads that file in the tree, which the same paragraph already names |

The work adds a rule and removes the settle's first writing of each operation, for every design built from this release on. The mechanisms that stood on the old rule stay: the reader of `## Rule changes`, the settle's groups and its `same text:` line, the reading of a check line inside a `to`, the notice of pins and copies, and the excuse of a pending `remove`. None can go, because the 13 designs of G9, and the unsettled designs of every repository that installs this release, state their rules only as operations no build wrote. What each caught against what it costs was not read for this frame.

Framed 2026-12-14 by framer, before the build.
