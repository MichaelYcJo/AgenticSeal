# Phase 2: 1796171339-a-release-milestone-names-its-number

## What this phase found

**The frame held.** Each document, section and sentence of `frame/design.md`
*Scope* items 5 to 9 and of `## Removes` stood at HEAD as stated, and the
handover H4 was kept as stated: the module's docstring cites
`docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built*, in the commit that writes the section. Each
path was opened in the tree.

**Choices taken from `left to the build` rows of `frame/plan.md`
*Alternatives considered*:**

- Where each sentence of *Scope* item 5's section stands: the section sits
  between *A milestone answers when, and takes four shapes* and *A label
  answers what it is about*, in the order the scenarios give: the number's
  proposal (S9, S10), the opening (S11), the description's five parts (H2),
  a later request (S12), an issue whose prefix changes the number (S13), and
  one closing paragraph that cites the checklist for the cut and the close
  (S14, S15). It shows no example description, since a description with a
  real version in it is a loaded file the release hygiene case refuses.
- Which case reads which text: S9 to S15, S16, S17 and *Scope* item 6 stand
  in `tests/text/test_a_release_milestone_names_the_release.py`, one case
  per scenario, each reading the section, the checklist or the batch
  section by its heading.
- The section's `check:` line names that file, so the rule has a case
  behind it as `skills/implement/SKILL.md` *2. Implement test-first, and let
  each rule name its test* asks.

**A statement of the frame the build could not keep as written.** The
search of `frame/plan.md` *Phases* must print nothing, and a case that holds
the search spells the old sentences it looks for, so the case itself printed
three lines of the search. The case builds the pattern from the sentences'
words joined by `[ ]`, so no line of the file spells an old sentence. The
paragraph that opened with the old shape's rule had its bold lead reworded
(*A goal milestone is named by what it builds and carries no number*)
because the search's alternative `A planned milestone is named` matched the
new lead as well; the new lead states the same rule for a goal milestone.

**No mutation run, and why.** The phase adds no unit that adds behaviour:
the changes are three documents, a paragraph of the shipped skill, a
docstring citation and cases that read the text. Contract rule 15 is the
red: the 12 cases of the new file were run against the documents as they
stood before the phase, with the phase's patch reverted, and all 12 failed.
They pass with the texts in place (12 passed).

**Run on the real path, and what is not run.** The cases of S9 to S17 read
the texts in the tree (executed: `bin/test` over the new file, 12 passed).
The search of the phase's *Verified by* cell, typed from the top level at
HEAD, printed nothing and exited 1 (executed). The orchestrator's run, the
open release milestone read on the tracker and its description brought to
H2, and the run of S13 on a real issue, are `unverified` rows of `gaps.md`
`## Not verified`.

**The set run (executed).** `bin/test tests/text tests/behaviour
tests/github/test_release_milestone.py
tests/github/test_release_completeness_check.py -q`: 1068 passed, 11
skipped, 1 warning. The warning is
`skills/code-review/SKILL.md:385` as a near-miss contract citation, a file
this phase does not change. `ruff check` passed and `ruff format` left the
new test file unchanged after one reformat, before the commit. No file under
`agents/` or `evals/` changed, so the eval harness was not reached.

**The read of the range.** `agentic range
agentory/threads/1796171339-a-release-milestone-names-its-number --from
0ad1db76a --out <scratch>/range.txt`, run at `225209d7f`, printed 1107
lines, then once more at `b403f211d` for the one commit after it, `4e9161f2e`, which rewrote the search case's pattern, read in its hunks and the changelog, plan, gaps and routing files
whole. Statements HEAD contradicts: none in the files this phase writes;
none in `routing.md` or the frame lines it does not write. The read caught
the matching of the search (above). The sample of the old rule's other
places, `git grep -n -i 'never by a version\|never holds a number\|prediction kept' -- docs skills agents .github tests README.md`,
printed nothing, and is a sample of three spellings; it does not reach a
sentence a line wrap splits, and the round reads the three documents for
those.
