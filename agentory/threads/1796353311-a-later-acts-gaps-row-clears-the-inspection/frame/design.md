# Design: an open gaps row whose promise a later act first applies clears the inspection

## Grounding

The tree as read at `8e75883d5`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/forms/the-inspection.md` *The inspection* | The inspector's acts are `agents/inspector.md` step 3's and step 4's, and the form names none of them, so the clearance is written in step 4 alone and the form does not change (*Scope* item 1, `## Rule changes`) |
| `docs/checks/the-fold.md` *The fold, and what tells it from a deletion* | The settling session decides every open `## Not verified` row of a released record before its directory goes, so a row of the new kind has a party that closes it after the merge, and the settle's texts do not change (*Scope*, out) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | Whether a cell and a row name a later act is a judgment of meaning, so the inspector and the proofer read it and no script does (*Scope*, out; `plan.md` *Alternatives considered*) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **A document is cut by who opens it and at which step** | `skills/implement/framing.md` opens by saying no party but the framer acts from it, so the inspector's step 4 states its clearance in its own words and cites no sentence of that file (*Scope* items 1 and 2) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The inspector's verdict gates every pull request, so `plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and what the gate reads, and `## Removes` says what goes |

- **G1** (read, `agents/inspector.md` *Order of work* step 4, the paragraph opening "The rows of `gaps.md` `## Not verified` that hold a promise's run on the real path"). A row of that kind that stands open is a `withheld` reason naming it, and the one exception is a row that names a person for a run whose platform the orchestrator's machine lacks too, which `frame/questions.md` holds as that person's row. A row naming the orchestrator at an act after the merge is a `withheld` reason by these words.
- **G2** (read, Owlery's work item for MichaelYcJo/owlery#545, `agentory/threads/1796339492-nothing-records-which-agenticseal-changes-the-bundle-took/` in the local worktree of that issue at Owlery commit `c58213b4`). The issue names it as its example, and it stands in Owlery and not in this repository, whose #545 is a release pull request. Its `gaps.md` holds one open row: S14 and *Done when* item 3, answered by "the orchestrator, at the settle of the release this work merges into". Its `frame/plan.md` *Phases* row 2 gives *Done when* item 3 to the rule of `## Rule changes` item 3, read by review, and names its first application as the settle the orchestrator runs. Its `inspection.md` *The parties* row on `gaps.md` cleared past the row because it "asks for no run the orchestrator could take before the pull request, and no person and no platform it lacks". The inspector's hand-back that the issue quotes was not opened, since no record holds it.
- **G3** (read, `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path*). Two causes alone excuse the build from a run, an agent's spawn and a platform the build's machine lacks, and the orchestrator takes the run where one holds. No sentence tells the framer how to write the cell of a promise that a later act first applies.
- **G4** (read). Each text that writes or reads a promise's row names the orchestrator or a person as the row's answerer, and no third: `agents/crafter.md` *Order of work* step 7, `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, `skills/code-review/SKILL.md` the paragraph opening **A promise is read four ways**, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, and `templates/records/sdd-plan.md` *Phases*. The list is built from the parties that write, read or close the row, as `docs/running/the-agent-set.md` splits them: the framer, the builder, the fix pass, the proofer, the orchestrator, the inspector and the settling session.
- **G5** (executed, `git grep -n -i 'lacks too\|platform the build\|spawns an agent\|names that party\|no run on the real path' -- ':!agentory/threads'` at `8e75883d5`). It prints `agents/crafter.md` step 7 and step 10, `agents/inspector.md` step 4, `skills/code-review/SKILL.md`, `skills/implement/framing.md`, `skills/implement/orchestration.md` step 2, `templates/records/sdd-plan.md` *Phases*, `tests/text/test_broad_gate_rule.py`, and `tests/text/test_the_rules_have_one_owner.py` twice. Each line of G4's texts is a *Scope* item. Step 10 of `agents/crafter.md` and the line of `tests/text/test_broad_gate_rule.py` say a promise no run reached goes back `unverified` with who answers it, which holds for the new kind. Of `tests/text/test_the_rules_have_one_owner.py`, the line that pins "your own environment lacks too" holds, and its docstring says "the inspector lets only such a row stand open" (*Scope* item 8). The search is a sample of G4's list, not the list.
- **G6** (executed, `git grep -l 'gaps' -- skills/code-review/scripts/chain_check.py` at `8e75883d5`, exit 1, nothing printed). No arm of the pull request check reads `gaps.md`, so no script refuses an open row at the pull request. `lib/gaps.py` is read by `agentic pr-body`, which copies the rows, and by the settle, which prints the open ones (read, `skills/code-review/scripts/pr_body.py` and `skills/settle/scripts/settle.py`, their imports of `lib/gaps.py`).
- **G7** (read, `skills/settle/SKILL.md` *The settling session's procedure* step 6). The settling session closes each open row as moot, answered by another record or a later run, a measurement no record asks for, or a measurement re-homed as an issue. A row whose act is the settle, or an act before it, is answered by that act's run, and a row whose act comes after the settle is one of the two measurement kinds.
- **G8** (read, `agentory/config.json` and `skills/settle/scripts/fold_check.py`). The one size limit a check of the tree holds is `Document token ceiling`, which `agentic fold` reads over the policy root `docs/` alone. This work changes no file under `docs/`, so no limit applies to the files it grows. The suites are those `CONTRIBUTING.md` *What a contribution is asked for* names.

## Scope

In:

1. `agents/inspector.md` *Order of work* step 4, the paragraph G1 quotes, names the open row of a promise that a later act first applies, beside the row a person answers, and says what clears it: the phase's *Verified by* cell as H1 states, the row as H2 states, and an act that runs only after the pull request merges (S1, S2, S3, S8).
2. `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* states what makes a promise one that a later act first applies, has the framer write its cell as H1 states, and names this kind beside the two causes that excuse the build from a run (S4).
3. `templates/records/sdd-plan.md` *Phases*, the placeholder that names the two causes, names the kind too and cites item 2's paragraph for it (S4).
4. `agents/crafter.md` *Order of work* step 7 says a run the cell gives to a later act is not the crafter's to take, and its row's `Who must answer` cell is H2's (S5).
5. `skills/implement/fix-pass.md` *The narrow set, then the read of the range* says the same of the row a fix pass writes (S5).
6. `skills/code-review/SKILL.md`, the paragraph opening **A promise is read four ways**, has the round read that the row names the act and its party as the cell does, and says the open row is then no finding (S6).
7. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 says a run the cell gives to a later act is no run the orchestrator takes before the pull request, and its row stays open for the settling session (S7).
8. Each docstring that states which open rows the inspector lets stand is rewritten so it does not exclude the new kind: the docstring in `tests/text/test_the_rules_have_one_owner.py` that G5 quotes, and the docstring of the case in `tests/behaviour/test_the_inspector_inspects.py` that reads the rows of the runs on the real path, which says "an open row is a `withheld` reason".
9. A case that reads `agents/inspector.md` in the tree holds that step 4 names the new kind and what clears it, seen red with the new sentences deleted (S1, the issue's *Done when* item 1).

Out:

- The role bundle's inspector. The issue's second *Done when* line gives each side its own issue, and Owlery's is MichaelYcJo/owlery#802 (`routing.md` *Why this way*).
- `skills/settle/SKILL.md` and `docs/checks/the-fold.md`. The settling session already decides every open row, and G7 shows a row of the new kind fits a kind it closes (S9).
- `lib/gaps.py` and every script. No script refuses an open row at the pull request (G6), and a script that read the cell or the row would decide a question of meaning (`plan.md` *Alternatives considered*).
- `docs/forms/the-inspection.md` and every other document under `docs/`. None states which open rows the inspector lets stand (`## Rule changes`).
- The sentences that place the orchestrator's runs after the last round, in `agents/proofer.md`, `skills/code-review/SKILL.md`'s opening, `skills/code-review/gate-to-pull-request.md` and `skills/code-review/orchestration.md`, and `agents/crafter.md` step 10. Each holds, since a later act's run is no run the orchestrator takes before the pull request (G5).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | Given an open row of `gaps.md` `## Not verified` for a promise whose phase's cell is H1's, and whose `Who must answer` cell names the same act and party (H2), where the act runs only after the pull request merges, when the inspector reads it at step 4, then the row gives no `withheld` reason | the case of *Scope* item 9; the round reads the paragraph's meaning |
| S2 | Given an open row naming a later act where the cell gives the promise's run to the build or the orchestrator, or names another act or another party, or the act is one a party could take before the pull request, when the inspector reads it, then it is a `withheld` reason naming the row | the round reads the paragraph |
| S3 | Given an open row naming the orchestrator for a run it could take, or a row naming a person for a run whose platform no machine of the run has, when the inspector reads it, then it reads as it did before this work: the first withholds and the second stands | the existing case on step 4's rows stays green; the round reads the paragraph |
| S4 | Given a promise that a later act first applies, when the framer writes its phase's *Verified by* cell, then `skills/implement/framing.md` and the plan template have it write H1, and no row of `frame/questions.md` | the round reads both texts |
| S5 | Given a cell that gives a promise to a later act, when the crafter closes the phase or a fix pass writes the promise's row, then the row is H2's and names no other answerer | the round reads both texts |
| S6 | Given an open row that is H2's for a cell that is H1's, when a round reads the promise, then the open row is no finding; a row whose act or party differs from the cell's is a finding | the round reads the paragraph |
| S7 | Given a cell that gives a promise to a later act, when the orchestrator takes its runs on the real path, then it takes no run for that promise and closes no row of it | the round reads step 2 |
| S8 | Given a work item framed before this change whose cell and row name the later act and its party in other words, as G2's do, when the inspector reads its row, then it reads the row as the new kind, since the paragraph asks what the cell and the row mean and no spelling | the round reads that the paragraph names no spelling |
| S9 | Given a released work item whose record holds a row of the new kind, when the settle runs, then the settling session decides it by step 6 of its procedure as it stands | G7 (read); nothing changes |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The cell of a promise that a later act first applies.** A later act is one that runs only after the work item's pull request merges, so no party of the run can take it before the pull request opens; the settle after the release that carries the work is one. The *Verified by* cell of the phase that delivers such a promise names three things for it. First, the reading that holds the promise's rule before the merge: a case that reads the rule's file in the tree, or, where the rule stands only as an operation of the design's `## Rule changes`, the round that reads that operation. Second, the later act that first applies the promise. Third, the party that takes that act | the crafter and the fix pass, which write H2 from it; the proofer at each round; the orchestrator at step 2; the inspector at step 4 |
| H2 | **The row of such a promise.** The row of `gaps.md` `## Not verified` names the promise in its `Item` cell and says the later act first applies it. Its `Who must answer` cell names the act and the party that takes it, as H1's cell names them. No party closes it before the pull request, and the settling session decides it after the release, by step 6 of `skills/settle/SKILL.md` *The settling session's procedure* | the proofer; the orchestrator; the inspector; the settling session, through `agentic settle`'s list of open rows |

## Rule changes

- nothing
  why: no document under `docs/` states which open rows the inspector lets stand, and `docs/forms/the-inspection.md` *The inspection* names none of the inspector's acts.

## Removes

- nothing
  why: the work adds no mechanism; it widens the exception of a check the inspector already makes, and the `withheld` it stops was one the inspector of G2 had to clear past by judgment.

Framed 2026-12-04 by framer, before the build.
