# Review round 1: 1797904838-a-status-cell-keeps-the-tables-cells

```aicd
target: 1161d9f96 against origin/release/next
```

This is the work item's first round, so no fact is carried from an earlier one. Every verdict below was reached at the target in a clone of the branch, written `<clone>` in the commands. Stage 1 read issue #2101, `routing.md`, the diff and the code it calls: `run_path.py#_phase_header`, `run_path.py#_section_table`, `lib/tables.py#gfm_table`, `lib/tables.py#CELL_PIPE`, `open_row.py#_read`, `open_row.py#_replace` and `open_row.py#top_of`, and `lib/gitcmd.py#git`. Stage 2 read the frame, `gaps.md`, `changelog.md` and the phase record.

## Findings

### 1. decisions-after-the-frame.md still keeps every Status cell for the builder, while the task-list paragraph now has the party that defers a phase write `deferred #N`

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/decisions-after-the-frame.md:37-38`, `tests/text/test_the_rules_have_one_owner.py:1055`
evidence: executed `git grep -n -i "status cell" -- agents skills docs` at 1161d9f96 (33 lines); read `skills/implement/SKILL.md:576-583`, `skills/implement/sentences-against-the-code.md:30-33`, `docs/running/the-agent-set.md:202-205`, `skills/implement/decisions-after-the-frame.md:11-38`
```

Why it matters: the change rewrote who writes a `deferred #N` cell. At the base, `skills/implement/SKILL.md` had the party that builds a phase fill its cell "with the commit or the `deferred #N`". At the target, `skills/implement/SKILL.md:576-578` has the builder write the commit and "the party that defers a phase" write `deferred #N`, as *Scope* item 3 asks. The tree names the orchestrator as the party that defers rows (`skills/implement/sentences-against-the-code.md:30`, `docs/running/the-agent-set.md:203`). The orchestrator records that deferral as a decision made after the frame, and the file it opens for that, `skills/implement/decisions-after-the-frame.md:37-38`, still says a rewritten row of *Phases* keeps a "Status cell [that] stays the builder's". So two sentences of the tree disagree on whether the orchestrator writes a Status cell. An orchestrator that follows decisions-after-the-frame.md leaves the deferred row's cell empty, and no builder comes to fill it. `skills/implement/sentences-against-the-code.md:15-17` then counts that row as a later row, because the cell does not read `deferred #N`. The builder of the phase before it then skips the two reads that the plan's last phase owes. The owner's rule of 2026-12-21, as the spawn prompt relays it, is that one issue's change leaves no two sentences of the tree saying different things. The phase record claimed it found no place outside the policy root, other than crafter step 8 and the task-list paragraph, that states how a Status cell is written. That claim does not hold: its own search pattern (`status cell`) prints line 37 of decisions-after-the-frame.md.

The search printed 33 lines. A search on these words is a sample under contract rules 12 and 19, because a sentence can state the fact in other words. The other lines that name a writer of the cell agree with the target: `agents/crafter.md:27-29` and `:174`, `skills/implement/agentic-route.md:144`, `docs/running/the-run.md:211` (the implementer fills it with the commit) and `skills/implement/fold-and-reframe.md:45` (the framer writes none). The remaining lines read the cell or name the commit it holds. `tests/text/test_the_rules_have_one_owner.py:1055` pins the old wording, so the fix changes that test in the same commit.

```text
skills/implement/decisions-after-the-frame.md, lines 37-38, replace
  `frame/grounding.md`; `frame/plan.md`, including a row of *Phases*, whose Status cell
  stays the builder's, *Operational impact* and the prefix row of *Judgments of the run*,
with
  `frame/grounding.md`; `frame/plan.md`, including a row of *Phases*, whose Status cell
  the orchestrator writes only where it defers the phase, with `agentic status-cell` as
  `skills/implement/SKILL.md` *3. The SDD file set* states, *Operational impact* and the
  prefix row of *Judgments of the run*,

tests/text/test_the_rules_have_one_owner.py, line 1055, replace
        "a row of *Phases*, whose Status cell stays the builder's",
with
        "a row of *Phases*, whose Status cell the orchestrator writes only where it "
        "defers the phase, with `agentic status-cell`",
```

```aicd
verdict: fixed d794d9fc9
answer: The sentence now reads "a row of *Phases*, whose Status cell this rewrite leaves to `agentic status-cell`, as `skills/implement/SKILL.md` *3. The SDD file set* states", and its pin in tests/text/test_the_rules_have_one_owner.py changed with it, seen red by `agentic red --from 286c06aee` over the document. The paste-ready words ("the orchestrator writes only where it defers the phase") were not applied, since an orchestrator that builds also writes the commit. `git grep -n -i "status cell" -- agents skills docs` after the fix still prints: agents/crafter.md:27 (the builder's write and the repair), :51 (the flow drawing writes none), :114 (reads deferred rows), :174 and :177 (the builder writes with the command and commits it); docs/layout/the-record-layout.md:192 (what a bare commit is read as); docs/running/the-agent-set.md:242 and the-broad-gate.md:211-212 (read the cell); docs/running/what-a-script-gates.md:123 (the gate reads it); skills/code-review/gate-to-pull-request.md:459-460 (the gate reads it) and :472 (the orchestrator repairs what the preflight names, which the round judged consistent); skills/implement/SKILL.md:347, :356, :453, :535, :560, :586 (name the commit in the cell or the builder's commit of it), :576-583 (the task-list paragraph, under other words); agentic-route.md:144 (the crafter fills it); decisions-after-the-frame.md:37 (the fixed sentence); fix-pass.md:331 (reads it); fold-and-reframe.md:45 (the framer writes none); framing.md:277 (reads it); scripts/agentic.py and scripts/status_cell.py (the command); sentences-against-the-code.md:16 (reads it); docs/experiments kinds.tsv:53 (a dated record). trail/phases/phase-1.md said the search at 6cf7486cb found no further place that states how the cell is written, which missed this sentence.
```

### 2. A name that a branch and a tag share is refused as "more than one commit" when both refs name the same commit

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/scripts/status_cell.py:68`, `skills/implement/scripts/status_cell.py:93-112`, `docs/running/what-a-script-gates.md:125`, `tests/skills/test_status_cell.py:133-142`
evidence: executed `bin/test tests/skills/test_tmp_status_cell_probe.py -q -s -n0` in `<clone>`, case `test_tmp_p1_branch_and_tag_on_one_commit`
```

Why it matters: `resolved` refuses any revision for which git writes `is ambiguous` on stderr (`status_cell.py:110-112`), and it prints `AMBIGUOUS`, "git reads `x` as more than one commit". git warns whenever two refs share the name, including when both point at one commit. The probe tagged and branched `x` at HEAD, and the command exited 1 with `agentic status-cell: git reads `x` as more than one commit`. git read `x` as one commit through two refs, so the sentence tells the builder something false. The refusal itself is defensible, because git's choice between the refs is silent once the warning is off. What is wrong is the sentence, and the docstring at `status_cell.py:95-96`, the row of `docs/running/what-a-script-gates.md:125` and the assertion at `tests/skills/test_status_cell.py:142` all repeat it. Few runs will meet this, because a builder passes `HEAD` or a hash. The fix changes only the words. `frame/design.md` A4 says "as more than one" too, so the orchestrator rewrites that row in place if the fix lands.

```python
# skills/implement/scripts/status_cell.py:68
AMBIGUOUS = "git reads `{rev}` as a name more than one ref holds, so name the commit by its hash"

# status_cell.py:95-96, the docstring of `resolved`
#   ... or `(None, None, why)` where git reads REV as no commit or as a name
#   more than one ref holds, or reads a commit HEAD does not descend from.

# tests/skills/test_status_cell.py:142
        assert "git reads `x` as a name more than one ref holds" in err
```

In the row of `docs/running/what-a-script-gates.md:125`, replace `a revision git reads as no commit or as more than one` with `a revision git reads as no commit or as a name more than one ref holds`.

```aicd
verdict: fixed d794d9fc9
answer: The refusal now reads "git warns that `<rev>` is ambiguous, so name the commit another way, such as by its hash", with the docstrings, the row of docs/running/what-a-script-gates.md and the case, which now holds a branch and a tag at two commits and at one, seen red by `agentic red --from 286c06aee` over status_cell.py. The paste-ready words ("a name more than one ref holds") were not applied: git also warns where one branch is named as a commit's short hash, shown in a scratch repository, so one ref holds that name. frame/design.md A4 still says "as more than one commit", for the orchestrator to rewrite. trail/phases/phase-1.md says "A revision is read as more than one commit where git warns", which HEAD no longer prints.
```

## Confirmations

What matched: the change does what #2101 asks. `status_cell.py:153-164` rewrites only the cell under the header's `Status` cell, and `agents/crafter.md:173-176` and `skills/implement/SKILL.md:580-583` name the command as the way the cell is written. The probe `test_tmp_p3_the_issues_row` wrote the issue's own row, one pipe too many with the commit outside the table, and the command exited 1 with the reader's sentence quoting that row.

What matched: what worked before still works. The change adds a module and one entry of `agentic.py#TOOLS` and changes no reader. The probe `test_tmp_p2_fence_and_comment_above_the_section` put a fenced copy of the table and a multi-line HTML comment above the live `## Phases` section. The command wrote the live row alone and left every other byte as it stood.

What matched: the tests protect the change. Two seams were broken one at a time in `<clone>`: the `agentic.py#TOOLS` entry for `status-cell` pointed at `open_row.py`, and `rows_of` read the fixed `PLAN_PHASES_HEADER` in place of `run_path.py#_phase_header`. The dispatch case of `tests/skills/test_agentic.py` and `test_accepts_a_plan_of_an_older_header` of `tests/skills/test_status_cell.py` each failed. The phase record's other seam and mutation claims (`trail/phases/phase-1.md`) were read as claims and agree with the cases they name.

Other claims checked against the code, none of them a finding:

- The row of `docs/running/what-a-script-gates.md:125` claims to list the refusals at exit 1 and exit 2. The code also refuses a `--phase` value that is not a number (`status_cell.py:70`, `:204-206`) and a work item no repository holds (`status_cell.py:66`, `:219-221`) at exit 1, and a path that is no directory (`status_cell.py:194-196`) at exit 2. The row leaves those three out.
- `skills/code-review/gate-to-pull-request.md:472` has the orchestrator repair a Status cell that the preflight names, and it does not name the command. `skills/implement/SKILL.md:580-583` binds the builder and the party that defers, and no other party. H1 names the orchestrator's repair of a cell among its readers. The two texts do not contradict each other, so this is no finding.
- The probe `test_tmp_p4_refusal_that_names_no_row` shows that a refusal can name no row: a header directly under a line of text is refused by naming that line. `skills/implement/SKILL.md:582-583` and the crafter's *Job* give the repair of "the row the refusal names", so for such a refusal the crafter has nothing it may repair and hands back. That stops the crafter and leads it to no wrong write.
- The probe `test_tmp_p5_base_commit_accepted` showed that a commit older than every commit of the phase is accepted, as `frame/plan.md` *Operational impact* states: the command checks only that HEAD descends from it.

Nothing else stays open in this round besides the two findings. The suite is labelled `unverified` in `gaps.md` row 2 with the broad run as its answerer, which is honest. Once a fix pass and its verifying round leave nothing open, the next acts are the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn.

## Nits

| What differs | Location |
|---|---|
| The first *Out* bullet says the framer writes the other cells of a *Phases* row and the orchestrator rewrites them in place. At the target, the crafter's *Job* (`agents/crafter.md:27-29`) also lets the crafter repair the row a refusal of the command names, and those cells are part of that row. | `agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/frame/design.md` *Scope* |
| Row 2 names "the repository-wide typecheck", and the `Broad gate` command of `agentory/config.json` holds no typecheck. | `agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/gaps.md:14` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether each sentence on writing a `deferred #N` cell that #2097 writes names `agentic status-cell` once this branch merges the base, as *Overlap with the release* expects. The base holds no #2097 commit at the target. | `agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/frame/plan.md` *Overlap with the release* | the orchestrator, at the merge of the base, and the round that reads that merge |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_status_cell_probe.py -q -s -n0` in `<clone>`, five cases in one file run once: p1 a branch and a tag `x` at HEAD, `--commit x`; p2 a fenced copy of the table and a multi-line comment above `## Phases`, `--phase 2 --commit HEAD`; p3 phase 1's row with one pipe too many and a commit in a sixth cell; p4 the header directly under a line of text; p5 `--commit` naming the root commit after a later commit | 5 passed. p1 exit 1 with `git reads `x` as more than one commit`. p2 exit 0, the live row written and the fenced copy unchanged, the file otherwise byte for byte as it stood. p3 exit 1 with the reader's sentence quoting the six-cell row. p4 exit 1 with the sentence on a header directly under `text above`, which names no row. p5 exit 0, the cell written with the root commit. |
| Break 1: `skills/implement/scripts/agentic.py`'s `status-cell` entry pointed at `skills/implement/scripts/open_row.py` with `Edit`, then `bin/test tests/skills/test_agentic.py -q -n0 -k status` in `<clone>`, then restored | 1 failed: `test_accepts_each_tool_and_hands_its_script_every_argument[status-cell-...]` |
| Break 2: `status_cell.py#rows_of`'s `header = RUN_PATH._phase_header(text)` replaced by `header = RUN_PATH.PLAN_PHASES_HEADER` with `Edit`, then `bin/test tests/skills/test_status_cell.py -q -n0` in `<clone>`, then restored | 1 failed, 39 passed: `test_accepts_a_plan_of_an_older_header` |
