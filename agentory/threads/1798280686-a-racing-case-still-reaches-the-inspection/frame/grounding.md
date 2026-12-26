# Grounding: 1798280686-a-racing-case-still-reaches-the-inspection

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script may gate the presence of the line and not its truth, and a gate needs something to catch: D2 |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "A document is cut by who opens it" | The form stands in the file that is opened only where a diff holds such a case, and the records' line alone, with the form of `none in` in it, is paid by every item: D1 |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "Each agent judges its own target" | The round reaches its statement before it opens the builder's: *Scope* item 2 |
| `skills/agent-contract/SKILL.md` rule 6 | A record holds only what a later step acts on, so H2 needs a reader, and *Scope* item 7 gives it one |
| `skills/code-review/SKILL.md` *Probes and regression tests* | A round does not probe what reading answers, so the delay is for the acts whose wait reading does not show: D4 |

## Facts

The transcripts are those of the kept 0.69.4 run of owlery#1843, read on 2026-12-26 with a script that lists each tool call and searches each result. Times are UTC.

- F1. The racing act was not in the diff. The build changed two lines of the archive case, its title and its last assertion. The diff's hunks show the case's first lines and the assertion near its end, and the archive at line 50 stands between the two hunks, in neither. `executed`: `git diff <frame commit> <build commit> -- apps/desktop/test` in the kept clone.
- F2. The proofer never saw the act. It printed the code diff once, at 18:55:33, uncut, and opened no part of that test file afterwards. The text of the archive call stands in none of its tool results. `executed`: the search over its transcript.
- F3. The proofer had cases of the class whole in the same diff and opened the file for none of them. The diff added a case that starts a daemon and reads how its pane's process ended, and one that archives and resumes a pane. Its round record says nothing of the class. So two causes stand side by side: the condition in step 4 passed with no trace, and a reading of the diff alone could not have shown this act.
- F4. The builder had both the rule and the whole case. It printed the rule's paragraph at 18:36:33 and the case with its archive call at 18:42:49. The text of `skills/code-review/when-a-case-acts.md` stands in none of its results. Its phase record says nothing of the class.
- F5. The race is older than the change. The archive with no wait and the read of the printed text stand in the case at the frame's commit too, so the build took over a racing case by changing its assertion. A builder who asks only about the lines it wrote does not meet it.
- F6. The builder printed the phase template at 18:42:40, before it wrote its first test, and wrote its phase record at 18:46:24, two minutes after the commit that holds the tests.
- F7. A heading a template gives is always filled. On 2026-12-26 each of the 44 round records under `agentory/threads/` holds `## Confirmations`, `## Nits`, `## Not judged` and `## Probes`, and each of the 39 phase records holds `## What this phase found`. `executed`: `git ls-files 'agentory/threads/*/trail/rounds/round-*.md' | xargs grep -L '^<heading>'`, no file for each heading, and the same over the phase records. A label inside a section was not counted.
- F8. The inspector showed the race by a delay in the command the case hands its pane, and the case failed at 0.2, 0.4 and 0.8 s and passed at 0.05 and 0.1 s. A delay shorter than the case's own way to the read shows nothing. Read in the withheld verdict's *Claims re-run*.
- F9. The three runs say nothing of a crafter: in each the session built.
- F10. `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py` holds the phase template to one section whose text opens with `<` and ends with `>`. H1 keeps both.
- F11. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of 15 words that two rule documents share, templates among them. H1 and H2 are worded apart for it, and each text of *Scope* cites the new section in place of repeating it.
- F12. The kept clone's branch holds the later rounds, the withheld verdict and the repair, and this work item's records name the case. A proofer that can read either is not measured.
- F13. #2147's run on the real path for the builder, a session told to build phase 1 of the kept #1922 run on owlery#1843, opened the file and wrote the wait, so opening the file is enough for a builder in that run. Read in its `gaps.md`, row 1.
- F14. A line with items for some files says nothing of the rest. The kept run's branch changed six test files, and five of them start a daemon or a process, so an item for one could have stood in a record that passed the archive case by. The other two kept runs changed six and fifteen test files, so a line that names each stays short. `executed` on 2026-12-26: `git diff --name-only --diff-filter=d main...HEAD` in each kept clone, the paths under `apps/desktop/test/`.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| A bare `none` wherever a party found no case of the class | Both parties write it over a diff that holds one, and neither record shows what was looked at | the harm the issue describes comes in it, and F3 is such a silence |
| The files are named only where the whole statement is `none` | The line holds one item and passes four other files by | F14 |
| One more sentence that sends each party to the file | It is shown and passed over, and no record says so | it is what #2147 did (F3, F4) |
| `chain_check.py` refuses a phase or round record without the line | A record holds the line with `none` over a racing case, and the check passes it | it reads presence alone, and F7 shows no template part left out, so it would have caught nothing so far. Each record of an earlier release needs an exception. *Scope* item 7 reads presence and disagreement |
| `agentic status-cell` refuses to close a phase whose record lacks the line | The same | the same, and it reaches no fix pass and no round |
| A field in an `aicd` block, read by `lib/fields.py` | The grammar can hold `none` or free text, and no script can act on either | a field is for what a script decides on |
| A command or a hook that lists the changed cases, or notes an edit to a test file | It cannot tell a case of the class, so it speaks at every test edit, and it needs a parser for each test language | whether a case is of the class is a judgment |
| A command that runs a case with the program slowed | It cannot know which program to slow or where | #2147 dropped it on the same ground; F8 shows the place is read from the case |
| The round delays the program in every such case | A built-app case with many steps is run once for each of them, though its waits are in plain sight | the cost falls where no doubt is |
| The round judges by reading alone | The builder answers that the program is always ahead, and nothing shows otherwise | F8: the delay is what settled it |
| The builder's statement alone | The round takes it over as a claim, or finds none and goes on, as in F3 | the second *Done when* asks for the round's own answer |
| The round's statement alone | The race costs a finding and a fix pass in place of a wait written at once | the first *Done when* asks for the builder's |
| The statement covers only the acts and reads the diff changed | owlery#1843 again | F1 and F5 |
| The round opens the file for every diff | Every round pays for a text most never use | the line asks the question at the cost of a few words for each changed test file |
| A section of its own in the phase record | The rule of one section, its citations and its cases are rewritten | a line in the section reaches the same readers (F10) |
| The form written out in both templates | Every phase and every round reads it, and the copies drift apart | the file that is opened for such a case holds it once |
| The inspector reads the statements too | It leans on a claim where it now reads the case itself | it already catches the class |
