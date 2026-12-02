# Questions for the planner: 1796255375-two-values-files-of-one-moment

The issue left two judgments open, and the tree answered both:

- Whether a forced equal clock is the failure: `frame/design.md` *Grounding* G1.
- Whether two values files of one key may share a moment in the module itself, and which writers the answer reaches: the first `chosen` row of `frame/plan.md` *Alternatives considered*, with the rows beside it.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does each `pytest (windows-latest, 3.12, --splits 4 --group <N>, ...)` job pass on its first attempt with the fix, the case of `frame/design.md` A1 among them? Neither the framer's machine nor the build's runs Windows, so no probe here can answer it. | a person | A first-attempt pass of every Windows group closes the issue's second *Done when* item. A failure of the case reopens the frame, and a failure of another case is read against the run's log. | The orchestrator dispatches `tests` on the pushed branch, as `frame/plan.md` *Phases* states, and quotes the run's id and the first attempt of each Windows group in the pull request for the person to read. | open |
