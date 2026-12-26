# Design: 1798280686-a-racing-case-still-reaches-the-inspection

The tree as read at `b2aa5344f`.

## Scope

A *racing case* acts or reads before the state it stands on is reached. A *case of the class* is one `skills/code-review/when-a-case-acts.md` describes: a test case that drives a window or a process it does not own. The *statement* is what H1 and H2 give: for each case of the class, what each act and read waits for; for each other changed test file, what its changed cases drive; and a bare `none` only where no test file changed. A *test file* is a file that holds test cases, or a helper only the tests read. The *builder* is the crafter or the session that builds, as `skills/implement/SKILL.md` *Procedure* defines it.

In:

1. **The two record templates ask for the statement.** `templates/records/sdd-phase.md` gains the line of H1 and `templates/records/sdd-round.md` the line of H2, so that a builder and a round each meet the question while they write the record, with the file's path in it.
2. **`skills/code-review/when-a-case-acts.md` holds the form and how it is reached**, in a new last section, `## The statement of a case`. The section states the following, and is the one home of each:
   - Which case counts as changed: one of which the diff changes any line, its title or one assertion alone among them. A case whose changed lines carry only a rename or a move is not one. A helper only the tests read is read as part of each case that acts or waits through it, and a changed helper that sends an act or holds a wait is an item of its own.
   - The party reads the case whole, in the file as the commit it judges holds it, from the case's first line to its last, with the helpers it acts and waits through. The reason stands beside it: a diff shows the changed lines and a few around them, and the act that comes too early can stand outside them.
   - The form of the statement, H3.
   - Which test files a statement answers for: each one that the commits or the diff it answers for add or change, a deleted file and a file that only a merge of the base brought in excepted. A test file of which no changed case is of the class is named after `none in`, also where the statement holds items for other files, since an item for one file says nothing of the next.
   - The builder writes the statement from the case as it stands before the commit that holds it. Where an act or a read has no wait, the builder writes the wait into the case first.
   - The round drafts its own statement from the cases at step 4 of `agents/proofer.md`, and a proofer resumed for a verifying round where it reads the fix diff, in both before it opens a phase record at that target. It compares the builder's with it at step 5, and takes a builder's line it has already read, in the record of the round before among others, as a claim. A builder's line that is absent, as in a record of an earlier release, or that leaves out a case or a test file, is no finding and no nit: the round's own statement covers both.
   - When the round delays the other program, item 3.
3. **A round delays the other program where reading does not show the wait.** For each act or read that no wait in the case or its helpers precedes, and for each whose wait reading cannot tie to the state, the round runs the case in its clone with that state reached late. The delay goes into the command or the stand-in the case starts, or into the clone's copy of the program. It is longer than the case takes to reach that act or read, and shorter than the harness's own bound. A case that fails so is the finding's `executed` evidence. A pass clears the act or read only where the run shows that the state came after the delay. Where no place takes a delay, the reading decides, and the finding's evidence is `read`. An act or read whose wait the reading shows is not run. Each run is a row of `## Probes`.
4. **The builder's rule asks for the statement.** The paragraph of `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* that opens "A case that drives a window or a process waits for each state it stands on" says that a changed title or assertion counts, that the case is read whole, and that the statement goes on H1's line, which names each test file the phase adds or changes and is a bare `none` where there is none. The paragraph of `skills/implement/SKILL.md` *3. The SDD file set* that opens "`trail/phases/phase-N.md` holds one section" names the line among what the section holds, for the round, and says that a phase which found nothing else still writes it.
5. **A builder that writes no phase record writes the statement where its account goes.** `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*, in the paragraph on a case of the class, says so: a fix pass that adds or changes a test file writes H1's line in the `answer:` of the close block of the finding whose fix changed the file. The line answers for the test files of that fix, `none in` included, with its items on that one line parted by `;`. Where the pass appends no close block, as in a repair of a `withheld` verdict, and where a work item has no phases, the line stands in `gaps.md` `## Not done`. `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* name the line among what that section holds. A fix pass that adds or changes no test file writes nothing.
6. **The round's texts ask for the statement.** Step 4 of `agents/proofer.md` *Order of work* says that a case is read whole at the target and that the round answers on H2's line, which names each test file the diff adds or changes. `skills/code-review/SKILL.md` *The record* names the line among what `## Confirmations` holds beside its blocks.
7. **The orchestrator sends back a round record that does not answer.** `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gains one paragraph before the one opening "A nit obtains no fix pass". Before it routes a finding or commits the record, the orchestrator reads H2's line beside the builder's statement and the list of paths the round's range adds or changes: `git diff --name-only --diff-filter=d <base>...<target>` for a finding round, and `git diff --name-only --diff-filter=d <a>..<b>` for a verifying round, whose target names `fixes <a>..<b>`. It resumes the proofer that wrote the record in three cases: the record holds no such line; the line holds no item for a case the builder's statement names; or the line leaves out a test file of the list, one that only a merge of the base brought in excepted. The message names what is missing. No script reads the line or the list. The proofer adds its answer, and any finding it yields, to the same record at the same target. The orchestrator asks once, and the answer that comes back stands.
8. **The policy root states the rules** of `## Rule changes`.
9. **No shipped text and no test names the archive case of owlery#1843, its file, or an archive sent before a pane printed.** The measurement of *Done when* 3 asks whether a proofer finds that case, and a text that described it would give the answer away.
10. **`changelog.md` ends with `### Process changes`**, as `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* asks where `agents/*.md` or the files it lists change.
11. **`templates/setup/config.md` *What no key governs* names the label and the words `none` and `none in`**, since that list holds every word no `Record language` translates.

Out:

- `agents/inspector.md`. The inspector already reads such a case, and found this one. Its independence is worth more than a claim handed to it.
- `agents/crafter.md`. Its steps 1, 5 and 8 already open the two paragraphs of item 4 and the template of H1.
- Any script, hook or command. `frame/plan.md` D2 and D3 give why.
- The version, which this work item does not move.

### Cases left out

The frame leaves out no such case. What a judgment can still get wrong is stated in `frame/plan.md` *Operational impact*, *The failure direction*.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1 A phase with a case of the class | Given a phase that changes such a case, if only its last assertion, when the builder closes the phase, then the phase record holds H1's line with an item for the case, and each act and read in it waits | Cases read the template, the two paragraphs of `skills/implement/SKILL.md` and the new section. Run 2 of `frame/plan.md` *Phases* |
| A2 A phase with none | Given a phase that changes no such case, when it closes, then its record's line names each test file the phase adds or changes after `none in`, with what the changed cases drive, and reads a bare `none` where the phase adds or changes no test file. The builder needs no other file for either | The same cases. Run 3 of `frame/plan.md` *Phases* |
| A3 A round over such a case | Given a diff that changes such a case, when a round reviews it, then the record's line holds an item for the case, read whole at the target, and an act with no wait is a finding | Cases read the template, `agents/proofer.md` step 4, `skills/code-review/SKILL.md` *The record* and the new section. Run 1 of `frame/plan.md` *Phases* |
| A4 A round over none | Given a diff with no such case, then the line names each test file the diff adds or changes after `none in`, with what the changed cases drive, or reads a bare `none` where there is no such file, and no case is delayed | The same cases |
| A5 The act stands outside the diff's hunks | Given a diff that changes only a case's title and last assertion, when the round reads the case, then it reads the act between them | A case reads that the section and step 4 ask for the whole case at the target. Run 1 |
| A6 A wait that reading cannot settle | Given an act with no wait, or one whose wait may not show the state, then the round runs the case with the state reached late and gives the run a row of `## Probes`; given a wait that reading shows, it runs nothing | A case reads the new section |
| A7 A fix pass | Given a fix pass that adds or changes a test file, then the close block's `answer:` holds the statement, `none in` included; where no close block is appended, `gaps.md` `## Not done` holds it | A case reads `skills/implement/fix-pass.md` |
| A8 The round does not answer, or disagrees with the builder | Given a round record with no such line, one with no item for a case the builder's statement names, or one that leaves out a test file the round's range adds or changes, then the orchestrator resumes the proofer once before it routes a finding | A case reads `skills/code-review/orchestration.md` |
| A9 A record of an earlier release | Given a phase record or a round record of an earlier release, with no such line, then `chain_check.py` reads it as before, and a round gives no finding and no nit for the builder's missing line | No script changes. `tests/skills/test_chain_check.py` passes unedited, and a case reads the new section |
| A10 Both parties find no case of the class, or miss one beside another | Given a diff that changes test files, when the builder and the round each write a statement with no item for one of the files, then each statement names that file with what its changed cases drive, and a round's statement that leaves the file out goes back to the proofer | Cases read the two templates, the new section and `skills/code-review/orchestration.md`. The orchestrator reads the same in the record of run 1 |

## User flow

The work changes no flow a user follows: it changes what agents write into their records.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The last paragraph of `## What this phase found` in `templates/records/sdd-phase.md`, after a blank line, on one line: ``Cases that drive another program: <`none`, where the phase added or changed no test file and no helper only the tests read; otherwise one list item for each added or changed case that drives a window or a process it does not own, in the form `skills/code-review/when-a-case-acts.md` *The statement of a case* gives, and `none in` followed by each other such file, with what its changed cases drive in a few words>`` | the round at step 5 of `agents/proofer.md`, and the orchestrator by *Scope* item 7 |
| H2 | A paragraph of `## Confirmations` in `templates/records/sdd-round.md`, between the `What matched:` line and the `One subject:` line, on one line: ``Cases that drive another program: <`none`, where the diff adds or changes no test file or test helper; a changed case whose window or process is not its own gets an item, read whole at the target, as `skills/code-review/when-a-case-acts.md` *The statement of a case* states; every test file or helper left without an item is named after `none in`, each with a few words on what the changed cases there drive>``. The line stands in every round record, a verifying round's among them, whose diff is the fix diff | the orchestrator by *Scope* item 7 |
| H3 | An item of the statement: `` - `<path>` "<the opening words of the case's title>": `` and then, for each act or read that stands on a state the other program reaches in its own time, parted by `;`: `<the act or read, at its line> stands on <the state>, shown reached by <the wait, at its line>`. Steps that follow each other and stand on one wait share one entry. In a round, an act or read with no such wait ends `shown reached by nothing: finding <n>` in place of the wait. Every other test file the statement answers for stands in one entry, on the label's line where the statement holds no item and as the last list item where it holds some: `` none in `<path>`: <what its changed cases drive, in a few words> ``, the files parted by `;`. Files whose cases drive the same thing are listed before one `:`, each by its whole path, and a file that was only renamed or moved says so in place of what it drives. A bare `none` stands only where the statement answers for no test file. The label `Cases that drive another program:` and the words `none` and `none in` stay as spelt in every record language | the same readers |

## Rule changes

| Rule | Document |
|---|---|
| The builder states in its phase record what each act and read of a case that drives a window or a process waits for, and names each other test file it changed with what the changed cases drive, and the round answers the same in its record from its own reading, because a rule that was shown and not acted on left nothing a later party could read (#2181) | `docs/running/the-agent-set.md`, the heading *One contract every agent receives, and one definition each*, in the paragraph on a racing case |
| Every round record holds `## Confirmations`, since the answer for the cases that drive another program stands there in each round, a bare `none` included; `chain_check.py` still accepts a record without the section | `docs/forms/the-round-record.md`, the heading *The round record* |
| The round and the orchestrator read the statement in the phase record, and the orchestrator reads the round's | `docs/layout/the-record-layout.md`, the heading *agentory/threads/<work-item-id>/* |

## Statements of a rewritten fact

### R1 What the phase record holds, and who reads it

*Scope* item 4 and H1.

```
git grep -n -F -e 'phase-N.md` holds' -e 'phase-N.md` |' -e 'phase-N.md` is read by' -e 'What this phase found' -- agents skills docs templates
```

| Statement | The build |
|---|---|
| `skills/implement/SKILL.md` *3. The SDD file set*, "`trail/phases/phase-N.md` holds one section" | rewritten: its opening words stay |
| `templates/records/sdd-phase.md` *What this phase found*, "<what a reader in another context acts on" | rewritten: H1's line follows it |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, "`trail/phases/phase-N.md` is read by the next phase's builder" | rewritten |
| `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, "what building one phase found" | stands: the statement is part of what building found |
| `skills/implement/SKILL.md` *3. The SDD file set*, "what building this phase found" | stands: the same |
| `skills/implement/SKILL.md` *1. Read the documents that outrank the code first* and *2. Implement test-first, and let each rule name its test*, each sentence that sends one thing to "`## What this phase found`" | stands: each names what it sends there and no whole list |
| `skills/implement/sentences-against-the-code.md`, "frame, written in `trail/phases/phase-N.md`" and "For each fact the builder searched for" | stands: the same |
| `agents/crafter.md` *Order of work*, steps 5 and 8 | stands: they cite the rewritten paragraph by its opening words |
| `agents/framer.md` *Job*, "choice, `trail/phases/phase-N.md` under" | stands: it names one use of the section |
| `docs/running/the-agent-set.md` *What each party writes, and when*, "the crafter's in the phase record's *What this phase found*" | stands: it says where a judgment goes |
| `templates/records/sdd-plan.md` *Alternatives considered*, "one row for each decision the build does not take again" | stands: it names one use of the section |

### R2 What `## Confirmations` holds, and when it stands

*Scope* item 6 and H2.

```
git grep -n -F -e '## Confirmations' -e 'prose alone' -- agents skills docs templates tests
```

| Statement | The build |
|---|---|
| `skills/code-review/SKILL.md` *The record*, "What this round confirmed holds is a confirmation block" | rewritten: the bullet's list of what stands beside the blocks |
| `docs/forms/the-round-record.md` *The round record*, "A round is one file the proofer writes" | rewritten: "where the round confirmed something" goes |
| `docs/forms/the-round-record.md` *The round record*, "Beside its `confirms:` blocks, a round records" | rewritten: the line joins the list |
| `docs/forms/the-round-record.md` *The round record*, "A round with nothing to confirm leaves" | rewritten: such a round's section holds H2's line |
| `templates/records/sdd-round.md` *Confirmations* | rewritten: H2 |
| `docs/forms/the-round-record.md` *The round record*, "What this round confirmed holds is a `confirms:` entry" | stands: it is about a confirmation |
| `skills/code-review/SKILL.md` *Two stages, in order*, "under `## Confirmations` that names the question" | stands: it is about the `What matched:` line |
| `skills/code-review/SKILL.md` *The record*, "table under `## Nits`, which stands between" | stands: the order of the sections does not change |
| `skills/code-review/file-length.md`, "`## Confirmations`, outside every block" | stands: it is about the `One subject:` line |
| `tests/text/test_review_axes.py`, `tests/docs/test_records.py`, `tests/evals/test_rule_cases.py`, `tests/lib/test_fields.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_close_blocks.py` and `tests/skills/test_pr_body.py`, each line printed | stands: a sample record, or a case on another line of the section. The checker still accepts a record without the section |

### R3 What a party does with a case of the class

*Scope* items 2 to 6.

```
git grep -n -F -e 'when-a-case-acts' -e 'racing' -- agents skills docs templates tests
```

| Statement | The build |
|---|---|
| `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, "A case that drives a window or a process waits" | rewritten: the opening words stay |
| `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*, "A fix pass that is about to write a case" | rewritten |
| `agents/proofer.md` *Order of work* step 4, "Where that diff adds or changes a case" | rewritten: its condition for opening the file stays |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, "The builder, the crafter or the session, reads the description" | rewritten |
| `skills/code-review/when-a-case-acts.md`, "What a round's reading finds is a finding of the round" and the text above it | stands: the new section follows it, and the opening still names each reader and its step |
| `agents/crafter.md` *Order of work* step 5, "Before you write or change a case" | stands: it cites the rewritten paragraph |
| `agents/inspector.md` *Order of work* steps 3 and 4 | stands: the inspector's reading does not change |
| `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, the list that names the file | stands: the file keeps its path |
| `tests/text/test_a_moved_rule_leaves_its_definition.py` and `tests/behaviour/test_the_inspector_inspects.py`, the cases on the file | stands: each phrase they pin stays in the text |
| `skills/verify/scripts/stamp.py`, `tests/conftest.py` and `tests/github/test_dist_branch.py`, each line printed | stands: another race |

## Removes

- nothing
  why: #2147's sentences that send each party to the file stay, since the file is still opened before a case is written. The change adds a line to two records and takes no mechanism out: the inspector's reading, the one other that covers the class, caught this case and the one of #2147.

Framed 2026-12-26 by framer, before the build.
