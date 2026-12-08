# Implementation Plan: 1796702508-a-clean-base-merge-owes-no-round

## Technical context

The tree as read at `34f0d451e`.

- `skills/code-review/scripts/chain_check.py`: the records arm, `records`, which phase 1 changes; the commit walk `follows` and its reading for the inspection, `follows_inspection`, whose first answer hides a later merge (`frame/design.md` *Grounding* G4); the broad gate arm, `broad_gate`, which this work leaves as it reads.
- `lib/merge_resolution.py`: the one reading of what a merge commit's resolution changed, which H1 takes as it stands.
- `lib/small_change.py`: the count of the branch's own commits after the last record, which this work leaves as it counts.
- `skills/code-review/scripts/run_path.py`: the two askers of the arms and the flow that picks their bases (G7), which phase 2 changes; its reading of a lapse already takes `lib/merged_base.py`'s base.
- `lib/merged_base.py`: the base H2 takes, as it stands.
- `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*: the paragraph *Scope* item 3 rewrites.
- The cases: `tests/skills/test_chain_check.py`, `tests/skills/test_run_path.py` and `tests/text/test_the_rules_have_one_owner.py` (G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| `agentic path` asks both arms with the base `lib/merged_base.py` gives, the records' bases where it gives none (H2) | A branch whose newest merge is of another branch than the base gives that branch's tip, and the base's commits merged earlier read by that tip; `lib/merged_base.py`'s docstring already states this of the inspection's reading | chosen: the base is the one the drawing already reads a lapse against, so the three readings of one drawing stand on one base, and it is the base as it stood when it was merged in, which no fetch moves. G3 shows it removes the defect, and G5 that a commit of the branch's own still owes |
| `agentic path` asks both arms with the base `agentic gate` resolves | A remote-tracking ref is only as fresh as the last fetch (`skills/verify/scripts/gate_base.py#resolve_base`), so a merge of a base newer than that ref reads its commits as the branch's again; and the drawing would read the remote's state, which it reads nowhere else | rejected |
| The commit walk lists only HEAD's first-parent line, so that no caller's base decides which commits are the branch's | At the pull request CI checks out GitHub's merge ref, the head merged into the base (`.github/workflows/hygiene.yml`, the comment on the release step), so the branch's own commits do not stand on the line HEAD's first parent starts, and a fix no round read passes. The parent order of that ref was read from the workflow's comment and not probed: no pull request stood open on 2026-12-08 | rejected |
| The records arm reads each merge after the last record's `target:` by its resolution, and a merge resolved by hand owes a verifying round whatever the count (H1) | A git older than 2.36 reads no merge, so every merge there owes a round; the inspection arm already refuses at the same CI for the merge CI checks out, so no environment that passed before fails on every run now | chosen: the core's row *No fix that no round reads* has the records arm hold every change after the last round, and the owner section already owes this round. #1709 kept merges out because the count reads none (G8), and H1 judges a merge apart from the count, as the owner section does. It replaces the structure kept below, whose premise #1709 named and this work no longer meets |
| The records arm keeps reading no merge, as #1709 chose | With H2 alone, `agentic path` draws no round after a merge resolved by hand, where today it draws one only because the base's commits read as the branch's. The round stays held by the orchestrator's own reading alone, and the pull request's check passes a resolution no round read | rejected |
| The records arm asks the commit walk with merges read, and takes its first answer | G4: a small commit of the branch's own before the merge is the first answer, the count passes it, and the merge after it is never read | rejected |
| `lib/small_change.py` counts a resolution's lines, and a small resolution passes to the inspector | A resolution made by hand passes with no round wherever it is small, while the owner section owes it a round whatever its size; it is a change to the rule of a small last pass that nothing here asks | rejected |
| The orchestrator reads what a merge owes from `agentic path`, and no longer runs the command itself (`frame/design.md` `## Removes`) | Where `agentic path` cannot ask the records arm, it draws the round from the closes' words and says so on stderr; `agentic gate`'s preflight still refuses on the records arm before the broad run | chosen: once the arm reads the command, a second reading by hand states one fact in two places, and `skills/core/SKILL.md` *The rule a mechanism is kept against* has the change remove what stood on the old fact in the same commit |
| The orchestrator keeps its own run of the command beside the arm | The paragraph keeps a step whose answer the arm already gives at every run of the check, and a later edit to one reading leaves the other behind | rejected |
| The broad gate arm reads a merge by its resolution too, as the issue asks | At a pull request whose checks stood in for the broad run after a merge resolved by hand, the arm refuses, so the orchestrator runs the broad gate again for every such merge, against the stand-in the owner section gives "whatever the command above names" and the core's row *No inspection without the broad run* | rejected |
| The broad gate arm keeps reading no merge, and with H2 the base's commits stop reading as the branch's | None found: the run a merge owes, or its stand-in, is the orchestrator's by the core's row, and the drawing does not show it | chosen: it is the issue's result for this arm, a clean merge owing no gate, within the stand-in |
| The records arm's reading of merges and H2's base live in the files that hold their subjects: the arm's judgment in `chain_check.py#records`, the reading of a resolution in `lib/merge_resolution.py`, the base in `lib/merged_base.py`, and the choice of base in `run_path.py` beside the choice it already makes for a lapse | `chain_check.py` grows by the arm's new judgment | chosen: what follows the last round record is the records arm's one subject, and the reading of a resolution and the base already stand in modules of their own |
| A module of its own for the base `agentic path` asks the arms with | A second module answers which base the drawing reads, beside `lib/merged_base.py`, and the drawing's reading of a lapse takes the base from the other | rejected |
| Whether the records arm reads the merges through a new mode of the commit walk or in a pass of its own, and whether the drawing's three readings share one unit for the base | None: H1 and H2 state what each answers, and no other program reads the shape of the units | left to the build: no other person, program or later phase breaks on either way |
| Each further place outside the policy root that states the records arm reads no merge, or the bases the drawing asks the arms with, beyond *Scope* items 1 to 5 and the lines of `frame/keep-1.txt` | The search of G10 is a sample, so a sentence in other words stays false | left to the build: the proofer of the round after each phase reads what the build took, in `trail/phases/phase-N.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The pull request's check reads a merge of the base after the last review round by what its resolution changed: a merge resolved by hand owes a verifying round, a clean one owes nothing, and the orchestrator reads that answer in place of running the command itself. *Scope* items 1 to 3; H1 | `bin/test tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/skills/test_broad_gate.py tests/text/test_the_rules_have_one_owner.py tests/lib/test_merge_resolution.py tests/lib/test_small_change.py -q`, since `agentic path` and `agentic gate` ask the records arm, each new case shown red against `34f0d451e`. S2 on the real path: `skills/code-review/scripts/chain_check.py --baseline main` run as a subprocess, as CI runs it, in a repository a case builds with a merge resolved by hand after the last round, exits 1 with the records arm's line. The search of `frame/design.md` G10 with `frame/keep-1.txt`, run as `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* gives it, prints nothing. The operations of `frame/design.md` `## Rule changes`: the round after this phase reads each against the tree, and the settle after the release that carries this work, taken by the settling session, first writes them | `3b3f04df5` |
| 2 | H1 | `agentic path` asks the two arms against the base as it stood when it was merged in, so a clean merge of a moved base draws no round and no run of the gate, and a merge resolved by hand draws the round. *Scope* items 4 and 5; H2 | `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/skills/test_pr_body.py tests/hooks/test_ask_under_automation.py -q`, the S1 case shown red against `34f0d451e`. S1 on the real path: `skills/code-review/scripts/run_path.py <item>`, the script `agentic path` runs, as a subprocess in a repository built as G3 builds it, prints a drawing whose last step is the inspection to come marked `now`, with no round and no run of the gate to come | `7b39a80a4` |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1885, `fix/1885-a-failed-git-in-follows-is-not-read` | `skills/code-review/scripts/chain_check.py#follows` and its readers, among them the records arm, whose reading of merges H1 adds, and `run_path.py`'s askers, which H2 changes (from its issue, read on 2026-12-08; its frame stood uncommitted then) | #1884 | The milestone's description orders #1884 before it. #1885 makes each reader of the walk answer a failed git as not read, and the merge reading H1 adds is one more reader its frame then meets in the tree, inside rounds it spends anyway |
| #1888, `feat/1888-pr-body-composes-the-quote-lines` | `skills/code-review/scripts/chain_check.py`, its inspection arm and its module docstring, whose records arm entry *Scope* item 1 rewrites (from its issue, read on 2026-12-08; its frame stood uncommitted then) | #1884 | The milestone's description orders #1884 before it, and the two change different arms of one file |
| #1886, `fix/1886-current-branch-reads-the-full-ref` | `tests/skills/test_chain_check.py`, where #1886 adds one case for `declared_for_this_branch` (its commit `50f4e29f1`, read on 2026-12-08) | #1886 | It adds a case and changes no line of `chain_check.py`, and its build and broad run were committed by `14616396d` on 2026-12-08, so it is likelier to be cleared first |
| #1879, `fix/1879-a-later-acts-row-goes-to-its-party` | `tests/text/test_the_rules_have_one_owner.py`, where #1879 adds a case and this work rewrites another (`git diff --shortstat 23ece0501 HEAD` on its branch, read on 2026-12-08) | #1879 | Outside its records its diff held two files and 20 changed lines on 2026-12-08, and its build and broad run were committed by `79a4a58fa` that day |

#1880 and #1883 change no file this work changes and nothing this work reads (from their issues, read on 2026-12-08).

## Operational impact

No migration, no new variable and no new dependency.

The pull request's check blocks more. A ready pull request, and `agentic gate`'s preflight, now refuse where a merge after the last round record's `target:` changed a path outside the work item's directory in its resolution, or cannot be read, and no round followed it. A wrong allow lets a resolution made by hand reach the base with no round having read it, which the owner section already forbids. A wrong deny falls where git cannot read the merge, a git older than 2.36 among them, and there the inspection arm already refuses the merge CI checks out, so this adds no environment where the check fails on every run.

Prompt budget: none. The change asks no person anything.

Platforms not tested: the cases run where the suite runs; the framer ran the probe on macOS alone.

What the gate reads: for each merge commit after the last round record's `target:`, the parents git lists and the paths `git show --remerge-diff` prints, through `lib/merge_resolution.py`. It names no new line as not read. Whether a listed resolution is right is the proofer's to judge, in the round the refusal owes.

`agentic path` draws no round and no run of the gate for a merge of the base that git made on its own, and draws the round for one resolved by hand.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | What did the reading of the frame against the issue at the spawn propose? 0 proposals: 0 agreed, 0 agreed with a change, 0 rejected. | the frame as committed at `8dcb44695` | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-08 | Which prefix the pull request's title takes: `fix:`. After a clean merge of the base, the records arm read no merge and `agentic path` asked both arms against the old base, so a moved base drew a round and a run of the gate that nothing owed, while `skills/code-review/orchestration.md` had the orchestrator read a merge by its resolution; the records arm now reads each merge after the last round by its resolution and the drawing asks against the merged base. Phase 1's first commit carries `feat:` in its subject, and the branch is not rewritten. | `changelog.md`; `git diff --stat 8dcb44695 eb72e4c9a` changes `skills/code-review/scripts/chain_check.py`, `skills/code-review/scripts/run_path.py`, `skills/code-review/orchestration.md`, `lib/merge_resolution.py`, `lib/merged_base.py` and three test files outside the records | `skills/commit-pr-convention/SKILL.md` *Commit messages*, the prefix table |
