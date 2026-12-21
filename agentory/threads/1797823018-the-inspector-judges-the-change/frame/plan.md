# Implementation Plan: the inspector withholds on the change, a record of the run is a note, and the preflight takes the form it read (#2066)

## Technical context

The tree as read at `671b0812e`.

- `agents/inspector.md` *Order of work* steps 2 to 4 and its *Rules*: what
  produces the withholds (`frame/design.md` *Grounding*, G1), and what each
  step caught (G2, G3).
- `templates/records/sdd-inspection.md`, which no script reads past its
  verdict block (G9).
- `skills/verify/scripts/gate_records.py`, the records arm, which the
  preflight and the broad run run (G5) and which reads no crafter route's
  frame (G6, G7).
- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request*, whose repair of the records alone
  spawns the inspector with no preflight (G5).
- `skills/core/SKILL.md` *The first value: efficient development through
  the AICD process* and *Judgment is not licence to skip a party*.
- The texts and cases G10's searches print, and the policy documents
  `## Rule changes` names.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The grounds are H1: the change against the issue, a defect of the code or its tests that no round named, the release note's fragment, and the gate's record | A record of the run that HEAD contradicts reaches the merge where no round read it and the inspector did not open it | chosen: the issue's item 1, and G2: every one of the 9 grounds that named a defect stands on a read H1 keeps, while the 62 that named a record each cost a fix, a broad run and a second inspection |
| A2. Keep as grounds the parts of the frame a script or a person reads after the verdict, and drop the rest | 21 of the 62 grounds named such a part, and the forms they named are already command-written or refused by the arm (G3), so the inspector keeps withholding on bookkeeping the preflight holds | rejected |
| A3. `changelog.md` stays a ground | A withhold on a sentence of the fragment still costs a fix and a second inspection | chosen: the release note is built from it (G4), so a sentence HEAD contradicts is published as the change's description; it is part of the diff the release ships, and no record of the run |
| A4. `changelog.md` is a note | A release note that promises what the code does not do is published, as Owlery 1797542342's would have been (G3) | rejected |
| A5. A note names only a record the inspector opened for its audit, and it opens no record to look for one but `user-flow.md` | A wrong record the inspector never opens reaches the merge with no note | chosen: the rounds read the records a later step acts on (`agents/proofer.md` *A round reads the records a later step acts on, for what their reader will do with them*), and a reading that gates nothing is a cost with no catch |
| A6. The inspector reads every record step 4 listed and notes each contradiction | The reading cost of step 4 stays whole while the verdict no longer depends on it | rejected |
| A7. No note at all | A contradiction the inspector met in its audit reaches nobody, and the issue asks for the note | rejected |
| A8. H4's read joins `skills/verify/scripts/gate_records.py` | A refusal there reaches only a repository whose orchestrator runs the preflight or the broad run | chosen: the arm's subject is reading a judged work item's records exactly through their own readers, and this read is one more of them, through `lib/routing.py` and `run_path.py#_plan` (G6) |
| A9. Drop the read of a crafter route with no frame | A crafter route with no frame reaches the pull request, as Owlery 1797310251's did (G3), since no other reader holds it (G6) | rejected |
| A10. A module of its own for H4's read | A second finder of the judged work items beside the arm's own, which two modules must keep alike | rejected |
| A11. The inspector runs no arm, and the preflight runs before each spawn (H3) | A commit made between the preflight and the spawn is audited with no arm before it | chosen: the orchestrator spawns at the commit it ran the preflight at, so the arm reads every audited tree and the inspector withholds on no line of it |
| A12. Keep the inspector's own run of the arm | The arm runs a third time per audit, and each line it prints is a withhold on a record's form, the cost the issue names | rejected |
| A13. The pull request's check runs the arm | A refusal arrives after the verdict and owes a repair and a second inspection | rejected |
| A14. `user-flow.md`'s absence is the orchestrator's step alone, and a drawn step HEAD contradicts is a note | A frame that owes a drawing reaches the pull request with none where the orchestrator skips its step | chosen: `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* already has the orchestrator obtain it before the inspector runs, and the drawing ships nowhere: the body copies it for the person |
| A15. The preflight refuses a design whose `## User flow` owes a drawing that does not stand | The arm reads prose for a spelling no form gives (G8), which `skills/core/SKILL.md` *The rule a mechanism is kept against* bars, or the work adds a spelling to the form, the cause #2064's *Why it repeats* item 4 names | rejected |
| A16. Keep the withhold on `user-flow.md` | 3 of the 62 grounds, each a cycle of a drawing, a second broad run and a second inspection (G2) | rejected |
| A17. The inspector names the change's departure, and the orchestrator reads whether the frame states it | The orchestrator miscounts a departure the frame did not cause | chosen: the frame is a record of the run, and the orchestrator holds the frame and writes the row of `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| A18. The inspector reads the frame to say whether it departs | The inspector reopens a record of the run in every audit | rejected |
| A19. The route's rows against the diff are a note | A diff that outgrew a `straight to the PR` route reaches the merge with no round, unless the orchestrator raises the route on the note | chosen: no ground of G2 named a route the diff outgrew (G3), and raising a route is the orchestrator's, by the paragraph opening **A route is raised when the work outgrows it** of `skills/implement/agentic-route.md` *Under agentic* |
| A20. Keep the route's withhold | A step with no catch on record keeps its cost | rejected |
| A21. The steps keep their numbers (H5) | A citation of step 4 for a ground H1 drops still reads as valid by its number, and only the search finds it | chosen: step 4 keeps the fixes no round read, which most citations of it name (G10), and #2067 cites step 5 |
| A22. Renumber the steps to the new content | Every citation across the tree changes, and the later items of the release cite numbers that moved | rejected |
| A23. A crafter's phase whose Status cell is in another shape and has no record is no ground and no refusal | Such a phase reaches the pull request with no record | chosen: no script decides on a cell its form does not spell (G7), and the phase record is a record of the run |
| A24. The arm refuses a Status cell of another shape | A script decides on a line its form does not give | rejected |
| A25. Step 4 keeps its reading of a records-only fix, and its result is a note except in `changelog.md` | A records-only fix that misses its finding stands, named as a note | chosen: the core's row *No fix that no round reads* gives that fix to the inspector, so the reading stays, and H1 decides what it yields |
| A26. Drop the reading of a records-only fix | The core's row loses its reader, which the issue keeps | rejected |
| A27. Replace the inspector by the preflight and the pull request's checks | No party reads the change against the issue after the last round, and the row *No pull request without a cleared inspection* loses what holds it | rejected |
| A28. Keep the inspector as the last party, on the change | The inspector's cost per run stays above a script's | chosen: the premise that keeps it is checked: 9 grounds named a defect no round had named (G2), and the invariant the issue keeps stands on it |
| A29. The preflight's phase first | The inspector's withholds stay as they are for one phase longer | chosen: when phase 2 removes the inspector's arm, H3 already runs the arm before each spawn, so no commit of the branch has an audit with no arm |
| A30. A note opens no repair before the pull request; the orchestrator repairs a noted record where it judges the record's reader outside the run would act on it wrongly, and that repair owes the inspector again | A noted record the orchestrator leaves reaches the merge | chosen: a repair of the records lapses a `cleared` verdict (`docs/forms/the-inspection.md` *The three states*), so each repair costs an inspection, and the judgment of whether it pays is the orchestrator's (`skills/core/SKILL.md` *A rule is guidance for a judgment, not a sequence to execute*) |
| L1. The wording of each text *Scope* names and of the arm's refusal | | left to the build: the rounds read each against the fact the frame states, H4 states the refusal's form, and no program reads its words |
| L2. A further place outside the policy root that states a ground H1 drops and that G10's searches did not print, such as a docstring or a comment | | left to the build: the proofer reads what the build found in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The preflight refuses a crafter route with no frame, and the orchestrator runs the preflight before every spawn of the inspector. *Scope* item 8's read and its docstring entry, *Scope* item 9, operations 1 and 7 of `## Rule changes`, and the cases of S3 on `skills/code-review/gate-to-pull-request.md`, S4 and S9; H3, H4 | `uv run --no-project tests/run_tests.py -q` over `tests/skills/test_gate_records.py`, `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_the_inspector_inspects.py` and each further file the change falls in; the `Fast checks` key's command. Real path for S4: in a scratch clone of the branch at the phase's commit, a work item whose `routing.md` names the clone's branch with `Implementation` `crafter` and no frame, where `bin/agentic gate --preflight --base <base>` exits 1 and prints H4's line, and with a frame of one phase row prints no such line | a05968123 |
| 2 | H3, H4 | The inspector withholds on the change alone and names a record of the run as a note, and every other text says so. *Scope* items 1 to 7, 10, 11 and 13, the docstring sentence of *Scope* item 8 on the inspector's own run, operations 2 to 6 and 8 to 16 of `## Rule changes`, *Scope* item 12's cases of these, and the cases of S1, S2, S3 on `agents/inspector.md`, S5 to S8 and S10; H1, H2, H5 | `uv run --no-project tests/run_tests.py -q` over `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/evals/test_rule_cases.py`, the other test files *Scope* item 12 names and each further file the change falls in; the `Fast checks` key's command. Done when 1, on the real path: a case reading `agents/inspector.md` in the tree finds H1's rule in *Rules*, step 4 under H5's lead, and no step that makes a reason of a record of the run. Done when 2 is a later act: the reading before the merge is that case; the act is the run of `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py` after the release; the owner takes it. S10, at the phase's commit: `git grep -n -i 'outgoing record' -- skills agents docs templates lib README.md README.ko.md ':!docs/experiments'` and `git grep -n -F -e "inspector's own run" -e 'inspector runs it too' -e "stay the inspector's" -e "stays the inspector's" -- skills agents docs templates lib ':!docs/experiments'` each print no line | 93f0cda80 |

## Overlap with the release

Read on 2026-12-21: #2067 and #2068 are open, and no branch holds a frame
of either (`git branch -a --list '*2067*' '*2068*'` printed nothing).

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2067, CI as the broad run's evidence | `agents/inspector.md` step 5 and the rule *The inspection covers HEAD, and a re-run audits what came after*; `skills/core/SKILL.md` *Judgment is not licence to skip a party*; `skills/code-review/gate-to-pull-request.md` and `docs/running/the-broad-gate.md`, where H3 places the preflight beside the broad run | #2066 | The issue orders it second and #2067 third; #2067 frames on the definition this work leaves, with step 5's number and lead kept (H5) |
| #2068, the fix of a `should` | `agents/inspector.md` step 4's reading of a small pass's closes, which this work keeps as it reads; `skills/code-review/orchestration.md` | #2066 | The issue orders it fourth; #2068 changes which fixes reach that reading, and reads H1 for what a fix the inspector reads yields |

## Operational impact

No migration, no environment variable and no dependency.

- **Older builds.** An `inspection.md` of an earlier release keeps its
  blocks, and the next run writes H2's sections over its tables. A work
  item in flight whose `routing.md` answers `Implementation` with `crafter`
  and that holds no frame is refused at its next preflight.
- **Failure direction.** The inspector allows more: a record of the run no
  longer withholds a verdict, so a wrong one can reach the merge where no
  round read it and the inspector named it only as a note. That is the
  cheaper mistake here, since 62 of 88 withhold grounds named such a record
  and each cost a fix, a broad run and a second inspection (G2). The
  preflight blocks more: a crafter route with no frame, a combination
  `skills/implement/agentic-route.md` *Under agentic* says does not stand.
- **Prompt budget.** None: the change puts no question before a person.
- **Platforms not tested.** The records arm's new cases run on Windows only
  in the pull request's checks.
- **What the gate reads.** H4: the `Implementation` row through
  `lib/routing.py`, the presence of `frame/design.md` and `frame/plan.md`,
  and the `## Phases` table through `run_path.py#_plan`. A table that
  reader refuses is the `phases` read's line, and an `Implementation`
  answer other than `crafter` decides nothing. Whether the frame fits the
  work is the orchestrator's reading at the spawn
  (`skills/implement/frame-reading.md`).
- **What it removes.** The inspector's read of the same combination at
  step 4, with the other steps `frame/design.md` `## Removes` names.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-21 | What did the reading of the frame against the issue propose? 1 proposal: 1 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's first hand-back, read uncommitted in the worktree; the framer folded the proposal before this work item's first commit, which holds the frame as folded, so no commit holds the frame the reading read, which departs from the order of the commits the section gives, as it did in #2065's run. The proposal: fold phase 3 into phase 2, so the texts that state the inspector's grounds change in the commit that changes the grounds, and the run spends one crafter spawn less. The issue's *Done when* item 1 is held by phase 2's case reading `agents/inspector.md` in the tree, and its item 2 by phase 2's *Verified by* cell as a later act of the owner. `## Removes` removes tests, so the route keeps the default of three. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-21 | Does round 1's *Not judged* row on phase 2's `git stash` and `git stash pop` leave a defect in the tree or another worktree? No. | The crafter's hand-back reported the stash list empty and the tree intact after the one push and pop; the round ran `git stash list`, found no `refs/stash` and one worktree (`trail/rounds/round-1.md` *Not judged*), and no other session worked in this clone during phase 2, so no other worktree's entry stood to be applied. The fix pass's prompt named contract rule 22 again. | contract rule 22 |
| 2026-12-21 | Does the issue allow A14 and A23, which drop the inspector's check of a missing `user-flow.md` and of a Status cell of another shape on the core's rule rather than on a record #2065 removed? Yes. | *Asked* item 1 of #2066 makes a record that only describes the run no ground for a withhold, and both are such records: the drawing describes a flow the diff already holds, and a Status cell records which commit closed a phase. *Asked* item 2's "dropped where #2064 A+B removed the record" governs a form check the inspector moves out; a Status cell's form is already read by the records arm's `phases` read at the preflight. | #2066 *Asked* items 1 and 2; `skills/core/SKILL.md` *The rule a mechanism is kept against* |
| 2026-12-21 | Does the change owe a run of the inspector's behaviour evals under `evals/behaviour/inspector/`? No. | No rule makes an edit owe a run (`evals/README.md`); the change rewrote the grader of `rule-inspector-record-sentence`, so the next `compare` of the inspector suite takes a new baseline, which the memo's `## Not done` names. | `evals/README.md` |
| 2026-12-21 | Does a third round run after round 2, whose two `should` findings each carry a `regression:` line? No. | Round 1 found three findings and round 2 two, both regressions of round 1's fix pass, which is a signal the run is not converging; the orchestrator fixed both after the last round with the record's paste-ready text, a tail the chain check reads as small by count, so the inspector confirms each close; the class beyond the fix went to #2071. A third round would read one sentence of `docs/layout/the-record-layout.md` and one class of cases at close to a finding round's price. | `docs/running/the-run.md` *The run*; `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* |
| 2026-12-21 | Which prefix the pull request's title takes: `feat:`. | The inspector withholds on a narrower set of grounds and names a record of the run as a note, the preflight refuses a work item routed to a crafter with no frame, and the orchestrator runs the preflight before every spawn of the inspector, each a change to what an agent does, whatever the issue's `refactor:` title. | `skills/commit-pr-convention/SKILL.md` |
