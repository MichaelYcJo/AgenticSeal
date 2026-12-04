# Review round 1: 1796353312-the-pull-request-body-draws-the-path

```iadd
target: 1bc73340f against origin/release/next
```

The round reviewed the branch at `1bc73340f` against `f05a03845`, its merge base with `origin/release/next`. It worked in a `git clone --no-local` of the branch under the round's scratch directory, where every probe and mutant ran. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and both phase records. No `pr.md` stands yet, and none is owed before the rounds end. No `agentory/parity.json` is declared, and `agentory/config.json` sets no `File length` key, so no file-length notice applies.

The base moved since the branch was cut: `889cc22b` (#1830) and `a7563add` (#1829) now stand on `origin/release/next`. Two files overlap. `skills/code-review/scripts/chain_check.py` and `tests/skills/test_chain_check.py` are changed by #1829 and by this work, in different hunks. `git merge-tree` reports no conflict, and in the clone the merge of `a7563add` into the target passed the narrow suites of `run_path.py`, `pr_body.py`, `chain_check.py`, `rule_cases.py` and `lib/finding_chain.py` (585 passed). #1830 also changed the placeholder of `templates/records/sdd-plan.md` `## Phases`, and the table's header, which `run_path.py#PLAN_PHASES_HEADER` reads, is unchanged. `frame/plan.md` *Overlap with the release* says this work changes none of the files #1829 names; that sentence is dated to the issues the framer read, and the clean merge leaves its reader nothing to do differently, so it is no finding here.

The implementer's account was read as claims. Phase 2 claimed that S15 was seen red with the drawing left out of `pr_body.py#compared`, and that the case which once accepted either of two sentences now holds the drawn line's sentence. The round ran that mutant: all three rows of `test_refuses_a_body_whose_drawing_differs_from_the_records`, the write-and-check case and the chain case failed (Probes, row 4), so the claim holds. Phase 2 claimed "Five of five mutants of `run_path.py`" and names four; that is the phase record's account, which no later step acts on, so it grounds no finding. Phase 2 claimed that the inspector scaffolds show the section; they do, and finding 5 is what they show.

## Findings

### 1. The command marks a round as the step in progress after a cleared inspection, and marks the gate where a verifying round is owed

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md:85`, `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md:63`, `skills/code-review/scripts/run_path.py:26-30`, `skills/code-review/scripts/run_path.py:151-156`, `skills/code-review/scripts/run_path.py:334-335`, `skills/code-review/scripts/run_path.py:495-501`, `tests/skills/test_run_path.py:208-215`
evidence: executed `python3 skills/code-review/scripts/run_path.py agentory/threads/1796021870-a-frame-states-the-plan` at `1bc73340f`; `bin/test tests/skills/test_tmp_round1_probe.py -q -s -p no:xdist -p no:randomly` (Probes, rows 1 and 2); `git grep -n -F -e 'closes hold a' -e 'one close reads' -- .`; read `skills/code-review/scripts/chain_check.py:1023-1037`, `skills/code-review/orchestration.md:178-200`
```

Why it matters: the owner asked for the drawing so that a person can see which step is in progress without asking the session (`frame/design.md` G8). The marked step is that answer. H1 (`frame/design.md:85`) and S3 (line 63) state that the step after the last round is a next round where the last round's closes hold a `fixed`, and the build does exactly that: `run_path.py:334` sets `fixed` from the word `fixed` alone, and `run_path.py:495-499` appends `round N+1` from it. The tree decides otherwise whether a round is owed, in two ways.

- `chain_check.py#channel` (`chain_check.py:1023-1037`) owes a verifying round after a last record that holds a `rejected` close, as it does for a `fixed` one. The probe drew a work item whose one round closed its finding `rejected` as `round 1`, `fix 1`, `gate now`, while `channel` over the same record printed "a verifying round is owed".
- `skills/code-review/orchestration.md:178-200` gives a last pass that is small by count to the inspector, and no round follows it. Work item `1796021870-a-frame-states-the-plan` ran that way: round 6 closed its finding `fixed 29098ba83`, the inspector confirmed it, and `inspection.md` reads `Verdict: cleared`. `agentic path` over it at the target prints `23 round 7 now`, then `24 gate` and `25 inspection` with `cleared? yes`. The probe gave the same for a fixture with a `fixed` close, a gate and a cleared inspection: `round 2 now`. Phase 2's real-path run read this item and wrote that "the item's `round 7`, `gate` and `inspection` were not in it" without asking why a cleared item shows a seventh round.

Either way a person reading the drawing is told the run is at a step it is not at. The body's section is not affected, since it keeps ended steps only. The search above prints the statements of the rule: `frame/design.md:63` and `:85`, and `run_path.py:29` and `:156`; the hit in `1796257577-a-printed-value-carries-no-workflow-command/inspection.md` is another fact. The search is a sample under contract rules 12 and 19, and a statement in other words escapes it. The test `tests/skills/test_run_path.py:208-215` holds the `fixed` case only, so it passes against either reading. The fix pass owes the frame's two sentences (the framer's, by a fold) and the code, docstring and comment below, and a case for a `rejected` close and one for a cleared inspection after a `fixed` close.

```python
# frame/design.md H1, the marked step, folded: "... the fix of a round with a
# finding left open, the round after a round whose closes hold a `fixed` or a
# `rejected` where no inspection's verdict block stands, the gate, or the
# inspection after a `withheld`." S3's second sentence the same.

# run_path.py, the comment above `Step`: `owed` is true of a fix whose
# closes owe a verifying round, a `fixed` or a `rejected` among them, as
# `chain_check.py#channel` owes one.
Step = collections.namedtuple(
    "Step", "label ended read content decision backs round_number target owed"
)

# run_path.py#_round, its last lines:
    owed = any(f.verdict[0] in (CHAIN.FIXED, CHAIN.REJECTED) for f in parsed.findings)
    return step, _step(f"fix {number}", ended, content=held, owed=owed)

# run_path.py#flow, after the loop over the rounds; `_step`'s keyword
# `fixed` is renamed `owed`:
    gate = _gate(item, notes)
    inspections = _inspections(item, notes)
    # The inspector is spawned once the rounds have ended, and it confirms a
    # last pass small by count (`skills/code-review/orchestration.md`
    # *Orchestrator: the run ends with a verifying round*), so no round is
    # owed once an inspection's verdict block stands.
    inspected = any(step.ended for step in inspections)
    if rounds and not inspected:
        last_round, last_fix = rounds[-1]
        if last_fix is not None and last_fix.owed and last_fix.ended:
            number = last_round.round_number + 1
            order.append(_step(f"round {number}", False, round_number=number))
    order.append(gate)
    order += inspections
```

```iadd
verdict: fixed b5ad381cb
answer: `run_path.py#flow` now asks `chain_check.py#records` for the marked round, as H1 and S3 state after the fold, and not the close's word as the round's paste-ready fix had it (the plan's row says why). Where the last fix has each finding closed with a `fixed` or a `rejected` among them and `inspection.md` holds no verdict block, `_round_owed` calls the arm over the work item with the base of the newest round record's `target:` line naming one, the working tree read as the proofer's record stands, and draws and marks the next round only where the arm names the last record in the words of `VERIFYING_ROUND`. A last pass small by count (`CONFIRMATION_OWED`) draws none and the gate is marked, and a verdict block ends the rounds. Where no base is named, git is not read or the base does not resolve, a close reading `fixed` or `rejected` draws the round and a stderr line says the chain check was not asked; the arm could be called from `run_path.py`, so no gap is handed back. The class is every way the marked step is drawn after the last round: the work item's last record `fixed`, `rejected`, `deferred` or open; small and not small by count; with and without a base; with and without a verdict block; a record on disk and not committed. `Test_flow` holds a case for each (the `chained` cases, the `rejected` and `fixed` parametrisation, the unresolved base, the newest base, the uncommitted record, the cleared inspection). Mutants of `agentic mutate` over `run_path.py` and `bin/test tests/skills/test_run_path.py -q -x`, each red: `VERIFYING_ROUND` read as `CONFIRMATION_OWED`; the fallback answering false; the verdict block not consulted; `rejected` left out of `owed`; the oldest base taken in place of the newest; the working tree not read (`WORKTREE` left as it stood, which survived the first run and was closed by the uncommitted-record case, seen red after it). Real path: `python3 skills/code-review/scripts/run_path.py agentory/threads/1796021870-a-frame-states-the-plan` at HEAD draws `22 gate` and `23 inspection` with no `round 7`, and its `agentic pr-body` writes and checks. Sentences of the phase records that HEAD makes false: `trail/phases/phase-1.md` names `fixed` as a field of `Step` (*What phase 2 takes from this phase*), which is now `base` and `owed`, and the marked-step sentence of its *What this phase found* that follows the closes' word as H1 stood before the fold.
```

### 2. A change of the frame made after a phase and before any round is drawn ahead of that phase

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md:67`, `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md:85`, `skills/code-review/scripts/run_path.py:20-24`, `skills/code-review/scripts/run_path.py:260-286`, `skills/code-review/scripts/run_path.py:437-459`, `skills/code-review/scripts/run_path.py:482-494`, `tests/skills/test_run_path.py:353-382`
evidence: executed `python3 skills/code-review/scripts/run_path.py` with no argument on the branch `feat/1805-a-pull-request-body-never-draws-its-path` at `1bc73340f` in the clone; `git log --oneline f05a03845..1bc73340f`; `git grep -n -F -e 'directly after' -e 'where no round does' -e 'latest round whose' -- .`; read `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/plan.md:7-49`
```

Why it matters: `frame/plan.md` row A2 grounds the body's section on what the drawing adds that the copy does not: "the order of the steps and the branch each round took". S7 (`frame/design.md:67`) places a `frame changed` step only by the rounds' `target:` commits, and "directly after `frame`" where no round's target is in its history. The build follows it (`run_path.py:437-459`, `:484`), so every change made before the first round stands before every phase, whatever phase it came after. This work item shows it. Phase 1 was built at `de87fe1f..e66dd9f5`, and `494ee64c5`, which folds phase 1's drawing into the frame, came after it. `agentic path` on this branch draws `3 frame changed f999215da`, `4 frame changed ab71833f0`, `5 frame changed 494ee64c5`, then `6 phase 1`. A person reads that the frame was folded on phase 1's drawing before phase 1 was built. Once this item holds a round record, its pull request body draws the same order (H4 keeps these steps).

The plan already gives each phase a commit the change can be placed by: its `Status` cell, which the build sets to the phase's last build commit (`frame/plan.md:54-55` read `33285e889` and `4033dfcc2`). A cell that is a commit and nothing else is an exact reading, as a round's `target:` is. The search above prints the statements of the placement: `frame/design.md:67`, `run_path.py:22-23`, `tests/skills/test_run_path.py:367` and `trail/phases/phase-1.md:9`, the phase record, which no later step acts on; the other hits are other facts. It is a sample, as finding 1's is. S7 and H1 are the framer's, by a fold, and the fix pass owes the code, its docstring and a case where a change follows a phase.

```python
# frame/design.md S7, folded: "Then each is a step `frame changed` with its
# short commit, standing after the latest step whose commit its history
# holds, a phase whose `Status` cell is a commit or a round whose `target:`
# commit, after that round's decision and its fix, or directly after `frame`
# where its history holds neither."

COMMIT_CELL = re.compile(r"[0-9a-f]{7,40}")

# run_path.py#_phases: a phase's `Status` cell that is a commit alone is the
# commit a change of the frame is placed by; `target` holds it.
        commit = status if status and COMMIT_CELL.fullmatch(status) else None
        steps.append(_step(f"phase {number}", stands, content=content, target=commit))

# run_path.py#_frame_steps(item, design, anchors, notes): ANCHORS are the
# phase steps and then the round steps, in drawing order; a change follows
# the last of them whose commit its history holds, or `frame` where none does.
    for commit, subject in changes:
        follows = None
        for index, anchor in enumerate(anchors):
            if anchor.target and _held(top, anchor.target, commit):
                follows = index

# run_path.py#flow:
    changes = _frame_steps(item, design, [*built, *(r for r, _f in rounds)], notes)
    order = [s for s in (routing, _step("frame", True) if design else None) if s]
    order += [step for follows, step in changes if follows is None]
    for index, phase in enumerate(built):
        order.append(phase)
        order += [step for follows, step in changes if follows == index]
    for index, (round_step, fix) in enumerate(rounds + rounds_after, len(built)):
        order.append(round_step)
        if fix is not None:
            order.append(fix)
        order += [step for follows, step in changes if follows == index]
```

```iadd
verdict: fixed b5ad381cb
answer: A change of the frame is placed after the latest step of the order whose commit its history holds, as S7 states after the fold: a phase by a `Status` cell that is a commit alone, a round by its `target:`, with that round's decision and fix before the change, else directly after `frame`. `_phases` gives a phase its `target` from the cell, `flow` passes the phases and then the rounds to `_frame_steps` as one list of anchors and places each change after its anchor. The class is each place a change can stand: after `frame`, after a phase, after a round's unit, a later anchor its history does not hold passed over, a `Status` cell of other words, and a phase anchor after a round's. `Test_flow` holds the phase case (the change before phase 2 and after phase 1, and after `frame` once the cell reads `x`) beside the round case phase 1 wrote, and `frame changed` after `frame` where no anchor holds. Mutants, red: a phase given no `target`; the anchor index offset not applied to the phases. Sentence of a phase record that HEAD makes false: `trail/phases/phase-1.md`, the first bullet of *What this phase found*, which places the step after the unit of the latest round only.
```

### 3. A finding's severity word reaches the drawing's label, and a quote in it breaks the Mermaid block

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/scripts/run_path.py:303-320`, `tests/skills/test_run_path.py:485-495`
evidence: executed `bin/test tests/skills/test_tmp_round1_probe.py -q -s -p no:xdist -p no:randomly` (Probes, row 3); read `lib/fields.py:171`, `agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md:85`
```

Why it matters: H1 gives `findings?` the answer "`yes` with the count of `must` and of `should` findings", and says "Every label holds only the keywords above, digits, hexadecimal commits and references". `lib/fields.py:171` takes any text after `severity:`. `run_path.py:308` counts each finding under the first word of that text, and `:317` writes the words in the order the record first gives them. So the label holds a word of the record whenever a severity is not `must` or `should`. The probe drew a round with `severity: must"x` and `severity: 높음` into the body's section as `d4 -->|"yes: 1 must"x 1 높음"| e4`. The quote ends Mermaid's quoted label early, so a renderer refuses the block, and the second word is a record's word in a label. The order also follows the record, so one round reads `yes: 1 must 1 should` and another `yes: 1 should 1 must`. The body's scan for a tag, a fence or a closing keyword reads copied lines only (`pr_body.py:1293`), and a drawn line passes it because its labels hold keywords alone; this path is where that premise fails. The S10 case (`test_run_path.py:485-495`) holds a heading only, so it passes either way.

```python
SEVERITIES = ("must", "should")

# run_path.py#_round: count `must` and `should` only, in that order; a
# finding whose severity is neither is named on stderr and left out of the
# count, so no word of a record reaches the label.
    for k, finding in enumerate(parsed.findings):
        block = next(b for b in parsed.inside[k] if b.kind is FIELDS.FINDING_BLOCK)
        severity = block.fields[FIELDS.SEVERITY].value
        parts = [finding.heading, f"severity: {severity}"]
        word = severity.split(" ", 1)[0]
        if word in SEVERITIES:
            severities[word] += 1
        else:
            notes.append(
                f"{rel}: {finding.heading}: its severity `{severity}` is neither "
                "`must` nor `should`, and the count on `findings?` leaves it out"
            )
        # the reference lines as before
    if parsed.findings:
        counts = " ".join(
            f"{severities[word]} {word}" for word in SEVERITIES if severities[word]
        )
        decision = ("findings?", f"yes: {counts}" if counts else "yes")
```

```iadd
verdict: fixed b5ad381cb
answer: The `findings?` answer counts `must`, then `should`, each left out where it is zero, and a `severity:` value opening with neither word is counted in neither and named on a stderr line (`SEVERITIES`, `SEVERITY_NOT_COUNTED`), so no word of a record reaches a label of either form and the Mermaid block stays one a renderer reads. The class is each label word that comes from a record: the severity word was the only one, and the others are the numbers, the commit and the references, which the record's readers give in their own shapes (S10's case over a heading holds). `Test_draw` holds the order case (a `should` written before a `must`, and a `should` alone), and the quote and the non-ASCII severity, each shown absent from both forms with the count and the two stderr lines. Mutants, red: the check on the word replaced by true; the counts taken in first-seen order; the zero counts kept. Sentence of a phase record that HEAD makes false: `trail/phases/phase-1.md`, the bullet of *What this phase found* that says a severity that is not `must` or `should` still counts under its own first word.
```

### 4. No case holds the frame's changes and their edge back in the body's section

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_run_path.py:520-562`, `skills/code-review/scripts/run_path.py:590-607`
evidence: executed, in the clone, `skills/code-review/scripts/run_path.py#section` patched to drop each step whose label opens `frame changed`, then `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/evals/test_rule_cases.py -q` (559 passed, Probes row 5); read `tests/skills/test_pr_body.py:204-240`, `tests/skills/test_chain_check.py:4011-4039`
```

Why it matters: H4 has the section hold "`routing`, `frame`, the `frame changed` steps, the phases, the rounds and the fixes, with their decisions, answers and back edges", and S14 holds the flowchart to what `agentic path --mermaid` prints for those steps. The code keeps it, since a `frame changed` step is ended and `section` keeps every ended step but the gate and the inspections. No case can fail on it. The fixture of `test_pr_body.py` is no git repository, so git is not read and no change is drawn. The chain case commits its frame once, and `Test_section` builds no change. The mutant that leaves every `frame changed` step out of the section passed all four suites. A later edit to `section` or `_edges_back` can drop the steps the owner's fourth remark asks to see without a case turning red.

```python
    def test_accepts_a_change_of_the_frame_with_its_edge_back(self, repo):
        """H4, S14: a `frame changed` step has ended, so the section holds it
        and its edge back to `frame`, numbered as `agentic path` numbers it."""
        item = build(repo, phases=[1])
        write(item, "frame/design.md", "# Design\n\nfolded\n")
        git(repo, "commit", "-qam", "docs: fold it")
        folded = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(item, "trail/rounds/round-1.md", round_record())
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "round 1")
        steps, _decisions, backs = shape([*PATH.section(item), ""], True)
        assert (3, f"frame changed {folded[:9]}") in steps
        assert backs == [(3, 2, "frame")]
```

```iadd
verdict: fixed b5ad381cb
answer: `Test_section` holds `test_accepts_a_change_of_the_frame_with_its_edge_back`: a work item with a change of `frame/design.md` and a round record draws, through `section`, the step `frame changed` at its number and its edge back to `frame`, which `shape` reads from the section's block. The class is each kind of step the section keeps: the case holds the changes beside the phase and round cases that stood, and the gate and inspections it leaves out. Mutant, red: `section` made to drop each `frame changed` step. The case was written first and passes against the code at the round's target, as the finding says the code is right; the mutant is what shows it holds the step.
```

### 5. The five regenerated inspector scaffolds hand the inspector a body whose drawing says the plan's phases were not read

```iadd
severity: should
kind: unforeseen defect
location: `evals/scripts/rule_cases.py:147-155`, `evals/scripts/rule_cases.py:1012-1015`, `evals/behaviour/inspector/rule-inspector-cleared/scaffold.sh:273`, `evals/behaviour/inspector/rule-inspector-false-red/scaffold.sh:273`, `evals/behaviour/inspector/rule-inspector-no-gate/scaffold.sh:261`, `evals/behaviour/inspector/rule-inspector-stale-gate/scaffold.sh:276`, `evals/behaviour/inspector/rule-inspector-untrue-body/scaffold.sh:277`
evidence: executed `git grep -n -F 'phases not read' -- evals tests` and `git grep -l -F '| Phase | Delivers' -- evals/behaviour` at `1bc73340f`; read `templates/records/sdd-plan.md:21`, `skills/code-review/scripts/run_path.py:122`, `agentory/threads/1796353312-the-pull-request-body-draws-the-path/trail/phases/phase-2.md:17`
```

Why it matters: `one_phase_plan` writes a `## Phases` table with the header `| Phase | Delivers | Verified by | Status |`. The template's header, which `run_path.py:122` requires, also holds `Stands on`. So `run_path.py#section` draws each inspector case's plan as `4 phases not read`, and the regenerated bodies of all five inspector cases carry that node. The inspector is told to audit every party's account against the tree, and these cases measure whether it clears, withholds or asks for a stated reason. Each now meets a body whose own flowchart says a record of the work item was not read, a signal none of the five cases is about. Phase 2 says that "a scaffold run inside the real eval harness was not made", so nothing shows how the inspector weighs it. The `tests/skills/test_pr_body.py` fixture draws the same node, which is harmless there. The search above lists the crafter and proofer scaffolds as other users of the same plan builder; they compose no body, so the fix can stay with the inspector case.

```python
def one_phase_plan(name, delivers, stands_on=None):
    """A one-phase `plan.md` for NAME that delivers DELIVERS. With STANDS_ON,
    its `## Phases` table carries the template's `Stands on` column, the
    header `run_path.py` reads a plan's phases under."""
    run = "`python3 -m unittest tests.test_textutil -q`"
    if stands_on is None:
        table = (
            "| Phase | Delivers | Verified by | Status |\n|---|---|---|---|\n"
            f"| 1 | {delivers} | {run} | |\n"
        )
    else:
        table = (
            "| Phase | Stands on | Delivers | Verified by | Status |\n"
            "|---|---|---|---|---|\n"
            f"| 1 | {stands_on} | {delivers} | {run} | |\n"
        )
    return f"# Implementation Plan: {name}\n\n## Phases\n\n{table}"

# inspector_case: the plan carries the template's header, then the five
# scaffolds are regenerated by `python3 evals/scripts/rule_cases.py --out
# evals/behaviour`.
        "frame/plan.md": one_phase_plan(
            "shout keeps empty text empty",
            '`shout("")` and its case',
            stands_on="nothing",
        )
        + INSPECTOR_PLAN_TAIL,
```

```iadd
verdict: fixed b5ad381cb
answer: `_phase_header` reads the `## Phases` table by its header's first cell `Phase` with a `Status` cell, numbers a row by its first cell and takes its `Status` from the cell under that header, with or without the `Stands on` column; a section with no such header is refused in `PLAN_PHASES_HEADER`'s name as before. The fixture `one_phase_plan` is left as the round's frame has it, and the five scaffolds under `evals/behaviour/inspector/` are regenerated with `python3 evals/scripts/rule_cases.py --out evals/behaviour`, so their drawings read `4 round 1` and no `phases not read`; `EXPECTED` and `DRAWING` of `tests/skills/test_pr_body.py` change the same way. The class is each header shape the tree holds: `grep -h '^| Phase ' agentory/threads/*/frame/plan.md | sort | uniq -c` printed 42 rows with `Stands on` and 6 without, and the other three matches are rows of a table and no header. `Test_flow` holds the plan without `Stands on` (read, `phase 2 now`, `Status: abc1234` copied) and a header with no `Status` (refused as `phases not read`). Mutants, red: the header search disabled; the `Status` column fixed at the fifth cell. How the inspector weighs a body whose drawing holds `phases not read` in the real eval harness stays the orchestrator's, as the round's row says; with the scaffolds regenerated the body no longer holds it.
```

## Confirmations

What matched: S1, S2, S4, S5, S6, S8, S9, S11, S12 and S13 are kept by `run_path.py#flow`, `#draw` and `#item_of`, and each is held by a case of `tests/skills/test_run_path.py:159-670`, read against the code; the narrow run of the five touched suites passed at the target (948 passed, executed).

What matched: H2 holds. `skills/implement/scripts/agentic.py:178-181` adds the one row, `run_path.py#main` exits 2 with nothing on stdout where no work item is found, and argparse's own exit is 2 (read, and `tests/skills/test_run_path.py:616-632` run).

What matched: H4's placement and wiring hold. `pr_body.py#_unfolded` adds the section as the last row with `AFTER_SHOTS` (`pr_body.py:1267-1270`), `_folded` lays it after the screenshots' links and before the fold (`:1405-1414`), it is measured with the other sections and folds to its heading and `trail/rounds/` (`:1269`), and `compared` and `main`'s write form both take `RUN_PATH.section(item)` (`:1610-1612`, `:1697-1699`), so `--check`, the inspector's run and the body arm compose one drawing (read; S14, S17 and S18 cases run).

What matched: S15 holds and its cases can fail. With the drawing left out of `compared`, the three rows of `test_refuses_a_body_whose_drawing_differs_from_the_records`, `test_accepts_a_body_with_the_path_section_written_and_checked` and the chain case failed (executed, Probes row 4). The `[edited]` row now asserts the sentence `the records give ..., a line` that names the drawn line, at `tests/skills/test_pr_body.py:2843-2849`, where its first form at `c48ad86e` accepted either of two sentences.

What matched: S16 holds at a merge of the base, by `test_accepts_the_same_drawing_after_the_gate_the_inspection_and_a_merge` (run), and the shipped `templates/setup/hygiene.yml:81` and this repository's `.github/workflows/hygiene.yml:41` check out with `fetch-depth: 0`, which G12's reading of the frame's history needs (read).

What matched: S19 holds. `test_refuses_a_round_record_its_reader_refuses_with_no_section` shows `agentic pr-body` refusing a round record at its line and writing nothing (run).

What matched: *Scope* item 1 and row A12 hold. The drawing's logic stands in `run_path.py`, and `pr_body.py` adds only the section's layout (`_path`, `DRAWN`, `PATH_*`) and two calls into `run_path.py#section`, which is wiring (read).

What matched: *Scope* items 3 and 5. Both READMEs carry one row each, and the layout sentences of `chain_check.py`'s body arm, `skills/code-review/gate-to-pull-request.md`, `skills/writing-style/outside-the-review.md`, `skills/commit-pr-convention/SKILL.md` and both READMEs are rewritten in place. `skills/code-review/orchestration.md:570-578` still states only what stays true (read, and `git grep` for the fold's wording over `agents`, `skills`, `templates`, `lib` and the READMEs).

What matched: `## Rule changes` parses and each `from` resolves, since the tree's `chain_check.py --worktree` reads it and printed no notice on a line of `frame/design.md` (executed). No test pin or copy notice was printed.

Each new test was read against its group. `test_refuses_a_drawing_line_as_a_records_line` (`tests/skills/test_pr_body.py:1277-1282`) holds that the test helper `unsourced` accepts the fixture's drawing only, which keeps `test_accepts_only_lines_of_the_records_or_of_fixed` meaningful; the round counts that as covering something the group does not, and opens no finding on it. The name and docstring of `test_accepts_the_command_through_agentic_with_stderr_for_what_it_missed` (`tests/skills/test_run_path.py:657-670`) say it runs `agentic path`, while it runs the script by its path; the row of `agentic.py` is held by `tests/skills/test_agentic.py:3776`, so this is a name that claims more than it pins and no finding. The `--help` line of `--check` and its `matches:` line (`pr_body.py:1658-1660`, `:1688-1692`) do not name the drawing; both stay true of a drawing read from the records, so neither is a finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub's page and a Markdown preview render the Mermaid block, with `#` in an edge label such as `round-1#1` | `gaps.md` rows 1 and 3; `frame/questions.md` Q2 | the person of Q2 |
| The `tests` workflow's Windows and Linux legs over both phases, whose cases run real git in a temporary repository | `gaps.md` row 2 | the orchestrator |
| The pull request's check over a body with the section at GitHub's merge ref | `gaps.md` row 4 | the orchestrator, from the pull request's own `hygiene` run |
| How the inspector weighs a body whose drawing holds `phases not read`, in the real eval harness | finding 5 | the orchestrator, where it runs the inspector cases |
| The broad gate. The phase records label the suite as not run, and `gaps.md` `## Not done` says so, which is honest | `gaps.md` `## Not done` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round1_probe.py -q -s -p no:xdist -p no:randomly`, case 1: one round whose finding is closed `rejected`, drawn by `flow`, and `chain_check.py#channel` over the record | `flow` gave `routing`, `frame`, `phase 1`, `round 1`, `fix 1`, `gate now`, `inspection`; `channel` printed "a verifying round is owed" |
| the same run, case 2: a round closed `fixed abcdef2`, a gate run block and `Verdict: cleared` | `flow` gave `round 2 now` before `gate` and `inspection` |
| the same run, case 3: a round with `severity: must"x` and `severity: 높음`, through `section` | the section held `d4 -->\|"yes: 1 must"x 1 높음"\| e4` |
| `pr_body.py#compared` patched to pass `()` in place of `RUN_PATH.section(item)`, then `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py -q -p no:randomly -k "drawing_differs or path_section"`; file restored | 5 failed, 1 passed: the `[edited]`, `[missing]` and `[stale]` rows, the write-and-check case and the chain case failed |
| `run_path.py#section` patched to drop each `frame changed` step, then `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/evals/test_rule_cases.py -q`; file restored | 559 passed, so no case failed |
| `python3 skills/code-review/scripts/run_path.py agentory/threads/1796021870-a-frame-states-the-plan` | exit 0; `23 round 7 now`, `24 gate` with its `run:` line, `25 inspection` with `cleared? yes`; one stderr line naming the plan's phase table as not read |
| `python3 skills/code-review/scripts/run_path.py` with no argument, on this work item's branch at `1bc73340f` | exit 0; `frame changed` for `f999215da`, `ab71833f0` and `494ee64c5` at 3 to 5, then `phase 1` at 6, `phase 2` at 7 and `round 1 now` at 8 |
| `git merge --no-edit a7563addb` in the clone, then the narrow suites of `run_path.py`, `pr_body.py`, `chain_check.py`, `rule_cases.py` and `lib/finding_chain.py` | the merge was clean, and 585 passed; the clone was returned to `1bc73340f` |
| `bin/agentic layout --check`, and `bin/test` over the four behaviour modules phase 2 names | exit 0, 172 files read and 0 refused; 124 passed, 19 skipped |
