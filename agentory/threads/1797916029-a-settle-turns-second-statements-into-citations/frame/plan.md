# Implementation Plan: a settle turns a fact stated in a second file into a citation of its home

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Step 8 starts from the facts steps 4 and 5 read, as row A2 gives them, and searches the tree for each | A copy of any other fact stays until a released work item or a promoted document decides that fact, and a builder's search meets it then | chosen: the read grows with what the settle's released work items and promoted documents decided and not with the tree, which a whole read does not fit (`frame/grounding.md` *Facts*), and it reached both copies the issue names, since each was a released decision a group lists |
| Step 8 rewrites the second statements that stand in a rule file, the set `skills/settle/scripts/rules.py#rule_files` reads, as row A3 gives it | A restatement in `README.md`, a docstring or a test stays, and a pin on it fails at the broad gate's step, which changes it | chosen: the plugin's own list of where a rule is stated holds both copies the issue names, which the policy root alone does not; a docstring is the code's text, and a pin is the broad gate's step's to change |
| The home is one of the rule files that state the fact, chosen among them by the acting party's file first, then the index's document, then a default, as row A4 gives it | Two parties act on a fact from files that each state their own part, and the settling session must judge which file holds what they share. The file the acting party opens states none of the fact, so the home is another file, which that party does not open at its step, and the fact stays where a work item has to move it | chosen: each citation then links to a statement of the fact, which is the one source `skills/core/SKILL.md` *The rule a mechanism is kept against* asks for, and step 8 only turns statements into citations and writes no new one. The order is the core's cut, it is how #2097 resolved its own copy, whose home already stated the fact (`frame/grounding.md` *Facts*), and a default the tree does not decide is written for the owner's review, as every other default of a settle is. A home in a file that states none of the fact was weighed and dropped (`frame/grounding.md` *Alternatives dropped*) |
| Two statements that disagree are settled by the code, as row A5 states | The code bears out neither, and the settling session writes a default as step 7 states | chosen: step 4 already decides between two designs that way, so the settle keeps one test for which text holds |
| The step is step 8, after step 7, and the later steps move by one, as H2 lists | A reader who cited step 8, 9, 10 or 11 by number from memory meets another step | chosen: it moves the fewest citations the search found (`frame/grounding.md` *Facts*), and its place among steps 6 to 8 changes nothing it reads |
| The list of row A6 stands in the pull request body alone, as H1 gives it | A settle that stops before its pull request leaves no list but its commits, which row A8 answers | chosen: a settle keeps no log and opens no work item |
| The settling session judges each copy, and no script lists candidates | A copy the session does not search for stays | chosen: this keeps the settle as it is, a session's reading of the decisions steps 4 and 5 read, over replacing the read with a word-window listing or a check at the commit. The premise that keeps it, checked: a word window does not read a paraphrase, and both copies the issue names were paraphrases (`frame/grounding.md` *Facts*) |
| The release checklist cites the procedure for the session's acts (`## Rule changes`) | The person working down the checklist on the day opens the procedure for the acts | chosen: the checklist's account would lack step 8, and a citation removes that copy where an added act would keep it |
| The wording of step 8, of the pull request step's added clause and of the checklist's citation, and whether step 8 ends with a `check:` line naming the case of *Scope* item 5 | none | left to the build: no reader breaks on either way, since the settling session and the owner read the meaning the rows of *User scenarios & acceptance* state, the case holds the facts those rows give and no spelling a script reads, and `agentic rules --check` reads a `check:` line wherever one stands |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The settle's procedure gains a step that reads the decisions steps 4 and 5 read for a fact stated in more than one rule file, keeps each in its home and turns the others into citations, and its pull request lists what it found; the release checklist cites the procedure in place of restating it: *Scope* items 1 to 5, H1 and H2. The build at 7b0d1b092 let the home be any one file, and this phase rebuilds the home to row A4, one of the files that state the fact | `bin/test tests/<file> -q` for each module of the suite under `tests/` that the change falls in, which the build finds, the cases that read the settle's procedure, the release checklist, the line wrap, the paste check and the cited sections among them; and the command of the `Fast checks` key. The broad run is the orchestrator's. *Done when* 2: the case of *Scope* item 5, reading `skills/settle/SKILL.md` in the tree. *Done when* 1 is a later act: before the merge, the same case holds that the pull request's step asks for the list H1 states; the act that first applies it is the first settle the owner runs after the release that carries this work, and the settling session of that settle takes it | 7b0d1b092 |

## Overlap with the release

Read 2026-12-22 from the milestone titled `release: 0.69.0` and each issue's
body (`gh issue view`, `executed`). #2107, #2113, #2114, #2116, #2117, #2118
and #2119 meet this work nowhere: none changes `skills/settle/SKILL.md`,
`docs/releasing/release-checklist.md` or the case this work renumbers, and
none changes a rule step 8 reads.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2111, the framer lists each statement of a rewritten fact | #2111 changes the frame's form and the builder's search for each fact a change rewrote, and step 8 cites contract rule 19's search and names that builder's search as the one that stays | #2112 | its change is text in the settle's skill, the release checklist and the cases that read them, a smaller diff likelier to clear first; #2111 then merges the release branch with step 8 in it, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` holds each citation at #2111's runs if it moves a section step 8 cites |
| #2120, three pairs of policy sentences agree | #2120's first pair rewrites a sentence of `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the section row A4's home test cites | #2112 | step 8 cites the section by its heading, which #2120's issue does not ask to change, so #2120 merging second reads the citation at its merge of the release branch and keeps it |

## Operational impact

None: no migration, variable, dependency or compatibility break, and this
pull request carries no version move. The answers `CONTRIBUTING.md` *What a
change to a gate must carry* asks of a change that adds a rule:

- **Failure direction:** step 8 blocks nothing. A wrong judgment either
  turns a statement into a citation its reader then has to open, or leaves a
  copy as the tree holds it today, and the owner reads each at the settle's
  pull request.
- **Prompt budget:** none. Step 8 asks the person nothing.
- **Platforms not tested:** none apply; the change is text and a text case.
- **What it reads:** no script reads step 8 or its list; the settling
  session judges each statement, and the owner reviews the pull request.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against #2112 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The orchestrator read the uncommitted frame that rides in the routing commit against the issue: step 8 of the settle's procedure holds *Done when* 2, and H1, the list in the settle's pull request, holds *Done when* 1 as a later act. That the read starts from the decisions steps 4 and 5 read, the released work items' and the promoted documents', rather than every document of the policy root is a narrowing of *Asked* 1 that the frame weighs on measured word counts and leaves to the owner as Q1 of `frame/questions.md`, whose default the run goes on. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-22 | Which prefix the pull request's title takes: `feat:`. | Every settle gains a step that turns a second statement of a decided fact into a citation of its home and lists what it did in its pull request, which no settle did before. | `skills/commit-pr-convention/SKILL.md` |
