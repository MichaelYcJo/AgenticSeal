# Review round 1: 1797700919-inspector-reads-what-only-it-caught

```aicd
target: b05ffae5d against c65fd7a45
```

This is the first round of the work item, so no fact was carried from an earlier round. The round read the issue with `gh issue view 2043`, then the diff `c65fd7a45..b05ffae5d` and the code it calls, and answered the three questions of stage 1 before it opened the frame. In this record, `<root>` is the branch's worktree, which the prompt names as the round's clone, and `<scratch>` is this round's scratch directory. `agentory/parity.json` is not declared, so no parity comparison was owed.

A check already refuses one line that a later step will meet, and the round opens no finding on it, since the check reads it exactly. `agentic pr-body <item> --records` refuses `trail/phases/phase-1.md:7`, because the line names the path of a worktree of this repository in the H1 command it quotes. The orchestrator meets that refusal at its run of `agentic pr-body` before the preflight. The same run also refuses the plan for having no title-prefix row, which the orchestrator writes before the preflight anyway.

## Findings

### 1. A re-run audit, the run a repair of the records alone reaches, does not run the records arm

```aicd
severity: must
kind: handover mismatch
location: `agents/inspector.md:473-509`, `agents/inspector.md:62-65`, `agents/inspector.md:162-173`, `tests/behaviour/test_the_inspector_inspects.py:1616`
evidence: executed `grep -n -E "gate_records|records arm" agents/inspector.md tests/behaviour/test_the_inspector_inspects.py` in `<root>`; read `agents/inspector.md:62-65`, `agents/inspector.md:473-534`, `skills/code-review/gate-to-pull-request.md:328-341`, `docs/running/the-broad-gate.md:205-209`, `skills/verify/scripts/gate_records.py:11-13`
```

Why it matters: H1 of `frame/design.md` fixes this: "the rule *The inspection covers HEAD, and a re-run audits what came after* has a run after an earlier verdict block take it as step 4 does". A9 says the same for "a run of the inspector that writes a verdict block, a first run or a run after an earlier block". P4 of `frame/plan.md` is chosen as "once in each run that writes a verdict block". The build puts the command only in step 4 (`agents/inspector.md:162`). Step 2 (`agents/inspector.md:62-65`) has a run that finds a verdict block in `inspection.md` read the re-run rule "in place of this step and steps 3 and 4". That rule's bullets (`agents/inspector.md:487-509`) read the old block's reasons, the gate's record and the commits since the block, and none of them names the arm. Only a re-run that follows a changed round record runs steps 2 to 4 whole (`agents/inspector.md:525-529`). The search on `evidence:` finds the arm at step 4 alone in the definition, and finds no case on the re-run rule that names it.

That re-run is the path the work exists for. When the inspector withholds on a record, `skills/code-review/gate-to-pull-request.md:328-341` has the orchestrator commit a repair of the records alone and spawn the inspector again at the new HEAD, with no preflight between. That spawn finds the earlier verdict block and audits as a re-run. G7 and the plan's *Judgments of the run* row name this repair as the reason P4 was chosen: "without P4 no party reads the arm's facts on such a repair before the merge". At HEAD no party runs the arm there. Meanwhile a first audit always runs beside a preflight and a broad run at the same commit, and each of those has already run the arm. So the arm runs only where it has already passed.

Three shipped statements say the arm answers that repair. Each is true once the fix below lands, so none of them changes: the `to` of the first operation of `## Rule changes`, at `docs/running/the-broad-gate.md:205-209`; the docstring at `skills/verify/scripts/gate_records.py:11-13`; and the first row of the `### Process changes` table in `changelog.md`. The case `test_step_4_runs_the_records_arm_and_compares_none_of_its_facts` cites "H1 and A9" in its docstring and reads step 4 alone. The new case below holds the re-run. The first snippet is a bullet of the rule *The inspection covers HEAD, and a re-run audits what came after* in `agents/inspector.md`. It goes between the bullet on the gate's record and the bullet on the branch's own commits.

```markdown
- the records arm, run once at HEAD as step 4 runs it, its exit code and
  each line it prints read as step 4 reads them, since a repair of the
  records alone reaches this run with no gate before it;
```

```python
# tests/behaviour/test_the_inspector_inspects.py, in `TestDefinition`
    def test_a_re_run_runs_the_records_arm_as_step_4_does(self):
        """#2043, H1 and A9: a run after an earlier verdict block runs the
        records arm as step 4 does, since a repair of the records alone
        reaches that run with no preflight before it."""
        text = " ".join(INSPECTOR.read_text(encoding="utf-8").split())
        rule = text[text.index("**The inspection covers HEAD") :]
        assert "the records arm, run once at HEAD as step 4 runs it" in rule
```

```aicd
verdict: fixed 613a29bb9
answer: The re-run rule's list gains the bullet the finding gave, so a run after an earlier verdict block runs the records arm once at HEAD and reads its exit code and lines as step 4 reads them. The new case, pasted as the finding gave it, failed with `agents/inspector.md` as `b05ffae5d` holds it (`bin/agentic red --from b05ffae5d ... agents/inspector.md`: red, exit 1 there, exit 0 at `d81d0db4c`). The frame's H1 and A9 are corrected by a row of `frame/plan.md` *Judgments of the run* in `d81d0db4c`; `docs/running/the-broad-gate.md`, the docstring of `skills/verify/scripts/gate_records.py` and the changelog's process row, which say the inspector runs the arm at the commit it audits, are true of both runs now and stand. The changelog's entry names the re-run's run of the arm in `8ec2df74a`. `bin/test tests/text tests/behaviour -q` at `613a29bb9`: 2204 passed, 24 skipped; the `Fast checks` command exited 0.
location: `agents/inspector.md:498-500`, `tests/behaviour/test_the_inspector_inspects.py:1605-1611`
```

### 2. A crafter's phase whose Status cell is a commit in backticks, with no phase record, is read by neither the inspector nor the arm

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:281-286`, `tests/behaviour/test_the_inspector_inspects.py:826-829`, `agentory/threads/1797700919-inspector-reads-what-only-it-caught/frame/plan.md:104-108`
evidence: executed `python3 <scratch>/test_tmp_status_cell_shapes.py <root> <scratch>/fixture`, and `git log --all -p --since=2026-11-01 -- 'agentory/threads/*/frame/plan.md'` filtered for the Status cells of added phase rows; read `skills/code-review/scripts/run_path.py:284`, `skills/verify/scripts/gate_records.py:221-229`
```

Why it matters: before the change, step 4 read every phase "whose Status cell holds a commit" under a `crafter` route. The narrowed sentence (`agents/inspector.md:281-286`) keeps "a commit in a shape other than the commit alone, such as `built <commit>, fixed <commit>`", and gives "a cell that is a commit alone" to the records arm. The arm reads a cell as a commit only where `COMMIT_CELL`, `[0-9a-f]{7,40}`, matches the whole cell (`run_path.py:284`, `gate_records.py:227`). The probe built a `crafter` work item with no phase record under five Status cells. The arm refused `abc1234d`, and it refused nothing for `` `abc1234d` ``, `` built `abc1234d` ``, `ABC1234D` or `abc1234d (fixed)`. A reader of the definition takes `` `abc1234d` `` as "the commit alone" in code spelling, and gives it to the arm, which decides nothing on it. So the phase clears with no record, which is the one fault the sentence still exists to catch. This is no imagined spelling: the history of this repository's plans holds Status cells reading `` `b1105cd57` `` four times and `` `aa79c8d52` `` twice. The definition's words are the words of A12, so the build follows the frame here. The sentence still gives two readings, and only one of them leaves the arm's shape to the arm.

The statements of "a commit alone" for this read are the sentence at `agents/inspector.md:281-286`, the two assertions at `tests/behaviour/test_the_inspector_inspects.py:828-829`, the plan's *Operational impact* paragraph **What is read** (`frame/plan.md:104-108`), and A12 of `frame/design.md`. The orchestrator answers A12 with a correction row. The case `test_accepts_the_status_cell_of_402765c4_as_no_commit` of `tests/skills/test_gate_records.py` already holds the arm's side of this, and it stays. The first snippet replaces the sentence of step 4 that opens "Where `routing.md`'s `Implementation` row reads `crafter`, a phase of"; the last replaces the paragraph **What is read** of the plan's *Operational impact*.

```markdown
   Where `routing.md`'s `Implementation` row reads `crafter`, a phase of
   `frame/plan.md` whose Status cell names a commit in any shape but the one
   the records arm reads as a commit, seven to forty lowercase hexadecimal
   characters and nothing else
   (`skills/code-review/scripts/run_path.py#COMMIT_CELL`), such as
   `built <commit>, fixed <commit>` or a commit in backticks, has its
   `trail/phases/phase-N.md`, and a declared party that left no record is a
   `withheld` reason naming the phase. A cell of that one shape is the
   records arm's.
```

```python
# tests/behaviour/test_the_inspector_inspects.py:826-829, in place of the two
# assertions on A12
        # #2043, A12: the read keeps each Status cell the records arm decides
        # nothing on, a commit in backticks among them, and gives the arm's
        # one shape to the arm.
        assert "in any shape but the one the records arm reads as a commit" in step_4
        assert "or a commit in backticks" in step_4
        assert "A cell of that one shape is the records arm's." in step_4
```

```markdown
**What is read.** The arm reads the forms its row of
`docs/running/what-a-script-gates.md` *The checks* names, and decides
nothing on a Status cell that is neither empty, seven to forty lowercase
hexadecimal characters and nothing else, nor `deferred #N`: the inspector
judges that cell at `agents/inspector.md` *Order of work* step 4.
`git status --porcelain` prints one line a path, and whose path a line is
stays the inspector's judgment.
```

```aicd
verdict: fixed 613a29bb9
answer: The sentence now keeps every Status cell but the arm's one shape, seven to forty lowercase hexadecimal characters and nothing else, citing `skills/code-review/scripts/run_path.py#COMMIT_CELL`, and names a commit in backticks among the shapes the inspector reads, as the finding gave it; the case's two assertions on A12 are replaced by the finding's three. The case failed with `agents/inspector.md` as `b05ffae5d` holds it (the same `agentic red` run). A12 and *Operational impact* **What is read.** are corrected by a row of *Judgments of the run* in `d81d0db4c`, and the paragraph is rewritten in place there; the changelog's sentence that said "a commit alone" names the one shape in `8ec2df74a`. `grep -n "commit alone"` over `trail/phases/phase-1.md` lists no line, so no sentence of the phase record is false of HEAD on this fact.
location: `agents/inspector.md:280-289`, `tests/behaviour/test_the_inspector_inspects.py:802-832`, `agentory/threads/1797700919-inspector-reads-what-only-it-caught/frame/plan.md:104-110`
```

### 3. An arm run that refuses another work item makes this work item's "read, and nothing refused" line a `withheld` reason

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:169-170`, `tests/behaviour/test_the_inspector_inspects.py:1626-1627`
evidence: read `skills/verify/scripts/gate_records.py:310-330`, `skills/verify/scripts/gate_records.py:161-183`
```

Why it matters: step 4 says "Where it exits with another code, each line it prints is a `withheld` reason, quoted as printed". The arm judges every work item whose `routing.md` the branch's commits add or change (`gate_records.py:161-183`). For each judged item it finds nothing to refuse, it prints `<item>: read, and nothing refused` (`gate_records.py:318-319`). It still exits 1 when another item is refused (`gate_records.py:330`). So a branch that also touches a second work item's `routing.md`, with a refusal there, makes the inspector quote its own work item's passing line as a reason. The orchestrator then reads that line as something to repair, and the line names nothing that is wrong. H1 has the same words, so the build follows the frame. The orchestrator answers H1 with a correction row. The first snippet replaces the lines of step 4 that hold the sentence on another exit code.

```markdown
   item's directory as read, compare none of those facts by reading. Where
   it exits with another code, each line it prints, except a line that
   names a work item's directory as read, is a `withheld` reason, quoted as
   printed, and the audit goes on to its other reads. Where it
```

```python
# tests/behaviour/test_the_inspector_inspects.py:1626-1627, in place of the
# phrase on another exit code
            "Where it exits with another code, each line it prints, except a line "
            "that names a work item's directory as read, is a `withheld` reason, "
            "quoted as printed",
```

```aicd
verdict: fixed 613a29bb9
answer: A line that names a work item's directory as read is excepted from the lines a non-zero exit makes `withheld` reasons, as the finding gave it, and the case's phrase follows. The case failed with `agents/inspector.md` as `b05ffae5d` holds it (the same `agentic red` run). H1 and A10 are corrected by a row of *Judgments of the run* in `d81d0db4c`. A search for the other statements of the rule, `git grep -n -F "each line it prints" -- agents skills docs`, listed this paragraph (`agents/inspector.md:169`), the re-run bullet that reads the lines as step 4 does (`:499`), and `skills/implement/framing.md:135`, which is on another command; a sample under contract rule 12.
location: `agents/inspector.md:162-174`, `tests/behaviour/test_the_inspector_inspects.py:1626-1652`
```

## Confirmations

What matched: whether the change does what the issue asks, apart from the findings above. Each of the issue's four kinds is now a read the definition names, read at `agents/inspector.md`. A case that holds nothing is the re-run of a mutation claim (`:95-100`). A case that passes at the base is the rule on a `seen red` (`:451-462`), unchanged. A case that races is the read of `skills/code-review/when-a-case-acts.md` at step 3 (`:101-107`). A case that writes into the tree is the two listings (`:107-114`). Shipped text against the code is the `## Removes` read (`:114-120`) and the `to` read (`:157-161`). The issue's second *Done when* item has its count: `git show c65fd7a45:agents/inspector.md | wc -w -c` printed `5145 31179`, and the same at HEAD printed `5683 34223`, as `changelog.md` states (executed). For the text #2041 made dead, the round read steps 3 to 5 and the rules. Each remaining sentence on a run with no broad run belongs to a spawn that names no PID (`:91-93`, `:239-244`, `:400-405`), so none of them is dead (read).

What matched: whether what worked before still works, apart from finding 2. The removed count "Those are the three acts" is cited nowhere else. `git grep` for `left no record`, `Status cell holds a commit` and the inspector beside a phase record, run outside the work items' records, printed no other statement of the narrowed read (executed). `lib/routing.py:259-264` and `docs/running/the-agent-set.md:212-215` still hold. The closing paragraph of `skills/code-review/when-a-case-acts.md` (`:55-62`) agrees with step 3's sentence on a case found acting before its state (read).

What matched: whether the tests protect the change. The seam the diff touches is the read the narrowed sentence gives to the arm, together with the arm's `read` line the definition takes as a pass. `agentic mutate` broke the arm's `record` read and its `READ` line one at a time. Each break failed a case (2 mutants, 2 red; see `## Probes`). The new text cases are the build's `seen red` claim, read as a claim (executed for the seam, read for the claim).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit; the build hands over with them `unverified` | `gaps.md` *Not verified*, row 1 | the orchestrator, at the broad run (contract rule 2) |
| The pull request body `agentic pr-body` composes holds the size sentence of H5 above the first `<details>`, on the copy G15 describes | `gaps.md` *Not verified*, row 2 | the orchestrator, before the preflight |
| The phase's `seen red` claim, that the nine cases fail with `agents/inspector.md` and `skills/code-review/when-a-case-acts.md` as `c31b82108` holds them; read as a claim, not re-run | `trail/phases/phase-1.md` *What this phase found* | the inspector, at step 3 |
| Whether an inspector can tell which case wrote a path when it runs several cases in one clone between the two listings of `agents/inspector.md:107-114`. Attributing a path to "a case the diff adds or changes" may take a run of each case alone, and the definition does not say so | `agents/inspector.md:107-114` | the orchestrator, which weighs whether the inspector's first audits under this definition show the question |

## Probes

| Command | Result |
|---|---|
| `python3 <scratch>/test_tmp_status_cell_shapes.py <root> <scratch>/fixture` | exit 0. Under a `crafter` route with no phase record, `records.phases` refused `abc1234d`. It refused nothing for `` `abc1234d` ``, `` built `abc1234d` ``, `ABC1234D` and `abc1234d (fixed)` |
| `bin/agentic mutate skills/verify/scripts/gate_records.py --replace "elif crafter and not stands and" "elif False and crafter and not stands and" --replace 'READ = "{item}: read, and nothing refused"' 'READ = "{item}: read, nothing refused"' --tests "bin/test tests/skills/test_gate_records.py tests/behaviour/test_the_inspector_inspects.py -q -x -p no:randomly -p no:xdist" --out "<scratch>/mutants-gate_records"` | exit 0: the baseline passed, then mutant 1 red and mutant 2 red; `2 mutants, 2 red, 0 SURVIVED`. `git status --porcelain` printed nothing before or after |
| `bin/agentic pr-body agentory/threads/1797700919-inspector-reads-what-only-it-caught --records` | exit 1. It refused the plan for having no title-prefix row in *Judgments of the run*, and refused `trail/phases/phase-1.md:7` for naming this machine's home directory and the path of a worktree of this repository |
| `grep -n -E "gate_records|records arm" agents/inspector.md tests/behaviour/test_the_inspector_inspects.py` | the command appears at `agents/inspector.md:162` alone, in step 4. The rule *The inspection covers HEAD, and a re-run audits what came after* holds no line naming the arm, and no case reads that rule for it |
