# Implementation Plan: 1796769426-the-cleared-case-leaves-a-status-cell-empty

## Technical context

The tree as read at `6b7947e95`.

`evals/scripts/rule_cases.py#inspector_case`, `#one_phase_plan`, `#fill` and `BUILD_SHA`. The case's home is `tests/evals/test_rule_cases.py`, beside `test_an_inspector_case_holds_no_pr_md_and_no_pull_request_body`, whose helpers `scaffold_files` and `shell_probe` run and read a scaffold. What the records say today stands in `frame/design.md` *Grounding*.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The closing commit writes `frame/plan.md` again with `BUILD_SHA` in the Status cell, and `fill` puts the build's commit there, as it does for the round record | none found: the frame commit keeps the empty cell a frame has before its build, and the cell names the commit the round reads | chosen |
| `one_phase_plan` writes `BUILD_SHA` in the cell from the frame commit on | the frame commit would name a commit that does not exist yet, which no real run writes, and `fill` runs only after the build | rejected |
| The phase record names the commit | `skills/implement/SKILL.md` *Document layout* says the phase record never names the commit, so the fixture would teach the inspector the opposite of the form | rejected |

Whether `one_phase_plan` takes an argument for the cell or the closing write builds the row itself, and where the case stands in the test file, are left to the build. No other program reads either choice.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 and 2 | `bin/test tests/evals/test_rule_cases.py -q`, the new case shown red at `6b7947e95` | 25e23a054c5bbdcfa4bd8510266a40fa405dead7 |

## Overlap with the release

The release's other items, #1905, #1906, #1875, #1864 and #1862, change no file this item changes (read from their issues on 2026-12-09; no frame of theirs was committed yet). This item merges as it is cleared.

## Operational impact

None: no migration, no variable and no dependency. An eval run of the inspector cases reads records that agree with each other, so a `withheld` verdict in the cleared case points at the inspector.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | Is the route raised from `straight to the PR` to the review chain? Yes: the build writes again the four committed `evals/behaviour/inspector/rule-inspector-*/scaffold.sh` files, which the frame did not name, so the change reaches files outside its tests and outside `evals/scripts/rule_cases.py`, and the counted clause of *A small change* no longer holds. The frame's gap the crafter filled is folded into `frame/design.md` *Scope* item 1, and the *Grounding* row that held the change to one file is removed. | the crafter's hand-back of phase 1 and `trail/phases/phase-1.md`, its gap; `git diff --stat 4a3c238a0 043efef44` | `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it**, and *A small change* |
| 2026-12-09 | Round 1 finding 2: H1 said `one_phase_plan`'s signature stays as it is, while *Alternatives considered* left an argument for the cell to the build, which took it. H1 is folded to what its readers stand on: each two-argument call that stood keeps its output byte for byte, and the third argument is the build's. | `trail/rounds/round-1.md` finding 2; `evals/scripts/rule_cases.py#one_phase_plan` at `98de3c2fc` | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The framer writes a decision's fold** (the session framed this item) |
| 2026-12-09 | Which prefix the pull request's title takes: `test:`. The work changes an eval case's fixture generator, the four scaffolds it writes and a case that reads them; no command, hook, agent definition or rule text a run reads changes, and the inspector under eval reads records that now agree. | `git diff --stat 6b7947e95 HEAD` changes `evals/scripts/rule_cases.py`, `evals/behaviour/inspector/rule-inspector-*/scaffold.sh` and `tests/evals/test_rule_cases.py` outside the records; `changelog.md` | `skills/commit-pr-convention/SKILL.md` *Commit messages*, the prefix table |
