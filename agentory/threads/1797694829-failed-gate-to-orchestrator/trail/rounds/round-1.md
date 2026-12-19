# Review round 1: 1797694829-failed-gate-to-orchestrator

```aicd
target: ee18ad6a1 against 4512b5580
```

This is the first round of the work item, so it carried no fact from an earlier round: every verdict below was reached at `ee18ad6a1`. The base is `origin/release/next`, which resolved to `4512b5580`, the merge base of the branch. The round read the issue (#2041) and `routing.md`, then the diff of `agents/inspector.md`, `docs/forms/the-inspection.md`, `skills/code-review/gate-to-pull-request.md` and `tests/behaviour/test_the_inspector_inspects.py` with the code they call (`skills/verify/scripts/broad_gate.py`, `skills/verify/scripts/gate_file.py`, the inspector's steps 2 to 5 and its re-run rule), and only then the work item's records.

## Findings

### 1. The orchestrator's text says the inspector after a failed gate always audits as a first run, which is false wherever `inspection.md` already holds a verdict block

```aicd
severity: should
kind: promise not shown
location: `skills/code-review/gate-to-pull-request.md:305-310`
evidence: read `skills/code-review/gate-to-pull-request.md:280-285`, `skills/code-review/gate-to-pull-request.md:305-310`, `agents/inspector.md:62-65`, `agents/inspector.md:429-481`; executed `git grep -n -F "to read on from" -- agents skills docs tests`
```

Why it matters: the build rewrote the sentence that told the orchestrator how the repair of a failed gate is read. The old sentence said the inspector's next run reads the repair's diff as `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* states. The new one, at `skills/code-review/gate-to-pull-request.md:308-310`, says "the inspector spawned beside the next run audits as a first run does, since the failed run left it no verdict block to read on from". That is true only where `inspection.md` holds no verdict block at all.

Two ordinary cases hold a block. In the first, an earlier inspection of the same work item withheld on a claim, the repair was made, and the gate beside the second inspector failed. In the second, the case acceptance row A5 of `frame/design.md` names, an inspector of an earlier release wrote `withheld reason: no broad run at HEAD` beside the failed run, and `skills/code-review/gate-to-pull-request.md:282-285` has the orchestrator commit that block. In both cases step 2 of `agents/inspector.md` (`agents/inspector.md:62-65`) sends the next inspector to the re-run rule, and that rule reads the block and the commits since (`agents/inspector.md:429-481`). It does not audit as a first run.

A5 promises that the orchestrator answers the earlier release's block "as the section states today". `frame/plan.md` *Operational impact*, in its paragraph on an orchestrator and an inspector of different releases, says the same with "as before". The sentence the section held for that answer is the one the build replaced. So the code does not keep A5, and no case holds it. The reader who acts on the new sentence is the orchestrator, and also #2043: H1 to H3 name #2043 as a reader, and it removes from `agents/inspector.md` what this item leaves dead. A reader told that no block survives a failed gate may take the re-run rule's handling of a `no broad run at HEAD` block for dead text, though A5 still needs it.

The search printed one line, `skills/code-review/gate-to-pull-request.md:310`. It is a sample under contract rules 12 and 19, since a statement of the same fact in other words escapes it. `frame/design.md` G9 and the first row of `frame/plan.md` *Alternatives considered* make the same claim of "audits whole" as cost reasoning, and this round lists them as a nit below.

```markdown
A repair of the failure takes one of the three readers the paragraph
opening **Commit `inspection.md`; a verdict other than `cleared` opens no
pull request.** gives it. The inspector spawned beside the next run reads
`inspection.md` as its step 2 states: where the file holds no verdict
block, it audits as a first run does, and where it holds one, as an
earlier inspection of the work item or an inspector of an earlier release
beside the failed run left it, it reads that block and the commits since,
the repair's among them, as `agents/inspector.md` *The inspection covers
HEAD, and a re-run audits what came after* states. On the
broad run's exit 2 nothing ran, and the inspector beside it is stopped as
at exit 1; a refusal about the key goes to a person, as
*A refusal about the `Broad gate` key* below says.
```

The fix pass also adds an assertion to `tests/behaviour/test_the_inspector_inspects.py#test_a_failed_gate_reaches_the_orchestrator_and_no_verdict` that holds the citation of the re-run rule in this sentence, and shows it red with the old sentence in place.

```aicd
verdict: fixed a91715ff3
answer: The sentence of `skills/code-review/gate-to-pull-request.md` on the inspector after a failed gate's repair now has it read `inspection.md` as its step 2 states: a first run's audit where no verdict block stands, and the re-run rule of `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* where one stands, an earlier inspection's or an earlier release's inspector's beside the failed run, which keeps A5. `tests/behaviour/test_the_inspector_inspects.py#test_a_failed_gate_reaches_the_orchestrator_and_no_verdict` holds the citation, seen red with `bin/agentic red --from ee18ad6a1 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -k 'failed_gate_reaches or broad_gate_to_the_broad_run'" agents/inspector.md skills/code-review/gate-to-pull-request.md`, which ended `agentic red: red (exit 1 with the paths as ee18ad6a1 holds them, exit 0 at HEAD a91715ff3; ...)`. The finding's search, `git grep -n -F "to read on from" -- agents skills docs tests`, run again at `4fc46fdd9`, prints no line. The same claim in `frame/design.md` G9 and the first row of `frame/plan.md` *Alternatives considered* is corrected by the orchestrator's correction row committed in `2901d1d8a` (the round's nit); `git grep -n -I -E "audits whole|second whole audit" -- agents skills docs ':!docs/experiments'` prints no line.
```

### 2. `## Removes` names a narrowing of `test_a_record_with_no_run_yet_is_read_again_after_the_gate` that the build never made and the base never held

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/design.md`, `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/plan.md`
evidence: executed `git diff 4512b5580...ee18ad6a1 -- tests/behaviour/test_the_inspector_inspects.py`; `git show 4512b5580:tests/behaviour/test_the_inspector_inspects.py | grep -n "once it returns\|spawned beside it reads\|so its verdict is"`; read `tests/behaviour/test_the_inspector_inspects.py:1347-1395`
```

Why it matters: the fourth row of `## Removes` says "The assertions on the verdict of an inspector spawned beside a failed run and on its commit" leave `tests/behaviour/test_the_inspector_inspects.py#test_a_record_with_no_run_yet_is_read_again_after_the_gate`. The diff does not touch that case. At the base it asserted three facts: the answer to a `no broad run at HEAD` verdict once the gate has recorded a run, the lead **On the broad run's exit 1 spawn nothing more.**, and the citation of the three readers of a repair. All three still stand in the tree and are still asserted. The search over the base's file for the removed sentences ("once it returns", "spawned beside it reads", "so its verdict is") printed nothing. No case at the base pinned the verdict or the commit that the paragraph's old sentences stated, so nothing was narrowed.

Two readers act on the row. `agentic pr-body` copies `## Removes` into the pull request body, where a person deciding the merge reads that an existing test lost assertions. The inspector, at step 3 of `agents/inspector.md`, confirms for every `## Removes` row that nothing of it stands in the tree, and at step 4 reads `## Removes` against HEAD. A row that names a removal HEAD shows never happened is a sentence HEAD contradicts. The second row of *Judgments of the run* grounds the raise to three rounds on "the third and fourth rows", each said to narrow an existing test. The third row alone grounds the raise, so the route stands. The grounds cell still states the same false fact to the settle, which reads that table for what each judgment cost and caught.

```markdown
In `frame/design.md` `## Removes`, delete the fourth row (the one whose
coordinate is
`tests/behaviour/test_the_inspector_inspects.py#test_a_record_with_no_run_yet_is_read_again_after_the_gate`).
The paragraph's old sentences on the verdict and its commit are the first
row's, and no case held them.

In `frame/plan.md` *Judgments of the run*, the orchestrator writes a
correction row, since the second row is its record of the raise:

| 2026-12-20 | Which frame statement this corrects: `frame/plan.md` *Judgments of the run*, the second row, whose grounds name the third and fourth rows of `frame/design.md` `## Removes` as narrowing an existing test. The third row narrows `tests/behaviour/test_the_inspector_inspects.py#test_step_5_reads_the_gate_record_and_runs_nothing`, and it alone grounds the raise to the default of three; the fourth row named no assertion the base held and is gone. | Round 1, finding 2: the diff leaves `#test_a_record_with_no_run_yet_is_read_again_after_the_gate` unchanged. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
```

```aicd
verdict: fixed 2901d1d8a
answer: The fourth row of `frame/design.md` `## Removes` is gone, and the orchestrator's correction row of `frame/plan.md` *Judgments of the run* says the third row alone grounds the raise to the default of three, which stands.
```

### 3. A8's run, which the plan gives the build, is not shown, and the command the plan names cannot show it

```aicd
severity: should
kind: promise not shown
location: `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/plan.md`, `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/design.md`, `agentory/threads/1797694829-failed-gate-to-orchestrator/trail/phases/phase-1.md`, `agentory/threads/1797694829-failed-gate-to-orchestrator/gaps.md`
evidence: executed `bin/agentic pr-body agentory/threads/1797694829-failed-gate-to-orchestrator --records`; `bin/agentic pr-body <scratch>/item-copy --records` and `bin/agentic pr-body <scratch>/item-copy --body <scratch>/body.md --base origin/release/next`, `<scratch>` being the round's scratch directory and `item-copy` a copy of the work item's directory with a title-prefix row added; read `skills/code-review/scripts/pr_body.py:427`
```

Why it matters: A8 serves the issue's second *Done when* item, that the body states the wait's cost before and after, or why it stays. The *Verified by* cell of phase 1 gives its run to the build: "the build runs `bin/agentic pr-body <item> --records` on the working tree, and its output holds the text of *Operational impact* (A8)". A8's *Verifiable how* cell says the same. `trail/phases/phase-1.md` labels no such run, and `gaps.md` holds no row for it.

The run cannot show A8 as the cell writes it. `--records` writes nothing of the body. On the copy with the prefix row added, its whole output was the one line `composes: the records of <scratch>/item-copy give the part below ## From the records`, and it exited 0, so no output of it holds the text. At `ee18ad6a1` it exits 1, refusing `frame/plan.md` for the missing row whose `Judgment` cell opens with `Which prefix the pull request's title takes:`. That row is the orchestrator's to write before the preflight, so this refusal is not a finding in itself. The form that writes the body, `--body`, refused on the copy because `pr.md` is not there, and `pr.md` is written only after the verdict. So no run before the verdict shows the body holding the text.

What the round read does hold A8 in substance. *Operational impact* states what the wait costs, why it stays, and what a failed gate costs before and after, and `skills/code-review/scripts/pr_body.py:427` names the section the body copies. The finding is the promise's owed run, which neither stands nor can stand where the cell puts it.

```markdown
A correction row of `frame/plan.md` *Judgments of the run*, written by the orchestrator:

| 2026-12-20 | Which frame statement this corrects: `frame/plan.md` *Phases*, phase 1, the *Verified by* cell's sentence on the second *Done when* item, and `frame/design.md` A8's *Verifiable how* cell. `agentic pr-body <item> --records` prints no body, and `--body` refuses before `pr.md` stands, so A8's run is the orchestrator's: the body that `agentic pr-body <item> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>` writes after the verdict holds the text of `frame/plan.md` *Operational impact* above the fold. | Round 1, finding 3. | `skills/code-review/SKILL.md` *A promise is read four ways* |

A row of `gaps.md` `## Not verified`:

| A8: the pull request body that `agentic pr-body <item> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>` writes after the verdict holds the text of `frame/plan.md` *Operational impact* above the fold | the orchestrator, when it writes the body after the verdict |

`trail/phases/phase-1.md`, under `## What this phase found`, gains one bullet
saying that the run of the cell was not taken and why, citing the correction row.
```

```aicd
verdict: fixed 2901d1d8a
answer: The orchestrator's correction row of `frame/plan.md` *Judgments of the run* gives A8's run to the orchestrator after the verdict, through `agentic pr-body <item> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>`, and the *Verified by* cell of phase 1 states it in place. `a91715ff3` adds the row of `gaps.md` `## Not verified` that names the orchestrator for it. `trail/phases/phase-1.md` states what phase 1 found at `b1105cd57` and holds no sentence on A8's run, so it is left as it reads.
```

### 4. Statements of the old verdict beside a failed gate are left standing in step 4 and in a case's docstring

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:198-203`, `tests/behaviour/test_the_inspector_inspects.py:609-615`
evidence: executed `git grep -n -i -E "failed or was stopped|keeps the verdict|keeps its verdict|that step's .no broad run" -- agents skills docs tests`; read `agents/inspector.md:198-203`, `agents/inspector.md:347-361`, `tests/behaviour/test_the_inspector_inspects.py:605-620`
```

Why it matters: contract rule 19 has a change remove, in the same commit, every other sentence, case and comment stating the fact it amends. The search printed three lines. Two of them state the old fact.

- `agents/inspector.md:201-203`, step 4: "where step 5 finds no broad run at the audited commit, that step's `no broad run at HEAD` is the verdict and the row adds no reason". With the gate's PID named, step 5 now writes no verdict and hands back (`agents/inspector.md:347-355`). An inspector beside a failed gate reads step 4 before step 5, and this sentence tells it that its verdict there is `no broad run at HEAD`. `frame/design.md` *Scope* puts the inspector's other steps out of scope for #2043, and `trail/phases/phase-1.md` says the same of these sentences. That defers a false sentence to another item's merge, a state outside this branch. Until #2043 merges, the release branch carries both readings. The fix is one clause.
- `tests/behaviour/test_the_inspector_inspects.py:612-615`, the docstring of `test_step_5_reads_the_gate_record_and_runs_nothing`, says the step "gives `withheld reason: no broad run at HEAD` where the record holds no run block at that commit, as while the gate failed or was stopped". The case now asserts the opposite beside a named PID. `frame/design.md` `## Removes`, third row, removed the assertion and left the sentence that describes it. The next builder who edits the case reads that sentence as what the case holds.

The third line the search printed, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:92`, still holds for a spawn with no PID, which is the verdict that case asserts. The search is a sample under contract rules 12 and 19.

```markdown
`agents/inspector.md`, step 4, the broad run's row:

   beside this spawn. It gives no `withheld` reason here, and where step 5
   finds no broad run at the audited commit, step 5 says what follows:
   with the gate's PID named you hand back with nothing written, and with
   none, `no broad run at HEAD` is the verdict and the row adds no reason.

`tests/behaviour/test_the_inspector_inspects.py`, the docstring of
`test_step_5_reads_the_gate_record_and_runs_nothing`, in place of
"and gives `withheld reason: no broad run at HEAD` where the record holds
no run block at that commit, as while the gate failed or was stopped, with
the audit's rows standing and its own reasons after that one.":

        audited commit. Where the record holds no run block at that commit,
        it hands back with nothing written where the prompt named the
        gate's PID (#2041), and gives `withheld reason: no broad run at
        HEAD` where it named none, with the audit's rows standing and its
        own reasons after that one.
```

```aicd
verdict: fixed a91715ff3
answer: Step 4 of `agents/inspector.md`, in the broad run's row, now says step 5 decides what follows: with the gate's PID named the inspector hands back with nothing written, and with none `no broad run at HEAD` is the verdict. `tests/behaviour/test_the_inspector_inspects.py#test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` holds the clause, seen red in the same `agentic red` run as finding 1, and the docstring of `#test_step_5_reads_the_gate_record_and_runs_nothing` states both cases. `4fc46fdd9` and the two commits before it rewrap the paragraph within the line limit `tests/behaviour/test_docs_line_wrap.py` holds. The finding's search, run again at `4fc46fdd9`, prints one line, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:92`, which states the verdict for a spawn with no PID and holds. The last bullet of `trail/phases/phase-1.md` says the step 4 sentences are #2043's to rewrite; that was true at `b1105cd57` and HEAD now holds the rewrite. The account of the pass's read: at `4fc46fdd9`, `bin/agentic range agentory/threads/1797694829-failed-gate-to-orchestrator --from ee18ad6a1 --out <scratch>/range.txt` printed `agentic range: ee18ad6a1df7aa0d5043aa0076a93dfd16e879d3..4fc46fdd99b454cfb4696a72c8da795a4ae6a23d` and `wrote: <scratch>/range.txt, 503 lines`, `<scratch>` being the orchestrator's scratch directory for the work item; the read reached line 503, the file's last. It leaves no statement HEAD contradicts standing but the phase record's sentence above. The narrow set at `4fc46fdd9`: `bin/test` over the 29 test files phase 1 ran, `1623 passed, 23 skipped`, and the `Fast checks` key's command, exit 0. The sample across the tree is the searches each close above names, by the words of the rule each fix reworded; it reaches `agents`, `skills`, `docs` and `tests`, and the part it did not reach stands in `evals/` and `README*.md`, which state the side-by-side start and no verdict beside a failed gate.
```

## Confirmations

What matched: whether the change does what the issue asks in its first item and first *Done when* item. Read: beside a named PID, step 5 writes nothing and hands back (`agents/inspector.md:347-355`). The orchestrator stops the spawn on any exit other than 0 and on a gate gone with no exit file, and commits no verdict block (`skills/code-review/gate-to-pull-request.md:272-286`). The policy sentence was added at `docs/forms/the-inspection.md:13-16`. The issue's second and third items are readings, answered in `frame/design.md` G2, G4 and G5. Finding 3 holds what is open of the second *Done when* item.

What matched: whether what worked before still works. Read: the gate exits 1 only where it appends no run block, and exits 0 on a passed run and on a run recorded over files the base fails (`skills/verify/scripts/broad_gate.py:510-545`), so the stop on a non-zero exit stops no inspector that a recorded run needs. The spawn with no PID keeps `Verdict: withheld reason: no broad run at HEAD` (`agents/inspector.md:356-361`). The exit-0 path keeps its commit of both records, and a hand-back beside an exit of 0 gets a spawn with no PID (`skills/code-review/gate-to-pull-request.md:205-209`). A refused write of `trail/gate.md` raises before any write (`skills/verify/scripts/gate_file.py:202-212`), and the stop at any non-zero exit covers it.

What matched: whether the tests protect the change, with the seam the diff narrows broken. The removed assertions held that a spawn with no PID gets the verdict. The round took that verdict out of the bullet for a spawn with no PID, and two cases failed (the first row of `## Probes`).

The round named its own axes besides the table's. It read the race between the orchestrator's stop and the inspector's read: step 5 writes only after it reads, so no ordering writes a block. It read two work items in one session (A7) and a session that resumes after a failed gate (A3). No finding came of them.

The build hands the broad gate over as `unverified` with the orchestrator named in `gaps.md` `## Not verified`, and that label is honest. The run on the real path of A1 and A2 is the orchestrator's before the preflight, as the plan's cell and the row of `gaps.md` both say.

## Nits

| What differs | Location |
|---|---|
| G9 says "the spawn after it audits whole", and the first row of *Alternatives considered* says the same of each failed gate. Where `inspection.md` already holds a verdict block, the spawn after the repair takes the re-run rule (finding 1). The figures stand as an upper bound, so no reader acts wrongly on them. | `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/design.md` *Grounding*, G9; `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/plan.md` *Alternatives considered*, first row |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the orchestrator's harness can stop a background inspector spawn, and what a stopped spawn leaves. The plan leaves the form to the build, and H1 gives the same result where no stop arrives. | `skills/code-review/gate-to-pull-request.md:272-276` | the orchestrator, at the run on the real path that `gaps.md` names |

## Probes

| Command | Result |
|---|---|
| Break: in `agents/inspector.md`, the bullet for a spawn with no PID rewritten to hand back in place of `Verdict: withheld reason: no broad run at HEAD`, through the `Edit` tool, then `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_a_run_that_failed_only_at_the_base_is_read.py -q -p no:randomly`, then restored | exit 1: `test_step_5_reads_the_gate_record_and_runs_nothing` and `test_step_5_opens_the_supporting_file_for_either_line_and_for_no_other_record` failed, 53 passed; `git status --porcelain` printed nothing after the restore |
| `bin/agentic pr-body agentory/threads/1797694829-failed-gate-to-orchestrator --records` | exit 1: `refused: ... frame/plan.md: holds no row under ## Judgments of the run, and the body quotes the one row whose Judgment cell opens with Which prefix the pull request's title takes:` |
| `bin/agentic pr-body <scratch>/item-copy --records`, the copy holding a prefix row the round added | exit 0, one line of output: `composes: the records of <scratch>/item-copy give the part below ## From the records` |
| `bin/agentic pr-body <scratch>/item-copy --body <scratch>/body.md --base origin/release/next` | exit 1: `refused: ... pr.md: is not there; the orchestrator writes it once inspection.md reads cleared` |
