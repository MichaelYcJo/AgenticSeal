# Review round 2: 1795946400-clean-base-merge-keeps-inspection

```iadd
target: e701d8da, fixes 3efa67b4..e701d8da
```

A verifying round over the diff of the last fixes, `3efa67b4..e701d8da`: the framer's fold `ba2ca98e`, the fix pass's `e363ac53` (code and guidance) and `805e52b8` (records), and the close blocks `e701d8da`. The range holds no merge (`git log --merges --oneline fd1de53d..e701d8da` printed nothing), so the code reviewed is the diff of those commits, read in a `git clone --no-local` of the branch worktree checked out at `e701d8da`. The records step 3 of `agents/proofer.md` names were read whole at that commit: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, both phase records and round 1. `Commit and pull request language` is English, so no `pr.<lang>.md` is owed. `pr.md`'s two quotes stand word for word as the first cells of the first two *Judgments of the run* rows (`read`).

Carried from round 1 without running again: the coordinates of `chain_check.py#follows`, `#CLOSING_RECORDS` and `#inspection`, which the range does not change, and its probes P2 and P3, whose code the range does not change either. Round 1's probe P1 was written again from its `## Probes` row and run through `main` (`## Probes`). Carried from the frame: the framer's `git ls-remote` and `git log --merges refs/pull/1684/head ^main` of G21, and its `rule_changes.py#parse` run over R1 to R4 (G20). R4's `from` was read in `docs/forms/the-inspection.md:48-51` and stands there once runs of whitespace are collapsed.

The fold `ba2ca98e` was read as a frame change against round 1's findings. It takes a third choice for finding 1: no row for a merge that owes no inspector. It places (a) and (b) as A9 and A10, each rejected with its failure scenario. It adds G21, S7 and R4, and rewrites D1, D2, *Scope* items 1, 3, 4, 5 and 6, A1 and the plan's failure scenario. Each of those agrees with the others and with the guidance at the target, except *Scope* item 5's new clause (finding 3) and *Scope* item 1's case (finding 2). G21 stands between G13 and G14 in the table, out of number order, which misleads no reader.

The base has moved since the merge this branch holds. `origin/release/v0.42.1` reads `1aac3b61`, #1690's pull request, which the branch does not hold. `git diff --name-only 7bf30352 origin/release/v0.42.1` names none of this work's files (`executed`). Merging it is the orchestrator's, and what it owes is read from the merge commit.

## Findings

### 1. The phase record still says a given `--base` that does not resolve is named by `BASE_UNSEEN`

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/trail/phases/phase-1.md:7`
evidence: read `skills/code-review/scripts/pr_body.py:382-391`, `skills/code-review/scripts/pr_body.py:675-681`; executed `git grep -n -F 'BASE_UNSEEN' e701d8da -- skills agentory/threads/1795946400-clean-base-merge-keeps-inspection`, `git grep -n -F 'BASE_UNSEEN' fd1de53d -- skills agentory/threads/1795946400-clean-base-merge-keeps-inspection`
regression: round-1#3
```

Why it matters: phase 1's departure paragraph says the value of `--base` "is passed to `_cleared_at_head`, which resolves it ... and names a base it cannot resolve with `BASE_UNSEEN`, writing no mark" (`phase-1.md:7`). At the target, `_cleared_at_head` names a given base with `BASE_GIVEN_UNSEEN` and keeps `BASE_UNSEEN` for the inspection's own base (`pr_body.py:675-681`). Finding 3's fix in `e363ac53` made the sentence false. Then `805e52b8` rewrote the last sentence of the same paragraph to the present guidance and left this clause as it stood. The inspector reads every phase record and samples its claims (`agents/inspector.md` step 3), so it meets a statement the code contradicts. *Scope* item 1 and D1 of the fold state the new sentence, and the phase record departs from both. The search at `e701d8da` printed design lines 35, 60 and 64, which are right, `phase-1.md:7`, the three lines of `pr_body.py`, and round 1. Finding 3's own search at `fd1de53d` already printed `phase-1.md:7`, and its grounds did not list it. Both searches are samples under contract rules 12 and 19.

```markdown
<!-- trail/phases/phase-1.md:7, the sentence opening "The value is passed to" -->
The value is passed to `_cleared_at_head`, which resolves it with `git rev-parse --verify` as it resolves the inspection's own base, and names a base it cannot resolve, writing no mark: with `BASE_GIVEN_UNSEEN` where `--base` gave it, since round 1's finding 3, and with `BASE_UNSEEN` where the inspection's `target:` line did.
```

```iadd
verdict: fixed c9492c13
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/trail/phases/phase-1.md:7`
answer: Applied as written: the sentence names `BASE_GIVEN_UNSEEN` for a given base and `BASE_UNSEEN` for the inspection's own.
```

### 2. *Scope* item 1 and S7 name a case through `main` that the build wrote against `inspection_mark`

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:35`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:60`, `tests/skills/test_pr_body.py:978-989`
evidence: read `tests/skills/test_pr_body.py:978-989`, `tests/skills/test_pr_body.py:1068`, `skills/code-review/scripts/pr_body.py:1328-1370`; executed `git grep -n -F 'PR.main([item, "--body", body, "--base", "no-such-ref"])' e701d8da -- agentory/threads/1795946400-clean-base-merge-keeps-inspection tests`, `bin/test tests/skills/test_tmp_proofer2_probe.py -q -s -p no:xdist`
regression: round-1#3
```

Why it matters: the fold has a case pin the sentence through the command: "`PR.main([item, "--body", body, "--base", "no-such-ref"])` prints it and writes no mark" (`frame/design.md:35`). S7 is verified by "*Scope* item 1's case" (`frame/design.md:60`). The fix pass wrote `Test_inspection_mark.test_names_a_given_base_that_does_not_resolve_as_given` instead. It asserts what `PR.inspection_mark(...)` returns and never runs `main` (`tests/skills/test_pr_body.py:978-989`). No phase record or close block names the departure. Finding 3's close says only that the case "failed against the reused sentence before the fix and passes after". This round confirmed that red with `agentic mutate` (`## Probes`). The frame chose a case of the command. The fix pinned the function below it, so the frame's account of its own case is false. That is where the defect came from. The behaviour holds through `main`: the probe ran it with `--base no-such-ref`, and it printed the new sentence and wrote no mark. So the cost is the record, which the inspector reads against the tests, and the print through `main`, which no case holds for this sentence. The search printed `frame/design.md:35` and round 1 alone, and no test. It is a sample under contract rule 12. S7 cites the case by name and changes with it.

Either the case moves to `Test_main` as the frame states, or a fold rewrites *Scope* item 1 and S7 to name the case as built. The first keeps the frame, and costs one case:

```python
# tests/skills/test_pr_body.py, in Test_main, in place of the
# Test_inspection_mark case at lines 978-989
    def test_names_a_given_base_that_does_not_resolve_as_given(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """#1689 round 1's finding 3, design *Scope* item 1 and S7. A
        `--base` git cannot resolve is named as the value given, not as a
        base the inspection names, and the body carries no mark."""
        item = cleared_item(repo)
        monkeypatch.setattr(PR, "MANIFEST", manifest_of(tmp_path, MANIFEST))
        monkeypatch.chdir(repo)
        body = tmp_path / "pr-body.md"
        assert PR.main([str(item), "--body", str(body), "--base", "no-such-ref"]) == 0
        assert MARK_LINE not in body.read_text(encoding="utf-8")
        assert capsys.readouterr().out.startswith(
            "agentic pr-body: `--base no-such-ref` names a base this repository "
            "cannot resolve, so whether the inspection has lapsed is not read "
            "and the body carries no inspection mark\n"
        )
```

The case is shown red again with `unseen = BASE_UNSEEN` in place of line 675, as finding 3's close showed the case it replaces (contract rule 15).

```iadd
verdict: fixed 0498c0b6
answer: The case moved into `Test_main` as the finding gives it, through `PR.main([..., "--base", "no-such-ref"])`, and the `Test_inspection_mark` case went, so the frame's *Scope* item 1 and S7 stand. `agentic mutate skills/code-review/scripts/pr_body.py --replace '    unseen = BASE_GIVEN_UNSEEN if base else BASE_UNSEEN' '    unseen = BASE_UNSEEN' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k test_names_a_given_base_that_does_not_resolve_as_given"` printed `red` (executed).
```

### 3. The inspector's step 2 now says its base arrives as a remote-tracking ref, where its opening says it arrives as a plain branch name and is resolved to a commit

```iadd
severity: should
location: `agents/inspector.md:74-77`, `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:39`
evidence: read `agents/inspector.md:36-50`, `agents/inspector.md:74-77`, `skills/code-review/gate-to-pull-request.md:84-92`, `skills/code-review/gate-to-pull-request.md:139-141`, `skills/code-review/gate-to-pull-request.md:169-173`; executed `git grep -n -E 'remote-tracking ref|plain branch name|the base it names|the base the prompt names' e701d8da -- agents skills agentory/threads/1795946400-clean-base-merge-keeps-inspection ':!*/trail/rounds/*'`
regression: round-1#2
```

Why it matters: the inspector's opening fixes what its prompt gives. "The base arrives as a plain branch name". The inspector resolves it once in the order `broad_gate.py#resolve_base` uses, and "every `<base>` below is the commit it prints, never the ref" (`agents/inspector.md:42-47`). The orchestrator's side agrees: "Pass the base as a plain branch name" (`gate-to-pull-request.md:139`), "spawn `inspector` with the base" (line 92), and the re-spawn where "`origin/<base>` or, with no remote, `<base>` resolves" (lines 171 to 173). `e363ac53` added to step 2 that `<base>` is "the base it names, which the orchestrator gives as the remote-tracking ref, such as `origin/<branch>`" (lines 76 to 77). One file now gives two readings of what arrives, and two of what step 2 passes to `--base`: the commit the opening resolved, or the value the prompt named. An inspector that takes the second reading passes the plain branch name the orchestrator sent. `agentic pr-body` resolves that name to the local branch, which round 1's probe P2 showed can stand behind the remote one. `--check` then composes no mark, the body the orchestrator wrote with `origin/<branch>` carries one, and the inspector withholds on the mark's line. That is #1689's symptom, moved to the inspector. The opening's reading already gave step 2 the commit the gate's `base` row names. Round 1's finding 2 listed `agents/inspector.md:74-76` without reading lines 42 to 47. Its paste-ready snippet carried the error into the fix, and the fold carried it into *Scope* item 5: "`<base>` being the base the prompt names, which the orchestrator gives as the ref of D1" (`frame/design.md:39`). The frame says what step 2 should pass. The fix wrote a sentence about what the orchestrator sends, against the file's own opening. That is where the defect came from. The search printed the two lines of step 2, the opening's two lines, `frame/design.md:39`, `gate-to-pull-request.md:139` and lines of `broad_gate.py` and `skills/verify/orchestration.md` that are about the gate. It is a sample under contract rule 12.

```markdown
<!-- agents/inspector.md:74-77 -->
2. **Check the body's copy of the records, then read, yourself.** Run
   `agentic pr-body <item> --body <file> --base <base> --check`, `<item>`
   being the work item's directory, `<file>` the body file the prompt names
   and `<base>` the commit the opening resolved the prompt's base to, the
   commit the `base` row of `agentic gate`'s report names. On any exit

<!-- frame/design.md:39, Scope item 5, the clause after the command -->
`<base>` being the commit the inspector resolves from the plain branch name its prompt names, as `agents/inspector.md`'s opening resolves it, which is the commit the gate's report names on its `base` row (D1),
```

*Scope* item 5 is a frame sentence, so the orchestrator chooses whether the fix pass writes it or a fold does.

```iadd
verdict: fixed 0498c0b6
answer: `agents/inspector.md` step 2 applied as written: `<base>` is the commit the opening resolved the prompt's base to. The framer folded design *Scope* item 5, item 1, S5, D1 and `frame/questions.md` at `c34626a9`. Re-run at HEAD (executed), `git grep -n -F 'remote-tracking ref, such as'` over `agents` and `skills` prints nothing.
```

### 4. The follow-up row still says the section has a *Judgments of the run* row written for each merge after the newest broad run

```iadd
severity: should
location: `agentory/follow-up.md:51`
evidence: read `agentory/follow-up.md:51`, `skills/code-review/orchestration.md:389-400`; executed `git grep -n -F 'for each such merge' e701d8da`
regression: round-1#1
```

Why it matters: the row opens on "each merge of the base after a work item's newest broad run". Its sentence on where each count is read says "from the *Judgments of the run* rows that section has the orchestrator write for each such merge". `e363ac53` changed that section, and it now writes a row only before an inspector is spawned after such a merge (`skills/code-review/orchestration.md:389-392`). The same commit then appended to the row's sentence "since a merge after the verdict that owes no inspector writes no row". So the row's sentence states the old universal and its correction side by side, which contract rule 19 forbids: "A correction written beside the sentence it corrects leaves both for the next reader to choose between". The repository owner counts from this row. The search printed `agentory/follow-up.md:51` alone. It is a sample under contract rules 12 and 19.

```markdown
<!-- agentory/follow-up.md:51, the sentence opening "Each count is read from" -->
Each count is read from the *Judgments of the run* rows that section has the orchestrator write for such a merge where an inspector is spawned after it, from each `trail/gate.md`'s run blocks, and from the merges themselves, as `git log --merges refs/pull/<N>/head ^<base>` lists a pull request's merges after its squash, with `git show --remerge-diff --ignore-submodules=none --format= --name-only` run on each, since a merge after the verdict that owes no inspector writes no row.
```

```iadd
verdict: fixed 0498c0b6
location: `agentory/follow-up.md:51`
answer: The sentence applied as written: the row names the *Judgments of the run* rows written for a merge where an inspector is spawned after it, and no sentence beside it corrects it.
```

### 5. The changelog's "The inspector's re-run sentence says the same" now follows the sentence on the *Judgments of the run* row

```iadd
severity: should
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/changelog.md:3`
evidence: read `agentory/threads/1795946400-clean-base-merge-keeps-inspection/changelog.md:3`, `agents/inspector.md:207-213`; executed `git diff 3efa67b4 e701d8da -- agentory/threads/1795946400-clean-base-merge-keeps-inspection/changelog.md`, `git grep -n -F 'says the same' e701d8da -- agentory/threads/1795946400-clean-base-merge-keeps-inspection`
regression: round-1#1
```

Why it matters: before `805e52b8`, "The inspector's re-run sentence says the same" followed the sentence on when a merge owes the inspector again. The fix inserted "A merge that owes no inspector writes no *Judgments of the run* row, whose commit would lapse the inspection; its record is the merge commit" between the two. The changelog fragment becomes the release note, and its readers now read that the inspector's re-run sentence says no row is written. It does not: `agents/inspector.md:207-213` names the merges that owe a new audit and nothing about a row. The search printed `changelog.md:3` alone. It is a sample under contract rules 12 and 19.

```markdown
<!-- changelog.md:3, from "`skills/code-review/orchestration.md`" to the end of the item -->
`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* owes `agentic pr-body --base <base>` after every such merge, and the inspector again only where `git show --remerge-diff` on the merge names a path other than the work item's `trail/gate.md` and `inspection.md`, or cannot read the merge, as for a merge of more than two parents; the inspector's re-run sentence says the same. A merge that owes no inspector writes no *Judgments of the run* row, whose commit would lapse the inspection; its record is the merge commit. `docs/forms/the-inspection.md` takes the `--base` reading at the settle.
```

```iadd
verdict: fixed c9492c13
location: `agentory/threads/1795946400-clean-base-merge-keeps-inspection/changelog.md:3`
answer: Applied as written: "the inspector's re-run sentence says the same" now follows the sentence on what a merge owes, and the row's sentence stands after it. The narrow set after the fix commits (executed): `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/text tests/behaviour tests/test_censuses.py -q` passed, 1497 passed and 10 skipped, and `uvx ruff check` and `format --check` over `tests/skills/test_pr_body.py` exited 0.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the rewritten paragraph writes the *Judgments of the run* row only before the inspector's spawn after a merge past the newest broad run. It also says that a merge after the verdict that owes no inspector writes none, and where its record stands (`skills/code-review/orchestration.md:389-400`). That agrees with *Scope* item 3, D2's new column and S1 of the fold (`frame/design.md:37`, `:67-72`, `:54`). A merge that owes no inspector then leaves only closing-record commits after the verdict: `trail/gate.md` where the broad run is taken again, and nothing where the stand-in is. So the inspection arm and `pr_body.py#_cleared_at_head`, which read the branch's own commits against `CLOSING_RECORDS`, still read the item as cleared (`read`). The plan's failure scenario and A1 say the same (`frame/plan.md:16`, `:22`). The close's search, run again, printed line 391 and the lines 184, 278 and 460 of other sections (`executed`). Findings 4 and 5 are two statements the fix left on the old fact.

```iadd
confirms: round-1#2
```
What holds: `skills/code-review/gate-to-pull-request.md:101-106` and `skills/code-review/orchestration.md:373-377` name `<base>` for `agentic pr-body` as the ref on the gate's `base` row, and say a bare branch name resolves to the local branch. The gate's report prints that row as the commit followed by the ref (`skills/verify/scripts/broad_gate.py:1690-1694`). `phase-1.md:7`'s last sentence, D1, *Scope* item 1 and G13's right cell agree (`read`). The close's search for "the base you gave" over `skills` and `agents` printed nothing (`executed`). The orchestrator's side is whole. The inspector's step 2 is finding 3.

```iadd
confirms: round-1#3
```
What holds: `pr_body.py#BASE_GIVEN_UNSEEN` (lines 386 to 391) names the value given, and `_cleared_at_head` picks it where BASE was given and keeps `BASE_UNSEEN` for the inspection's own base (lines 675 to 681). `agentic mutate` with `unseen = BASE_UNSEEN` in place of line 675 printed `red`, and the case's failing line is the sentence's comparison at `tests/skills/test_pr_body.py:984` (`executed`). The probe ran `main` with `--base no-such-ref`. In both modes it printed the new sentence, it wrote no mark, and `--check` exited 0 (`executed`). Findings 1 and 2 are the records and the case the fix left beside it.

```iadd
confirms: round-1#4
```
What holds: R4 changes `docs/forms/the-inspection.md` *The inspection*. Its `from` stands at lines 48 to 51 once whitespace is collapsed, and its `to` opens on "It", which reads as `agentic pr-body`, the subject of the sentence before it at lines 46 to 48 (`read`). The framer's `rule_changes.py#parse` run is carried (G20).

```iadd
confirms: round-1#5
```
What holds: G13's right cell, the `resolve_base` item of the plan's *Technical context* and A1 say that `agentic pr-body --base` does not call the gate's function and is given the ref the gate's report names (`frame/design.md:21`, `frame/plan.md:11`, `frame/plan.md:22`). The close's search printed G13's left cell and `frame/plan.md:11`, and both agree with the code (`executed`).

```iadd
confirms: round-1#6
```
What holds: both phase rows have four cells and their commit in `Status` (`frame/plan.md:37-38`). The close's search printed nothing in the frame (`executed`).

```iadd
confirms: round-1#7
```
What holds: the row's grounds state the departure from the issue's second line and that no case holds it (`frame/plan.md:57`). `pr.md:4` quotes its first cell, which did not change (`read`).

```iadd
confirms: round-1#8
```
What holds: `routing.md:20` names #1690 and #1688 and states the merge order by role (`read`). The close's search printed that line and round 1 (`executed`).

What matched: the narrow set over the files the fix changed. `bin/test tests/skills/test_pr_body.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_inspector_inspects.py -q` printed 177 passed. `uvx ruff check` and `uvx ruff format --check` over `skills/code-review/scripts/pr_body.py` and `tests/skills/test_pr_body.py` exited 0 (`executed`). The pins of the spelled commands, `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_the_inspector_inspects.py`, pass with the sentences the fix added after the commands.

What matched: the fold's A9 and A10 each state the failure of round 1's choices (a) and (b) on the tree. A9 changes the inspection arm, which *Scope* excludes. A10 owes the inspector on the stand-in path, where #1689 is (`frame/plan.md:30-31`). The new `## Removes` row names where the record of such a merge lands, and `agentory/follow-up.md` reads merges from `refs/pull/<N>/head` (`read`).

A gap with no finding: the line `_cleared_at_head`'s docstring gained at `skills/code-review/scripts/pr_body.py:660` is 105 characters, where its neighbours wrap near 79. Ruff passes it, and no party reads it at a step.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, labelled `unverified` in `gaps.md` | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/gaps.md:7` | the orchestrator |
| Whether an orchestrator follows the rewritten paragraph in a run, carried from round 1. A round reads the text and not an agent's run | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/gaps.md:8` | the repository owner, through `agentory/follow-up.md`'s counting row |
| The framer's `git ls-remote` and `git log --merges refs/pull/1684/head ^main` (G21), and its `gh` reads and count (G2, G9, G17), carried and not run again | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:22` | the inspector |
| What the merge of the moved base, `1aac3b61`, owes. The branch does not hold it at the target | `skills/code-review/orchestration.md:315-336` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_proofer2_probe.py -q -s -p no:xdist`, run once from the clone and kept at `<scratchpad>/1795946400-clean-base-merge-keeps-inspection/proofer-2/clone/tests/skills/test_tmp_proofer2_probe.py` | 1 passed. Round 1's P1 through `main`: `--base no-such-ref` printed "agentic pr-body: `--base no-such-ref` names a base this repository cannot resolve, so whether the inspection has lapsed is not read and the body carries no inspection mark", and the body held no mark. The same with `--check` printed the sentence and `matches:` and exited 0 |
| `bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '    unseen = BASE_GIVEN_UNSEEN if base else BASE_UNSEEN' '    unseen = BASE_UNSEEN' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k test_names_a_given_base_that_does_not_resolve_as_given"`, in the clone | `red: the cases failed against the mutation (exit 1)`; the case failed at `tests/skills/test_pr_body.py:984` on the reused sentence |
