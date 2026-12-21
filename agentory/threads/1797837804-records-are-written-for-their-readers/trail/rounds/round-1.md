# Review round 1: 1797837804-records-are-written-for-their-readers

```aicd
target: a2b636ccf against 8a3071b24
```

The round reviewed the branch's own change, `git diff 8a3071b24 a2b636ccf`, which is the range from the frame's commit `9dfc0c4b1` to `a2b636ccf` without the paths the clean merge `b3139a316` brought in from `release/next` (#2075, #2073). It read it against issue #2069, read through `gh issue view 2069 --json title,body,comments`, and by the rules the tree holds at the target. `git show --remerge-diff b3139a316` printed no resolution, so the merge's own change is empty. No round ran before this one, so no fact is carried. `<clone>` below is the round's clone under its scratch directory, and `<scratch>` the scratch directory. `agentory/parity.json` is not declared, so no parity comparison is owed.

The owner's word of 2026-12-21, that the change must not end saying two different things, was read as a class. The searches the round ran for it were `git grep` over the tree outside `agentory/threads` for `Grounding`, `rule_changes`, `--draft`, `same text`, `Technical context`, `operation`, `` `to` ``, `` `from` ``, `excused`, `rejected` rows and the sentences naming who opens the frame's files. They are samples by contract rule 12: a sentence that states the replaced fact in other words escapes them. Findings 1, 2, 6 and 7 are what they found that phase 3's searches did not.

Phase 2's S11 case and its step 4 and step 5 text cases were not shown red, as the phase record says. Reading settles that they can fail: at `841c2d3ca`, `settle.main` returns 2 for `--draft --apply` and raises no `SystemExit`, so `pytest.raises(SystemExit)` fails, and the text cases pin sentences the old step 4 and step 5 do not hold. No finding is taken on it.

## Findings

### 1. `skills/implement/SKILL.md` names the builder and the inspector among the readers of `frame/grounding.md`

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/SKILL.md:113-119`
evidence: read `skills/implement/SKILL.md:116-119`, `agents/crafter.md:71`, `agents/inspector.md:77`, `docs/layout/the-record-layout.md:207-211`
```

Why it matters: the paragraph opening **The frame is what HEAD holds.** of *Document layout* says that each reader of the frame, "the builder, the proofer, the inspector, a framer spawned later and the settling session among them, reads `frame/design.md`, `frame/grounding.md`, `frame/plan.md`, `frame/questions.md` and each keep file as HEAD holds them". After this change the crafter's step 2 says "Open no part of `frame/grounding.md`", the inspector's step 2 says the same, and `docs/layout/the-record-layout.md` says "no builder and no inspector opens it". A builder or an inspector that reads *Document layout* is told to read the file its own definition bars. This is the owner's example of a party opening the grounding that the change says does not open it. The sentence meant to say that whatever a party reads of the frame, it reads at HEAD, and the fix says that.

```markdown
**The frame is what HEAD holds.** A decision made after the frame's commit is written
into the frame in place, in the form `skills/implement/decisions-after-the-frame.md`
*Orchestrator: a decision made after the frame is committed* gives, and git keeps the
text it replaced. Each reader of the frame, the builder, the proofer, the inspector, a
framer spawned later and the settling session among them, reads each frame file its
step opens, of `frame/design.md`, `frame/grounding.md`, `frame/plan.md`,
`frame/questions.md` and the keep files, as HEAD holds it, and reads no row of
*Judgments of the run* as correcting any of them.
```

```aicd
verdict: fixed 8b888e3f8
answer: The paragraph opening **The frame is what HEAD holds.** of `skills/implement/SKILL.md` now says each reader reads each frame file its step opens, of the five named kinds, as HEAD holds it, so it no longer sends the builder or the inspector to `frame/grounding.md`.
```

### 2. The texts that say what `agentic path` reads still name `frame/design.md` alone

```aicd
severity: should
kind: unforeseen defect
location: `README.md:549`, `README.ko.md:538`, `docs/running/what-a-script-gates.md:107`, `docs/running/what-a-script-gates.md:118`, `skills/code-review/scripts/pr_body.py:609-616`
evidence: executed `git grep -n -o -F 'a fold that changes no line of `frame/design.md`' -- ':!agentory/threads'`, `git grep -n -o -F 'the commits that changed its `frame/design.md` with the lines' -- ':!agentory/threads'`, `git grep -n -F 'its `{OPTIN.QUESTIONS}`, `{OPTIN.PLAN}` and `{OPTIN.DESIGN}`' -- ':!agentory/threads'`
```

Why it matters: `skills/code-review/scripts/run_path.py:887` now draws a `frame changed` step for a commit that changes `frame/grounding.md` alone (S9), and the build rewrote `run_path.py`'s docstring and the earlier clauses of the two README rows to say so. Four statements still say the old fact:

- `README.md:549` ends the row by saying `agentic path` does not draw "a fold that changes no line of `frame/design.md`". A fold that changes only `frame/grounding.md` changes no line of the design, and it is drawn now. `README.ko.md:538` says the same in Korean.
- `docs/running/what-a-script-gates.md:118`, the `agentic path` row, says the same in its last cell.
- `docs/running/what-a-script-gates.md:107`, the `agentic pr-body` row, says it reads "the commits that changed its `frame/design.md`".
- `skills/code-review/scripts/pr_body.py:609-616`, `PATH_FROM`, is printed in every pull request body. It says the drawing comes from "git's history of its `frame/questions.md`, `frame/plan.md` and `frame/design.md`". A person reads it, and it leaves out the file whose changes the drawing now holds.

The searches are a sample of the fact's words, so the fix pass owes any further statement it meets. `tests/skills/test_pr_body.py:1560` compares the body's line with `PR.PATH_FROM`, so it follows the constant.

```python
PATH_FROM = (
    "Drawn by `agentic path` from the work item's records and git's history of "
    f"its `{OPTIN.QUESTIONS}`, `{OPTIN.PLAN}`, `{OPTIN.DESIGN}` and "
    f"`{OPTIN.GROUNDING}`: the steps "
    "that have ended, each with the number `agentic path` gives it, each "
    "question, judgment and change of the frame at the step the history places "
    "it, and none of the gate, the inspections or the step in progress, with "
    "one short line for each step listed under the flowchart."
)
```

In `README.md:549` and the last cell of `docs/running/what-a-script-gates.md:118`, "a fold that changes no line of `frame/design.md`" becomes "a fold that changes no line of `frame/design.md` or `frame/grounding.md`". In `README.ko.md:538`, "`frame/design.md` 의 줄을 바꾸지 않는 접기" becomes "`frame/design.md` 나 `frame/grounding.md` 의 줄을 바꾸지 않는 접기". In `docs/running/what-a-script-gates.md:107`, "the commits that changed its `frame/design.md`" becomes "the commits that changed its `frame/design.md` or `frame/grounding.md`".

```aicd
verdict: fixed 8b888e3f8
answer: The two README rows and the `agentic path` row of `docs/running/what-a-script-gates.md` say `frame/design.md` or `frame/grounding.md`, the `agentic pr-body` row names both files, and `PATH_FROM` of `pr_body.py` names `frame/grounding.md` with the other three, so each pull request body says it; the expected body of `tests/skills/test_pr_body.py` follows the constant. Searches run again at HEAD, outside `agentory/threads`: `git grep -n -o -F 'a fold that changes no line of `frame/design.md`'` prints README.md:549 and docs/running/what-a-script-gates.md:118, each now the start of the longer sentence naming both files; the other two searches print nothing. A further search for the sources of the path's history, `git grep -n -E "history of (its|the work item)|frame changed|changes? of the frame"` outside `agentory/threads`, `tests` and `docs/experiments`, printed only statements that name no file list (the docstrings of `lib/frame_parts.py`, `run_path.py`, `pr_body.py` and `docs/forms/the-inspection.md`), which stand. The search is a sample of the fact's words.
```

### 3. The settle's dry run puts a work item with no `frame/design.md` last in its group and calls it unordered

```aicd
severity: should
kind: frame gap
location: `skills/settle/scripts/changed_sections.py:343-372`, `skills/settle/scripts/changed_sections.py:390-404`, `skills/settle/scripts/settle.py:1463-1477`
evidence: executed `bin/test tests/skills/test_tmp_round1_probe.py -q -p no:xdist` in `<clone>`; read `skills/settle/scripts/changed_sections.py:370-372`, `skills/settle/scripts/changed_sections.py:400-403`, `skills/settle/scripts/settle.py:875-878`
```

Why it matters: before this change, a released work item with no `frame/design.md` joined no group, so the order of the designs never had to place one. `changed_sections.py#read` now puts every work item whose commits changed a section into that section's group, a work item with no design among them. `order` still dates a work item by the commit that adds its `frame/design.md`, and gives one with no design the commit `None`, at the end of the list. `unordered` then pairs it with every other member of the group, and the dry run prints "no ancestry orders the commits that add their frame/design.md, so order them by content". The probe built two released work items that changed one section, `1700000002-b` with no design committed first and `1700000001-a` with a design committed after it. The dry run listed `1700000001-a` first and `1700000002-b` second, and printed `unordered: 1700000001-a and 1700000002-b`, though `b`'s commit is an ancestor of `a`'s. The settling session reads the group's last work item as the latest decision, so it takes the wrong one, and the line tells it that git cannot order a pair that git orders. The tree holds such a work item: `agentory/threads/1797678600-suite-long-cases-split/` has no `frame/design.md`. H4 of `frame/design.md` says merge order "is read as the dry run reads it at `a35a89a90`", and that reading never met a work item with no design in a group, so the frame neither decides nor leaves this choice.

```text
The choice the frame leaves open: which commit dates a released work item with no
frame/design.md, whose commits changed a section of the policy root, in its group's
merge order, and what the dry run says of it. The commits `item_commits` already reads
for the work item, the earliest of them, are one candidate. Leaving such a work item
out of the groups, as before this change, is another. Whichever is chosen, the
`unordered` line holds only for a pair whose dating commits git cannot order, and its
words name what dated each work item.
```

```aicd
verdict: fixed 8b888e3f8
answer: Taken the choice the round names second in kind, ordering such an item by its merged commit as the others are: `changed_sections.py#order` dates a work item with no design by the first commit that adds any file inside its directory, from the same one `git log` it already reads, and sorts every item by that commit's place in the log, so such an item stands in merge order beside the others and is `unordered` only where git cannot order the two commits. An id no commit adds a file of still comes last with None. The words of `settle.py#UNORDERED`, the dry run's line, and `skills/settle/SKILL.md` name what dates an item. Case: `test_a_work_item_with_no_design_is_dated_by_the_first_file_it_added`, seen red with `agentic red --from 9558e2ca8` (`1 failed, 200 deselected`; `agentic red: red`), and `agentic mutate` over the two lines of the fix (the `anyfile` record and the sort key) printed `2 mutants, 2 red, 0 SURVIVED`. The paths of `order` that stand are held by the cases that passed before and after: an item with a design, a moved directory (`test_a_spec_moved_into_place_is_ordered_by_the_commit_that_moved_it`) and an id no commit adds (`test_a_work_item_no_commit_adds_is_marked_unordered`).
```

### 4. The last row of `## Rule changes` states a decision that `docs/running/what-a-script-gates.md` does not hold

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:111`, `docs/running/what-a-script-gates.md:10-21`
evidence: read `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:111`, `docs/running/what-a-script-gates.md:10-21`, `docs/running/what-a-script-gates.md:88-125`, `skills/settle/rule-changes.md:34-38`
```

Why it matters: the row says the build writes into `docs/running/what-a-script-gates.md`, under *The checks* and *Which gate a script holds*, that "No script reads a design's `## Rule changes`; whether a row states what the build wrote is the proofer's judgment". The diff takes the `## Rule changes` readings out of the table's rows and the test out of a check line, and writes neither half of the sentence into the document. The proofer's half stands in `skills/settle/rule-changes.md` *Rule changes*, which is no document of the policy root. The settling session reads this row against the section, as `skills/settle/SKILL.md` step 4 has it do, finds that the document does not state the decision, and writes it by hand, which makes a second copy of the sentence that `skills/settle/rule-changes.md` keeps. The other nine rows match the documents the diff wrote. The cheaper repair is the row, since the document states no gate there to describe.

```markdown
| No script in the table of the checks reads a design's `## Rule changes` | `docs/running/what-a-script-gates.md`, the heading *The checks* |
```

```aicd
verdict: fixed 2896f9a41
answer: The row now states the decision the document's diff holds at *The checks*: the pull request's check reads no design's `## Rule changes`, and `agentic settle` reads the sections each released work item's commits changed; it no longer names the proofer's judgment, which `skills/settle/rule-changes.md` states.
location: `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md`
```

### 5. The changelog says the checks still read designs in the operation form

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797837804-records-are-written-for-their-readers/changelog.md:9`
evidence: read `agentory/threads/1797837804-records-are-written-for-their-readers/changelog.md:9`, `docs/checks/the-pull-request-check.md:8-15`, `skills/verify/scripts/gate_records.py:57-63`
```

Why it matters: the last sentence of the first *Changed* entry reads "Designs written in the operation form before this release are still read by the checks, which name no line of them." After this change no check reads a design's `## Rule changes` at all. `chain_check.py` and `gate_records.py` lost the arms that read it, and the entry two bullets below says so. The release note is built from this file, so a person reads that the checks still read the section. The inspector reads the changelog against HEAD and withholds on a sentence HEAD contradicts (`agents/inspector.md`, ground (c)).

```markdown
Designs written in the operation form before this release pass the pull request's check and `agentic gate --preflight`, which read no line of them.
```

```aicd
verdict: fixed 8b888e3f8
answer: The last sentence of the first *Changed* entry of `changelog.md` now says designs in the operation form pass the pull request's check and `agentic gate --preflight`, which read no line of them.
```

### 6. Test docstrings and comments still state the grounding's old place and the operations' readers

```aicd
severity: should
kind: unforeseen defect
location: `tests/text/test_a_frame_names_what_the_build_fills.py:183`, `tests/text/test_review_axes.py:88`, `tests/text/test_review_axes.py:101`, `tests/text/test_the_rules_have_one_owner.py:1741`, `tests/skills/test_passages.py:3-6`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py:26-28`, `tests/text/test_a_moved_rule_leaves_its_definition.py:908`, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:323`, `tests/conftest.py:1593-1595`
evidence: executed `git grep -n -E 'Grounding' -- ':!agentory/threads'`, `git grep -n -i -E 'operation|chain_check' -- tests`
```

Why it matters: *Scope* item 4 re-points "the cases that pin those sentences", and phase 1 rewrote such docstrings in these same files, `tests/text/test_review_axes.py:59-63` among them. These sentences were left, and each states, in the present tense, a fact this work replaced:

- `tests/text/test_a_frame_names_what_the_build_fills.py:183`: "the limit and its measure go into `## Grounding`", where `skills/implement/framing.md` now sends them to `frame/grounding.md`.
- `tests/text/test_review_axes.py:88`: "the section that says what the *Grounding* lists", and `:101`, "a migration's *Grounding* lists each item of the original's output surface", where the list now stands under `## The original's output surface`.
- `tests/text/test_the_rules_have_one_owner.py:1741`: "reads each structural assumption into its own *Grounding* row", where the row is one of `## Facts` of `frame/grounding.md`.
- `tests/skills/test_passages.py:5` and `tests/text/test_no_passage_is_pasted_into_a_second_file.py:27-28`: `chain_check.py` "reads a design's `to`" through `passages.py`, an arm this work removed.
- `tests/text/test_a_moved_rule_leaves_its_definition.py:908`: "The row of *Document layout* on the operations a build writes", where the row now states rows of `## Rule changes`.
- `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:323`: "The design's operations are written into `docs/` by the build".
- `tests/conftest.py:1593-1595`: the helper is shared by "the cases the two old settle files keep", and those files are gone.

The next editor of each case reads the sentence as the rule in force. The list comes from two searches and is a sample, so the fix pass owes any further sentence it meets.

```text
tests/text/test_a_frame_names_what_the_build_fills.py:183
    "the limit and its measure go into `## Grounding`,"
 -> "the limit and its measure go into `frame/grounding.md`,"
tests/text/test_review_axes.py:88
    "what the *Grounding* lists"
 -> "what `## The original's output surface` lists"
tests/text/test_review_axes.py:101
    "while a migration's *Grounding* lists each item"
 -> "while a migration's `## The original's output surface` lists each item"
tests/text/test_the_rules_have_one_owner.py:1741
    "into its own *Grounding* row"
 -> "into its own row of `frame/grounding.md` `## Facts`"
tests/skills/test_passages.py:3-6
    "moved out of ... by #1216 so that `skills/code-review/scripts/chain_check.py`
     reads a design's `to` the way the test reads the rule documents."
 -> "moved out of ... by #1216, when `chain_check.py` read a design's `to` the way
     the test reads the rule documents; #2069 removed that reading."
tests/text/test_no_passage_is_pasted_into_a_second_file.py:26-28
    "which `skills/code-review/scripts/chain_check.py` reads a design's `to`
     through as well (#1216), and this module imports them."
 -> "and this module imports them."
tests/text/test_a_moved_rule_leaves_its_definition.py:908
    "# The row of *Document layout* on the operations a build writes, at the"
 -> "# The row of *Document layout* on the rules a build writes, at the"
tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:323
    "The design's operations are written into `docs/` by the build:"
 -> "The build writes its rules into `docs/`:"
tests/conftest.py:1593-1595
    "shared by `tests/skills/test_changed_sections.py`, `tests/skills/test_settle.py`
     and the cases the two old settle files keep."
 -> "shared by `tests/skills/test_changed_sections.py` and `tests/skills/test_settle.py`."
```

```aicd
verdict: fixed 8b888e3f8
answer: Each sentence the round listed is rewritten in the words the round gave, `tests/skills/test_rules.py` and a comment of `tests/text/test_settle_reads_before_it_removes.py` among the further ones found. The class was searched again at HEAD, outside `agentory/threads`: `git grep -n -E 'Grounding' -- ':!agentory/threads'` prints the template's title, fixtures of designs in the older form, the `frame/grounding.md` fixtures of `tests/skills/test_run_path.py`, `tests/skills/test_unstarted_job.py:3`, which cites G4 of an earlier work item's frame as it stood, and `tests/text/test_the_rules_have_one_owner.py:1581`, which says the section held what it held; each stands. `git grep -n -i -E 'operation|chain_check' -- tests`, filtered to the operation grammar, prints `tests/skills/test_passages.py:5` and `tests/text/test_settle_reads_before_it_removes.py:240`, both of which now say the reading is gone or what the document asked before #2069. The search is a sample, and it did not read each docstring of the test files.
```

### 7. The root's README states that no record under `agentory/threads/` is written for a person, and then names four that are

```aicd
severity: should
kind: unforeseen defect
location: `agentory/README.md:122-129`, `templates/setup/agentory-README.md:122-129`
evidence: read `agentory/README.md:122-132`, `skills/agent-contract/SKILL.md:80-91`, `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:44`
```

Why it matters: the paragraph says "no part of a record under `agentory/threads/` is written for a person", and the next sentence says `pr.md`, each `pr.<lang>.md`, `changelog.md` and `user-flow.md`, which stand under `agentory/threads/<work-item-id>/`, "keep the form a person reads". *Scope* item 1 of the frame asks for both: the issue's words, and the four files kept in a person's form. The README states the first as a rule with no exception and the second as a fact beside it, so the text says two different things, the owner's example of a record written for a person among them. A writer of `changelog.md` that reads the first sentence writes the release note's fragment for the parties. `skills/agent-contract/SKILL.md` rule 6 states the same rule without the contradiction. The fix keeps the sentence `tests/behaviour/test_the_frame_is_cut_by_reader.py` pins, and puts the exception into it. The two files stay equal.

```markdown
**A record under `agentory/threads/` is written for the parties that read it,
in the form their definitions agree on, and holds no field, label, citation or
formatting that no later step acts on.** A person reads `docs/`, the pull
request body and the release note, and those are where what the records decided
is put into a form a person reads well. `pr.md`, each `pr.<lang>.md`,
`changelog.md` and `user-flow.md` are where that conversion is written, so they
keep the form a person reads; outside them, no part of a record under
`agentory/threads/` is written for a person. `skills/agent-contract/SKILL.md` rule 6
states the rule, and `docs/layout/the-record-layout.md` *Each file is
read in a context other than its writer's* lists each record's readers and the
part each acts on.
```

```aicd
verdict: fixed 8b888e3f8
answer: The paragraph of `agentory/README.md` and of `templates/setup/agentory-README.md`, kept equal, now says that `pr.md`, each `pr.<lang>.md`, `changelog.md` and `user-flow.md` keep the form a person reads and that outside them no part of a record under `agentory/threads/` is written for a person, so the sentence `tests/behaviour/test_the_frame_is_cut_by_reader.py` pins stays and the exception stands inside it.
```

## Confirmations

What matched: whether the change does what the issue asks, for *Asked* 2 to 6. The grounding moves to `frame/grounding.md` from `templates/records/sdd-grounding.md`. The orchestrator's reading (`skills/implement/frame-reading.md:14`), a fold's framer (`skills/implement/fold-and-reframe.md:47`) and a disputing proofer (`agents/proofer.md` step 6) open it, and the crafter (`agents/crafter.md:71`) and the inspector (`agents/inspector.md:77`) do not. A rule change is one row (`skills/settle/rule-changes.md` *Rule changes*), and the settle lists the sections from git (`skills/settle/scripts/changed_sections.py`). The labels rule stands in `skills/agent-contract/SKILL.md:80-91`. The phase record and the inspection keep their fields by `frame/plan.md` A13 and A14, each with a named reader. The `aicd` fields and `## Not verified` keep their grammar with their readers (`lib/items.py`, `lib/gaps.py`). Read at the target.

What matched: whether what worked before still works. `python3 lib/launch.py skills/settle/scripts/settle.py --released-at origin/main` in `<clone>` exited 0 and listed 16 groups over the released work items of the tree, each with its place's lines and its designs' paths. `git diff --quiet 8a3071b24 a2b636ccf -- skills/core/SKILL.md` exited 0. The one regression found is finding 3.

What matched: whether the tests protect the change. The round broke three seams the diff touches, the history of `frame/grounding.md` in `agentic path`, the dry run's list of commits git could not read, and the local-mode handing of merge commits to `changed_sections.py#read`. The cases of the modules on both sides failed against each break (`## Probes`). The phase records' mutation claims for the units the diff adds were read as claims.

What matched: the subject *Scope* item 9 and A11 place in a module of their own, the reading of the sections a work item's commits changed, stands in `skills/settle/scripts/changed_sections.py`. `skills/settle/scripts/settle.py#timeline` and `skills/implement/scripts/close_blocks.py:231` call into it and hold none of its logic. Read at the target.

## Nits

| What differs | Location |
|---|---|
| *Scope* item 2 names `templates/records/sdd-inspection.md` among the files the label rule changes. The diff leaves the template as it stood, and its `Result` placeholders already held no label word, so no reader acts differently. | `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:45` |
| The row of `## Rule changes` on `docs/running/the-agent-set.md` says "The framer writes `frame/grounding.md` beside the design and the plan". The document says where the framer's judgments stand, in `frame/grounding.md` and `frame/plan.md` *Alternatives considered* (`docs/running/the-agent-set.md:276`), which states the same decision in other words. | `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:109` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the issue's *Asked* 1 is met. It asks for the principle "in `agentory/README.md`'s template and the record templates". The frame states it in the README and in contract rule 6, and drops the templates (`frame/plan.md` A8b: a placeholder is replaced when the record is written). The SDD set's reason is grounds only where the issue leaves the point open, and the issue names the templates. | `templates/records/`, `agentory/threads/1797837804-records-are-written-for-their-readers/frame/plan.md:30` | the orchestrator, with the owner where it reads the issue's word as binding |
| The repository-wide suite, lint and typecheck at the target. The round ran only the narrow cases its breaks and its probe needed. The label of `gaps.md` row 1 is `unverified` with its answerer named, and it is honest. | `agentory/threads/1797837804-records-are-written-for-their-readers/gaps.md:7` | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_run_path.py tests/lib/test_record_history.py -q -p no:xdist` in `<clone>`, with `skills/code-review/scripts/run_path.py:887` broken to `HISTORY.changes(top, paths[2])`, restored after | exit 1: `1 failed, 197 passed`, the failing case `test_accepts_a_commit_that_changed_the_grounding_alone_as_a_change_of_the_frame` |
| `bin/test tests/skills/test_settle.py -q` in `<clone>`, with `skills/settle/scripts/settle.py:1490` broken to `"unread": []`, restored after | exit 1: `1 failed, 199 passed`, the failing case `test_a_commit_git_cannot_read_is_named_and_the_run_goes_on` |
| `bin/test tests/skills/test_settle.py -q` in `<clone>`, with `skills/settle/scripts/settle.py:1462` broken to hand `None` in place of `merged`, restored after | exit 1: `2 failed, 198 passed`, the failing cases `test_local_mode_lists_a_released_and_an_unreleased_item` and `test_refuses_a_git_or_gh_that_did_not_answer_in_local_mode[merge_order]` |
| `python3 lib/launch.py skills/settle/scripts/settle.py --released-at origin/main` in `<clone>` | exit 0: `released at origin/main: 11 work items; 7 unreleased and untouched`, `16 groups, 2 to read whole; 24 open rows in 11 records`, and `Nothing was written and nothing was removed.` |
| `bin/test tests/skills/test_tmp_round1_probe.py -q -p no:xdist` in `<clone>`: a repository on `main` with a base commit, then `1700000002-b` with no design changing `docs/a.md` section `S`, then `1700000001-a` with a design changing the same section, and `settle.main(["--root", <repo>, "--released-at", "main"])` | exit 0 from the dry run. Its group 1 listed `1. 1700000001-a` then `2. 1700000002-b  no frame/design.md`, and `unordered: 1700000001-a and 1700000002-b: no ancestry orders the commits that add their frame/design.md` (finding 3) |
