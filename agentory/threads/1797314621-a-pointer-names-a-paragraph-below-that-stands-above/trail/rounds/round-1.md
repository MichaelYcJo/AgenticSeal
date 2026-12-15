# Review round 1: 1797314621-a-pointer-names-a-paragraph-below-that-stands-above

```iadd
target: bb32e242 against release/next
```

The base is `origin/release/next` at `16eade50`. The round reviewed the range `16eade50..bb32e242` in the branch's worktree and changed no file there except this record. It ran no probe and made no clone, because each question below was settled by reading. This is the work item's first round, so no fact is carried from an earlier one. `agentory/parity.json` is not declared, so no parity review applies.

## Findings

No finding.

## Confirmations

What matched: the change does what #1999 asks. The sentence at `templates/setup/config.md:534-539` now ends "which the paragraph above opening **A run that failed only in files that fail at the base is recorded** states". The paragraph it names opens at `templates/setup/config.md:467` with "**A run that failed only in files that fail at the base is recorded, and passes the gate's exit.**", in the same section and above the sentence. That paragraph states the `failing on base too` and `on-base-by-hand` conditions the sentence refers to. The quoted words are the opening of that paragraph and of no other paragraph in the file: `git grep -n -F "fail at the base is"` printed only lines 467 and 537 in the template (executed).

What matched: what worked before still works. The diff changes prose only (`git diff 16eade50..bb32e242 -- templates/setup/config.md`, executed). The one case that reads this sentence's neighbours, `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:189-207`, asserts sentences the diff leaves unchanged, and it compares flattened text, so the new line break does not affect it (read). Both new lines fall within the 88-column limit of `tests/behaviour/test_docs_line_wrap.py:41` (read). The bold opening words span a soft line break, as the paragraph's own bold opening at `templates/setup/config.md:467-468` already does (read).

What matched: no test is owed. The diff is prose only. `skills/verify/SKILL.md` *The narrow command still has to be able to fail* gives a prose-only change "whatever actually parses those files", and no case or check reads the pointer's words: `git grep -n -F "below on a recorded run"` printed only records of work items (executed). The diff touches no seam of that section's seams row, so the round owes no break. The promise S1 is checked by a read, as its *Verifiable how* cell states, and this round made that read in the first line above.

What matched: the class of the defect is covered. `grep -n -i "below\|above" templates/setup/config.md` lists every line in the file that points by direction (executed at the target). Each line that points to a section, a paragraph, an example or a table finds it where the pointer says: *Small change* (line 7, at 837), *Mode* (lines 24 and 79, at 187), *Broad gate* (line 31, at 228), *Commit and pull request language* (line 43, at 81), *What no key governs* (line 98, at 129), the example above (lines 190 and 224, at lines 67-76), the example key above (line 277, at line 240), *There is no default* (line 190, at 215), the tables at lines 353 and 365, *What the gate reads when a test fails* (lines 385, 386 and 398, at 400), *The criterion for choosing a value* (line 402, at 389), "the one described below" (line 426, at 467), and *A key that will not read is refused* (line 918, at 942). A pointer worded with "next paragraph", "earlier" or "further down" falls outside that listing. A search for those words found two "next paragraph" lines (37 and 40), and each points to the paragraph at line 44 that follows it (executed). That search is a sample, since a pointer can be worded in ways it does not list.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the crafter's hand-back labelled the broad suite `unverified` and named the orchestrator. The hand-back did not reach this round. No record at the target claims the suite passed: `gaps.md` `## Not verified` names only the narrow tests and the `Fast checks` command. | the crafter's hand-back of phase 1 | the orchestrator |

## Probes

| Command | Result |
|---|---|
