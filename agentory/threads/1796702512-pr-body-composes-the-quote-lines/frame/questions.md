# Questions for the planner: 1796702512-pr-body-composes-the-quote-lines

The issue left these open, and the tree answered each, so none is a row:

- Which lines `agentic pr-body` composes: the prefix row and each row a person answers (`frame/plan.md` *Alternatives considered* A2 and A3).
- What stays hand-written in `pr.md`: the `Closes` and `Part of` lines, the quote of a standing row of *Alternatives considered*, the sentence on a defaulted language key and the attribution line (`frame/plan.md` *Alternatives considered* A4 and A5).
- How a `pr.md` committed after a `cleared` verdict follows it: the closing records gain it (`frame/plan.md` *Alternatives considered* A6).
- Where `pr.md` is written in the order of the run, and what runs before the inspector in its place (`frame/plan.md` *Alternatives considered* A7, A13 and A14).
- Whether the inspector keeps its check of the body (`frame/plan.md` *Alternatives considered* A8).
- Whether a work item with no `frame/plan.md` gets a body, and what a work item on the ladder's second rung holds: the file, with its judgments alone (`frame/plan.md` *Alternatives considered* A15).
- Whether the spelling the prefix row is found by is one the records already hold (`frame/design.md` *Grounding* G6).

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the check on GitHub's runner accepts this work item's own body and a `pr.md` commit after the verdict | Does the `hygiene` check on GitHub's runner pass this work item's ready pull request, whose body the tree's `agentic pr-body` composes with the quotes' section, and, where a commit of `pr.md` follows the verdict, read the inspection as cleared? The check is the job `release` of the workflow `hygiene`, in `.github/workflows/hygiene.yml`, whose step `a declared review chain has the round record it claimed` runs the tree's `chain_check.py`. No probe answers it before the pull request: the runner checks out the pull request's merge ref and reads the body from its event, which no machine of the run does, so the build's cases and its runs in a clone hold `frame/design.md` S11 and S15 on one machine alone. | a measurement | **Passes**: `agentic pr-wait <N>` on this work item's pull request exits 0 with that job passed, S11 and S15 hold on the real path, and nothing changes. **Fails**: `agentic pr-wait <N>` exits 1 and names the job, its log names where the runner composes or reads otherwise than the checkout did, the pull request does not merge, and the difference is a defect of this work, repaired on the branch. | The work goes to its pull request on the cases and the runs that phases 1 and 2 of `frame/plan.md` name. The orchestrator takes the measurement with `agentic pr-wait <N>` once the pull request is open, and a check that fails keeps the pull request open. | open |
