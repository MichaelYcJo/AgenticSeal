# Questions for the planner: 1796088913-a-round-reads-the-plans-promises

The issue left these judgments open, and the tree answered each. Their grounds stand where each line points.

- What *Who keeps the acted-on records current* says while #1704's fold rule has not shipped: `frame/plan.md` *Alternatives considered*, D6 and the three rows under it, and `frame/design.md` *Grounding*, the row on `skills/implement/orchestration.md`.
- Which records a later step acts on, `changelog.md` among them: `frame/plan.md` *Alternatives considered*, D5, and `frame/design.md` *Data & interfaces*, H2.
- When a stale sentence of such a record is a finding: `frame/plan.md` *Alternatives considered*, D7.
- Whether the reader requires the `kind:` line: `frame/plan.md` *Alternatives considered*, D2, and `frame/design.md` *Grounding*, G2.
- Which kind a finding takes where two apply, and which kind a broken policy clause takes: `frame/design.md` *Data & interfaces*, H1.
- How the flow log counts by kind: `frame/plan.md` *Alternatives considered*, D3 and D13, and `frame/design.md` *Grounding*, G5.
- Whether the two stages stay: `frame/plan.md` *Alternatives considered*, D4, and `frame/design.md` *Grounding*, G7.
- What becomes of the record rows of *Comparison axes*: `frame/plan.md` *Alternatives considered*, D8, and `frame/design.md` `## Removes`.
- Whether the inspector's audit changes: `frame/plan.md` *Alternatives considered*, D9, and `frame/design.md` *Grounding*, G8.
- What a `frame gap` finding holds and where it goes: `frame/plan.md` *Alternatives considered*, D10.
- What a round does with a promise whose run is the orchestrator's: `frame/plan.md` *Alternatives considered*, D11.
- Whether the policy root changes: `frame/design.md` `## Rule changes`.
- Where this work meets the release's other items: `frame/plan.md` *Overlap with the release*.

Each run the build cannot take is the orchestrator's, in `frame/plan.md` *Phases* row 2, and none needs a platform the run's machines lack.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does the kind of a finding stand as a `kind:` line inside the finding block, which a pull-request check pinned to an earlier release refuses? The probe of `frame/design.md` G1 showed the refusal. The tree cannot say how many repositories run a `.github/workflows/hygiene.yml` pinned to an earlier release, or whether one move of the pin by a person in each is a price the owner accepts, and no probe reads another repository's workflow. | a person | **Inside the block** (`frame/plan.md` D1): the reader holds the six spellings, `agentic pr-body` carries the line to the pull request body, and a later count reads it exactly. A repository with an older pin fails its ready pull request on the first record that holds the line, until a person runs `agentic pr-checks remove` and then `agentic pr-checks install`. **Outside the block, as a line of prose in the finding's section**: an older check reads past it and nothing breaks. No script reads it, the body does not carry it, and the orchestrator routes and counts on a line whose spelling nothing holds. `frame/design.md` H1, *Scope* item 1, S1 to S5, the second and fourth `## Rule changes` items and phase 1 change with this answer | Inside the block, with the break stated in `changelog.md` and in `frame/plan.md` *Operational impact* | answered 2026-12-01 by the owner: inside the block |
