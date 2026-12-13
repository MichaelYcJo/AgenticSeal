# Design: the orchestrator tells the person where each issue of a run stands, in words that name no record, check or verdict (#1869)

## Grounding

The tree as read at `79174268e`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Judgment is spent where meaning is the question** | What failed at a step, said in words the person reads, is a judgment of meaning, so the orchestrator writes it under a text and no script composes it (`frame/plan.md` *Alternatives considered*, the rows on `agentic path` and on a `Stop` hook) |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **A document is cut by who opens it and at which step** | The orchestrator reports in every reply of a run, so the home stands in the half of the implement skill it already reads whole (*Scope* item 1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source: the rule against the repository's own words in a conversation stays in `skills/writing-style/outside-the-review.md` and the home cites it (G5). The rule this work adds is a mechanism, so `## Removes` says why nothing goes |
| `skills/implement/SKILL.md` *Document layout* | The home and the citations under `skills/` are edited in place; the two places in the policy root change through `## Rule changes` (*Scope* item 4) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms and what the rule reads; `## Removes` states what goes |
| `skills/writing-style/outside-the-review.md` *사용자와의 대화에만 해당하는 것* | It already holds, for every answer to the user, that a conversation uses no word the repository made. The home applies it to the words of a run and cites it, and states it again nowhere (H2 part 4) |

**G1. #1805 shipped as `agentic path`, before #1869 was filed.** `executed`:
`gh issue view 1805 --json state,closedAt` printed `CLOSED` and
2026-12-04; `gh pr view 1838 --json state,mergedAt` printed `MERGED` and
2026-12-04, and `git log --oneline --grep=1805` on this branch prints that
pull request's squash, whose subject says `agentic path` now draws the
path a work item took. `gh issue view 1869 --json createdAt` printed
2026-12-07. The owner filed #1869 with `agentic path` in the tree.

**G2. `agentic path` names each step by its record's kind, and marks one
step `now`.** `executed`, in a `git clone --no-local` of this branch under
the framer's scratch directory: `bin/agentic path` with this work item
checked out, where only `routing.md` stands, printed the steps `1 routing`,
`gate 1 now` and `inspection 1`. `bin/agentic path
agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to`
printed `routing`, `frame`, `phase 1`, `gate 1`, `inspection 1`,
`cleared? yes` and `end`, with the routing row's cells as
`Review: straight to the PR; ... Planning: the session` beneath. `read`:
`skills/code-review/scripts/run_path.py`'s docstring, *The flowchart* and
*The marked step*: a node holds its step's label and keywords and nothing
copied from its record's content, and the marked step is the first step of
the order with no record read. The drawing is in the records' terms, and it
holds no sentence of what a step found.

**G3. A refused merge leaves no record.** `read`: `docs/running/the-run.md`
*The run*, the paragraph opening **A person may delegate at the outset the
merge into the release branch**: where `agentic pr-merge` refuses, the
orchestrator "writes no record for the refusal" and names it in its report.
A reader of the records alone cannot say that the merge waits on the
person.

**G4. `pr.md` holds no sentence of the orchestrator's own.** `read`:
`skills/code-review/orchestration.md` *Orchestrator: the pull request opens
once the work item is cleared*: `pr.md` holds quotes of records, the
`Closes` and `Part of` lines and the attribution line, and "no sentence of
the orchestrator's own account". A rule on the orchestrator's words has
nothing of `pr.md` to govern.

**G5. The rule against the repository's own words in a conversation
exists, for every conversation.** `read`:
`skills/writing-style/outside-the-review.md` *사용자와의 대화에만 해당하는
것*, its item opening **이 저장소가 만든 말을 쓰지 않는다**, and the
`description` of `skills/writing-style/SKILL.md`, which lists "an answer to
the user in conversation" among its uses. It names no word of a run and no
moment of one, and it says nothing of what a reply holds.

**G6. The orchestrator reads each file that holds a report sentence whole.**
`read`: the openings of `skills/implement/orchestration.md` ("the
orchestrator reads both"), `skills/code-review/orchestration.md` ("The
orchestrator reads both"), `skills/verify/orchestration.md` ("The
orchestrator reads both") and `skills/code-review/gate-to-pull-request.md`
("This file is the orchestrator's, opened at the step
`skills/code-review/SKILL.md` names"). One citation in a file's opening
reaches each report sentence of that file.

**G7. The texts that report to the person, a sample.** `executed`, at
`79174268e`. The file set: each `.md` that `git ls-files 'skills/*.md'
'docs/*.md'` lists, outside `docs/experiments/` and the `.ko.md` editions,
whose first twelve lines name the orchestrator, with every file of
`docs/running/` and `docs/releasing/` that `docs/README.md` gives the
orchestrator, and `skills/implement/SKILL.md`,
`skills/code-review/SKILL.md` and `skills/verify/SKILL.md`, which the
openings of G6 send the orchestrator to. Within that set, `grep -n -i -E`
for a report, a reply or a hand-back of the orchestrator's and for telling,
saying or reporting to the person, the owner or the user, and each line it
printed read in its paragraph. The file set is made whole by its reader, the
orchestrator; the sentences in it are the other statements of a rule across
the tree, which contract rule 12 leaves a sample. It printed these places,
each a sentence where the orchestrator tells the person something during a
run:

- `skills/implement/orchestration.md` *Under agentic*, the paragraphs
  opening **Work whose done is a person's eye is not routed through review
  rounds** and **After the batch, no question for the person holds an
  `agentic` run**; and *Orchestrator: where a decision or a lesson is
  written*, the table's row for a lesson whose home no work item in
  progress changes.
- `skills/code-review/orchestration.md`, the opening paragraph **Under
  `agentic`, a route of this file that ends at a person**, and *Orchestrator:
  the pull request opens once the work item is cleared*, where the
  orchestrator names the platform risk in its hand-back.
- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request*: the rows for exits 1, 3 and 5 of the
  table of `agentic pr-wait`'s exits, the paragraph on `agentic pr-merge`,
  and the paragraph opening **Pass the base as a plain branch name, and
  quote the lines only the gate can tell.**
- `skills/verify/orchestration.md` *The broad gate*: the item for
  `failing in one run of two` and the paragraph opening **Three returns and
  stop.**
- `docs/running/the-run.md` *The run*, the merge paragraph of G3.
- `docs/running/the-review-and-parity-arms.md` *The declaration, and where
  the check went*, where "the orchestrator says so in the hand-back" under
  `stop before the pull request`.

It printed these too, each read and held as it stands:
`docs/running/the-broad-gate.md` *What the gate runs*, whose two lines
naming "its report" mean the gate's own output; `skills/implement/orchestration.md` *What the answer writes*,
where the person reads the reason inside a question, which is an ask and no
report; and each hand-back of an agent in `skills/implement/SKILL.md`,
`skills/implement/fix-pass.md` and `docs/running/the-agent-set.md`, whose
reader is the orchestrator.

**G8. AI-DLC's form.** `read`, through `gh api` on
`awslabs/aidlc-workflows`,
`core/aidlc-common/protocols/stage-protocol-reviewer.md` *What the user
hears from this section*: one sentence for each moment of a review, said
"once per round, never once per finding", and everything else silent; the
user hears "a second look", never a verdict as a token, and the trade is
named, never the agent's file or slug.

**G9. The owner's request.** `read`: #1869's body, "the owner asked for a
per-item status, done or in progress, in every reply". `unverified`, from
the orchestrator's spawn, which relays the owner's conversation of
2026-12-04: that each reply ends with the item, the step done and the step
in progress. The person answers it, through row Q1 of `frame/questions.md`.

**G10. The steps of a run.** `read`: `skills/code-review/scripts/run_path.py`'s
docstring *The flowchart* names the step kinds `routing`, `frame`,
`phase <N>`, `round <N>`, `fix <N>`, `gate <n>` and `inspection <n>`, with
`frame changed` for a fold; `skills/code-review/gate-to-pull-request.md`
*Orchestrator: from the preflight to the open pull request* gives the acts
after the inspection: `pr.md` and the body, the pull request's opening, the
wait on its checks, a merge of the base, and the merge. H2 part 3 lists the
steps from these two sources.

**G11. What the tree holds a commit of this work to.** `read`:
`tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads every
tracked file outside the records for a citation of a section, so a citation
of the home lands in the commit that writes the home; the frame's own
citations stand in records and are not read.
`tests/text/test_no_passage_is_pasted_into_a_second_file.py` names two files
of `skills/` and `docs/` that share a run of
`skills/settle/scripts/passages.py#WINDOW` words, so the citation sentences
of *Scope* item 3 are not one sentence pasted into three files, and the home
pastes nothing of G5's section. `agentory/config.json` declares no
`File length` key, so no file of the work has a length limit. `executed`:
`bin/agentic fold` in the scratch clone printed that it held the policy
root's documents to the `Document token ceiling` with none past it; the
two documents *Scope* item 4 changes grow by a clause each, at the settle.

**G12. No unsettled design changes the two sentences of *Scope* item 4.**
`executed`: `grep -rn -A2` for `file: docs/running/the-run.md` and
`file: docs/running/the-review-and-parity-arms.md` across
`agentory/threads/*/frame/design.md` printed operations on *The handoff*
and on other paragraphs of *The run*, and none whose `from` quotes the merge
paragraph or *The declaration, and where the check went*. `executed`: a
probe in the scratch clone read this design's `## Rule changes` through
`skills/settle/scripts/rule_changes.py#parse`, which returned both
operations and no error, and `#apply_op` changed each document at its
`from`.

## Scope

In:

1. **The home.** A section of its own in `skills/implement/orchestration.md`,
   headed as H1, holding what H2 states. S1 to S6.
2. **The file's opening.** The opening paragraph of
   `skills/implement/orchestration.md`, which lists what the file holds,
   names what the person is told during a run among it.
3. **A citation in each other text outside the policy root that reports to
   the person.** One sentence in the opening of
   `skills/code-review/orchestration.md`,
   `skills/code-review/gate-to-pull-request.md` and
   `skills/verify/orchestration.md` each, saying that each report to the
   person the file names is worded as the home states, citing it by H1.
   The places of G7 in each file are reached through that sentence (G6),
   and their own sentences stay as they read. S7.
4. **The policy root's two places**, through the operations of
   `## Rule changes`: `docs/running/the-run.md` *The run* and
   `docs/running/the-review-and-parity-arms.md` *The declaration, and where
   the check went*. The build writes neither file. S7.
5. **A case** that reads the files in the tree and holds: the home under
   H1 and each part of H2, the example of H2 part 7 holding none of the
   words H2 part 4 lists, and the citation of each file of *Scope* item 3.
   S1 to S7.

Out:

- **`agentic path`'s output.** It stays as it draws; why a line of it does
  not carry the status is `frame/plan.md` *Alternatives considered*.
- **`pr.md` and the pull request body.** `pr.md` holds no sentence of the
  orchestrator's own (G4), and the body is what `agentic pr-body` composes
  from records.
- **What waits on the person, and when a question is put.** The paragraph of
  `skills/implement/orchestration.md` *Under agentic* opening **After the
  batch, no question for the person holds an `agentic` run** lists what only
  a person can give; the home cites it and changes nothing of it. Whether
  and how often the person is asked about a correction is #1870's.
- **An agent's hand-back.** Its reader is the orchestrator, which acts on
  the records' terms it carries (G7).
- **What the plugin's commands print**, `agentic path` and the broad gate
  among them. A command's output is its own text, which contract rule 14
  pins where it changes; the home governs the orchestrator's words, and a
  line it quotes from a command follows H2 part 6.
- **`/agentic:update` and the refusals `skills/config/SKILL.md` reads to
  the person.** Each is one command's answer outside a run, and G5's
  section already governs its words.
- **G5's section.** It stays the home of the rule against the repository's
  own words in any conversation.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 every reply ends with where each issue stands | Given a run of a request's issues, when the orchestrator ends a reply to the person, then the reply ends with one line per issue of the request, each naming the issue, the step that ended last, the step in progress, and what waits on the person or that nothing does, in the words of H2 part 3 | the case of *Scope* item 5 reads H2 parts 1 to 3 in the tree; the run on the real path of *Phases* row 1 |
| S2 the final check held the work back | Given a work item whose final check held the work back, when the orchestrator reports it, then the report says what the change gets wrong, in terms of what it does, and what comes next and who takes it, and holds no word H2 part 4 lists | the case reads the example of H2 part 7 against H2 part 4; the run on the real path of *Phases* row 1 |
| S3 another step failed | Given a review that found something to fix, a full test run that failed, a final check that could not decide, a pull request check that failed or a merge that was refused, when the orchestrator reports it, then the report has the shape of S2, once for the step and never once for each finding | the case reads H2 part 5 |
| S4 something waits on the person | Given an issue that waits on the person, such as a refused merge, which leaves no record (G3), when a reply ends, then that issue's line says in plain words what the person decides or does, and the lines of the other issues say where each goes on | the case reads H2 parts 2 and 5 |
| S5 a line quoted as printed | Given another text that has the report quote a command's line as printed or name files, when the orchestrator writes that report, then the quote follows one plain sentence saying what it means, and the status line holds no quote | the case reads H2 part 6 |
| S6 a session that takes a run over | Given a session that resumes a run after a usage limit or on another machine, when it ends its first reply, then its lines are read from where each work item stands, as the paragraph H2 part 2 cites gives it, and not from a memory of the run | the case reads H2 part 2 |
| S7 the other texts cite the home | Given each file of *Scope* item 3, when the orchestrator reads it, then its opening cites the home by H1; and the two places of *Scope* item 4 cite it once the settle applies `## Rule changes` | the case reads each file of *Scope* item 3; the round reads the operations, and the settle after the release applies them |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The home's heading, spelt `## Orchestrator: what the person is told during a run`, in `skills/implement/orchestration.md`. A citation names it as `skills/implement/orchestration.md` *Orchestrator: what the person is told during a run* | the citations of *Scope* item 3, the `to` values of `## Rule changes`, which the settling session writes into the policy root, and the case of *Scope* item 5 |
| H2 | What the home states, in seven parts. **1. When.** From the person's answer to the batch until each issue of the request has ended, by its pull request's merge, its hand-over to the person, or the run's stop, every reply the orchestrator gives the person ends with the status lines of part 2, under `agentic` and under `manual` alike. **2. The status lines.** One line per issue of the request, holding in this order: the issue's number and a few words of what it asks; the step that ended last; the step in progress, or that none is; and what waits on the person, or that nothing does. Where a work item stands is read as the paragraph of *Orchestrator: the order inside a ticket* opening **Where a work item stands is read from `plan.md`'s Status column** states, beside the spawns the orchestrator has running. What waits on the person is what the paragraph of *Under agentic* opening **After the batch, no question for the person holds an `agentic` run** lists, cited and not listed again, and each row of `frame/questions.md` the run went on by default is said as a choice the person can still overturn. **3. The words for the steps**, as a table of each step of G10 and the words a report gives it: the routing batch, "deciding how the issue is run"; the frame, "planning", and a fold or a reframe, "revising the plan"; phase N of M, "building, part N of M"; round N, "review N"; the fix after round N, "fixing what review N found"; the broad run, "the full test run"; the inspection, "the final check"; `pr.md`, the body and the pull request's opening, "opening the pull request"; the wait on its checks, "the pull request's checks"; a merge of the base, "bringing in the release branch's newer changes"; the merge, "merging into the release branch". The words are row Q1's default. **4. The words a report leaves out**, an application of G5's section, which the part cites: a record's file name or path; a record's field, cell or section name, such as `Verdict`, `target:`, `Status` or *Judgments of the run*; a record's row, item or finding number, such as `Q1`, `H2` or a round's finding; a verdict, severity or close word, such as `cleared`, `withheld`, `undecided`, `must`, `should`, `fixed` or `deferred`; a check, its arm or its script, such as `chain_check.py` or the records arm; the plugin's names for its records' kinds and acts, such as a fold, a close block, a correction row or a run on the real path; and an agent's name. Left in: a command the person types, a pull request's or an issue's number or link, and a quote of part 6. **5. A step that failed.** A review that found something to fix, a full test run that failed, a final check that held the work back or could not decide, a pull request check that failed, and a merge that was refused are each said once for the step, in one or two sentences: what failed, in terms of what the change does or gets wrong, as the record's reason states it; and what comes next and who takes it, the person among them where it waits on the person. **6. A quoted line.** Where another text has the report quote a command's line as printed, or name files, the quote follows one plain sentence that says what it means, and stands outside the status lines. **7. The example.** One report after a final check that held the work back, in the form of part 5, holding no word part 4 lists. A report in a language other than English says what part 3's words say in that language | the orchestrator, at each reply of a run; the case of *Scope* item 5; the person, through row Q1 of `frame/questions.md` |

## Rule changes

- change
  file: docs/running/the-run.md
  section: The run
  from: and names the refusal in its report; the merge is then the person's, as it is without the delegation.
  to: and names the refusal in its report, worded as `skills/implement/orchestration.md` *Orchestrator: what the person is told during a run* states; the merge is then the person's, as it is without the delegation.
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: Under `stop before the pull request` nothing runs at the end, the orchestrator says so in the hand-back, and the broad run's record is owed when a pull request opens.
  to: Under `stop before the pull request` nothing runs at the end, the orchestrator says so in its report to the person, worded as `skills/implement/orchestration.md` *Orchestrator: what the person is told during a run* states, and the broad run's record is owed when a pull request opens.

## Removes

- nothing
  why: the work adds a rule, the home, and at `79174268e` no gate, check or copy of the tree states what it states. Each sentence of G7 says what one step's report names and stays the home of that, and the home says how each is worded and what every reply ends with, which no text at that commit said. No mechanism caught the defect the issue names, since the owner raised it from use (G9), so there is no catch record to set against a removal. The rule puts no new question to the person (`frame/plan.md` *Operational impact*), and it costs the orchestrator a line per issue in each reply.

Framed 2026-12-13 by framer, before the build.
