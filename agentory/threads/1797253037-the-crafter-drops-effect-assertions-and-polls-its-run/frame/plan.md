# Implementation Plan: the crafter drops effect assertions and polls its run (#1926, reopened)

## Technical context

The tree as read at `748839228`.

- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*: the builder's mutation rule, whose scope G4 of `frame/design.md` reads.
- `skills/verify/SKILL.md` *The narrow command still has to be able to fail*: the table both parties read (G9).
- `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*: the wait paragraph (G7).
- `skills/code-review/SKILL.md` *Probes and regression tests*: the round's seam rule (G4, G5).
- `agents/crafter.md` *Order of work*, step 6.
- `docs/running/what-a-script-gates.md` *The checks*: changed at the settle, from `## Rule changes`.
- The cases G10 names.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The builder breaks each seam its own diff touches, after its commit, with `agentic mutate`, and keeps or writes a case where no case fails (*Scope* item 1) | A diff that splits a large module touches many calls, and each break is one run of the narrow tests of both sides. The breaks of one file go in one call, and the list is bounded by the builder's own diff | chosen: the builder chose what to remove, so it holds the list before anyone else. In G5 the round found seven unheld seams, and closing them cost a fix pass, closes, a fold and a confirmation |
| The round alone breaks the seams, as today | The build leaves a removed case's behaviour unheld, and the round finds it. The fix pass, its closes, a fold and the inspector's confirmation follow, which took from 11:31 to past 12:03 in G5. A crafter run with no round, as A2's was, ships it (G1) | rejected |
| Only the framer's checklist on a removed test, made stricter | It stands since `f1ee797be`, and under it the build still left seven seams (G3, G5). The wiring of a split is written in the build, so a frame cannot list it beforehand | rejected |
| A script reads the diff for removed assertions and refuses the commit | Whether a remaining case holds what an assertion held is a judgment of meaning, which a script answers as "these differ" where the meaning is the same (`skills/core/SKILL.md` *The first value: efficient development through the IADD process*). It would also need a list of each language's assertion spellings, which *The rule a mechanism is kept against* forbids | rejected |
| `agentic red` run the other way: the base's cases against the new code | It shows that behaviour is kept, and not that a case left after the change holds it. A2's kept cases passed at the base too (`<review-2>`), and the breaks still passed | rejected |
| Replacing the mutation rule's structure: the builder breaks every line its diff changes | A split that moves a module breaks each moved line whose cases moved with it, which is the cost the rename row exists to spare. The premise that keeps the structure, a unit that adds behaviour plus the seams, was checked against G2: A2's 43 guards of the new module and the three surviving calls are exactly those two kinds | rejected |
| The seams' one list stands in a row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*, and the round's paragraph cites it (*Scope* item 2) | The proofer reads one more row on a round whose diff touches no seam | chosen: both parties are already sent to that section (G9), and a copy would fail `tests/text/test_no_passage_is_pasted_into_a_second_file.py` |
| The list stays in `skills/code-review/SKILL.md`, and the builder's paragraph cites it there | The builder opens a section of a 33 kB skill it otherwise never opens, at every phase | rejected |
| The list is stated in both skills in different words | Two statements of one fact go out of step at the next change (contract rule 19) | rejected |
| The round reads a break the build claims as a claim, and breaks each seam no claim holds (*Scope* item 3) | A build's break whose replaced text misses the seam reads as held. The round reads the claim's command against the seam and runs it again where reading cannot settle it | chosen: it is how the round already reads the build's mutation claim for a unit the diff adds. It removes the second run of a break the build ran, which the item **What it removes** of `CONTRIBUTING.md` *What a change to a gate must carry* asks for |
| The round breaks every seam again | Each claimed break runs twice at an unchanged tree, and the rule the work adds takes nothing out in return | rejected |
| The round takes the build's list of seams as its own | A seam the build missed is missed twice. G5's build left seven, and the core has each party judge its own target | rejected |
| A run in the background writes its exit code to a file as its last act, and one foreground call waits for that file (*Scope* item 4) | A run killed before its last act leaves no file, and the wait runs to its bound. The bound is the call's timeout, which the party sets | chosen: the wait ends on the run's end whatever the run printed, and the sentence has one reading (G7, G8) |
| The sentence stays as it is | The next reading fires on a wait the rule allows, or a crafter waits on a line a crashed run never prints | rejected |
| Each run goes in the foreground | A run longer than 600,000 ms cannot go there (G8). A2's first run let it write the module while the run went on (G6) | rejected |
| The Monitor tool waits | It streams one event for each line, and the harness names a Bash `until` loop for one event. A subagent still has to wait in a call for its result (G8) | rejected |
| A `PreToolUse` hook refuses `sleep` in a crafter's Bash call | It refuses the harness's own form of a wait. The cost the rule guards is one call for each run, which a hook on the text of a command cannot count | rejected |
| The wording of the new paragraph's lead, of the row and of the rewritten paragraph, and the test file each new case stands in | none | left to the build: the one phase writes both `agents/crafter.md`'s citation of the lead and the case that reads it, so no other person, program or later phase reads the lead before they agree |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A builder breaks the calls and the behaviours its change takes from the tests, and keeps a case where nothing else fails. A review round reads those breaks as claims, and a run in the background is waited on once, until it writes its exit code. *Scope* items 1 to 5; H1 | `bin/test tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py -q`, with each test file the phase adds or changes; `bin/test tests/text tests/behaviour -q` is the broad run's (`skills/verify/SKILL.md` *Scope: cheap and often, broad and once*). The issue's *Done when* "the crafter's texts change as it decides" is held by the cases of S1, S2, S3 and S5 reading the files in the tree. S6 spawns an agent, so the orchestrator takes it: a crafter of this branch's plugin builds owlery#1044 part 1 in a clone at `2ad9bcba` with the prompt of `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/frame/design.md` *The run of the re-measurement*, the item **The prompt**. The orchestrator then reads its phase record for H1 claims and its transcript for its waits, applies the three breaks of G1 to its HEAD one at a time, and runs the route's test files against each. In the same run it reads the cost S6a names. It then judges the figures by the readings of `frame/design.md` *User scenarios & acceptance*, the paragraph opening **What reading of S6 and S6a sends a decision back to a framer**. S7: the round reads the `## Rule changes` operation before the merge, and the settle after the release applies it, which the settling session takes | 2ec4aac9a |

## Overlap with the release

Read on 2026-12-14: each item's issue, and its worktree, where no frame was committed.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1968 | The runs a party takes. #1968's Asked 1 counts each test run a party repeats at unchanged code, and this work adds the builder's breaks and removes the round's second break of a claimed seam in `skills/code-review/SKILL.md` *Probes and regression tests* | #1926 | Its diff is smaller. #1968's reading of repeated runs then reads the round's seam rule as this work leaves it, and does not count a run this work removes |
| #1938 | `agents/crafter.md` *Order of work*: step 6 here, and the reading steps there. Also the phase record, which holds H1 as a mutation claim and which #1938's *Asked* 3 narrows | #1926 | Its diff is smaller, and it adds no form to the phase record. #1938 then narrows a record whose mutation claims already include the seams' breaks |
| #1970 | The rule of `## Rule changes` that #1970 weighs, to which this design adds an operation | #1926 | This design's operation stands in the form the settle reads today. #1970's *Asked* 1 reads the operations of the release's items, this one among them, after it merges |

#1969 changes how a change that removes tests is routed, from `frame/design.md` `## Removes`. This work changes neither that form nor the route's text, so it does not meet this one.

## Operational impact

No migration, environment variable or dependency. A crafter phase or fix pass whose diff removes, moves or narrows a case, or splits a module, runs one more `agentic mutate` call for each file of seams.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-14 | What did the reading of the frame against #1926 propose? 1 proposal: 0 agree, 1 agree with a change, 0 reject. | The reading read the frame the framer first handed back against #1926's body, its *Done when* and the reopening comment, and proposed that S6 also read the changed crafter's cost against the earlier work item's two readings, since this work adds a run of `agentic mutate` per file of seams to a crafter phase and the issue is about the crafter's cost. The framer agreed with a change: S6a reads the calls, weight and minutes of the seams' breaks apart from the whole, with the machine's load, and the round's saving stays `unverified` for the first measured run after the release; the frame as committed at `f6a582e40` holds the answer (*User scenarios & acceptance*, S6a and the paragraph opening **What reading of S6 and S6a sends a decision back to a framer**). | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-14 | Is the route raised from one review to the default of three? Yes. | Phase 1's diff narrows two existing cases, `tests/text/test_review_axes.py#test_a_round_breaks_the_seams_the_diff_touches` and `tests/text/test_broad_gate_rule.py#test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once`, as `frame/design.md` `## Removes` names them (read: `git diff 99a5f12ed ae1d4317a -- tests/text`). | `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it** |
