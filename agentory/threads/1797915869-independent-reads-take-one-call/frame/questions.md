# Questions for the planner: an agent's reads that wait on nothing take one call

Judgments the issue left open that the tree or the probe answered, so nobody reopens them:

- Which steps make runs of reads that wait on nothing, and how many calls each took: `frame/grounding.md` *Facts* M2 and M3.
- Which steps' texts name the command: `frame/plan.md` *Alternatives considered*, the row on the four step texts.
- Whether the command holds each step's list or takes its reads as arguments: `frame/plan.md` *Alternatives considered*, the row on a generic command.
- Whether `agentic section` is extended, replaced or kept: `frame/plan.md` *Alternatives considered*, the row on a module of its own, and `frame/design.md` `## Removes`.
- What produces the 1.26 tool calls for each model call: `frame/grounding.md` *Facts* P1.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the command is built for a saving of at most 2.5 % of the context summed | The measure shows runs a step names in three steps of the proofer and the framer: 40 model calls beyond a run's first and 7.35 M tokens across the 25 agents, 2.5 % of the 290.1 M summed (`frame/grounding.md` *Facts* M3). The harness's inline bound lowers that for the proofer's records (M5). Most of the runs, 177 of 247 calls, read files no step names, and no command reaches them. The issue asks for the command where the measure shows runs, and it shows them. The tree and the probe give the size of the saving. They do not say how large a saving outweighs a new command, its cases and four longer step texts, which `skills/core/SKILL.md` *The rule a mechanism is kept against* leaves to the owner's weighing. Is the command built? | a person | **Build the command**: the frame as written, two phases. The reading after the release shows whether tool calls for each model call moved for the proofer and the framer. **End at the measure**: phase 1 and *Scope* items 1, 2, 3 and 5 leave the plan. *Scope* item 4 stays, so the measure and its probe are kept, the orchestrator posts the measure, and the issue's Asked 2 and *Done when* 2 are answered as measured and not built | **Build the command** | answered 2026-12-22 by the owner: **End at the measure** |
