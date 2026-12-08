# Design: 1796769427-the-framer-fixes-a-symptom-without-its-source

## Grounding

The tree as read at `6b7947e95`, the release branch's commit this branch stands on. The branch's one later commit, `a269fd40a`, adds `routing.md` alone.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Its sentence "Do not avoid the change a problem calls for" is what the new rule applies at framing: the frame changes what produces a symptom before it adapts to the symptom. The same section has the rule name what it removes (`## Removes`). |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A pull request that adds a rule names what it removes, or why none can go, and states its failure direction and its prompt budget. `## Removes` and `frame/plan.md` *Operational impact* hold them. |
| `skills/implement/SKILL.md` *3. The SDD file set* | A row of `frame/questions.md` that `a person` answers blocks no build where the `Automation` row does not read `no`: the run builds on its default, and `agentic pr-body` quotes the row. Where the row reads `no`, the orchestrator may put it to the person. The narrowing row of S8 stands on this, and the rule cites the section and does not restate it. |
| `skills/implement/fold-and-reframe.md` *You have two routes back: a decision's fold, and the review chain's regression.* | "A decision the owner made, the version move and a prevention home are folded as they were made." The person's answer to the narrowing row reaches the framer by this route (S9), so the work names no new route and calls the answer no reframe. |
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the framer's definition and a skill's text, outside the policy root `docs/`, so the work edits no document of `docs/`, and `## Rule changes` holds the no-change block. |

- **G1 executed**: `git grep -n -i -E 'what produces|symptom' 6b7947e95 -- agents skills/implement skills/core` prints two lines. One is `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words*, "Build the list from what produces its members", which is about the members of a list. The other is a docstring of `skills/implement/scripts/close_blocks.py` naming a round record's heading. No text the framer reads asks it to name what produces a symptom before it weighs a fix. The issue says the two files "ask for the source of the inputs a sorting rule reads"; the checklist sentence is the nearest text the tree holds.
- **G2 executed**: `git grep -n -F "bug's cause" 6b7947e95 -- .` prints one line, in `skills/implement/framing.md` *Order of work* step 4, which reads "for a bug's cause, shown by the code read or by a probe that reproduces the bug, and not guessed". No test and no other file states that clause.
- **G3 executed**: `git grep -n -c -E 'step [0-9]+ of .skills/implement/framing.md.|framing.md. \*Order of work\* step' 6b7947e95 -- . ':!agentory/threads'` prints 17 lines in 8 files: `agents/framer.md` 2, `skills/implement/SKILL.md` 1, `skills/implement/orchestration.md` 1, `templates/records/sdd-design.md` 2, `templates/records/sdd-plan.md` 1, and 10 in three test files. Steps 5, 6 and 7 are cited by their numbers, so a step inserted before step 5 renumbers each of them.
- **G4 read**: `agents/framer.md` *Order of work* step 3 has a framer spawned for a fold or a routed `regression:` open `skills/implement/fold-and-reframe.md`, and open `skills/implement/framing.md` only for a phase's row, a search cell or a fact of the checklist. Every framer spawn reads `agents/framer.md` *Rules*. A rule that a fold must apply when it weighs a fix therefore stands in `agents/framer.md`.
- **G5 read**: `tests/behaviour/test_docs_line_wrap.py` lists `agents/framer.md` in `COVERED` and holds it to 88 display columns. `skills/implement/framing.md` is not in that list: `grep -n framing tests/behaviour/test_docs_line_wrap.py` prints nothing (executed).
- **G6 read**: `tests/behaviour/test_a_cited_section_stands_in_its_file.py` refuses a citation, a backticked path followed by italic text, whose italic text is neither a heading nor a bold rule lead of the cited file. It reads step 4's citation of the rule (*Scope* item 2), so the citation and H1 are spelt alike.
- **G7 read**: this repository's `CLAUDE.md` *The core* says that an agent spawned here receives the installed plugin's copy, the last release's. A framer spawned during this release's run reads a definition without the rule, so the run on the real path in `frame/plan.md` *Phases* points the framer at the built files.

## Scope

In:
1. `agents/framer.md` *Rules* gains a rule that opens with H1's sentence, holds the results S2 to S10 and states H2.
2. `skills/implement/framing.md` *Order of work* step 4: the clause of G2 becomes the step of the rule. Step 4 asks, for a symptom the issue reports, a bug's failure among them, what produces it, and cites the rule by H1. The steps keep their numbers (S11).
3. A case reads `agents/framer.md` and `skills/implement/framing.md` in the tree and pins S1 to S11. Each assertion is shown red with the sentence it pins deleted, as contract rule 15 asks.

Out:
- The rule #1905 asks for, that a frame which sets a number from runs names the limits outside the repository that bound it. It is #1905's *Done when*, and #1905's inspector reads it against #1905. H2 is what this work leaves that rule to cite.
- `skills/implement/fold-and-reframe.md`: the person's answer already returns as a fold of a decision the owner made (its row among the policy clauses above).
- `templates/records/sdd-design.md` and `templates/records/sdd-plan.md`: the *Grounding* placeholder already asks for each fact a decision stands on, and the *Alternatives considered* placeholder already asks for each alternative dropped with its failure scenario, so the producer's row and the `rejected` row fit them as they stand.
- An eval case under `evals/behaviour/framer/` (`frame/plan.md` *Alternatives considered* A11).
- `skills/implement/orchestration.md` *Under agentic*: the narrowing row runs on its default there by `skills/implement/SKILL.md` *3. The SDD file set*, and the work needs no sentence of that section.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the rule stands | Given `agents/framer.md`, when a framer reads *Rules*, then a rule opens with H1's sentence | the case of *Scope* item 3 |
| S2 the producer is named first | Given an issue that reports a symptom, such as a failure, a delay, a load or a cost, when the framer frames its fix, then `frame/design.md` `## Grounding` names what produces the symptom, read from the tree or measured by a probe and labelled as every row there is, before `frame/plan.md` *Alternatives considered* weighs a fix. A producer neither read nor measured is named nowhere as one | the case of *Scope* item 3; the run on the real path in `frame/plan.md` *Phases* |
| S3 a producer the repository holds or adds to | Given that what produces the symptom stands in the repository, or that a run of the repository's own adds to it whatever else adds to it from outside, and that it is not what the issue asks to change, then the frame frames the change of what produces it, and the fix of the symptom alone is a `rejected` row of *Alternatives considered* | the case of *Scope* item 3; the run on the real path |
| S4 a producer outside the repository | Given that what produces the symptom stands outside the repository, as H2 defines it, and that no run of the repository's own adds to it, then `## Grounding` says where it stands, and the frame frames the fix of the symptom | the case of *Scope* item 3 |
| S5 the issue asks to change the producer | Given that what produces the symptom is what the issue asks to change, then the frame frames that change as the issue asks, and the rule asks for no `rejected` row of the symptom's fix and no narrowing row | the case of *Scope* item 3 |
| S6 a producer no read and no probe shows | Given that no read of the tree and no probe the framer can run in its environment shows what produces the symptom, then the rule sends the question to `agents/framer.md` *A question a command answers is answered by running it*, whose row of `frame/questions.md` says why no probe could run, and `## Grounding` says that the producer was not shown. The rule states no second path for this case | the case of *Scope* item 3 |
| S7 a wait, a retry, a longer limit or a rerun | Given a fix that is a wait, a retry, a longer limit or a rerun, then its row of *Alternatives considered* names what produces the delay or the failure, citing the `## Grounding` row. It is `chosen` in place of the change of what produces it only where S4 holds or the person's answer of S9 took the narrowing, and its row says which. No sentence of the rule lets the frame keep to the symptom on the framer's own judgment | the case of *Scope* item 3 |
| S8 the narrowing is offered | Given a frame that frames the change of what produces the symptom, when the framer judges that the person may want the work kept to the symptom, then a row of `frame/questions.md` whose `Who can answer` cell reads `a person` offers that narrowing, and its `Default until answered` is the frame as written. A run that builds on the default and a run that waits for the answer build the same plan | the case of *Scope* item 3 |
| S9 the narrowing is taken | Given the row of S8, then the work keeps to the symptom only where the person's answer to that row takes the narrowing. The answer reaches the framer as a fold of a decision the owner made (`skills/implement/fold-and-reframe.md` *You have two routes back: a decision's fold, and the review chain's regression.*), and the rule calls it no reframe | the case of *Scope* item 3 |
| S10 a fold weighs a fix | Given a framer spawned for a fold or a routed `regression:` whose decision weighs a fix of a symptom, then the rule binds it as it binds a first frame, since it stands in `agents/framer.md` (G4) | the case of *Scope* item 3, which pins S1 |
| S11 the step | Given `skills/implement/framing.md`, when a framer drawing a first frame reaches step 4 of *Order of work*, then the step asks what produces a symptom the issue reports and cites the rule by H1. The clause of G2 is gone, and steps 5, 6 and 7 keep their numbers (G3) | the case of *Scope* item 3; `tests/behaviour/test_a_cited_section_stands_in_its_file.py` (G6) |
| S12 frames drawn before the rule | Given a frame drawn by a framer whose definition does not hold the rule, the frames of this release's other work items among them (G7), then no party re-judges it by the rule | read: the rule binds the framer that reads it, and no check reads a frame for it |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The rule's opening sentence, exactly `**A fix of a symptom is framed only after what produces the symptom is named.**`, in `agents/framer.md` *Rules*. A text cites the rule as `agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named* | step 4 of `skills/implement/framing.md` (*Scope* item 2); the case of *Scope* item 3; `tests/behaviour/test_a_cited_section_stands_in_its_file.py`; a later text that cites the rule |
| H2 | The rule is the one statement, in the framer's texts, of what stands outside the repository: a host, a service or a platform the repository does not run. A rule of `agents/framer.md` or `skills/implement/framing.md` that splits on what stands outside the repository cites the rule by H1 and states no second definition | the framer and the crafter of #1905, whose third *Done when* item asks for a rule on the limits outside the repository that bound a number set from runs (`frame/plan.md` *Overlap with the release*) |

## Rule changes

- nothing
  why: the work item's subject is `agents/framer.md` and `skills/implement/framing.md`, which are not under the policy root `docs/`. No document under `docs/` states what a frame does with a symptom's producer: `git grep -n -i -E 'what produces|symptom' 6b7947e95 -- docs` prints only uses of the word for a round record's finding heading, a release pull request's title and an issue's title, which are other facts (executed).

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The clause asking for a bug's cause, shown by the code read or by a probe that reproduces the bug, and not guessed (G2) | `skills/implement/framing.md` *Order of work* | the rule H1 opens (*Scope* item 1), which asks what produces a symptom, a bug's failure among them, read from the tree or measured by a probe; step 4 cites the rule (*Scope* item 2) |

No other mechanism can go. G1 shows that no other text asks the framer for a symptom's producer, so no existing rule does what this rule does. The clause above caught bugs framed on a guessed cause, and the rule keeps that catch. What the rule would have caught is the two frames the issue reports from another repository, which this tree does not hold: that is the issue's claim, unverified here, and the repository owner answers it. The rule's cost is one `## Grounding` row and one row of *Alternatives considered* in each frame of a symptom, and at most one row of `frame/questions.md` that `a person` answers (`frame/plan.md` *Operational impact*).

Framed 2026-12-09 by framer, before the build.
