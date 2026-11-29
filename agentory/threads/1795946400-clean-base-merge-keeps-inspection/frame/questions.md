# Questions for the planner: 1795946400-clean-base-merge-keeps-inspection

The issue left these judgments open, and the tree answered each. Their grounds stand where each line points, and nobody reopens them here:

- Whether the issue's first *Done when* line already holds in this repository's check: yes, in the inspection arm (`frame/design.md` *Grounding* G3); where the symptom does stand here, `agentic pr-body`'s mark: G4.
- Whether the check or the guidance holds a merge's own resolution: the guidance (`frame/plan.md` *Alternatives considered* A1 and A2, on `frame/design.md` *Grounding* G7, G8, G9 and G17).
- Whether a path whose content equals the base's is what keeps the inspection, as the issue words it, or git's own reading of the resolution: git's reading (`frame/plan.md` *Alternatives considered* A3, on `frame/design.md` *Grounding* G8).
- Whether `agentic pr-body` stays owed after a merge that owes no inspector: yes, with `--base` (`frame/design.md` *Data & interfaces* D2; `frame/plan.md` *Alternatives considered* A5).
- Which base `agentic pr-body --base` reads, and how a spelling resolves: the ref `agentic gate` resolved its `--base` to, as the `base` row of its report names it, such as `origin/<branch>`, which git resolves as given; in the inspector's step 2, the commit the inspector resolves from the plain branch name its prompt names, the commit on the same row (`frame/design.md` *Grounding* G13, *Data & interfaces* D1, `trail/phases/phase-1.md`).
- Where the record of a merge that owes no inspector stands: in the merge commit and G7's command on it, with no *Judgments of the run* row (`frame/design.md` *Grounding* G21, *Scope* item 3; `frame/plan.md` *Alternatives considered* A9 and A10).
- What a merge of more than two parents owes: what a resolution outside the records owes (`frame/design.md` *Grounding* G8, *Data & interfaces* D2).
- Whether the core's invariant table changes: no (`frame/design.md` *Grounding* G16).
- Whether the git floor moves: no (`frame/design.md` *Grounding* G17).
- Whether anything here is a `feat:`: this frame reads it as `fix:`, and the prefix is the orchestrator's to judge (`frame/design.md` *Grounding* G18).
- How the issue's line on cases reads here: it names the other repository's check and its pinned copies. In this one, line 1 is pinned by the existing case of G3, *Scope* item 2 pins the mark across a clean merge, and line 2 is held by the guidance rather than by a case (`frame/plan.md` *Alternatives considered* A2).
- Which items of the release this work meets: none (`frame/plan.md` *Overlap with the release*, on `frame/design.md` *Grounding* G19).
- Whether this item carries the version move: no (`frame/plan.md` *Operational impact*).

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does the owner accept that this work departs from #1689's second and third *Done when* lines, so that a merge's own resolution owes the inspector by the guidance of `skills/code-review/orchestration.md` and not by the check, with no case holding it? | the owner | (a) no answer yet: the pull request carries `Part of #1689`, and #1689 stays open for those two lines; (b) accepted: the acceptance is folded into #1689's body and a later pull request, or this one before it merges, carries `Closes #1689` | (a): `Part of #1689`, since closing an issue whose *Done when* the tree does not meet needs the owner's word, and the inspector withheld on it (`inspection.md`, the block at `8a0041e1`) | open |
