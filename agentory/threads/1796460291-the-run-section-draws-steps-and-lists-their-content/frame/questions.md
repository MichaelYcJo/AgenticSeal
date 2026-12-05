# Questions for the planner: the run section draws its steps and lists their content (#1852, #1847)

The issues left these judgments open, and the tree, a document or a probe answered each. They are not questions:

- Whether the section and `agentic path` number their steps the same way, which #1847 leaves to the frame: `frame/plan.md` *Alternatives considered* row A2 and the rows under it, on `frame/design.md` G3.
- What a `frame changed` step says in place of the commit's subject, which #1852 leaves open: row A3 and the rows under it, on `frame/design.md` G4.
- What guards a record's text once it stands in the body's list rather than in an escaped node: row A4 and the rows under it, on `frame/design.md` G5.
- Where a question's answer stands once the flowchart holds no copied text: row A5 and the rows under it.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does GitHub's pull request page draw the section so a person reads it, #1852's fourth *Done when* item: a flowchart whose boxes hold a number and a step's kind, with no tall column of narrow boxes, and under it, inside the same block, a list in which each step's content is whole and wraps to the page? Only GitHub's renderer in a browser shows it, on a pull request page, which opens only after the build and the review, an act that leaves the build's machine; no probe of the framer's runs that renderer | a person | **It reads:** #1852's first and fourth *Done when* items hold on the page. **A box is still too tall or too wide, the list does not render as a list, or a code in a label shows as written:** a defect of H1, H2 or H4, sent to a fix pass before the merge with the section quoted. **It reads, and the flowchart is too long to follow:** a new issue, since the steps and their order are #1842's and this work keeps them | The build goes on Mermaid's flowchart syntax and GitHub's Markdown, held by the cases of `tests/skills/test_run_path.py` and `tests/skills/test_pr_body.py` and by phase 3's run over #1842's work item, whose body holds the section whole. The person looks at this work item's own pull request, whose body holds the section once the work item holds a round record | open |
