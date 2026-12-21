# Review round 2: 1797837804-records-are-written-for-their-readers

```aicd
target: 610175eaa, fixes a2b636ccf..610175eaa
```

This is a verifying round. It reviewed the fix diff `git diff a2b636ccf 610175eaa` and nothing else as code. The diff holds 2896f9a41, the orchestrator's rewrite of the last `## Rule changes` row; 3f44521b4, its row of *Judgments of the run* on *Asked* 1; 8b888e3f8, the fix pass; and the closes in `trail/rounds/round-1.md`. It read the record of round 1 first, then issue #2069 again (`gh issue view 2069 --json title,body,comments`), then the records at the target. Carried from round 1 as coordinates only: the places its findings named and the commands on their `evidence:` lines. Each was opened or run again here. No verdict was carried. `<clone>` below is the round's clone under its scratch directory.

The owner's word that the change must not end saying two different things was applied to each close. For each fixed fact, the round searched the tree outside `agentory/threads` for the fact's words, not only the lines the closes name. The searches are samples by contract rule 12. Finding 1 below is what they found.

## Findings

### 1. Three docstrings still say the merge order is the commits that add the designs

```aicd
severity: should
kind: unforeseen defect
location: `skills/settle/scripts/changed_sections.py:32-36`, `skills/settle/scripts/settle.py:52-58`, `skills/settle/scripts/settle.py:1449-1458`
evidence: executed `git grep -n -i -E "commits? that add(s)? (the|their|each|its) design|order of the commits that add" -- ':!agentory/threads' ':!docs/experiments' ':!tests/skills/test_settle.py'`; read `skills/settle/scripts/changed_sections.py:343-377`
regression: round-1#3
recurs: round-1#3
```

Why it matters: the unit is `changed_sections.py#order`. 8b888e3f8 changed it so that a work item with no `frame/design.md` is dated by the first commit that adds a file inside its directory. The fix rewrote `order`'s own docstring, `unordered`'s docstring, `settle.py#UNORDERED` and `skills/settle/SKILL.md` *What the dry run shows* to say so. Three other statements of the same fact were left, and each still gives the rule the fix replaced:

- The module docstring of `changed_sections.py`, lines 33-35, says "`order`, `merge_order` and `unordered` give the merge order of the work items, which is the order of the commits that add their designs".
- The module docstring of `settle.py`, lines 56-57, says the group lists "its work items in merge order: the commits that add each design".
- The docstring of `settle.py#timeline`, lines 1453-1454, says "the merge order is the commits that add the designs". This is the function round 1's finding 3 named.

On the frame's side, H4 of `frame/design.md` says merge order "is read as the dry run reads it at `a35a89a90`". Round 1 named that as the gap, and the fix pass chose an answer: date such an item by its first file. That fix is new against the frame, not a restatement of it, and only the frame's own sentence stays to rewrite (*Nits*). The next reader of these modules reads the docstrings as the dating rule, and a work item with no design breaks that reading. The search is a sample of the fact's words, so the fix pass owes any further statement it meets.

```text
skills/settle/scripts/changed_sections.py:33-35
    "the merge order of the work items, which is the order of the commits that add
     their designs, or in local mode of their pull requests' merge commits"
 -> "the merge order of the work items, which is the order of the commits that add
     their designs, or for a work item with no design its first file, or in local
     mode of their pull requests' merge commits"
skills/settle/scripts/settle.py:56-57
    "its work items in merge order: the commits that add
     each design (`changed_sections.py#order`)"
 -> "its work items in merge order: the commits that add
     each design, or a design-less work item's first file (`changed_sections.py#order`)"
skills/settle/scripts/settle.py:1453-1454
    "the merge order is the commits that add the
     designs (`changed_sections.py#order`)"
 -> "the merge order is the commits that add the
     designs, or a design-less work item's first file (`changed_sections.py#order`)"
```

```aicd
verdict: fixed 50084298d
answer: The module docstrings of `changed_sections.py` and `settle.py` and the docstring of `settle.py#timeline` now say the merge order is the commits that add the designs, or a design-less work item's first file, in the words the round gave. Search run again at HEAD over `skills/settle` and `docs` outside `docs/experiments`: `git grep -n -i -E "commits? that add(s)? (the|their|each|its) design|order of the commits that add|merge order" -- skills/settle docs ':!docs/experiments'`. Every line it prints either now names the first file, states no dating rule (`skills/settle/SKILL.md` lines 6, 79, 228 and 338, `docs/checks/the-fold.md:66`, `docs/releasing/release-checklist.md:54`, `docs/releasing/issues-and-milestones.md:111`, the group docstrings and the `#merge_order` docstring of local mode), or is the order of listed documents (`settle.py:119`), which is another fact. The search is a sample of the fact's words; the docstring of `order`, `unordered`, `UNORDERED` and `skills/settle/SKILL.md` line 92 were fixed in round 1.
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/implement/SKILL.md:116-119` now says each reader of the frame "reads each frame file its step opens", so it sends neither the builder nor the inspector to `frame/grounding.md`. The other statements of who opens the file agree with it: `agents/crafter.md:71`, `agents/inspector.md:77`, the `frame/grounding.md` row of *3. The SDD file set* and `docs/layout/the-record-layout.md:202-211`. Read at the target.

```aicd
confirms: round-1#2
```
What holds: `README.md:549` and `README.ko.md:538` name `frame/grounding.md` in both their clauses. The `agentic pr-body` and `agentic path` rows of `docs/running/what-a-script-gates.md` name it too. `PATH_FROM` of `skills/code-review/scripts/pr_body.py` names all four files, and `tests/skills/test_pr_body.py` expects that line. Round 1's three searches, run again here, print only the rewritten sentences. A further search for frame files listed beside the history found `run_path.py#_history`'s docstring, which names the three paths `versions` reads and states the changes of both files correctly.

```aicd
confirms: round-1#3
```
What holds: `changed_sections.py#order` dates a work item with no design by the first commit that adds a file inside its directory, and sorts every item by that commit's place in the log. Round 1's probe was written again and run in both orders. A design-less item committed first stands first in its group, one committed last stands last, and neither run prints an `unordered` line. Those are the two rows of `## Probes`. The replaced code handled three kinds of item: one with a design, a moved directory, and an id no commit adds. Each still holds, by `order`'s code and its three cases named in the close. Finding 1 above is what the fix left in the docstrings.

```aicd
confirms: round-1#4
```
What holds: the last row of `## Rule changes` at `frame/design.md:111` now states what `docs/running/what-a-script-gates.md` *The checks* holds. The chain-check row lists no `## Rule changes` reading, and the `agentic settle` row reads, "through `git log` and `git diff-tree`, the sections of the policy root that each released work item's commits changed". The row no longer asks for a sentence that `skills/settle/rule-changes.md` keeps. Read at the target.

```aicd
confirms: round-1#5
```
What holds: `changelog.md:9` now says designs in the operation form pass the pull request's check and `agentic gate --preflight`, which read no line of them. That matches `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* and the arms of `skills/verify/scripts/gate_records.py`. Read at the target.

```aicd
confirms: round-1#6
```
What holds: each docstring and comment round 1 listed is rewritten. Round 1's two searches, run again here, print only fixtures of designs in the older form, the template's title, the kept line of `tests/skills/test_unstarted_job.py:3`, the past-tense sentence of `tests/text/test_the_rules_have_one_owner.py:1581`, and the two rewritten docstrings of `tests/skills/test_passages.py:5` and `tests/text/test_settle_reads_before_it_removes.py:240`, which now say the reading is gone.

```aicd
confirms: round-1#7
```
What holds: `agentory/README.md:122-132` and `templates/setup/agentory-README.md:122-132` are equal (`diff -q` printed nothing). Each says the four files keep the form a person reads and that "outside them, no part of a record under `agentory/threads/` is written for a person". The sentence `tests/behaviour/test_the_frame_is_cut_by_reader.py` pins stands inside it. `skills/agent-contract/SKILL.md` rule 6 says the same. Read at the target.

What matched: the row of *Judgments of the run* that 3f44521b4 added answers round 1's *Not judged* item on *Asked* 1. It states the judgment, its grounds, A8b and contract rule 6, and the document judged against. No frame statement contradicts it. Whether the issue's word binds the templates stays the owner's to overrule, as the row's form leaves it.

What matched: the seam the fix diff touches is the dry run's grouping over `changed_sections.py#order`. The round ran it end to end in both orders (`## Probes`). The fix pass's mutation claim for the two changed lines was read as a claim. The new case asserts the order `[b, a]`, which only the sort key gives, so the case can fail.

## Nits

| What differs | Location |
|---|---|
| H4 says merge order "is read as the dry run reads it at `a35a89a90`". The fix pass now dates a work item with no design by its first file, an answer to the gap round 1 named, which the frame does not state. No reader acts on H4 wrongly, since the settling session reads `skills/settle/SKILL.md` *What the dry run shows*, which says it. | `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:95` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The repository-wide suite, lint and typecheck at the target. The round ran only its probe. The suite stays `unverified`, and `gaps.md` names its answerer. | `agentory/threads/1797837804-records-are-written-for-their-readers/gaps.md:7` | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round2_probe.py -q -p no:xdist` in `<clone>`, case `test_tmp_designless_first`: round 1's probe, where `1700000002-b`, with no design, changes `docs/a.md` section `S` before `1700000001-a` changes it | the dry run exited 0. Group 1 listed `1. 1700000002-b  no frame/design.md` then `2. 1700000001-a`, and no `unordered` line |
| the same file, case `test_tmp_designless_last`: `1700000001-a` commits first and `1700000002-b` after it | the dry run exited 0. Group 1 listed `1. 1700000001-a` then `2. 1700000002-b  no frame/design.md`, and no `unordered` line |
