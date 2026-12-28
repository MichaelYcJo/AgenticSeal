# Questions for the planner: 1798421236-a-long-wait-loses-the-agents-cache

The owner answered Q1 on 2026-12-28 and left the case out. The judgments the issue left open that the tree or a probe answered, each with where its grounds stand:

- How an agent wakes in time, and where the bounds stand: `frame/plan.md` D1, D4 and D8.
- Whether a hook or a one-hour cache holds it better: `frame/plan.md` D2 and D3.
- Which party the bounds bind, and where a session finds its own: `frame/plan.md` D5 and D9.
- What happens when Claude Code changes the five minutes: `frame/design.md` *Rule changes*, the first row.
- Whether an agent whose cache has expired is resumed: `frame/plan.md` D6.
- Who reads the later run, and what each result calls for: `frame/design.md` H3.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether an agent that thought for minutes before a full run or wait may lose its cache once | *Done when* 1 of #2192 asks that the text "has it wake before its cache expires". An agent that thinks for over three minutes and then runs a foreground call to its bound of 120 seconds, or thinks for over two and then waits the whole 180, can still lose its cache once, and no text can see it coming. No agent of December did. Is this case left out of the issue? | a person | **Leave it out**: the change stands as built, and the follow-up row names such a loss apart. **Give agents a one-hour cache**: the case is covered, and by `frame/grounding.md` F7 every kind of agent costs more than with the rule followed | the change is built and reviewed without it, and the work item waits for the answer where a round or the inspection finds that the case departs from the item | answered 2026-12-28 by the owner: **Leave it out** |
