# Review round 1: 1796312032-the-settle-and-remaining-skills-audited

```iadd
target: e637ab761 against release/next
```

The round reviewed the branch at `e637ab761` against its merge base with
the release branch, `8452f2ae7`, in a `git clone --no-local` of the branch
worktree. The range holds no merge of the base. The round read
`routing.md`, the four files of `frame/`, `gaps.md`, `changelog.md` and the
three phase records whole at the target, then the diff of every file the
range changes outside the work item's directory, and each row F1 to F36 of
`frame/design.md` *Scope* item 3 against the sentence where it stands after
the build (S4, S5). No earlier round exists, so nothing was carried from
one.

Carried rather than re-established: where the facts of the removed
sentences stand, as G10 to G13 and G20 give them, was opened for each row
that leans on it and found as the frame says (F4, F7, F10, F25, F29); the
preload sums of G9 were not taken again, since S7 printed no file; the
crafters' counts for `bin/test tests/text tests/behaviour -q` (1081 passed,
19 skipped) and for phase 3's other files (2486 passed) are claims this
round did not run, and the narrower runs under `## Probes` are what it ran.

## Findings

### 1. An English reply to another team now reads two ways on whether the writer hedges what it verified

```iadd
severity: should
kind: frame gap
location: `skills/writing-style/SKILL.md:118`, `skills/writing-style/SKILL.md:334`, `skills/writing-style/SKILL.md:359`, `skills/writing-style/outside-the-review.md:84`, `skills/writing-style/outside-the-review.md:87`, `skills/writing-style/outside-the-review.md:103-105`
evidence: executed git grep -n -F -e '관측 종결어미' -e 'Hedge only' -e '확신의 정도를 문장에 담는다' -- . ':!agentory/threads'; read skills/writing-style/SKILL.md:7, skills/writing-style/SKILL.md:112-120, skills/writing-style/SKILL.md:334-336, skills/writing-style/outside-the-review.md:16, skills/writing-style/outside-the-review.md:84-105, and the base's skills/writing-style/outside-the-review.md:77
```

Why it matters: before the build, the lead of
`skills/writing-style/outside-the-review.md` *다른 팀에 답할 때* read
"이 절의 규칙이 앞의 문장 규칙을 덮는다" (the base's line 77), so the
section's rule of observation endings on verified conclusions displaced the
sentence rules of either language, and the English bullet **Cross-team
replies** stood beside it. F17 and A13 move the exception into the rule it
excepts, and phase 2 wrote it into the Korean rule alone:
`skills/writing-style/SKILL.md:118` reads "예외는 하나다. 다른 팀에 답하는
글에서는 확인한 것에도 관측 종결어미를 쓴다." The English twin of that rule,
**Hedge only what you did not verify.** at
`skills/writing-style/SKILL.md:334`, still reads "State plainly what you
verified in code" with no exception, and F21 removed the English bullet on
replies. A writer of an English reply to another team opens the section for
that text, which holds in every language (`skills/writing-style/SKILL.md`
*적용 방법*), and meets three statements that do not settle the question.
The lead at `skills/writing-style/outside-the-review.md:84` says the
section follows the exception that *확신의 정도를 문장에 담는다* states. The
bullet at line 87 gives the reason in terms that hold in any language: an
assertion reads as a notice, not as a consultation. The English-form
paragraph at lines 103-105 carries two rules into English, the source before
the claim and the closing act, and says nothing of hedging. One reading
hedges the verified conclusion because the section's reason holds in
English. The other states it plainly because the English rule names no
exception, and the description at `skills/writing-style/SKILL.md:7` and the
opening of `outside-the-review.md` (line 16) say that a section for one text
adds to the sentence rules and never replaces them. Item 8 of *스스로 점검하는
법* (line 359) asks whether the writer used observation endings, a Korean
form, and gives an English writer no check either way.

The frame decides that *확신의 정도를 문장에 담는다* owns the one exception
(A13) and that its statements of "adds, never replaces" stand as they read
(F17). It neither decides nor leaves to the build whether the English
sentence rule carries the same exception, and no fold has answered it. The
build took the reading that the exception lives in the Korean section only,
and the reader that breaks is any agent or session that writes an English
reply to another team.

```text
The choice the frame leaves open: whether the exception of
skills/writing-style/SKILL.md *확신의 정도를 문장에 담는다*, that a reply to
another team uses an observation form even for what the writer verified,
holds for a reply written in English.

If it holds, the English bullet **Hedge only what you did not verify.**
names that exception and cites skills/writing-style/outside-the-review.md
*다른 팀에 답할 때*, and that section gives the English form of a hedged
verified conclusion beside the two English examples it already holds.

If it does not, the section's lead (line 84), its second bullet (line 87),
its English-form paragraph (lines 103-105) and item 8 of *스스로 점검하는 법*
each say that a reply in English states what the writer verified plainly.

Each statement the answer reaches, from the command on the evidence line, a
sample under contract rules 12 and 19: skills/writing-style/SKILL.md:118,
:334 and :359; skills/writing-style/outside-the-review.md:84, :87 and
:103-105; and F17 and A13 of the frame.
```

```iadd
verdict: fixed 6ec15d6d9
location: `agentory/threads/1796312032-the-settle-and-remaining-skills-audited/changelog.md`
answer: Built the first option, as the fold at `132911f9d` decides (F17's last cell, A13, A13b rejected, and the paragraph under *Phases*); the words are the build's (L1). The English rule **Hedge only what you did not verify.** keeps its lead (H2) and now names the one exception, a reply to another team that words even what the writer verified as an observation, and cites `skills/writing-style/outside-the-review.md` *다른 팀에 답할 때* for the reason and the English form; the lead of that section names both rules, the Korean by `skills/writing-style/SKILL.md` *확신의 정도를 문장에 담는다* and the English by `skills/writing-style/SKILL.md` *Hedge only what you did not verify.*; its paragraph on a reply in English now gives the form of a verified conclusion ("from what we can see, a request that sets both flags is rejected") beside the bare assertion it is not written as, and keeps the two earlier examples; item 8 of *스스로 점검하는 법* stands as it reads, as F17 has it. The case of G3 reads both new citations, and each resolves: the probe `test_tmp_citations.py` in the fix pass's scratch ran `tests/behaviour/test_a_cited_section_stands_in_its_file.py#cited_in` and `#resolves` at `6ec15d6d9` and printed `skills/writing-style/SKILL.md 338 … '다른 팀에 답할 때' resolves` and `skills/writing-style/outside-the-review.md 84 … 'Hedge only what you did not verify.' resolves` (executed); `bin/test tests/text tests/behaviour -q`, which holds that case, gave 1081 passed, 19 skipped (executed). `changelog.md`, whose sentence on the exception named the Korean rule alone, now names the rule of each language and the English form. The evidence command, rerun at `6ec15d6d9`, prints `skills/writing-style/SKILL.md:112`, `:118`, `:334` and `:362` and `skills/writing-style/outside-the-review.md:84`: the heading and the Korean exception stand as the fold keeps them, `:334` is the English rule with its exception, `:362` is item 8, which F17 keeps, and `:84` is the lead naming both rules. Phase 2's record says of F21 that the English form carries the bullet's two English examples, which held at its commit; at HEAD the paragraph holds those two and a third, the form of a verified conclusion.
```

### 2. The opening of `legacy-parity` states a closed list of the parties that open it, and the session that orchestrates the work, which opens it too, is not on it

```iadd
severity: should
kind: unforeseen defect
location: `skills/legacy-parity/SKILL.md:15-24`
evidence: executed git grep -n -e 'legacy-parity' -- . ':!agentory/threads' ':!tests' ':!evals'; executed git grep -n -F -e 'opens this file by its own definition' -- . ':!agentory/threads'; read skills/legacy-parity/SKILL.md:13-24, skills/legacy-parity/SKILL.md:61-66, skills/implement/orchestration.md:581-584, skills/code-review/SKILL.md:27-30, agents/tracer.md:3-5
```

Why it matters: the commit `720a73441` claims that five skills "named a
closed list of their readers ... so each sentence now names its party", and
F22 rewrote such a list in `skills/commit-pr-convention/SKILL.md` for that
reason. The build's opening of `skills/legacy-parity/SKILL.md` writes a new
one: line 15 reads "Each party opens this file by its own definition:", and
the list under it names the tracer, the framer, the crafter, the proofer and
the inspector alone. The sentence is a universal over the file's readers,
and the tree already makes it false. The session that orchestrates the work
opens the file where `skills/implement/orchestration.md:581-584` sends it
for *Recording the comparison*. It has no definition, and the file's own
line 63, which phase 3 rewrote, gives that session the act of asking the
user where no original resolves. A session reviewing a migration at a
person's request opens *Parity review* through
`skills/code-review/SKILL.md:29`, also with no definition. An orchestrating
session that reads the opening to learn what the file asks of it finds no
item for itself, though the resolution order then names it. The words of
the opening are the build's (L1), so the round judges them as code. F33's
cell gives the five agents and what each opens the file for, and it does
not ask for a closed list. The fix keeps each of the five items as it
reads, and the session it adds is the party F33's own second sentence names.

```markdown
`agentory/parity.json`. Each agent below opens this file by its own
definition, and the session that orchestrates the work opens it where
`skills/implement/orchestration.md` *What the answer writes* sends it, and
asks the user where no original resolves (*The migration config*):
```

The five list items below the paragraph stay as they read. The fix pass
owes the same reading to F33's last cell in `frame/design.md`, which names
the five agents, through the orchestrator's fold where the orchestrator
judges the cell should name the session too.

```iadd
verdict: fixed 6ec15d6d9
location: `agentory/threads/1796312032-the-settle-and-remaining-skills-audited/changelog.md`
answer: Fixed in the build's own words, as the fold at `132911f9d` permits (F33's last cell and the second row of 2026-12-04 in *Judgments of the run* name the paste-ready wording as one way). The paste-ready paragraph ends in a colon after the session's clauses, so its list of five agents would read as continuing the session's sentence; the fix keeps the colon on the agents' sentence, "Each agent below opens this file by its own definition:", leaves the five items as they read, and adds a paragraph after the list naming the session that orchestrates the work, which has no definition and opens the file where `skills/implement/orchestration.md` *What the answer writes* sends it to *Recording the comparison* and to ask the user where no original resolves (*The migration config*). No sentence of the opening says that a list holds every party: the session that reviews a migration at a person's request through `skills/code-review/SKILL.md:29`, which the finding also names, is held by no closed list and is not added, since F33 names the orchestrating session alone. The citation of *What the answer writes* resolves through the case of G3 (the probe printed `skills/legacy-parity/SKILL.md 28 skills/implement/orchestration.md 'What the answer writes' resolves`, executed). Phase 3's row ran at `6ec15d6d9`: `bin/test tests/text tests/behaviour -q` gave 1081 passed, 19 skipped, which holds the line wrap of this file and `tests/text/test_review_axes.py`; the other files the rows of phases 2 and 3 list ran together, 2711 passed; the command of G5 printed nothing and exited 1 (each executed). `changelog.md`'s "`legacy-parity` names each party that opens it", the universal the finding names, now names the agents by their definitions and the session beside them. The evidence commands rerun: `git grep -n -F -e 'opens this file by its own definition' -- . ':!agentory/threads'` prints nothing, since the opening now reads "Each agent below opens this file by its own" across a line break; `git grep -n -e 'legacy-parity'` prints the places the finding read, none of which states who opens the file as a closed list, and `agents/tracer.md:26` "are your caller's" stands, since the definitions are outside this work (S7) and phase 3's record names it. Phase 3's record says of F33 that the opening holds a list with one item per party, which held at its commit; at HEAD the list holds one item per agent, and the session stands in the paragraph after it.
```

## Confirmations

What matched, `skills/settle/` (phase 1, F1 to F12, H1 and R1 to R4), read
at the target: no "you", "your" or "yours" stands in a file of
`skills/settle/`. The executed `git grep -n -w -i -e you -e your -e yours`
printed nothing, where the same search at the base printed nine lines of
those F1 names. The bound of
two questions stands in the opening alone (`skills/settle/SKILL.md:31-33`),
and step 7 keeps its act. The answer "none" for a session that cannot ask
stands in *Directories a person names* (`skills/settle/SKILL.md:354-355`),
with what the body says. Each fact of the sentences F4 removed stands in the
docstring phase 1's table names: `settle.py#deleted_plans`, `#blobs`,
`#adding_plans`, `#versions` and `#earlier_judgments`, and
`no_item_commits.py#log_of` with the module docstring. These were read by
printing each docstring, and the two kept sentences that phase 1 rewrote
keep what a reader acts on. F5 names no issue. F6 and F7 name the `Broad
gate` command and the `Reference specs` key, and `templates/setup/config.md`
*Reference specs* **What it governs.** states what F7 cites. F10's fact
stands in `docs/releasing/branch-and-release.md:79` and
`docs/releasing/release-checklist.md:241`. F11 cites
`skills/commit-pr-convention/SKILL.md` *Branch names*, whose first bullet
gives a branch cut from an issue its number. F8, F9 and F12 read as their
cells state. The title reads as H1 gives it.

What matched, `skills/writing-style/` (phase 2, F13 to F21, *Scope* item 2,
H1, R5 and R6), read and executed: no corner bracket stands in either file.
The signs left are the lines phase 2's two lists name: the executed
`git grep -n -e '—' -e '→' -e '·' -e '↔' -e '「' -e '」' -- 'skills/writing-style/*.md'`
printed lines 28, 69, 83, 91 to 93, 146, 149, 150, 172, 173, 175, 206, 208
to 210, 223 and 240 of `SKILL.md`, and none of `outside-the-review.md`.
Each is a fenced block, a code span, a bad or literal column, or one of the
two lines phase 2 names under L3 and leaves as *Scope* item 2 has it. Each
rename of H1 reads as the handover spells it, and the code spans `## 먼저`
and `## 구성 규칙` stay in the first paragraphs of both language sections.
The rewritten leads of *Scope* item 2 and F18 hold no sign. F14, F15, F16,
F18, F19 and F20 read as their cells state. F16's new reason, that both
endings are spoken forms and read one step less formal in writing, is the
build's claim, as phase 2 says. The round reads it as true of Korean usage,
and it makes no text of the table an exception. F21's two English
examples stand at `skills/writing-style/outside-the-review.md:103-105`.
Each other clause of the two bullets is already a rule of the section it
repeated: the conclusion first, no coined term, a table only for numbers,
`file:line` only where opened, the addressee and the correction line, no
questioned premises and no argued-down option, read at
`skills/writing-style/outside-the-review.md:86-93` and `:115-124`.
Finding 1 is the one place where phase 2's rows leave two readings.

What matched, the other five skills and the experiment (phase 3, F22 to
F36, *Scope* item 4, R7 to R9), read: F22 to F32 and F34 to F36 read as
their cells state. Each citation F26 writes names a heading that stands,
and the case of S1 passed over it. F23's lead gives the history a title's
shape and a prefix's spelling, the language to the key and the row to the
table, which agrees with *Commit messages*. F30's "stages the move" agrees
with step 3 of `skills/config/SKILL.md` *Procedure*, which has the command
stage the change. F33's second sentence, which the fold added to *Scope*,
names the session that orchestrates the work and keeps `original not found`
and the path of `parity-paths.json`, which `tests/text/test_review_axes.py`
holds; finding 2 is on the opening. Both editions of the experiment document
take the moved method as their section's second paragraph, with no new
heading, and the hook sentences stay in step 4 of `skills/update/SKILL.md`.

What matched, H2, executed: a diff of every heading, bold lead, numbered
item and `check:` line of the files of G1 between `8452f2ae7` and the target
shows changes only in the leads H2 excepts. Those are the leads of F1, F17,
F18, F21, F23, F25 and F29 and the two of *Scope* item 2, besides the text
after an unchanged lead. Every numbered step keeps its number. The
blockquote at `skills/writing-style/SKILL.md:132`, which phase 2 read as a
sentence and not a lead, is cited by no file.

What matched, S2, S3, S7 and H3, executed at the target: the search of S2
printed nothing and exited 0, the command of G5 printed nothing and exited
1, `git diff --stat cc5d311be HEAD -- agents skills/core skills/agent-contract`
printed nothing, and the lines the diff adds under `docs/` hold no issue
number.

What matched, the records a later step acts on, read at the target:
`routing.md`; *Scope*, *User scenarios & acceptance*, *Data & interfaces*,
`## Rule changes` and `## Removes` of `frame/design.md`; *Alternatives
considered*, *Phases*, *Overlap with the release*, *Operational impact* and
*Judgments of the run* of `frame/plan.md`; Q1 of `frame/questions.md`, open
on its default under `Automation` `yes`; `frame/keep-1.txt`; each row of
`gaps.md` `## Not verified`; and `changelog.md`. The target contradicts no
sentence of them that a reader acts on. *Phases* names the three commits
the phase records give, each `## Not verified` row names the party that
answers it with the broad gate labelled `unverified`, and the claims of
`changelog.md` hold at the target. *Operational impact* and `## Removes`
answer what `CONTRIBUTING.md` *What a change to a gate must carry* and
`.github/PULL_REQUEST_TEMPLATE.md` ask of a pull request that adds no
mechanism and changes no gate.

The diff adds and changes no case (A7), so no case is weighed under
`skills/code-review/SKILL.md` *The record*, and no `seen red` claim stands
to read.

Two sentences the round read and that ground no finding. First,
`skills/commit-pr-convention/SKILL.md:87`, "It governs prose and nothing
else", names no antecedent for "It". Phase 3 names it as reading two ways
before the phase, and *Scope*, Out, has such a sentence named in the phase
record and changed by no phase. The bullets under it still point to the
`Commit and pull request language` key, so the orchestrator may send it to
the framer as a later item. Second, `agents/tracer.md:26-27` says the
other sections of `skills/legacy-parity/SKILL.md` "are your caller's",
which F33's list gives to other parties. The tracer still reads only its
three sections, so the sentence leads it to the right act, and the
definitions are outside this work (S7).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate, the full suite, the repository-wide lint and the typecheck at the target; the round ran the modules under `## Probes` alone (contract rule 2) | the target | the orchestrator, at its broad run, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| What a settling session, an agent or a session writes under the rewritten texts; no run starts one for this work | `gaps.md` `## Not verified` | the repository owner, as `gaps.md` names |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_language_section_of_writing_style_opens_alone.py tests/behaviour/test_both_editions_carry_the_same_folds.py tests/text/test_settle_reads_before_it_removes.py tests/behaviour/test_the_broad_gate_row_is_asked_for_and_runs_as_written.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_update_reads_the_config_directory_in_use.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_review_axes.py tests/behaviour/test_first_setup_asks_once.py -q` at the target | 292 passed, 1 warning, exit 0; the warning names `skills/code-review/SKILL.md:387`, a file of the other part that stands as the base holds it |
| The search of S2 piped to `diff - frame/keep-1.txt` | printed nothing, exit 0 |
| The command of G5 | printed nothing, exit 1 |
| `bin/agentic rules --check` | exit 0 |
