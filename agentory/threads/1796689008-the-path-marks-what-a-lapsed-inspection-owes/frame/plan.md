# Implementation Plan: after a lapsed cleared inspection, agentic path marks the step owed next (#1856)

## Technical context

The tree as read at `66ce00fd8`.

- `skills/code-review/scripts/run_path.py`, the command `agentic path` runs: its reading of `inspection.md`'s verdict blocks, its asking of the records arm and the broad gate arm, its base resolution in the checkout it reads git in, and the paragraph on the marked step of its module docstring. That it can ask the reading the inspection arm asks, and that it cannot load `pr_body.py` when imported, is `frame/design.md` G5.
- `skills/code-review/scripts/chain_check.py`, whose reading of the commits after an inspected commit H1 asks, and whose records arm and broad gate arm the command already asks. Nothing in it changes.
- `hooks/ask-under-automation.py`, whose base H2 moves into `lib/merged_base.py`. That the base stands there alone is G6, and that it keeps a clean merge from reading as a lapse is G3.
- `lib/gitcmd.py` and `lib/sibling.py`, through which the new module starts git and is loaded.
- `tests/skills/test_run_path.py` and `tests/hooks/test_ask_under_automation.py`, whose cases stand on the two readers, and the case of the first that G7 names.
- `docs/running/what-a-script-gates.md` *The checks*, the row `## Rule changes` changes (G8).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. After a lapsed `cleared` verdict, the drawing asks the records arm and the broad gate arm as it does after a `withheld` verdict, and draws an inspection to come after the steps they owe (H1) | After a merge of a moved base whose resolution changed only the work item's records, the two arms, asked with the bases they are asked with today, owe a round and a run of the gate that the policy does not (G4), so the drawing marks a round first. The same holds after a `withheld` verdict today, and its repair is out of scope (`frame/design.md` *Scope*) | chosen: a commit after a cleared verdict owes the same round, run of the gate and inspector as one after a withheld verdict (`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*), and G2 shows the two arms owing them there |
| A2. The drawing keeps ending at `end` after a cleared verdict, with grounds | A person who follows the run reads that it has ended while the inspection arm says the inspector runs again (G2), which is #1856's defect. No ground holds: the drawing already marks the steps owed after a `withheld` verdict, and the lapse is a reading `chain_check.py` answers exactly | rejected |
| A3. After a lapse, the drawing draws only the inspection to come and asks no arm | A commit after the verdict that touches code owes a verifying round and a run of the gate (G2). The drawing marks the inspection, the orchestrator spawns the inspector first, and the inspector's run is spent on a tree no round and no broad run has read | rejected |
| A4. The lapse is read against the base `lib/merged_base.py` gives, the second parent of the newest merge on HEAD's first-parent line, or the base the verdict's `target:` line names where that line holds no merge (H2) | A merge of the base made somewhere other than HEAD's first-parent line, as a merge reached through another merge, gives no base, and the base's commits it brought read as following the verdict. The hook reads the same base and has the same edge | chosen: it is the base the hook already reads to tell a run that has ended (G6), and it reads a clean merge of a moved base as no lapse (G3), as `docs/forms/the-inspection.md` *The three states* defines it |
| A5. The lapse is read against the base the verdict's `target:` line names, as `agentic pr-body` reads its mark without `--base` | After a clean merge of a base that moved since the verdict, the base's own commits read as following the verdict (G3), and the drawing marks an inspection, and through the two arms a round and a run of the gate, that nothing owes. The orchestrator merges a moved base before it hands a pull request over (`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*), so the false mark comes at the end of most runs | rejected |
| A6. `agentic path` gains a `--base` option and reads the lapse against it | A person who types `agentic path` without it gets A5's answer, and the command grows an argument for a base the hook already reads without one | rejected |
| A7. The base stands in a module of its own, `lib/merged_base.py`, which the hook and `agentic path` both read (H2) | The hook loads one more module inside its guard. Where the module is absent, the guard reads the run as not ended, and the hook refuses as it did before it read the run's end (G6) | chosen: the base is one judgment, which a module of its own holds once (`agents/framer.md` *A new subject lives in a module of its own*, `skills/core/SKILL.md` *The rule a mechanism is kept against*) |
| A8. `run_path.py` holds its own copy of the hook's command for the newest merge | Two statements of one base, and a change to one leaves the hook and the drawing reading the end of a run differently | rejected |
| A9. The base goes into `pr_body.py` beside its reading of a cleared inspection, or into `chain_check.py` beside the reading its inspection arm asks | `pr_body.py` answers for the body, and `run_path.py` cannot load it when imported without a cycle (G5). `chain_check.py` is the pull request's check, which is always handed the pull request's base, so a reader's base where none is handed is no fact of the check | rejected |
| A10. `run_path.py` reads the lapse through `pr_body.py`'s reading of a cleared inspection, as the hook does | The load cycle of G5, and that reading's sentences for a lapse not read say that the body carries no inspection mark, which is false of a drawing | rejected |
| A11. `run_path.py` asks the inspection arm itself and reads `the inspection has lapsed` out of its sentences | The arm answers in sentences, and the reading it asks answers by a kind (G5). Reading the kind spares the command a match on the words of a message that another work item may reword | rejected |
| A12. Where whether the inspection has lapsed cannot be read, the drawing ends as the verdict reads and says so on one stderr line (H1) | In local mode, where git does not read the records, each drawing of a cleared work item carries the line | chosen: the drawing claims no step that no reading showed, and the line tells the person that the end was not checked, as the line on a records arm that cannot be asked does |
| A13. Where the lapse cannot be read, the drawing draws an inspection to come | The drawing marks an inspection that no reading owes, in every local-mode drawing among others | rejected |
| A14. Where the lapse cannot be read, the drawing ends at `end` and writes nothing | A person reads that the run has ended where nothing checked whether it has, the defect of A2 in a narrower case | rejected |
| A15. The lapsed inspection's node takes a keyword, such as `lapsed`, or its list line holds the arm's sentence | A node's keywords and a step's line come from what the record's writer wrote (#1873), and the arm's sentence is not the record's. The steps to come already show that the run goes on | rejected |
| A16. Each further place outside the policy root that states that no arm is asked after a `cleared` verdict, or that names the hook's command for the newest merge, beyond the sample G7 and G6 printed | | left to the build: the proofer stands on the list, and reads in `trail/phases/phase-1.md` under `## What this phase found` each such place the build found and what it did there |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | After a cleared inspection that a later commit or merge has lapsed, `agentic path` marks the round, the run of the gate or the inspection owed next instead of ending at `end`, and the base it reads the lapse against comes from one module that the question hook reads too. *Scope* items 1 to 6, H1, H2 | Suites: `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q`, and `bin/agentic layout --check`. The real path, run by the crafter with output in `trail/phases/phase-1.md`: in a scratch clone of the repository at the phase's commit, the crafter writes a work item's records as a run leaves them, `routing.md`, a frame, a round record whose finding is closed `fixed`, a run block in `trail/gate.md` and a verdict block reading `cleared` against the clone's first commit, and commits them; then `bin/agentic path <item>` after a commit outside the records that is not small by count (S1), after a commit to the work item's `gaps.md` in its place (S3), and after a clean merge of a base that moved after the verdict in their place (S5); and the hook's command as `hooks/hooks.json` gives it, fed an `AskUserQuestion` payload from that clone after the clean merge and after the commit of S1, refusing where it refused before this work (S9). The rule change: the round that reads this phase reads the two operations of `frame/design.md` `## Rule changes` against the row they change; the settle after the release that carries this work first applies them, and the settling session takes it | |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1857 | `skills/code-review/scripts/run_path.py`: #1857 changes the reason the command's reading of its checkout gives for records kept under the git directory, and this work adds a stderr line that carries that reason (H1, S8); both rewrite parts of the module docstring and add cases to `tests/skills/test_run_path.py`. As read on 2026-12-08, #1857 has no branch and no frame | #1856 | #1857's framer then reads one more line that carries the reason it changes, and its case of the reason holds that line too, inside the rounds #1857 spends anyway. The reverse order would leave this branch a merge of #1857's change and a merge round of its own |
| #1867 | Its `frame/design.md` `## Rule changes`, as committed on `fix/1867-close-blocks-are-placed-by-code` at `54465ccd0`, adds a row to `docs/running/what-a-script-gates.md` *The checks*, the section this work's two operations change. Its branch changes `lib/fields.py`, which `run_path.py` reads through `chain_check.py`, by adding a block kind this work does not read | #1867 | No file of code is changed by both. The settle applies each operation by its own `from` or at the end of the section's last table, and this work's two `from` texts stand in the `agentic path` row, which #1867's added row leaves as it is, so either order costs nothing |
| #1863 | Its `frame/design.md` `## Rule changes`, as committed on `fix/1863-mutate-restores-the-original-after-an-ended-run` at `26aaeca5e`, changes the `agentic mutate` row of `docs/running/what-a-script-gates.md` *The checks*, the section this work's two operations change | #1863 | No file of code is changed by both, and the two items' operations quote different rows, so the settle applies each by its own `from` in either order |

#1868, as its branch `fix/1868-old-code-runs-without-git-stash` stood at `9f91ce6f2` on 2026-12-08, changes the agent contract, `skills/verify/` and `agents/crafter.md`, and meets none of this work's files, rules or checks.

## Operational impact

No migration, no environment variable and no new dependency. This work does not move the version, which moves at the release in a pull request of its own (`docs/releasing/branch-and-release.md`).

`hooks/ask-under-automation.py` is a gate, and this work changes where it takes its base from, as `CONTRIBUTING.md` *What a change to a gate must carry* asks a change to a gate to state:

- **Failure direction.** Neither. The hook reads the same base through `lib/merged_base.py` (H2, S9). Where the module is absent or raises, the hook's guard reads the run as not ended, so the hook refuses a question it would have let through, as it does today for any reader it cannot load. A wrong refusal costs the orchestrator one more refusal at a question, and a wrong allow would put a question to a person who is not there.
- **Prompt budget.** No question is added.
- **Platforms not tested.** The build's machine is macOS. Ubuntu and Windows run in the pull request's CI legs.
- **What the gate reads.** Unchanged: the `Automation` row of each `routing.md`, each work item's `inspection.md` as `agentic pr-body` reads a cleared inspection, and the question list.

`agentic path` gates nothing and exits 0 whatever it reads. A person who follows a run after a lapse now reads a step marked `now` where the drawing ended before.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
