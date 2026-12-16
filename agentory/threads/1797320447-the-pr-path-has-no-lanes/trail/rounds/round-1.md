# Review round 1: 1797320447-the-pr-path-has-no-lanes

```iadd
target: 0607ba6a against f0ad3b7a
```

This is the first round, so no earlier round's fact is carried: each fact below was read or run at `0607ba6a` this round. `<clone>` stands for this round's `git clone --no-local` of the branch at `0607ba6a`, in the proofer's scratch directory, where every probe and break ran through `bin/test` and `bin/agentic` of the clone.

## Findings

### 1. `agentic path --mermaid` colours an inspection answered `undecided` as a pass

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/run_path.py:337-339`, `skills/code-review/scripts/run_path.py:1303-1306`, `skills/code-review/scripts/run_path.py:180-183`, `agentory/threads/1797320447-the-pr-path-has-no-lanes/changelog.md:3`, `tests/skills/test_run_path.py:2835`
evidence: executed `bin/test tests/skills/test_tmp_round1.py -p no:xdist -s -q` in `<clone>`, case `test_tmp_undecided_inspection_class`; executed `git grep -n -F -e "answered otherwise" -e "Every other answer passes" -e "every other answer as a pass" 0607ba6a -- .`; read `docs/forms/the-inspection.md:72`, `lib/fields.py:102-104`
```

Why it matters: the issue asks for colour "for a pass or a refusal", and the README row of `agentic path` now says the drawing shows "a decision's pass and refusal in two colours". An inspection has three verdicts (`lib/fields.py:102-104`). `undecided` is neither a pass nor a refusal: it is a question waiting for the owner, and the pull request's check fails on it as it fails on `withheld` (`docs/forms/the-inspection.md:72`). `_mermaid_form` puts every decision that is not in `REFUSALS` into the `pass` class (`run_path.py:1303-1306`). So the probe's work item, whose only inspection reads `undecided`, printed `class d4,dinspection1 pass`, and its `cleared?` diamond is drawn green beside the label `undecided`. A person runs `agentic path` to see how far a stopped run has got. The colour then tells that person the inspection passed when the run is in fact waiting on their answer. The body's section draws no inspection, so only the command's output shows this.

The frame told the build to do this: `frame/design.md` H1 (line 93) and S3 (line 76) put each decision "answered otherwise" in the second class, and `trail/phases/phase-1.md` records the `undecided` case as a gap it filled "as the sentence reads". The search above printed the statements of the rule: `run_path.py:182` (docstring), `run_path.py:338` (comment), `changelog.md:3`, `frame/design.md:76`, `frame/design.md:93`, and the phase-1 record. The phase record is not a record a later step acts on. A search on these words is a sample: a statement in other words escapes it. The snippet covers the code, the docstring, the comment and the changelog. H1 and S3 are frame sentences, and the orchestrator owes them a correction row. The case `test_accepts_a_pass_and_a_refusal_in_two_classes` keeps its assertions, and a new case beside it pins the `undecided` answer.

```python
# run_path.py, the constants: the answers of a decision that refuse, a round
# with findings and an inspection that withheld, and those that pass, a round
# with none and an inspection that cleared. An inspection answered
# `undecided` waits on a person and is in neither class.
REFUSALS = {(FINDINGS_QUESTION, YES), (CLEARED_QUESTION, "no")}
PASSES = {(FINDINGS_QUESTION, "no"), (CLEARED_QUESTION, YES)}

# run_path.py, _mermaid_form:
                if (question, answer) in REFUSALS:
                    refused.append(f"d{key}")
                elif (question, answer) in PASSES:
                    passed.append(f"d{key}")

# run_path.py, the module docstring's sentence at line 181, rewritten:
# A decision answered `yes` to `findings?` or `no` to `cleared?` is in one
# `classDef` class, `refusal`, one answered `no` to `findings?` or `yes` to
# `cleared?` in another, `pass`, and an inspection answered `undecided` in
# neither; the marked step keeps its own, `now`.

# changelog.md line 3, the sentence rewritten:
# A decision answered `yes` to `findings?` or `no` to `cleared?` is coloured
# as a refusal, one answered `no` to `findings?` or `yes` to `cleared?` as a
# pass, and an inspection answered `undecided`, which waits on a person, is
# left uncoloured.

# tests/skills/test_run_path.py, Test_draw, beside
# test_accepts_a_pass_and_a_refusal_in_two_classes:
    def test_accepts_an_undecided_inspection_in_neither_class(self, repo):
        """S3: an inspection answered `undecided` waits on a person, so its
        decision is in neither the pass class nor the refusal class."""
        item = build(
            repo,
            plan_text=plan([(1, "")]),
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection=verdict("undecided"),
        )
        lines = self.block(drawn(item, True))
        held = [
            line for line in lines
            if line.startswith("    class ") and "dinspection1" in line
        ]
        assert held == [], held
```

```iadd
verdict: fixed 3f81146c
answer: Built as the frame's first correction row states, from the snippet read against `run_path.py#_mermaid_form`: `PASSES` beside `REFUSALS`, the `else` arm made `elif (question, answer) in PASSES`, so an inspection answered `undecided` is in neither class; the comment above the constants, the module docstring's sentence (wrapped in `6f9c616d`) and `changelog.md` say so. The fix adds a branch and replaces no mechanism. The new case `tests/skills/test_run_path.py` `Test_draw::test_accepts_an_undecided_inspection_in_neither_class` is seen red against `run_path.py` as `51b27ec8` holds it, failing on the line that finds `dinspection1` in the pass class: `bin/agentic red --from 51b27ec8 --tests "bin/test tests/skills/test_run_path.py -q -p no:cacheprovider -k test_accepts_an_undecided_inspection_in_neither_class" skills/code-review/scripts/run_path.py` printed `agentic red: red (exit 1 with the paths as 51b27ec8 holds them, exit 0 at HEAD ddb75cdf; 0 of 1 paths did not stand at 51b27ec8, and 0 files of HEAD's were taken out; 3.5s)`. Mutation claim, breaking the `elif` back to `else`, `PASSES` without `(CLEARED_QUESTION, YES)` and `PASSES` without `(FINDINGS_QUESTION, "no")`: `bin/agentic mutate skills/code-review/scripts/run_path.py --replace '                elif (question, answer) in PASSES:' '                else:' --replace <the two others> --tests "bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -x -q -p no:cacheprovider" --out <scratch>/mutants-run_path`, `<scratch>` being this fix pass's scratch directory, printed `agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (94.5s)`; the existing `test_accepts_a_pass_and_a_refusal_in_two_classes` keeps its assertions. The evidence's `git grep -n -F -e "answered otherwise" -e "Every other answer passes" -e "every other answer as a pass" -- .`, run again at `6f9c616d`, still prints `frame/design.md:76` and `:93`, which the frame's first correction row corrects; `trail/phases/phase-1.md:11`, a record of its phase's commit that says `undecided` is in the pass class, where HEAD now puts it in neither; and `trail/rounds/round-1.md:17` and `:22`, the finding itself. `README.md`'s row of `agentic path`, "a decision's pass and refusal in two colours", still holds. `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -q` at `6f9c616d` printed `422 passed`.
```

### 2. *Scope* item 6 and plan rows A5 and A6 name another drawer than the one the build's orchestration obtains, and the build is the right one

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797320447-the-pr-path-has-no-lanes/frame/design.md:55`, `agentory/threads/1797320447-the-pr-path-has-no-lanes/frame/plan.md:28`, `agentory/threads/1797320447-the-pr-path-has-no-lanes/frame/plan.md:31`
evidence: read `skills/code-review/orchestration.md:44-65`, `skills/code-review/orchestration.md:275-295`, `agentory/threads/1797320447-the-pr-path-has-no-lanes/trail/phases/phase-3.md:7-13`, `agentory/threads/1797320447-the-pr-path-has-no-lanes/frame/plan.md:68`
```

Why it matters: *Scope* item 6 has the orchestrator resume "the crafter that built the last phase". Row A5 chooses "the builder that built the last phase", and row A6 rejects a fresh crafter. The paragraph the build wrote (`skills/code-review/orchestration.md:275-295`) obtains the drawing from the implementer, as the paragraph opening **A fix pass resumes the implementer** (`orchestration.md:44-65`) defines it. That implementer is the crafter that made the last build phase or the last fix pass. It is resumed below the context threshold that paragraph states. At or above the threshold, or where its session no longer exists, a fresh crafter is spawned with the phase records. Phase 3 records this departure and asks for a correction row. `frame/plan.md` *Judgments of the run* holds none at the target: its one row, at line 68, is the reading at the spawn.

This round judges the build right, on three grounds:

- A5's own ground is that "resuming the last crafter spends the context that already holds the code". Where a fix pass after the last phase was a fresh spawn, the crafter that holds the final code is that fix pass's crafter, and the crafter that built the last phase does not hold it.
- A6 rejects a fresh spawn on cost alone, against a resume that can be made. A resume past the threshold, or of a session that is gone, is the case the fix-pass paragraph already answers with a fresh spawn. The frame leaves that case with no drawer.
- Phase 3's own *Verified by* run (a) spawns a crafter from a clone of the branch, and does not resume one.

The frame is the record a later reader acts on. The inspector holds the build to the frame's sentences, and the settle reads `chosen` rows for what the run decided. Either of them, reading *Scope* item 6 and A5 uncorrected, would withhold over a correct paragraph or settle the guidance onto the narrower drawer. A correction row makes the frame state what the build does, by the paragraph opening **A correction row is what the frame states.** of `skills/implement/SKILL.md`.

```markdown
| 2026-12-16 | Which frame statement this corrects: `frame/design.md` *Scope* item 6, and `frame/plan.md` *Alternatives considered* rows A5 and A6. Where `## User flow` owes the drawing, the orchestrator obtains `user-flow.md` from the implementer, as the paragraph opening **A fix pass resumes the implementer** of `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* defines it: the crafter that made the last build phase or the last fix pass, resumed below that paragraph's threshold, and a fresh crafter handed the phase records at or above it or where that session no longer exists. Where `routing.md` answers `Implementation` with `the session`, the orchestrator draws it itself. | A5 chose the resume because the resumed context holds the final code, and after a fix pass that context is the fix pass's crafter's. A6 rejected a fresh spawn on cost where a resume can be made; past the threshold or after the session ends, none can. `trail/phases/phase-3.md` records the departure, and round 1's finding 2 judged the build right. | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* |
```

```iadd
verdict: fixed 51b27ec8
answer: No code changes: the frame's second correction row of `frame/plan.md` *Judgments of the run*, committed in `51b27ec8` (read with `git merge-base --is-ancestor 51b27ec8 HEAD`, exit 0), corrects *Scope* item 6 and rows A5 and A6 to what phase 3 built in `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*: the implementer, as the paragraph opening **A fix pass resumes the implementer** defines it, resumed below its threshold, a fresh crafter handed the phase records at or above it or where that session is gone, and the orchestrator itself under `the session`. The paragraph at HEAD says the same, so nothing of the tree was changed for this finding.
location: `agentory/threads/1797320447-the-pr-path-has-no-lanes/frame/plan.md`
```

### 3. An orchestrator whose route runs no round is never sent to obtain the drawing before the inspector

```iadd
severity: should
kind: frame gap
location: `skills/code-review/orchestration.md:275-295`, `skills/implement/orchestration.md:54-118`
evidence: read `skills/code-review/SKILL.md:17-25`, `skills/implement/orchestration.md:58-61`, `skills/implement/orchestration.md:827-844`, `skills/implement/orchestration.md:869-887`, `agentory/threads/1797320447-the-pr-path-has-no-lanes/frame/design.md:55`; executed `git grep -n -F -e "user-flow" -e "User flow" 0607ba6a -- skills/implement/orchestration.md skills/code-review/gate-to-pull-request.md` (exit 1, nothing printed)
```

Why it matters: the only instruction that has the orchestrator obtain `user-flow.md` stands in `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* (`275-295`). A session opens that file "before round 1" of a review run (`skills/code-review/SKILL.md:20-21`). Step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* is the order every route follows. It names the route where `Review` reads `straight to the PR` and no round runs (`58-61`), and it names no drawing. Neither does `skills/code-review/gate-to-pull-request.md`, which the orchestrator of every route opens; the search above printed nothing. The paragraph opening **Work whose done is a person's eye is not routed through review rounds** (`827-844`) can give such an item a frame through its `frame/questions.md` row, and keeps it out of rounds (`869-887`). That kind of work is the one most likely to change a flow a user follows. Where its `## User flow` owes the drawing, the orchestrator reaches the `--records` run and the inspector's spawn without being asked for the drawing. The inspector then withholds for a missing `user-flow.md`. The repair sentence ("Where an inspector's `withheld` verdict names `user-flow.md`, the orchestrator obtains the repair the same way") stands in the same unopened section, so who draws is left to the orchestrator's guess. That costs a whole inspection, and the drawer may then be the orchestrator under a `crafter` route.

*Scope* item 6 places the step in that one section, and nothing in the frame decides or leaves the route with no round. The orchestrator of that route breaks on it, so this is a gap of the frame and not a defect of the build.

```text
The choice the frame leaves open: where an orchestrator whose route runs no
round (Review `straight to the PR`, including the person's-eye work of
skills/implement/orchestration.md) learns that it obtains user-flow.md before
its `agentic pr-body <item> --records` run, and from whom. Each of these
places closes it, and the frame chooses one:
- step 2 of skills/implement/orchestration.md *Orchestrator: the order inside
  a ticket*, which every route reads, names the drawing before the --records
  run and cites the paragraph of skills/code-review/orchestration.md for who
  draws;
- the paragraph moves out of *Orchestrator: the run ends with a verifying
  round* into a file that every route opens at that step;
- the frame states that a work item whose design owes the drawing is never
  routed without rounds, and the routing text says so.
```

```iadd
verdict: fixed ddb75cdf
answer: Built as the frame's third correction row states: step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* now says that where `frame/design.md` `## User flow` owes the drawing, on every route, `straight to the PR` among them, the orchestrator obtains `user-flow.md` next, before its `agentic pr-body <item> --records` run, and cites the paragraph opening **Where `frame/design.md` `## User flow` says the work changes a flow** of `skills/code-review/orchestration.md` for who draws it and how it is committed, which stays the one home of who draws. The new case `tests/behaviour/test_the_inspector_inspects.py` `TestDefinition::test_step_2_of_the_ticket_obtains_the_drawing_on_every_route` pins the step's sentence, its place before the `--records` run and the cited paragraph's opening; it is seen red against the step as `51b27ec8` holds it, failing where it looks for the sentence: `bin/agentic red --from 51b27ec8 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:cacheprovider -k test_step_2_of_the_ticket_obtains_the_drawing_on_every_route" skills/implement/orchestration.md` printed `agentic red: red (exit 1 with the paths as 51b27ec8 holds them, exit 0 at HEAD ddb75cdf; 0 of 1 paths did not stand at 51b27ec8, and 0 files of HEAD's were taken out; 2.6s)`. Each pinned phrase is shown by a break of it alone; a first batch left the phrase "before the run below" unheld (the mutant "after the run below" survived), so `03edc5cb` pins it, and the batch run again: `bin/agentic mutate skills/implement/orchestration.md --replace 'on every route, `straight to the PR`' 'on a route with rounds, not `straight to the PR`' --replace <the two others> --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:cacheprovider -k test_step_2_of_the_ticket_obtains_the_drawing_on_every_route" --out <scratch>/mutants-orch-2`, `<scratch>` being this fix pass's scratch directory, printed `agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (2.8s)`. `changelog.md`'s process row names the step (`6f9c616d`). `trail/phases/phase-3.md` says step 2 "names no drawing", true of its commit `9a23f6ca`; at HEAD step 2 names it. `bin/test tests/text tests/behaviour -q` at `6f9c616d` printed `1442 passed, 24 skipped, 1 warning`, and the `Fast checks` command exited 0.
location: `skills/implement/orchestration.md`, `tests/behaviour/test_the_inspector_inspects.py`
```

## Confirmations

What matched: whether the change draws the path as the issue's item 2 asks, for the part the frame did not leave to the owner. Read `run_path.py:1272-1326` and ran `bin/agentic path --mermaid` in `<clone>` on two settled work items of the tree. Each printed one `flowchart LR` block of three `subgraph` lanes in the order the issue names. Routing stood with the person, the frame, phases and fixes with the parties that build, and rounds, gates and inspections with the parties that check, with each round's `findings? yes` in the `refusal` class. The renderer is GitHub's Mermaid, which the issue's *Asked* preface allows where three lanes read. Whether they read, and the edge back from a withheld inspection, are `frame/questions.md` Q1 and Q2 (below).

What matched: whether the body carries the flow the issue's item 3 asks for. Read `pr_body.py:1436-1448` (`_flow`), `pr_body.py:807` (`read_item`), `pr_body.py:1561-1563` (`_unfolded`) and `pr_body.py:1730-1731` (`_folded`). Every line of `user-flow.md` after its title is copied with its source `(user-flow.md, line)`, so it meets every refusal of a copied line. `_leaks` walks every file of the work item, so a machine path in the file is refused too. The section stands after the path's section, outside the fold, and is never folded. The inspector's step 4 (`agents/inspector.md:137-147`) withholds where the frame owes the drawing and it is missing or contradicted. The frame records the renderer and why (plan row A1).

What matched: whether what worked before still works. The text form of `agentic path` is untouched (`run_path.py:1244-1263` unchanged). The body's section keeps its steps, numbers, edges back and list, and only the layout lines of the block change. The two settled work items' drawings held every step and edge of the column in the lanes. A body composed by an earlier release now differs on those lines, which `pr_body.py`'s docstring and plan *Operational impact* state (S5). A work item with no `user-flow.md` gets no section and no line (`_flow` returns `[]`). A commit of `user-flow.md` alone after the last round touches only the work item's directory, so `chain_check.py`'s records arm owes no round for it (G7, read at `chain_check.py:77`). It is no closing record (`chain_check.py:397`), so a drawing after `cleared` lapses the inspection, as the new paragraph says.

What matched: whether the tests protect the seams the diff touches. Two breaks were run in `<clone>`, each restored after its run (`## Probes`). With `user-flow.md` taken out of `read_item`, four cases of `test_pr_body.py` failed. With the forward edge `n<k> --> n<k+1>` not written, 25 cases of `test_run_path.py` and `test_pr_body.py` failed, among them `Test_flow::test_accepts_the_steps_in_the_order_of_the_commits_they_name`. So the rewritten `read_flow`, which now walks the edges because the lanes group the nodes by kind, still holds the order the old helper held by node order.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub's Mermaid renderer parses the lane block and draws three readable lanes, an empty lane among them; no renderer ran this round | `frame/questions.md` Q1; `gaps.md` *Not verified* rows 1 and 2 | the owner, at this pull request |
| The issue's item 2 asks that a withheld inspection draw an edge back to the party that fixed it. The probe `test_tmp_withheld_then_inspection_edge` shows the build draws `dinspection1 -->\|"no"\| ninspection2`, inside the lane of the parties that check, and the body draws no inspection at all. The frame leaves both to the owner with their grounds (plan rows A3 and A4) | `frame/questions.md` Q2 | the owner, at this pull request |
| Phase 3's runs (a) and (b) on the real path, which the cell gives to the orchestrator after the last round | `gaps.md` *Not verified* rows 4 and 5 | the orchestrator |
| The suite, the repository-wide lint and the typecheck, labelled `unverified` by each phase as contract rule 2 has it; this round ran none of them | `agentory/config.json` `Broad gate` | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_run_path.py -q` in `<clone>`, to set up the runner before the breaks | 168 passed |
| `bin/agentic path --mermaid agentory/threads/1797314620-a-gaps-row-deferring-the-suite-reads-two-ways` and the same for `1797303089-the-inspector-withholds-before-the-gate-ends`, in `<clone>` | each exit 0, one `flowchart LR` block of three lanes; round decisions `yes` in `refusal`, `no` and `cleared? yes` in `pass` |
| `bin/test tests/skills/test_tmp_round1.py -p no:xdist -s -q` in `<clone>`, two cases run once | 2 passed. `test_tmp_undecided_inspection_class`: a lone `undecided` inspection printed `class d4,dinspection1 pass` (finding 1). `test_tmp_withheld_then_inspection_edge`: a `withheld` then `cleared` pair printed `dinspection1 -->\|"no"\| ninspection2` |
| Break: `USER_FLOW` taken out of the tuple of `read_item` in `pr_body.py`, through the `Edit` tool; `bin/test tests/skills/test_pr_body.py -q` | 4 failed, 249 passed: `test_accepts_every_line_after_the_title_in_a_section_of_its_own` and the three of `test_refuses_a_line_that_would_break_the_body_at_its_line_of_the_file`; restored |
| Break: the `elif after:` arm of `_mermaid_form` in `run_path.py` made `elif after and False:`, so no forward edge between two steps is written; `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py -q` | 25 failed, 396 passed, among them `Test_flow::test_accepts_the_steps_in_the_order_of_the_commits_they_name` and `Test_main::test_accepts_a_body_with_the_path_section_written_and_checked`; restored |
