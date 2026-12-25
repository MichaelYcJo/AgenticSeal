# Grounding: the settle's dry run counts what earlier settles removed

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process* | the script counts what a cell spells and decides no kind; the edge cases no session acts on go to the docstring (*Scope* items 4 and 5) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | a reading guessed from words is not made, so a cell with no backticked path is counted as naming no document |
| `CONTRIBUTING.md` *The test layout* | the new module's own test file (*Scope* item 4) |

## Facts

- F1. The issue's figures hold in kind and have moved in number. `agentic settle --released-at 7d05d32ad` prints 199,320 bytes for 18 released work items. The section of the earlier settles is 147,208 of them, and all other sections together are 52,112. Executed: `bin/agentic settle --released-at 7d05d32ad`, its output split at the section's headings. The issue's 14 work items were read before the release of v0.69.3 reached `main`.
- F2. The section holds 173 rows under 49 different `Judged against` cells. Those cells name 19 documents by a backticked `.md` path, and 11 rows under 4 cells name none. The rows come from 11 releases. One line for each document, in a form close to H1's, takes 1,294 bytes, so the dry run comes to about 54 KB with the new heading. Executed: a probe that calls the script's own reader and counts its answer.
- F3. Under `--all-earlier` the dry run prints 1,165,147 bytes today, for 1,295 rows. The same count takes 79 lines and 8,473 bytes over 92 releases. Executed: `bin/agentic settle --released-at 7d05d32ad --all-earlier` and the same probe.
- F4. The rows of one document take between 4 and 39 KB for the eight documents with the most: 38,946 bytes for `skills/implement/decisions-after-the-frame.md`, 30,640 for `skills/implement/orchestration.md` and 16 KB or less for the others. The rest of the dry run is 52 KB. Executed: the output of F1, its groups summed by document.
- F5. What produces the size is the rows' text: the section writes the judgment and the grounds of every row of the two newest removing commits, and one of these, the settle of #2108, removed 26 work items. Read in `skills/settle/scripts/settle.py` and in `git log`.
- F6. The reader of the removed plans returns each row with its cell, its work item and its release, and the section's text is written in one place, so a count needs no further `git` call. Read in `skills/settle/scripts/settle.py`.
- F7. The script already loads two modules of its own directory, one for each section with a judgment of its own to make. Read in `skills/settle/scripts/settle.py`.
- F8. The docstring of `skills/settle/scripts/settle.py` already states most of the edge cases the skill states. Read in both files.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Keep the rows and bound them more tightly, by one removing commit or by a count of rows | one large settle fills the section again, as #1481's bound showed | a commit is no bound on size, and a bound on rows hides rows without saying on which document |
| One line for each cell as written | 49 lines for 173 rows, and 510 for 1,295: a cell is free text, so the lines grow with the rows | the issue asks for growth with the documents |
| One line for each section, the path with its heading | a heading is spelt in many ways in the cells, and a renamed heading splits one document's count | the issue asks for the document |
| `--earlier-rows` prints the whole dry run with the rows in it | the settling session pays 52 KB again for each document it looks up | the session has read the rest already |
| A flag that takes no document | the one way to the rows is 147 KB, which is what no session read | the session needs the rows of the kinds it weighs |
| `--all-earlier` keeps printing rows | one flag widens the reading and prints the rows, so the counts over every release can never be read alone | 1,165,147 bytes against about 60 KB for the counts |
| Counts over every removing commit by default | the releases on each line grow with each settle | #1481 asked that the default not grow with the releases, and the last line names the flag |
| The counting inside `skills/settle/scripts/settle.py` | the file, which holds the reading, the apply and the notes, gains one more subject | a new subject lives in a module of its own |
