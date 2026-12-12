# Design: an inspection re-run reads a round-read repair as unread (#1954)

## Grounding

The tree as read at `5f6a980a7`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No fix that no round reads* | A change after the last round is read by a round, or by the inspector where it touched the records alone or is small by count. A repair a verifying round read is no fix the inspector reads in a round's place, so the run after the verdict reads it as a first run reads the commits a round read: H1 and *Scope* item 1 |
| `skills/implement/orchestration.md` *A small change* | The inspector judges the two judged clauses for the commits after the last round record. A commit before that record's `target:` is held to neither clause, which A1 states |
| `docs/forms/the-inspection.md` *The inspection* | The inspector's order of work is `agents/inspector.md`'s, so the change stands in that file and writes no `## Rule changes` operation (G6) |

**G1. What produces the symptom, and whether it still stands at `5f6a980a7`.** `read`: `agents/inspector.md` *Rules*, the rule *The inspection covers HEAD, and a re-run audits what came after*. Where `inspection.md` holds a verdict block when the inspector starts, the run reads that block's reasons, the gate's record and the branch's own commits since the block's `target:`, and "opens no other record". It reads each listed commit that touches a path outside `agentory/threads/<item>/` "as step 4 reads a close or a fix no round read", and step 4 reads such a commit against the two judged clauses of `skills/implement/orchestration.md` *A small change*. The rule names no round record written after the block, so a repair that a verifying round read is still judged as a fix no round read, and the closes of that round are never opened. The rule also says that a close a `confirms:` line of the newest block names "is named again on a line of the block you append", which carries a finding of a record that is no longer the last (G4). The defect stands at `5f6a980a7`. The producer is this rule's text, which is what #1954 asks to change, so no row of `frame/plan.md` weighs a fix of the symptom alone.

**G2. The rule is unchanged since the release the issue cites.** `executed`: `git diff --stat v0.58.0 5f6a980a7 -- agents/inspector.md skills/implement/orchestration.md skills/core/SKILL.md skills/code-review/scripts/chain_check.py` printed nothing.

**G3. A first run already reads a round written after an earlier verdict.** `read`: `agents/inspector.md` step 2 opens a `trail/rounds/round-N.md` "for the claims step 3 samples and the closes step 4 confirms". Step 4 runs `chain_check.py --inspecting`, reads each finding it names in the words of `CONFIRMATION_OWED`, and carries a `confirms:` line of the newest block only for "each finding of the last record". It reads against the two judged clauses only the commits after the last record's `target:`. So a first run reads the round's record and its closes, and judges no commit the round read. This is the structural assumption the chosen row of `frame/plan.md` *Alternatives considered* stands on.

**G4. The check names what a re-run after a round leaves unread.** `executed`: a probe built a repository in the framer's scratch directory with `skills/code-review/scripts/chain_check.py` of a `git clone --no-local` at `811b5aa84`. Its branch holds round 1 at the code commit, a small `fixed` pass, a verdict block reading `withheld` with `confirms: round-1#1`, a repair of 80 added lines in a second file, round 2 at the repair confirming `round-1#1`, a small `fixed` pass of round 2's finding 1, and its close. `python3 skills/code-review/scripts/chain_check.py --baseline main --root <world> --inspecting` exited 0 and printed two lines of the records arm. One names `round-2.md`'s finding 1 with "the inspector's confirmation is owed, a `confirms: round-2#1` line in the newest verdict block". The other refuses the block's `confirms: round-1#1` as naming "no finding of the last round record". The rule's first listing command, `git log --ignore-submodules=none --no-merges --name-only <target>..HEAD ^main`, run in the same repository, printed `trail/rounds/round-2.md` under the round's commit and under its close's commit. So the rule's own listing already shows each round record written or changed after the block, and the run that carries `confirms: round-1#1` into its block writes a line the check refuses.

**G5. How often a re-run follows a round record.** `executed`, 2026-12-13, by a script under the framer's scratch directory: for each work item under `agentory/threads/` at the newest tag matching `v0.5*` that holds its `inspection.md`, and for each verdict block followed by a later block, `git diff --name-status <earlier target>..<later target> -- <item>/trail/rounds/`. Of 67 such pairs, 56 changed no round record, 8 added one, 1 changed one, and git could not read 2. The count shows how often a round record follows a verdict block, whichever release's inspector wrote the block, and not how often the rule misread one. The 56 are the re-runs the rule's own reading serves, which is the premise that keeps it (`frame/plan.md` *Alternatives considered*).

**G6. Each other place that states or cites the rule.** `executed`: `git grep -n -e 're-run audits what came after' -e 'opens no other record' -e 'named again on a line of the block' -e 'audits as a first run does' 5f6a980a7 -- . ':!agentory/threads'` printed `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md` and `tests/behaviour/test_the_inspector_inspects.py`, and nothing under `docs/`. The search is a sample, since a citation wrapped across two lines escapes it, and reading `skills/code-review/gate-to-pull-request.md` for the rule's title found a second citation there. In that file, the paragraph opening **Commit `trail/gate.md` once the gate has written it, and `inspection.md` once the inspector has** sends a `no broad run at HEAD` verdict to a run that reads the earlier verdict's reasons, and the paragraph opening **On the broad run's exit 1 spawn nothing more.** says the next run "reads that repair's diff as" the rule states. A first run reads the whole diff, so both hold as they stand. `agents/inspector.md` step 2 sends a run that finds a verdict block to "what the rule gives in place of this step and steps 3 and 4", and step 4 names a confirmed close again "where the rule has you read the commits since that block". Both hold once the rule gives the first-run audit for H1's case, as it already does for a block that stands on no audit.

**G7. The phrases the definition's cases pin.** `read`: `tests/behaviour/test_the_inspector_inspects.py` *TestDefinition* pins, in the rule, "opens no other record", "as step 4 reads a close or a fix no round read", "is named again on a line of the block you append" and "stands on no audit, and the run after it audits as a first run does", among other phrases of the same cases. The change keeps each of them, so no case is narrowed.

**G8. What the checks of the tree hold the commit to.** `read`: `tests/behaviour/test_docs_line_wrap.py` lists `agents/inspector.md` among the files whose prose lines stay within 88 columns. `agentory/config.json` sets no `File length` key, and its `Document token ceiling` is read for the policy root alone (`skills/settle/scripts/settle.py`). The census of `tests/censuses.py` refuses a real machine path in every tracked file, the work item's records among them.

## Scope

In:

1. **The rule *The inspection covers HEAD, and a re-run audits what came after*** in `agents/inspector.md` *Rules* states H1, in its closing paragraph beside the cases that already audit as a first run does. The sentence that opens the rule's list, which says the run "opens no other record", names that the closing paragraph's cases audit as a first run does. A1, A2, A4.
2. **A case of the definition** in `tests/behaviour/test_the_inspector_inspects.py` *TestDefinition* that pins H1's condition, its consequence and its failure case in the rule, shown red against the definition at `5f6a980a7`. A1, A2, A4.
3. **`changelog.md`** of the work item, under `### Fixed`.

Out:

- **`skills/code-review/scripts/chain_check.py` and the core's row.** The check already names a close owed after the new round and refuses a `confirms:` line of an earlier record (G4). What goes unread is the inspector's reading, not the check's.
- **The re-run's reading where no commit since the block touches a round record.** It stays as it stands (A3), since every commit outside the records after such a block is a fix no round read (G1, G3).
- **`skills/code-review/gate-to-pull-request.md` and `docs/`.** Their statements hold as they stand (G6).
- **An eval case of the inspector** under `evals/behaviour/inspector/`. `frame/plan.md` *Alternatives considered* weighs it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 a round read the repair | Given an `inspection.md` whose newest block reads `withheld`, then a repair a verifying round read, the round's record committed, and a small pass that closes one of its findings `fixed`, when the inspector runs again, then it audits as a first run does. It reads the repair's commits as commits the round read and judges neither judged clause on them. It reads the round's `fixed` close as step 4 reads a close owed its confirmation. Its block names no `confirms:` line for a finding of an earlier record | the case of *Scope* item 2, reading `agents/inspector.md` in the tree; the orchestrator's run of `frame/plan.md` *Phases* row 1 |
| A2 a round record changed | Given a newest block, and a later commit of the branch that changes a round record the block's tree already held, such as a close block rewritten, when the inspector runs again, then it audits as a first run does, as in A1 | the case of *Scope* item 2 |
| A3 no round since the block | Given a newest block and only commits since it that touch no path under `trail/rounds/`, when the inspector runs again, then it reads the block's reasons, the gate's record and the commits since the block as the rule reads them at `5f6a980a7` | the cases of *TestDefinition* that pin the rule today (G7), unchanged |
| A4 the listing fails | Given a newest block whose `target:` the listing command cannot read, so that git exits non-zero, when the inspector runs again, then it audits as a first run does | the case of *Scope* item 2 |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Where a commit that the rule's first command lists, `git -C <root> log --ignore-submodules=none --no-merges --name-only <target>..HEAD ^<base>`, touches a path under `agentory/threads/<item>/trail/rounds/`, a round record was written or changed after the newest verdict block, and the run audits as a first run does: steps 2 to 4 whole, step 4's reading of a pass small by count through `chain_check.py --inspecting` among them, with no `confirms:` line of the newest block carried except as step 4 carries one. Where that command exits non-zero, the run audits as a first run does as well | the inspector on each run that finds a verdict block in `inspection.md`; the orchestrator, which spawns that run after a verifying round as the paragraph of `skills/code-review/gate-to-pull-request.md` opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.** gives it |

## Rule changes

- nothing
  why: the policy root states no reading of a run after a verdict, and `docs/forms/the-inspection.md` *The inspection* gives the inspector's order of work to `agents/inspector.md` (G6)

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| nothing | | the change adds sentences to one rule and a case, and rewrites no sentence a case pins (G7) |

Framed 2026-12-13 by framer, before the build.
