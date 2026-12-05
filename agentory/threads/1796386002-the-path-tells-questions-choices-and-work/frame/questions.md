# Questions for the planner: the path tells which questions were asked, what was chosen and what each step did (#1842)

The issue left these judgments open, and the tree, a document or a probe answered each. They are not questions:

- Whether a drawing of questions, choices and work changes anything for its reader, or what 0.51.0 added goes: `frame/plan.md` *Alternatives considered* rows A1 and A2, on `frame/design.md` G1.
- Which records the drawing copies and where each stands: `frame/design.md` H1 and its table *What each step copies*, on G3.
- What a phase shows when its `Delivers` cell holds only numbers: rows A5 and A6 and the two rows under A6, on G4.
- How copied text is written for Mermaid and where it is cut: rows A3 and A4 and the rows under each, on G7 and G8.
- Where a question and a judgment stand in the flow, and what a merged work item shows: rows A9, A10 and A11 and the rows under A9, on G5 and G6.
- In which order the steps stand, which of them anchor a row, and how many `gate` steps a gate that ran twice shows: rows A23 and A24 and the rows under each, on `frame/design.md` G17.
- What the body's section carries, and whether it reads the same at the merge ref: row A12, on G9.
- What a fix shows, and whether a commit inside a copied line breaks the issue's bullet on commit hashes: row A7 and the rows under it, and the rows under A14, on `frame/design.md` G16.
- Which decisions no form holds: `frame/design.md` *Scope*, out, its first two items.

| # | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|
| Q1 | Does GitHub's page draw the section's Mermaid block as a flowchart a person can read, with each character that `frame/design.md` H3 writes as an entity code shown as the character, each line of a step on a line of its own, and no node too wide or too long to read? The cases hold the text of the block. Only a renderer shows what it draws: GitHub's runs in a browser, and a render with Mermaid's command line tool was not permitted in the framer's environment (`frame/design.md` G8), so neither the tree nor a probe answers it | a person | **It renders and reads well:** the issue's second *Done when* item holds on GitHub's page. **A code shows as written, a line break is not taken, or the block shows an error:** a defect of H3 or H2, sent to a fix pass before the merge with the block quoted. **It renders, and a node is too wide or too long to read:** the length of H2's cut changes, by the same route | The build goes on Mermaid's documentation of entity codes and of `<br>` in a quoted label. The cases of `tests/lib/test_mermaid_label.py` and `tests/skills/test_run_path.py` stand for the rendering until a person opens this work item's own pull request, whose body holds the section once the work item holds a round record, and looks | open |
