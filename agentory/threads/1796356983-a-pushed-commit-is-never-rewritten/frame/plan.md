# Implementation Plan: a pushed commit is never rewritten, and a row naming a commit is read by command first (#1831)

## Technical context

The tree as read at `0ef082eeb`.

- `skills/implement/SKILL.md` *Document layout*, *2. Implement test-first, and let each rule name its test* and *4. The closing memo holds only what the diff cannot show*, the three homes (`frame/design.md` *Grounding* G3, G6 and G7).
- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, its steps 1 and 2 and the paragraph opening **The orchestrator writes its row before it sends a decision** (G3, G6, G7).
- `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **A conflict with the base is integrated by merging the base into the branch, never by a rebase** (G1).
- `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, `skills/agent-contract/SKILL.md` rule 6 and `skills/verify/SKILL.md` *And something has to read the row afterwards* (G1 to G3).
- `docs/releasing/release-checklist.md` *Before starting*, which `## Rule changes` amends (G9).
- The records that name a commit by its hash, and the one script that reads two of those names (G5).
- The tree's checks a commit meets (G8).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The first rule's home is a paragraph of `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, beside the commit rules, cited by contract rule 6, by step 1 of *Orchestrator: the order inside a ticket*, by `skills/code-review/orchestration.md`, by `skills/implement/fix-pass.md` and by the release checklist (*Scope* items 1, 2, 5, 8 and 9) | A framer reads only three other sections of that file, so the rule reaches it through contract rule 6's citation alone | chosen: the crafter reads that file whole and the orchestrator reads it too, and contract rule 6 already sends every agent that commits to that section (G3). The commit rules a builder follows stand there, so the rule is read where a commit is made |
| A2. The first rule's home is step 1 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | The crafter never opens that file (G3), so a crafter amends its phase commit after its Status cell names it, and the next round's records arm refuses a `fixed` or a `target:` that HEAD no longer holds | rejected |
| A3. The first rule's home is contract rule 6 itself | Every spawn of the proofer, the inspector and the tracer, which commit on no branch of the work item, pays for a push rule only the orchestrator can act on, and the orchestrator holds the contract only through the rules step 1 names (G3), so step 1 would cite it all the same | rejected |
| A4. The rule binds every commit of the work item's branch, pushed or not (*Scope* item 1) | A party that made a slip a moment ago adds a commit where an amend would have left one | chosen: a round record's `target:`, a Status cell and a `fixed` name a commit before any push (G5), and the framer and the crafter cannot tell from their own context whether the orchestrator has pushed the commit they are about to correct (G4). A feature branch squashes into its base, so the added commit costs the history nothing, and a commit that only a rewrite repairs goes to the person (S5) |
| A5. The rule binds a pushed commit alone, as the issue words it | The crafter amends its phase commit after its Status cell names it, or after the orchestrator pushed it while the crafter worked, and sees neither; a framer's fold amends the frame commit the orchestrator read at the spawn | rejected |
| A6. A `PreToolUse` hook on `Bash` that denies `git commit --amend`, `git rebase`, `git reset` and a forced `git push` | The hook reads a command's words, and a rewrite has spellings it does not list, such as `push -f`, a `+` refspec, `--force-with-lease`, `git -c` and an alias. That is a reading guessed from words, which `skills/core/SKILL.md` *The rule a mechanism is kept against* bars from blocking. It also fires in a person's own session and in a probe's clone, which the rule leaves free (S4), and its one catch record is one release of another repository (G10) | rejected |
| A7. A check that reads the rows of *Judgments of the run* and the second cell of a closed row for the commits and the runs they name | Whether a row's claim is what a command printed is meaning, which no script reads exactly. #1639 weighed a check, a subcommand, a hook and an agent field for those rows and set them aside (`docs/running/the-run.md` *The run*) | rejected |
| A8. H1's paragraph states the whole class, the amend, the rebase, the reset and the forced push, with their one reason. The paragraph on a conflict with the base keeps its merge and cites H1's paragraph, and the release checklist is re-pointed (*Scope* item 8, `## Rule changes`) | None found | chosen: the four acts take a commit out of the branch's history for one reason (G5), and one home states them so a reader at an amend also meets the rebase. The paragraph on a conflict keeps what it alone states, when the orchestrator merges |
| A9. The paragraph on a conflict keeps its rebase sentence and reason, and H1's paragraph cites it for the rebase | Two paragraphs state the same reason. A later change of one leaves the other, and a reader at an amend reads a rule that names no reset | rejected |
| A10. The first half of the second rule stands in `skills/implement/SKILL.md` *Document layout*, after the paragraph opening **A record that says what the tree held names the commit that held it** (*Scope* item 3) | None found | chosen: the builder writes the rows of `gaps.md` and the orchestrator those of *Judgments of the run* and `frame/questions.md`, and both read that file (G3). The paragraph it follows is the rule on why a record names a commit at all |
| A11. The first half of the second rule stands in the paragraph opening **The orchestrator writes its row before it sends a decision** | The crafter writes rows of `gaps.md` that name a commit, never opens `skills/implement/orchestration.md` (G3), and goes on naming a commit from a phase record's mention of it | rejected |
| A12. Step 1's sentence on a fact of a commit is rewritten in place, so a commit, a pull request or a workflow's run is read by command and no longer by a file opened, and the rest of the sentence stays (*Scope* item 5) | None found | chosen: the sentence as it stands (G6) lets a file's mention of a commit count as a reading of it, which the new home forbids. A fact of a run or of the tree read from a file stays sound, since the file is what the record states |
| A13. Step 1 stays as it reads, and the new home alone states the rule | Step 1 still lets the orchestrator name a commit from a file it opened, and the orchestrator reads two rules on one act that say different things | rejected |
| A14. A run that shows part of an item closes the row for what it showed, and each part it did not show stands open in a row of its own (*Scope* item 4) | None found | chosen: the closed row records what the run showed, so nobody runs it again, and the open row is what `agents/inspector.md` step 4 and `agentic unverified` read as open |
| A15. The row stays open until one run shows the whole item | What the run showed has no record, and the next party runs it again | rejected |
| A16. The row is closed, and its second cell names the part the run did not show | The `Item` cell reads `closed` over a scenario nobody ran, which is the close Owlery's inspectors withheld on (G10), and `agentic unverified` counts it closed | rejected |
| A17. `agents/inspector.md` step 4 keeps its pointer to step 2 of *Orchestrator: the order inside a ticket*, which cites item 4's paragraph (*Scope* item 6) | The inspector takes one more citation to reach the rule | chosen: the issue asks for the writer's rule, and the inspector's read of a closed row already lands on it through step 2 (G7) |
| A18. Contract rule 6 carries the citation of H1's paragraph (*Scope* item 2) | Each agent reads one more clause at each spawn | chosen: it is the sentence on a commit that every agent that commits reads, the framer among them (G3) |
| A19. `agents/framer.md` names the rule for the framer alone | The next agent definition that commits on the branch has to be found and given the same sentence | rejected |
| L1. The sentences of each paragraph and each citation, outside H1's lead | None found | left to the build: no other program reads them, and the case of *Scope* item 10 is written in the same phase against what the build writes |
| L2. The bold leads of the paragraphs of *Scope* items 3 and 4, and whether item 4's rewrite keeps its paragraph's opening words | None found | left to the build: only texts this phase writes cite them, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` holds each citation to whichever lead the build writes |
| L3. Each further place outside the policy root that states, cites or reads what the work changes, and that the searches of G1 and G2 did not print | A place the build does not find goes on stating the old rule | left to the build: the proofer reads what the build found, in `trail/phases/phase-1.md` under `## What this phase found` |
| L4. Whether the new paragraphs carry a `check:` line naming the case | None found | left to the build: the *Verifiable how* cells of S1 to S8 name the case, which `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* accepts, and `agentic rules --check` refuses only a `check:` line whose target does not resolve, which the phase's suites run |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | design *Scope* items 1 to 11; H1 | `bin/test tests/text tests/behaviour -q` (`CONTRIBUTING.md` *What a contribution is asked for*), and `bin/test tests/<file> -q` on each other test module the phase changes; `bin/agentic layout --check` where the phase adds a test file; `uvx ruff check` and `uvx ruff format --check` on each Python file the phase changes. The issue's *Done when*, on the real path: the case of *Scope* item 10, which reads the files in the tree, shown red with H1's paragraph deleted, then with the paragraph of *Scope* item 3 deleted, then with that of *Scope* item 4 deleted. The operation of `## Rule changes` (S9) is no *Done when* item: the round reads it, and the settle applies it after the release | cc22f367d |

## Overlap with the release

The spawn names #1829 and #1830 as merged into the release branch, and the milestone `release: 0.51.0` orders this work after both and beside #1805. Read on 2026-12-04, #1829 (PR #1836) and #1830 (PR #1835) are in the history of `0ef082eeb`, which this frame reads, so step 2 of *Orchestrator: the order inside a ticket*, which #1830 changed, is read here as it merged. #1805's branch, read at `e967cca5e` on 2026-12-04, changes none of the files this work changes (`git diff --stat` against the release branch). Its frame's *Scope* item 5 names `skills/code-review/gate-to-pull-request.md`, `skills/writing-style/outside-the-review.md`, `docs/forms/the-inspection.md` and `docs/checks/the-pull-request-check.md`, none of which this work changes, and its `agentic path` reads the forms of the round records and of the plan's tables, none of whose form this work changes. None meets this work.

## Operational impact

No migration, no environment variable and no dependency. This pull request carries no version move.

The work adds two rules and changes no gate, so of `CONTRIBUTING.md` *What a change to a gate must carry* these apply:

- **Prompt budget.** No question to a person during the run. A commit that only a rewrite repairs adds one row of `frame/questions.md` that a person answers, which `pr.md` quotes (S5).
- **Platforms not tested.** None: the change is text and a case that reads text.
- **What it reads.** No script reads either rule. The proofer reads the rows of a work item's records at each round, and the inspector at step 4.
- **What it removes.** As design `## Removes` states.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | What the reading of the frame at the spawn proposed: 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The orchestrator read the frame at `d3cd13608` against the issue's rules and its *Done when*. The frame widens the first rule from a pushed commit to every commit of the work item's branch (A4), since a round's `target:`, a Status cell and a `fixed` close name a commit before it is pushed and an agent cannot see whether the orchestrator pushed it, and it moves the reason of the rebase sentence to H1's paragraph (A8). Both serve the issue's rule as its grounds give them, so no proposal was put. The orchestrator's spawn prompt said `agents/crafter.md` already forbids an amend; the frame's G1 search found no such sentence, and the frame stands on the search. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | No text of the plugin said that a commit of a work item's branch is never rewritten, nor that a row naming a commit or a pull request is written after reading it by command, so a rewritten commit orphaned the records that name it and a row could name what no run had shown. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
