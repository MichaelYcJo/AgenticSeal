# Review round 1: 1797678595-orchestration-md-cut-by-step

```aicd
target: 8e0273246 against cf722901f
```

In this record `<scratch>` is this round's scratch directory, and `<clone>`
is the round's clone of the branch at `8e0273246`, made in that directory
with `git clone --no-local`. This is the first round, so no fact was carried
from an earlier round: every verdict below was reached at the target.

The chain check's run over this record prints notices at the operations of
`frame/design.md` `## Rule changes`, lines 234 to 309, each saying that a
test pins text the operation takes out. Each named pin reads a file other
than the one the operation changes. `tests/lib/test_core.py:180` and
`tests/hooks/test_core_start.py:142` read the output of `lib/core.py`.
`tests/skills/test_settle.py:1350` and `:3302` use the citation as fixture
data. `tests/text/test_broad_gate_rule.py:198` reads the broad gate's
documents. The pins of `tests/text/test_the_rules_have_one_owner.py`
(`:127`, `:1233`, `:1303`, `:1323`, `:2414`, `:2590`) and
`tests/behaviour/test_the_inspector_inspects.py:1250` read
`skills/implement/orchestration.md`, `skills/implement/framing.md`,
`agents/proofer.md`, `skills/code-review/gate-to-pull-request.md`, the two
`README` files and `CONTRIBUTING.md`, where the cited text still stands.
Each of those cases is in the suites that `trail/phases/phase-4.md` records
as passing over the operations as written (read, a claim this round did not
run again). So no notice names a pin of a rule's wording or of
a fact a reader acts on in a changed document, and no finding is taken from
them.

## Findings

### 1. The merge of the base that a release's order owes is named only inside the file opened once the orchestrator is already merging

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/orchestration.md:504`, `skills/code-review/merge-of-the-base.md:3`, `tests/text/test_a_moved_rule_leaves_its_definition.py:1501`
evidence: executed `git -C <clone> grep -n -i -e 'has landed' -e 'merges the base' -e 'merge the base' -e 'merging the base' -- skills agents docs/running`; read `skills/code-review/merge-of-the-base.md:3-22`, `skills/code-review/orchestration.md:504-510`, `skills/code-review/orchestration.md:498-508` at `cf722901f`, `skills/code-review/SKILL.md:20-21`, `skills/implement/merge-order.md:1-26`, `templates/records/sdd-plan.md:27`
```

Why it matters: the paragraph opening **A conflict with the base is
integrated by merging the base into the branch** says when the orchestrator
merges. It merges once the branch whose changes conflict with this one has
landed. Where the work item's `frame/plan.md` *Overlap with the release*
orders this branch after another work item, it merges once that item has
landed, before this branch's next round, or before its broad run where no
round is to follow. At `cf722901f` the paragraph stood in
`skills/code-review/orchestration.md` *Orchestrator: the pull request opens
once the work item is cleared*. `skills/code-review/SKILL.md:20-21` has the
orchestrator open that file before round 1, so the orchestrator held the
timing while it ran the rounds.

The diff moves the paragraph to `skills/code-review/merge-of-the-base.md`.
That file's opening (`:3`) and the paragraph that names it
(`skills/code-review/orchestration.md:504`) open it only "before it merges
the base into the work item's branch" or before it hands over or merges a
pull request whose branch holds such a merge. So the condition that tells
the orchestrator to merge now stands inside a file that only the act of
merging opens. The search above prints the timing at
`skills/code-review/merge-of-the-base.md:16-19` alone.
`skills/implement/merge-order.md`, which the orchestrator opens when a
release holds another work item, gives the order the pull requests merge
in and not this merge, and the plan template's *Overlap with the release*
(`templates/records/sdd-plan.md:27`) does not ask the framer to state it.
This work item's own plan states it only because its framer read the
paragraph where it stood before.

An orchestrator of a release whose items are ordered therefore has no text
in hand that tells it to merge the base once the earlier item lands. It
runs the next round and the broad run on the unmerged tree. The merge then
comes later and owes a second verifying round where its resolution changes
code, and a second broad run. That is a result a person waits for, so it is
a change of what a party does. The changelog claims "No rule changes what a
party does"; `skills/code-review/merge-of-the-base.md:3` opens the timing
rule only once the merge is under way. The frame chose these conditions, in
`frame/design.md` H1 row 6, *Opened* column, and in the row of the second
table under G5 that reads "where the base is merged into the branch". The
build keeps that row word for word, so the defect is the frame's choice,
found here at stage 1.

The fix names the timing as a condition that opens the file, at both places
that state the conditions, and in the case that pins them. The orchestrator
owes a correction row for H1 row 6 of `frame/design.md`. Under `straight to
the PR` the orchestrator may not open `skills/code-review/orchestration.md`
at all, which was also so at `cf722901f`, so this fix restores the base's
reach and no more. The two new sentences may share a run of 15 words. The
fix pass words them apart if
`tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses the
pair.

```markdown
<!-- skills/code-review/orchestration.md, the paragraph at :504 -->
**A merge of the base into the branch is weighed in a file of its own.**
The orchestrator first opens `skills/code-review/merge-of-the-base.md`
*Orchestrator: a merge of the base into the branch* in three cases: where
it is about to merge the base into the work item's branch; once a work item
that this item's `frame/plan.md` *Overlap with the release* orders it after
has landed, before the branch's next round, or before its broad run where
no round is to follow; and where it is about to hand over or merge a pull
request whose branch holds such a merge. That file states when and how a
conflict with the base is integrated, and what the merge owes a round, the
broad run and the inspector.

<!-- skills/code-review/merge-of-the-base.md, its opening at :3 -->
The orchestrator opens this file before it merges the base into the work
item's branch, once a work item its plan's *Overlap with the release*
orders it after has landed, before the branch's next round or broad run,
and before it hands over or merges a pull request whose branch holds such a
merge. `skills/code-review/orchestration.md` *Orchestrator: the pull
request opens once the work item is cleared* names it, and that section
holds the rest of what the pull request owes before it opens.
```

```python
# tests/text/test_a_moved_rule_leaves_its_definition.py, the entry of
# `skills/code-review/merge-of-the-base.md` at :1501: a third condition in
# "opened", and a second "named by" row for it.
        "opened": (
            "before it merges the base into the work item's branch",
            "orders it after has landed, before the branch's next round",
            "before it hands over or merges a pull request whose branch holds such "
            "a merge",
        ),
        "named by": (
            (
                REVIEW_ORCHESTRATION,
                CLEARED,
                "**A merge of the base into the branch is weighed",
                "about to merge the base into the work item's branch",
            ),
            (
                REVIEW_ORCHESTRATION,
                CLEARED,
                "**A merge of the base into the branch is weighed",
                "*Overlap with the release* orders it after has landed",
            ),
        ),
```

```aicd
verdict: fixed 4cd8f8727
answer: Fixed as the correction row on `frame/design.md` H1 row 6's *Opened* cell gives it. In `9bf458c3a` the paragraph at `skills/code-review/orchestration.md:504` takes the paste-ready text: it opens the merge file in three cases, the second once a work item that this item's *Overlap with the release* orders it after has landed, before the branch's next round or its broad run. The opening of `skills/code-review/merge-of-the-base.md` states the same condition in other words ("as soon as a work item that the plan's *Overlap with the release* sets before this one has landed"), so the pair shares no 15-word run. The pasted-passage case passed (executed). In `tests/text/test_a_moved_rule_leaves_its_definition.py`, "opened" holds that condition and "named by" a second row whose condition is "*Overlap with the release* orders it after has landed". A mutation run of the opening put words between the condition's subject and the plan, and it survived the condition's last words. `4cd8f8727` makes the case read the whole condition, and the run again gave 2 of 2 red (executed). The evidence search, run again at `4cd8f8727`, prints the timing at the paragraph (`skills/code-review/orchestration.md:507-509`), at the file's opening (`skills/code-review/merge-of-the-base.md:3-6`) and in the paragraph that owns the rule (`:15-22`). The other lines it prints are refusals and rows that cite the merge file, and texts on another landing. With the condition restored, the changelog's sentence "No rule changes what a party does" stands as written. The changelog's figures follow the two files that grew, in `e333dbe1e`.
location: `skills/code-review/orchestration.md:504-513`, `skills/code-review/merge-of-the-base.md:3-11`, `tests/text/test_a_moved_rule_leaves_its_definition.py:1501-1536`
```

### 2. The runs on the real path send a route's raise to the routing section, and the raise now stands in another file

```aicd
severity: should
kind: promise not shown
location: `skills/implement/before-the-preflight.md:31`, `tests/text/test_the_rules_have_one_owner.py:1273`
evidence: executed `git -C <clone> grep -n -e 'how the work' -e 'work is routed' -- skills agents docs templates`; read `skills/implement/before-the-preflight.md:28-33`, `skills/implement/before-the-preflight.md:78-85`, `skills/implement/orchestration.md:328-519`, `skills/implement/agentic-route.md:166-184`, `skills/implement/orchestration.md` at `cf722901f` (its paragraph opening "A fix that a failing run causes" in step 2, and the heading `### Under agentic` under `## Orchestrator: how the work is routed`)
```

Why it matters: `skills/implement/before-the-preflight.md:28-33` says that
where no round runs, the fix a failing run causes is the build's, "unless
the route is raised as `skills/implement/orchestration.md` *Orchestrator:
how the work is routed* states". At `cf722901f` *Under agentic* was a
subsection of that section, so the citation reached the paragraph opening
**A route is raised when the work outgrows it, and never lowered.** The
diff moved *Under agentic* to `skills/implement/agentic-route.md` (`:166`)
and gave this citation the path of the file that stays. What the cited
section holds now (`skills/implement/orchestration.md:328-519`) says
nothing about raising a route. An orchestrator taking a run on the real
path, the one moment it opens this file, follows the citation and finds no
rule for when the fix it is about to make owes a round.

The third paragraph of the drain (`:85`) reaches the same rule through this
one, so the one repair covers both. `frame/design.md` *Scope* item 10
promises that each place citing a moved part names its new home. No case
can fail on this place, because the heading it cites still stands.
`tests/text/test_the_rules_have_one_owner.py:1273` pins the stale citation
instead.

The search printed six other citations of the section, and each still
cites what the section holds: `skills/implement/agentic-route.md:7` and
`:86`, `skills/implement/decisions-after-the-frame.md:84`,
`skills/implement/merge-order.md:5`, `skills/implement/orchestration.md:33`
and `skills/implement/routing-question.md:129`. The search runs on the
section's words, so a citation of the raise in other words would escape it.
This is a sample, under contract rules 12 and 19. A flattened listing of
every citation of *Orchestrator: the order inside a ticket*, the other
section that lost a subsection, found no such case there.

```markdown
<!-- skills/implement/before-the-preflight.md, :28 to :33 -->
A fix that a failing run causes is read by a round like any other fix, and
the run is taken again once that round leaves no finding open. Where no
round runs, that fix is the build's, and no round is owed to read it unless
the route is raised by `skills/implement/agentic-route.md` *Under agentic*,
the paragraph opening **A route is raised when the work outgrows it**; the
run is taken again after the fix and before the preflight.
```

```python
# tests/text/test_the_rules_have_one_owner.py, :1270 to :1275, and the
# docstring's "the routing section's raise" read as the raise of
# `skills/implement/agentic-route.md` *Under agentic*.
    assert (
        "`skills/implement/agentic-route.md` *Under agentic*, the paragraph "
        "opening **A route is raised when the work outgrows it**" in fix
    ), "the runs no longer say how a fix a failing run causes reaches a round"
```

```aicd
verdict: fixed 75747b1f2
answer: The paste-ready text is taken word for word at `skills/implement/before-the-preflight.md:28-33`, and the case at `tests/text/test_the_rules_have_one_owner.py` asserts the new citation, its docstring naming the raise of `skills/implement/agentic-route.md` *Under agentic*. A mutation that writes the old citation back fails the case (executed). The evidence search, run again at `4cd8f8727`, prints no line of `skills/implement/before-the-preflight.md`. It prints the six citations the round sampled, each still citing what the routing section holds, the section's heading, and `docs/method/aicd.md:17`, which is prose and no citation. The drain's third paragraph (`:85`) reaches the raise through this one and is unchanged.
```

## Confirmations

What matched: whether the change does what the issue asks, apart from findings 1 and 2. Each section the issue's first *Asked* item names is placed by step in the two tables under `frame/design.md` G5. The seven parts moved to files whose openings name the orchestrator and the condition, and the step text names each file (read: the seven files whole, and `skills/implement/orchestration.md` and `skills/code-review/orchestration.md` whole at the target). The three restated sentences of `## Removes` are cut down to their citations (read). The figures of the issue's second *Done when* line stand in `changelog.md`, and each pair matched `wc -w -c` run at `111cd3fa6` and `bc7e4fd5`, the sums among them (executed). Since `bc7e4fd5` no file under `skills/` has changed (executed: `git diff --stat bc7e4fd5 HEAD -- skills`, empty).

What matched: whether what worked before still works, apart from findings 1 and 2. `<scratch>/moved.py` listed each sentence of the two base files that no tracked file at the target holds word for word: 48 of 402 and 13 of 243. `<scratch>/nearest.py` set each beside its closest sentence at the target. Each is a citation that names the new file, an opening the frame asked for, or a sentence a row of `## Removes` names, apart from the one finding 2 names (executed). The same comparison over each other Markdown file the diff changes found citation changes only. The reverse comparison over the nine files found no new sentence other than openings and citations (executed). `<scratch>/cites.py` resolved every backticked `.md` path followed by an italic heading in the tracked Markdown files at the target, and printed none that its file lacks (executed). The sentence on the hook's second reading that `## Removes` takes out is stated at `docs/running/the-run.md` *The run*, in the paragraph opening **After the batch asked before the first edit**. The crafter's 2.3 figure is at `docs/running/the-agent-set.md` *What a spawn costs*. Each work item's records in a commit of their own is at `skills/implement/orchestration.md:164-167` (read).

What matched: whether the tests protect the change. The seams the diff touches are the naming of each new file and the messages of `skills/code-review/scripts/chain_check.py#MERGE_OWES` and `skills/code-review/scripts/pr_merge.py`. A break of each was run in `<clone>`, and each failed a case (the two rows of `## Probes`). The cases `tests/text/test_a_moved_rule_leaves_its_definition.py` adds for the seven files hold the leads, the openings and the naming of each new file. No earlier case covers these files, so none duplicates its group. The timing finding 1 names is held by no case (executed: `git -C <clone> grep -n -F 'next round, or before its broad run' -- tests`, empty), and finding 1's fix adds that case.

What matched: whether the diff put each subject the frame placed where *Scope* items 1 to 7 place it. Each moved part stands in its own file, and the one rule the frame keeps in the old file, the lead of H3, stands at `skills/implement/orchestration.md:180` as `plan.md` A16 chose (read).

## Nits

| What differs | Location |
|---|---|
| A blank line splits the `## Removes` table, so its last three rows stand after the break with no header. `agentic pr-body` copies the section whole, so the body would show them as text and not as rows of the table. | `agentory/threads/1797678595-orchestration-md-cut-by-step/frame/design.md:336` |
| `## Not verified` holds no row for the run that the *Verified by* cell of phase 4 gives the orchestrator for S9: the read of the body's figures once `pr.md` is committed. The phase 4 crafter composed the body with a probe and found both tables in it (`trail/phases/phase-4.md`). | `agentory/threads/1797678595-orchestration-md-cut-by-step/gaps.md` *Not verified* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite over the whole tree, the repository-wide lint and the typecheck at the target, labelled `unverified`, as the crafters handed them over | the whole tree | the orchestrator's broad run |
| The cases on Linux and Windows | `.github/workflows/test.yml` | the pull request's checks |

## Probes

| Command | Result |
|---|---|
| `python3 <scratch>/moved.py <clone> cf722901f fwd`, then `python3 <scratch>/nearest.py <clone> <scratch>/missing.txt` | 48 of 402 and 13 of 243 sentences of the two base files are not word for word at the target. Each is a citation change, an opening, a row of `## Removes`, or the citation finding 2 names |
| `python3 <scratch>/moved.py <clone> cf722901f reverse` over the nine files | the new sentences are openings and citations |
| `python3 <scratch>/cites.py <clone>` | no backticked `.md` path with an italic heading in a tracked Markdown file names a heading its file lacks |
| In `<clone>`, the naming paragraph at `skills/code-review/orchestration.md:504` with the merge file's path taken out, then `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_rules_have_one_owner.py tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py -q -n 6`, restored after | 1 failed, `test_the_text_of_the_step_names_each_file_cut_from_an_orchestration_file`; 140 passed |
| In `<clone>`, `MERGE_OWES` of `skills/code-review/scripts/chain_check.py` written back to the old section, then `bin/test tests/skills/test_chain_check.py -q -n 6 -k "lapsed or inspection or broad_gate"`, restored after | 3 failed: `Test_lapsed::test_refuses_a_merge_it_cannot_read_saying_why`, `Test_lapsed::test_accepts_a_commit_and_a_merge_with_the_path_they_changed`, `Test_inspection::test_refuses_a_cleared_inspection_a_merge_resolved_by_hand_follows`; 77 passed |
| `git -C <clone> grep -n -F 'next round, or before its broad run' -- tests` | nothing: no case pins the timing of finding 1 |
