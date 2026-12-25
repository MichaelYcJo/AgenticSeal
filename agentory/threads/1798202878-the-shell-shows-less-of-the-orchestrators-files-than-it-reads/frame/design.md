# Design: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

The tree as read at `17474b956`.

## Scope

The shell shows 30,000 bytes of a command's output and saves the rest to a file, so an orchestrator that prints a longer file misses its end. This work cuts the orchestrator's files at the step that opens each piece, and a check holds each piece under that bound.

In scope:

1. **`skills/implement/orchestration.md` is cut in three**: itself, `skills/implement/start-of-a-run.md` and `skills/implement/reports-and-lessons.md` (H1, H2).
2. **`skills/code-review/orchestration.md` is cut in three**: itself, `skills/code-review/the-rounds.md` and `skills/code-review/dispatch-and-opening.md` (H1, H2).
3. **`skills/code-review/gate-to-pull-request.md` is cut in three and leaves the tree**: `skills/code-review/preflight.md`, `skills/code-review/after-the-inspection.md` and `skills/code-review/open-pull-request.md` (H1, H2).
4. **What applies only where the orchestrator takes the broad run itself** stands in `skills/code-review/broad-run.md`, taken from `gate-to-pull-request.md`, `skills/verify/orchestration.md` and `skills/code-review/merge-of-the-base.md` (H1, H2).
5. **`skills/implement/SKILL.md` and `skills/code-review/SKILL.md` are not split.** The opening of each holds a table of which part the orchestrator opens at which step (H5).
6. **The reasons for the shape of the routing question** move from `skills/implement/routing-question.md` to `docs/running/the-routing-declaration.md` (H6).
7. **A posted token table holds the orchestrator's row** (H7), a paragraph of `skills/verify/orchestration.md` *Measure the run, and feed the flow log*.
8. **The check of the bound** (H4), in a module of its own, `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`. The cases that hold what a piece contains and where it is named extend `tests/text/test_a_moved_rule_leaves_its_definition.py`, which holds the earlier cuts the same way.
9. **Each citation of a moved text is re-pointed** (R1 to R5), and a test that reads a moved text reads it in its new file with its assertions unchanged.

Out of scope:

- **A change of what any rule says.** A rule's sentence changes only where H3 gives the change.
- **When the inspector is spawned beside the dispatched run**, which #2156 changes, and **the preloaded texts of the agents**, which #2158 cuts.
- **A script, a hook or a configuration key.** `lib/`, `hooks/` and the scripts change in citations alone.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out |
|---|---|---|---|
| "Every piece the orchestrator opens whole is under the shell's inline limit" | A session whose `BASH_MAX_OUTPUT_LENGTH` is set below 30,000, or a later version of Claude Code with a smaller bound | A piece can pass that session's bound, and the shell saves it to a file as today | The bound belongs to the harness, and no file of the plugin can read a user's setting before the text is written. The largest piece measures about 23,000 bytes, so a bound down to that size still holds |
| "The orchestrator reads its largest files in part" | `skills/settle/SKILL.md`, over 30,000 bytes, printed through the shell by a session that settles | That session can miss the file's end | A person starts the settle by its own skill, and no step of the orchestrator's files opens it. The check names the file as one it does not read |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A piece is shown whole | Given any supporting file under `skills/`, when the shell prints it in a call of its own, then the whole file is shown and none of it is saved to a file. | the check of H4 on the tree, and one `cat` of the largest file it reads |
| A2. A file that grows past the bound | Given a supporting file of more than 30,000 bytes, when the check runs, then it fails and names the file, its size and the bound, and says that the file is cut at the step that opens each part. | a case of the check on a written file |
| A3. A `SKILL.md` past the bound | Given a `SKILL.md` past the bound beside an `orchestration.md`, when its opening lacks the table of H5, the table leaves out a part, or it names a part that is itself past the bound, then the check fails and names the file and the part. | a case for each of the three |
| A4. Each piece is opened at its step | Given an orchestrator at a step of H1, then the text it works from there names the piece and the condition, and the piece opens by naming its reader and the condition. | the cases of `tests/text/test_a_moved_rule_leaves_its_definition.py`, with one entry for each new file |
| A5. No rule is lost or doubled | Given the files before the cut and the pieces after it, when a reader runs the comparison of H2, then each line it prints is one that H1, H3 or a file's title gives. | the comparison, run by the builder at each phase and by the proofer |
| A6. A citation reaches its text | Given a citation of a moved section or paragraph, when a reader follows it, then the file it names holds that text. | `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, the search of R3, and the lists of R1 to R5 |
| A7. A repository whose `Test runner` names a check | Given that key, then an orchestrator reaches the open pull request with no step that sends it to `skills/code-review/broad-run.md`, and each rule that also binds it stands in a file it opens. | a case that reads the condition where `preflight.md`, `skills/verify/orchestration.md` and `merge-of-the-base.md` name the file |
| A8. The orchestrator's cost is seen | Given a token table the orchestrator posts for a work item, then it holds a row for each orchestrating session. | a case that reads the paragraph of H7, and the orchestrator's run in the last phase |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The pieces, when each is opened and what names it: the table *H1, the pieces* below | The orchestrator at each step; #2156 and #2158, which change text in them; each later phase that cites them |
| H2 | Where each section, paragraph and sentence goes, *H2, the placement* below, and the comparison that shows it | The builder of each phase; the proofer |
| H3 | Each sentence whose words change because of its new place, *H3, the joints* below | The builder of each phase; the proofer, which reads the comparison's output against it |
| H4 | The check: *H4, the check of the bound* below | Whoever changes a file under `skills/`; #2158 |
| H5 | The tables of the two `SKILL.md` files, *H5, the parts of a `SKILL.md`* below | The orchestrator; the check of H4 |
| H6 | The sentences that leave `routing-question.md`, *H6, the reasons* below | Whoever changes the routing question |
| H7 | A token table of a work item that the orchestrator posts outside the comment of `agentic cost`, such as one on the item's issue, holds one row for each `orchestrator <n>` block that `agentic cost --work-item <dir>` prints, beside the agents' rows. The row gives the block's model calls, cache write, cache read, output and largest context, and the context at the first spawn. Where the block names other work items in its window, the table says that the row covers them too. The rule asks for no table where none is posted | The orchestrator; the person who reads the issue |

### H1, the pieces

The opening of each new file begins `The orchestrator opens this file` and names the condition of its row. *Named at* is the text that sends the orchestrator there. In step 2 of *Orchestrator: the order inside a ticket*, a name the step lacks today is added at the point the row gives.

| File | Opened | Named at |
|---|---|---|
| `skills/implement/orchestration.md` | before the first edit of a work item, as today | `skills/implement/SKILL.md`, its opening |
| `skills/implement/start-of-a-run.md` | before the orchestrator collects the questions of the batch; and at a section of it, where a text cites one | the first sentence of step 1 of *Orchestrator: the order inside a ticket*, since the `SessionStart` hook sends a session to that heading and not to the file's opening; and that opening |
| `skills/implement/reports-and-lessons.md` | once the batch is answered, before the first reply of the run; and where a decision or a lesson is to be written | step 1 of the same order, and the paragraph of `start-of-a-run.md` opening **Once the batch is answered** |
| `skills/code-review/orchestration.md` | before the first phase is spawned or built; and in a session asked only for a review, before round 1 | step 2, at the spawn of the crafter; and the opening of `skills/code-review/SKILL.md`, in the sentence on a session orchestrating a review run |
| `skills/code-review/the-rounds.md` | before round 1 is spawned | step 2, at the proofer's rounds, the opening of `skills/code-review/orchestration.md`, and that sentence of `skills/code-review/SKILL.md` |
| `skills/code-review/dispatch-and-opening.md` | when the build's last phase closes | step 2, where it cites the dispatch, and the opening of `skills/code-review/orchestration.md` |
| `skills/code-review/preflight.md` | once no round is to follow, before the runs on the real path | step 2, at the drain of the rows, and the opening of `skills/code-review/SKILL.md` |
| `skills/code-review/broad-run.md` | where `Test runner` reads `local` or is absent: before `agentic gate --record` is started, when a gate run ends, and when a merge of the base follows a broad run | `preflight.md` (H3, J12); `skills/verify/orchestration.md` *The broad gate*; `merge-of-the-base.md` |
| `skills/code-review/after-the-inspection.md` | once the inspector has handed back | step 2, after the inspector's spawn |
| `skills/code-review/open-pull-request.md` | once `inspection.md` reading `cleared` is committed, before `pr.md` is written | step 2, at that point |
| `skills/verify/orchestration.md` | once the pull request is open and the work item's last segment has handed back, for *Measure the run, and feed the flow log*; and at a section of it, where a text cites one | step 2, before the scratch directory is removed, and the opening of `skills/implement/orchestration.md` |

Step 1 of the order also says once that each file is printed in a call of its own, because the shell shows 30,000 bytes of one command's output and saves a longer one to a file. No other file repeats it.

### H2, the placement

A section moves whole, with its heading and its text unchanged, except where a row says otherwise. A paragraph is named by its opening words.

| From | What | To |
|---|---|---|
| `skills/implement/orchestration.md` | *Orchestrator: the order inside a ticket* | stays |
| | *Orchestrator: what needs a person is asked in one batch, before the first edit*; *Orchestrator: how the work is routed* with *What the answer writes* and *A small change*; *Orchestrator: when a work item is required* | `start-of-a-run.md`, in this order |
| | the paragraph **Two parties read the row.** of *Orchestrator: where a decision or a lesson is written* | `start-of-a-run.md`, the first paragraph of the batch's section |
| | *Orchestrator: what the person is told during a run*; the rest of *Orchestrator: where a decision or a lesson is written* | `reports-and-lessons.md`, in this order |
| `skills/code-review/orchestration.md` | *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* | stays |
| | *Orchestrator: the rounds end with a verifying round* with *A regression is routed by comparing the fix with the frame*; *Orchestrator: verify the proofer's report before acting on it* | `the-rounds.md`, in this order |
| | the paragraph **An orchestrator whose context has compacted** of *Orchestrator: the pull request opens once the work item is cleared* | `the-rounds.md`, the last paragraph of *Orchestrator: verify the proofer's report before acting on it*, since its own words place it before a finding is routed or a report verified |
| | the rest of *Orchestrator: the pull request opens once the work item is cleared* | `dispatch-and-opening.md` |
| `gate-to-pull-request.md` | the paragraph **Where `agentory/config.json` holds `Test runner` at `local`**, from its first sentence to the one opening "Each spawn of the inspector waits on the dispatched run"; then its sentences opening "Where nobody attends the session", "Where `gh` cannot read the issue", "Before each such spawn" and "Where `gh` reads the issue" | `preflight.md` *Orchestrator: from the preflight to the inspector's spawn* |
| | the paragraphs **Where `agentory/config.json` names a check in `Test runner`**, **`agentic pr-body <item> --records` runs before**, **Pass the base as a plain branch name**, **The preflight is the orchestrator's**, **Every spawn of the inspector follows the preflight** and **A refusal about the `Broad gate` key** | the same section, after it, in this order |
| | the other sentences of the first row's paragraph, from "No other run of the suite" to "Each spawn of this paragraph follows the preflight", then the paragraph **On the broad run's exit 1 spawn nothing more.** | `broad-run.md` *Orchestrator: the broad run beside the inspector's spawn* |
| | the paragraphs **Commit `inspection.md`; a verdict other than `cleared`**, **A note of `inspection.md` opens no repair** and **The stamp is drawn** | `after-the-inspection.md` *Orchestrator: once the inspector hands back* |
| | the section's first paragraph ("Once `inspection.md` reading `cleared`"), the `agentic pr-wait` paragraph with its table, the two paragraphs on `agentic pr-merge`, **The stated limit**, **A repository that still opens a draft**, and **The orchestrator writes the pull request body once** | `open-pull-request.md` *Orchestrator: the open pull request*, in this order |
| `skills/verify/orchestration.md` *The broad gate* | **It fires once**, **A record shows**, **Where `agentory/config.json` names a check** and **Three returns and stop.** | stay, since each also binds where `Test runner` names a check |
| | every other paragraph of the section, from **It belongs to the orchestrator.** to "Without the comparison", and **Nothing outside the work item's records is edited** | `broad-run.md` *Orchestrator: what the broad run covers and how it is read*, in this order |
| `merge-of-the-base.md` | **A merge after the newest broad run owes the broad run again** | `broad-run.md` *Orchestrator: a merge after the newest broad run* |
| | every other paragraph, **The stand-in counts only while the base's tip is in HEAD** among them, whose read also binds where `Test runner` names a check | stays |

A reader shows that each rule stands in one piece with the program below. It takes each file apart into its sentences and table rows, leaves out the citations, and counts each unit in the files before the cut and in the pieces after it. `left` is a unit the pieces lack, and `came` is one they hold more often than the old files did, a copy among them. The program is written to a scratch directory and is no file of the tree.

```python
import collections, pathlib, re, subprocess, sys

def units(text):
    out = []
    for block in re.split(r"\n\s*\n", text):
        rows = block.splitlines()
        parts = rows if block.lstrip().startswith(("|", "#", "```")) else [" ".join(rows)]
        for part in parts:
            part = " ".join(part.split())
            part = re.sub(r"\*\*", "\x01", part)
            part = re.sub(r"(?:`[^`\s]+\.md` )?\*[^*]+\*(?: (?:above|below))?", "§", part)
            part = re.sub(r"`[^`\s]+\.md`", "§", part)
            out += [u for u in re.split(r"(?<=[.:;?!])\x01?\s+(?=[\x01A-Z`\"§])", part) if u]
    return collections.Counter(u.replace("\x01", "") for u in out)

root, base, old, new = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3].split(","), sys.argv[4].split(",")
before, after = collections.Counter(), collections.Counter()
for path in old:
    before += units(subprocess.run(["git", "-C", str(root), "show", f"{base}:{path}"], capture_output=True, text=True, encoding="utf-8", check=True).stdout)
for path in new:
    after += units((root / path).read_text(encoding="utf-8"))
for word, diff in (("left", before - after), ("came", after - before)):
    for unit, count in diff.items():
        print(f"{word} {count}: {unit}")
```

Its arguments are the worktree, `17474b956`, the old files and the new files, each list joined by commas. `frame/plan.md` names the lists of each phase. It does not read whether a citation names the right file: A6 does.

### H3, the joints

*Path* means that the sentence keeps its words and the citation in it gains or changes its path, and that `above` or `below` leaves where the text no longer stands in that file. A citation of a section that R1 to R5 list is re-pointed there and has no row here.

Where a cited lead and the lead itself come to stand in two files, and the paste check counts the lead whole as a copy, the citation gives the lead's opening words alone, and a case that pins the citation follows it. J7's paragraph opening **Where a work item stands** is one.

| # | Now in | The sentence | What changes |
|---|---|---|---|
| J1 | `implement/orchestration.md`, step 1 | the paragraph opening **The orchestrator decides which branch the pull request lands on**, and *Orchestrator: how the work is routed* | path: `start-of-a-run.md` |
| J2 | the same, step 2 | *Orchestrator: when a work item is required* | path: `start-of-a-run.md` |
| J3 | the same, its opening | the list of what the file holds and of the parts cut from it | the list names the parts it still holds, and each new file of H1 with its step. "the orchestrator reads both" becomes a pointer to the table of H5 |
| J4 | `start-of-a-run.md` | **Two parties read the row.** | the lead reads **Two parties read the row of a kept correction.** |
| J5 | the same | *Orchestrator: the order inside a ticket*, twice | path: `skills/implement/orchestration.md` |
| J6 | the same, **A rule that restricts what agents may do** | the row's coordinate, "which *Orchestrator: where a decision or a lesson is written* gives" | "which the paragraph opening **Two parties read the row of a kept correction.** gives" |
| J7 | `reports-and-lessons.md` | *Orchestrator: the order inside a ticket* and the paragraph opening **A problem that recurs within a run** | path: `skills/implement/orchestration.md` |
| J8 | `code-review/orchestration.md`, its opening | "a route of this file that ends at a person"; "Each report to the person that this file names" | both name this file, `the-rounds.md` and `dispatch-and-opening.md`. The two new files do not repeat the paragraph |
| J9 | the same, its opening | the list of what the file holds; "The orchestrator reads both" | as J3 |
| J10 | `the-rounds.md` | *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, twice; the paragraphs opening **Two commits after the build are the orchestrator's** and **A verifying round and an inspection after the work item's first** | path: `skills/code-review/orchestration.md` |
| J11 | the same, the row *The record* of the framer's route | the paragraph opening **The orchestrator commits its records at the points** | path: `skills/implement/orchestration.md` |
| J12 | `preflight.md`, after "Each spawn of the inspector waits on the dispatched run" | none today | one sentence is added: where `Test runner` reads `local` or is absent, the orchestrator opens `skills/code-review/broad-run.md` before it starts the gate, for the gate's log and PID, for what the spawn's prompt then names, and for what follows the run's end |
| J13 | the same, "Where `gh` cannot read the issue" | "each one again that this section gives" | "each one again that this file, `after-the-inspection.md`, `broad-run.md` or `open-pull-request.md` gives", with the paths whole |
| J14 | the same, **Where `agentory/config.json` names a check** | the paragraph opening **On the broad run's exit 1 spawn nothing more.**; "the exit 1 row of the table above" | path: `broad-run.md`; the table is the one of `open-pull-request.md` *Orchestrator: the open pull request* |
| J15 | the same, **Every spawn of the inspector follows the preflight** | "by this file or by `merge-of-the-base.md`" | names `after-the-inspection.md`, `broad-run.md` and `open-pull-request.md` too |
| J16 | the same, its opening | "What this file has the orchestrator tell the person" | covers this file and the three files J15 names, which do not repeat it |
| J17 | `after-the-inspection.md` | "as the stated limit above says" | the paragraph opening **The stated limit** of `open-pull-request.md` |
| J18 | the same | "start the broad gate again and start the inspector beside it at the same commit, as above" | "as `preflight.md` gives", with the path whole |
| J19 | `after-the-inspection.md`, `open-pull-request.md` and `broad-run.md` | the paragraph opening **Every spawn of the inspector follows the preflight** | path: `preflight.md` |
| J20 | `broad-run.md` | the paragraph opening **Run `agentic pr-body <item> --records` on the working tree**; *A refusal about the `Broad gate` key* | path: `preflight.md` |
| J21 | the same | the paragraph opening **Commit `inspection.md`; a verdict other than `cleared`** | path: `after-the-inspection.md` |
| J22 | the same | `skills/verify/orchestration.md` *The broad gate*, for what a word means; *Three returns and stop* below | the first is the second section of the same file; the second gains the path `skills/verify/orchestration.md` *The broad gate* |
| J23 | the same, **A merge after the newest broad run** | "The stand-in applies whatever the command above names" | the command is the one `merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* gives |
| J24 | `skills/verify/orchestration.md` | "The rest of this section describes the recorded run" | `broad-run.md` describes it, and *Three returns and stop* stays below. The file's opening says that the reading of the run stands there |
| J25 | `merge-of-the-base.md`, **Where `agentory/config.json` names a check** | "The paragraphs below on the broad run, the stand-in and the broad run's record read where" | "The section *Orchestrator: a merge after the newest broad run* of `broad-run.md`, and the sentences below on the stand-in and the broad run's record, read where" |
| J26 | the same, **The stand-in counts only while** and **A merge after the inspector's verdict** | "what this section gives a merge after the newest broad run"; "once its conditions above hold" | that section of `broad-run.md` gives both |
| J27 | `skills/implement/kept-corrections.md`, its opening | "the paragraph on how a later run reads the row this file has written among it" | that paragraph stands in `start-of-a-run.md`, in the batch's section |
| J28 | `skills/implement/SKILL.md`, its opening | the list of the orchestrator's files the crafter does not open | gains each new file of H1 that the phase writes |
| J29 | `implement/orchestration.md`, step 1 and step 2 | the sentences H1 asks for | added, each naming the file and its condition where the sentence that stands there does not already name them |
| J30 | each piece whose text uses a word that another sentence of its old file defined | the definition, which stands in one piece alone | a sentence in the opening of each other piece that uses the word says what it means there. Phase 2 found one, "the check", in `code-review/orchestration.md` and `dispatch-and-opening.md`; the build of each later cut looks for the same |

### H4, the check of the bound

- The bound is 30,000 bytes of the file as git stores it, held as one constant whose comment gives the measurement of `frame/grounding.md` F1 with its date and the version of Claude Code.
- It reads each tracked `skills/<name>/*.md` that is no `SKILL.md` and fails on one past the bound. No list names the files: `skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a party opens only what its step needs* makes each of them a file a party opens at a step, so a piece added later is read on the day it is added.
- It reads each `SKILL.md` that stands beside an `orchestration.md`, which is the half the orchestrator opens too. One at or under the bound passes. One past it holds the table of H5.
- For that table, each part named in italics in the first column is a heading of the file or the opening of a bold lead in it. The text it opens, a section to the next heading of its level or a lead's paragraph, is at or under the bound. Each `##` section of the file is named, or where the section is itself past the bound, each `###` section under it and its opening paragraph is.
- Its docstring names what it does not read: a `SKILL.md` with no `orchestration.md` beside it, a file outside `skills/`, and several files printed by one command.

### H5, the parts of a `SKILL.md`

The table stands in the file's opening, under its title, with the header `The orchestrator opens` and `At this step`. A sentence under it says that a part a text cites is opened at the step that cites it. The rows give the parts and the steps below, and the wording of a step is the build's.

`skills/implement/SKILL.md`:

| The orchestrator opens | At this step |
|---|---|
| *1. Read the documents that outrank the code first* | before it collects the questions of the batch |
| *The language the records are written in*, *Document layout*, *3. The SDD file set* | before it creates the work item's directory and writes its first record |
| *A commit names its repository in the command that makes it*, *A work item's branch is never rewritten, and a correction is a new commit* | before its first commit |
| *The builder is the party that builds a phase or makes a fix pass*, *2. Implement test-first, and let each rule name its test* | before it builds a phase or writes a fix itself |
| *5. Incorporate review: read the round records first* | once a round's record stands |
| *4. The closing memo holds only what the diff cannot show* | before it writes, closes or drains a row of the memo |

`skills/code-review/SKILL.md`:

| The orchestrator opens | At this step |
|---|---|
| *Two stages, in order* | before it spawns round 1 |
| *The record* | once a round's record stands, before it routes a finding |
| *Comparison axes*, *Probes and regression tests* | before it verifies the proofer's report |
| *Earlier rounds* | before it starts a verifying round |

### H6, the reasons

These leave `skills/implement/routing-question.md` for a new section of `docs/running/the-routing-declaration.md`, `## Why the routing question has its shape`, in this order. Every act stays where it is.

| Paragraph of `routing-question.md` | What leaves |
|---|---|
| **The routing question is one of the questions** | the text from "It is one decision" to the paragraph's end |
| **Ask question 1 without the boxes** | why the boxes are not in question 1's call ("three of its four answers" to "mean nothing for"), why question 3 is ("because it means something" to "`complete`"), and the last sentence, on three presets. What stays: the lead, that the orchestrator puts both calls and question 1's holds no box, that question 3 goes in question 1's call wherever *Question 3, the merge* puts it, that no answer of question 1 writes the `Merge` row, and that under `manual` the second call follows at once |
| "`agents/framer.md`'s rule *You ask nobody anything*" | whole |
| **A label names no destination**, **The exit is last.**, **What is checked is the answer** and **The ceiling.** | whole |
| **Question 1 is put every time** | the sentence opening "A mark read off the ladder" |
| **The order is the specification.** | the sentences between the lead and "The orchestrator puts the boxes" |

`routing-question.md` names the section once, in its opening, for whoever changes the question.

## Rule changes

| Rule | Document |
|---|---|
| A supporting file under `skills/`, a Markdown file beside a skill's `SKILL.md`, is under the 30,000 bytes the shell shows of one command's output, and a `SKILL.md` past it that stands beside an `orchestration.md` says which part the orchestrator opens at which step; any other `SKILL.md` is held to no size; the check of H4 holds both | `docs/layout/the-record-layout.md` *The size a reader takes whole* |
| The reasons for the shape of the routing question stand with the declaration it writes, and the file the orchestrator opens at the batch holds the acts alone | `docs/running/the-routing-declaration.md`, a new heading *Why the routing question has its shape*, and the citation of the reports rule in *The declaration, and where the check went* |
| The files whose change owes a process row are the present pieces: the list gains the eight new files of H1 and loses `gate-to-pull-request.md` | `docs/layout/the-record-layout.md`, the paragraph opening **A change to the way of working writes its process row in its own fragment.** under the heading that holds it |
| The rounds, the regression's route, the reports, the lessons, the dispatch and the update of an open pull request's body are cited where they now stand | `docs/running/the-run.md` *The run* |
| A repair's readers, a small change and the read of whether a round follows are cited where they now stand | `docs/running/the-agent-set.md`, the three places R1 to R3 print |
| The rounds' rules are cited where they now stand | `docs/forms/the-round-record.md` *The round record*, and each place R2 prints |
| The counted clause of a small change is cited where it now stands | `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* |
| The rule on where a lesson is written is cited where it now stands | `docs/releasing/release-checklist.md`, the place R1 prints |

## Statements of a rewritten fact

The searches of R1, R2 and R4 name the files that cite the file a text leaves. Which of a file's citations name a moved text is shown by the citation check, which reads a file as running text: with the text moved, each citation that still names the old file fails there.

### R1 The file that holds the start of a run, the reports and the lessons

*Scope* item 1.

```
git grep -l -E 'implement/orchestration\.md|"implement", "orchestration\.md"' -- . ':!agentory/threads' ':!CHANGELOG.md'
git grep -l -E 'A small change|What the answer writes' -- . ':!agentory/threads' ':!CHANGELOG.md'
bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q
```

| Statement | The build |
|---|---|
| `CONTRIBUTING.md` *What a change to a gate must carry*, "holds the reasoning the budget is drawn against"; `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "asked once, together, before the first edit"; `README.md` and `README.ko.md`, the rows an answer writes | rewritten: `start-of-a-run.md` |
| `skills/implement/SKILL.md`, `skills/implement/agentic-route.md`, `skills/implement/decisions-after-the-frame.md`, `skills/implement/merge-order.md`, `skills/implement/routing-question.md` and `templates/records/sdd-routing.md`, the batch, the routing, the ladder and *What the answer writes* | rewritten: `start-of-a-run.md` |
| `agents/inspector.md`, `docs/checks/the-pull-request-check.md`, `docs/running/the-agent-set.md`, `lib/small_change.py`, `skills/code-review/orchestration.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/when-a-case-acts.md`, `skills/implement/agentic-route.md` and `templates/setup/config.md`, *A small change* | rewritten: `start-of-a-run.md` |
| `docs/running/the-run.md`, `docs/running/the-routing-declaration.md`, `docs/releasing/release-checklist.md`, `skills/implement/kept-corrections.md`, `skills/settle/SKILL.md`, `skills/verify/orchestration.md`, `skills/code-review/orchestration.md` and `skills/code-review/gate-to-pull-request.md`, the reports and the lessons | rewritten: `reports-and-lessons.md` |
| `skills/implement/bootstrap.md`, "goes back to"; `skills/implement/merged-in-parts.md`, `skills/implement/multi-repository.md` and `skills/implement/routing-question.md`, "holds the rest of starting a work item". They name no section, so no check reads them | rewritten: `start-of-a-run.md` |
| the tests the searches print, where a case reads a moved text | rewritten: the path, with the assertions unchanged |
| each citation of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, and each other one that names the file and no section: the start of a session in the READMEs, `lib/core.py` and `docs/checks/the-routing-check.md` | stands: the order and the file stay |

### R2 The file that holds the rounds and the dispatch

*Scope* item 2.

```
git grep -l -E 'code-review/orchestration\.md|"code-review", "orchestration\.md"' -- . ':!agentory/threads' ':!CHANGELOG.md'
bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q
```

| Statement | The build |
|---|---|
| `README.md`, `README.ko.md`, `agents/crafter.md`, `docs/forms/the-round-record.md`, `docs/running/the-agent-set.md`, `docs/running/the-run.md`, `lib/chain_stop.py`, `lib/finding_chain.py`, `skills/code-review/SKILL.md`, `skills/code-review/scripts/chain_check.py`, `skills/code-review/scripts/pr_body.py`, `skills/implement/scripts/close_blocks.py`, `skills/implement/agentic-route.md`, `skills/implement/before-the-preflight.md`, `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`, `skills/implement/merged-in-parts.md`, `skills/implement/orchestration.md`, `skills/code-review/gate-to-pull-request.md` and `templates/records/sdd-plan.md`, the rounds and the regression's route | rewritten: `the-rounds.md` |
| `CONTRIBUTING.md` *Opening a pull request*, `docs/running/the-run.md`, `templates/setup/config.md`, `skills/implement/orchestration.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/merge-of-the-base.md` and `skills/verify/orchestration.md`, when the pull request opens and the dispatch | rewritten: `dispatch-and-opening.md` |
| `gate-to-pull-request.md`, "unless the dispatched run of" and "the inspector's next spawn waits as that section of"; `skills/implement/before-the-preflight.md`, "unless a dispatched run of"; `skills/implement/orchestration.md`, "as that section of". They name no section, so no check reads them | rewritten: `dispatch-and-opening.md` |
| `skills/code-review/SKILL.md`, "opens `skills/code-review/orchestration.md` before round 1" | rewritten: names `skills/code-review/orchestration.md` and then `the-rounds.md`, since the first holds how a round is spawned |
| `dispatch-and-opening.md`, "what the merge owes a round, the broad run and the inspector" | rewritten: `merge-of-the-base.md` for the round and the inspector, `broad-run.md` *Orchestrator: a merge after the newest broad run* for the broad run |
| the tests the search prints, where a case reads a moved text | rewritten: the path, with the assertions unchanged |
| each citation of `skills/code-review/orchestration.md` for the resume of an agent, the route of a finding by its `kind:` line or a nit's correction | stands: that section stays |

### R3 The steps from the preflight to the open pull request stand in one file

*Scope* items 3 and 4.

```
git grep -n -E 'gate-to-pull-request|preflight to the open' -- . ':!agentory/threads' ':!CHANGELOG.md'
```

The search prints no line once phase 3 has closed. Each statement below is rewritten to the file it names.

| Statement | The build |
|---|---|
| `skills/code-review/SKILL.md`, its opening; `skills/code-review/merge-of-the-base.md`, the issue body's file and "Each spawn of the inspector in this paragraph"; `skills/code-review/orchestration.md`, "An inspection after the work item's first, by", the issue body's file, and "no round follows the pass, and the orchestrator opens"; `skills/implement/merged-in-parts.md`; `skills/implement/orchestration.md` step 2, the inspector's spawn; `skills/verify/orchestration.md`, "the inspector is spawned with no PID" and "owns when"; `skills/verify/scripts/broad_gate.py`; `skills/verify/scripts/gate_base.py`; `skills/implement/agentic-route.md`, the refusal about the key | rewritten: `preflight.md` |
| `docs/running/the-agent-set.md`, "states the repair's readers"; `skills/code-review/orchestration.md`, "it owes the inspector again and then the body's write"; `skills/implement/fix-pass.md`; `skills/implement/sentences-against-the-code.md`; `skills/verify/orchestration.md`, "says what follows the repair's round"; `skills/implement/agentic-route.md`, the `undecided` verdict | rewritten: `after-the-inspection.md` |
| `docs/running/the-run.md`, the update of the body; `skills/code-review/merge-of-the-base.md`, `agentic pr-merge`'s read of the base; `skills/code-review/orchestration.md`, "the row of exit 1 of the table" and "`agentic pr-wait <N>` runs once"; `skills/code-review/pr-first-part.md`; `skills/code-review/scripts/pr_wait.py`; `skills/verify/orchestration.md`, "sends the work back to the loop" | rewritten: `open-pull-request.md` |
| `skills/implement/before-the-preflight.md`, "leaves `trail/gate.md` stale"; `skills/implement/orchestration.md`, "the gate's record with `inspection.md` reach the branch in one commit"; `skills/verify/orchestration.md`, "commits what the run wrote" | rewritten: `broad-run.md` *Orchestrator: the broad run beside the inspector's spawn* |
| `skills/code-review/orchestration.md`, its opening and "The steps from the preflight to the open pull request are" | rewritten: names `preflight.md`, `after-the-inspection.md` and `open-pull-request.md`, each with its part |
| `README.md` and `README.ko.md`, the table row of the AICD process's own steps | rewritten: the links name `dispatch-and-opening.md`, which holds the push and the dispatch, and `open-pull-request.md` |
| `docs/layout/the-record-layout.md`, the list of files | rewritten, as `## Rule changes` states |
| `gate-to-pull-request.md` itself | removed: `skills/code-review/gate-to-pull-request.md` |
| the tests the search prints, comments and docstrings among them | rewritten: the file that holds the text the case reads |

### R4 The section that holds the reading of the broad run

*Scope* item 4.

```
git grep -l -E 'verify/orchestration\.md|"verify", "orchestration\.md"' -- . ':!agentory/threads' ':!CHANGELOG.md'
```

| Statement | The build |
|---|---|
| `skills/verify/SKILL.md`, "the rule that nothing outside those records is edited" and "states of a `new` failure"; `skills/verify/failing-on-base.md` step 1; `skills/verify/one-run-of-two.md`, its opening; `skills/verify/scripts/gate_compare.py`, its docstring; `templates/records/sdd-plan.md` *Judgments of the run* | rewritten: `broad-run.md` *Orchestrator: what the broad run covers and how it is read* |
| the cases of `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py`, `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py` and `tests/text/test_broad_gate_rule.py` that read a moved paragraph | rewritten: the path, with the assertions unchanged |
| `skills/verify/SKILL.md`, the sentence "holds it, read against the base commit" | rewritten: *The broad gate* for when the run is taken, and `broad-run.md` for how it is read |
| each citation of *Three returns and stop*, those of the dispatch and of `skills/implement/agentic-route.md` among them | stands: *The broad gate* keeps when the run is taken and the returns, and names `broad-run.md` for the rest |

### R5 The conditions under which the pull request's checks stand in for the broad run

*Scope* item 4.

```
git grep -n -E 'stand-in|stands? in for it|stood in for|stand in for the broad' -- skills docs agents lib
```

| Statement | The build |
|---|---|
| `gate-to-pull-request.md`, the row of exit 0 and the paragraph opening **Where the work item's `routing.md` reads `Merge`** | rewritten: the conditions are `broad-run.md` *Orchestrator: a merge after the newest broad run*'s, and the read of the base's tip stays `merge-of-the-base.md`'s, so each sentence cites both |
| `merge-of-the-base.md`, the three paragraphs that name the stand-in | rewritten, by J25 and J26 |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the row of a merge | rewritten: `broad-run.md` *Orchestrator: a merge after the newest broad run* says which run takes the checks, and `merge-of-the-base.md` what holds where `Test runner` names a check |

### R6 The orchestrator reads each half whole

*Scope* item 5.

```
git grep -n -E 'reads both|The orchestrator reads this file|orchestrator reads this' -- skills
```

| Statement | The build |
|---|---|
| `skills/implement/SKILL.md`, "**The orchestrator reads this file and"; `skills/code-review/SKILL.md`, "The orchestrator reads this file with"; `skills/code-review/orchestration.md`, "The orchestrator reads both" | rewritten: the orchestrator opens the parts of the `SKILL.md` that the table of H5 names, each at its step |
| `skills/verify/SKILL.md`, "The orchestrator reads this file with"; `skills/verify/orchestration.md`, "The orchestrator reads both" | stands: `skills/verify/SKILL.md` is under the bound, and the check reads it |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The file of the steps from the preflight to the open pull request | `skills/code-review/gate-to-pull-request.md` | `preflight.md`, `after-the-inspection.md`, `open-pull-request.md` and `broad-run.md`, by H2. With the path and the heading gone, a citation nobody re-pointed fails the citation check |
| The part of its opening that says what the one file holds | `skills/code-review/gate-to-pull-request.md`, its opening | the openings of the four files (H1, J16) |
| The reasons for the routing question's shape | `skills/implement/routing-question.md`, the paragraphs of H6 | `docs/running/the-routing-declaration.md` *Why the routing question has its shape* |

The check of H4 takes no other mechanism out. The citation check reads whether a name resolves and the paste check reads copies, and neither reads a size. The nearest one, the `Document token ceiling` of `agentic fold`, reads the policy root alone.

Framed 2026-12-25 by framer, before the build.
