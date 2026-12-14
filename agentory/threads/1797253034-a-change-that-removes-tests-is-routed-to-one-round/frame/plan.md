# Implementation Plan: a change that removes tests is routed to one round (#1969)

## Technical context

The tree as read at `b16c39a2f`.

- `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it**, which *Scope* item 1 extends. The route is written before the frame exists (`frame/design.md` G2), and no script reads how many rounds it gives (G3).
- `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, which *Scope* item 2 extends. It is read only where a framer drew the frame (G10).
- The cases that find both places by their words (G5), and the case of *Scope* item 3.
- The work item's `changelog.md`.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The route's reading against `## Removes` stands in the paragraph opening **A route is raised when the work outgrows it**, at the moments of *Scope* item 1, and *The frame is read against the issue at the spawn* cites it (*Scope* items 1 and 2) | An orchestrator at the reading does not follow the citation, and the item reaches its first round on one review. The inspector then withholds on the route, as on owlery#1133 (G1) | chosen: the paragraph is where every raise already stands, where the **Review** bullet and `agents/inspector.md` step 4 send a reader, and where a frame the orchestrator drew is read too. The citation puts the reading in the list the orchestrator works through at the one step where it holds a framer's frame before the first round |
| The rule stands in *The frame is read against the issue at the spawn* alone | A frame the orchestrator draws has no reading at the spawn (G10), so S7 has no rule | rejected |
| A `## Removes` row that removes, moves or narrows an existing test raises the route. Rows that remove something else keep it, with a row saying why. The no-change block writes no row (S1 to S5) | An orchestrator misjudges a row, such as a test helper's removal, as no test, and keeps one review. Its row names that row and its reason, so the inspector reads the judgment against the diff | chosen: the class is the one the **Review** bullet keeps at the default of three, and the issue's *Done when* admits a row that says why not |
| Every `## Removes` row raises the route to the default of three | 3 of the 8 earlier items whose `## Removes` named a removal named no test (G4). Each would run to its third finding round on a ground the **Review** bullet does not name, such as a rule sentence taken out | rejected |
| Only a row that removes a test makes the orchestrator write anything, and other rows write no row | The issue's *Done when* asks that an item whose `## Removes` holds a row is raised or has a row saying why not. Without that row, the inspector cannot tell a reading that found no test from no reading | rejected |
| A script refuses a work item whose `## Removes` holds a row and whose `frame/plan.md` holds no route row in a fixed spelling, in the records arm of `skills/code-review/scripts/chain_check.py` or in `agentic pr-body` | Nothing runs either script between the frame and the first round. The chain check first runs at a round's hand-back, and `agentic pr-body --records` after the rounds, so a raise it forces comes after the first round, as owlery#1133's came after its inspection. It adds a spelling that every item with a `## Removes` row writes. Its record of catches is the one run of G1, which the inspector caught | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against*, since the catch it adds is a refusal later than the reading of *Scope* item 1 and earlier than the inspector's only by the broad run |
| A `PreToolUse` hook on `Agent` refuses the first proofer spawn of such an item | The hook would have to find the work item from the spawn's working directory and read prose for the route's number of rounds (G3). `hooks/spawn-marks-orchestrator.py` refuses nothing and prints nothing on any path, and a refusal at a spawn stops a run wherever it misreads | rejected |
| A script prints the `## Removes` rows whose coordinate's path a `tests` glob of the `Small change` key matches, for the orchestrator to read at the reading | It prints a section of `frame/design.md`, which the orchestrator reads whole at that step. A test narrowed in a file outside the globs is missed, and the printed list reads as the whole class | rejected |
| *Why this way* keeps predicting the number of rounds when `routing.md` is written, and the reading of *Scope* item 1 raises it once the frame stands | A prediction that the frame proves wrong stands until the reading. The reading comes before the first round, which is when the number of rounds first matters | chosen: the premise that keeps the structure is that `routing.md` is written and committed before the first edit, before any frame exists, and that `straight to the PR` or the review chain is chosen there. That premise is checked in `frame/design.md` *Grounding*, the row of the paragraph opening **The orchestrator writes the answer down before the first edit**, and in G1's times |
| The number of rounds is decided only once the frame stands, and *Why this way* gives none | An item on the second rung of *Orchestrator: when a work item is required* has no frame, so its route would have no number of rounds at all. The inspector reads the route from *Why this way* and would have to read it from two records | rejected |
| The route's answer is folded into the reading's own row of *Judgments of the run*, beside its four numbers | A frame the orchestrator draws has no reading and no such row (G10). The reading's row would then answer two questions, and a reader would look for the route in two places | rejected |
| The sentences the cases of G5 pin keep their words, and the reading is added beside them | The paragraph grows by the reading. A reader meets the diff's raise and the frame's raise in one paragraph | chosen: a pinned case that is narrowed would be a `## Removes` row of this work item, and would raise this item's own route, for no change in what the cases hold |
| The inspector's definition stays as it is (`frame/design.md` *Scope*, *Out*) | An inspector reading a row that keeps one review takes the row's reason for the diff's, and does not read the removal itself | chosen: step 4 already reads the route against the diff and withholds where the route no longer fits, whatever a row says |
| The inspector withholds where the row of H1 is missing, or where it was committed after the first round | A second reader of the fact the inspector already reads through the diff, and a reading of commit order for a prose row | rejected |
| Each further place outside the policy root that states, cites or reads the raise or the reading at the spawn, beyond the places the searches of `frame/design.md` G5 printed | The proofer reads the diff against *Scope* items 1 and 2 and stands on the build's account of the places it changed | left to the build: the proofer reads what the build took in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The orchestrator reads the frame's list of removals against a route of fewer than three rounds before the first review round, raises the route where a test is removed, moved or narrowed, and otherwise writes why it keeps it. *Scope* items 1 to 4; H1 and H2 | `bin/test <files> -q`, where `<files>` are the test files that read the two places *Scope* items 1 and 2 change, the case of *Scope* item 3 among them, which the build finds (G5 names those found at `b16c39a2f`). The case is shown red with the reading's sentence deleted, and again with the citation deleted. The whole suite, `uv run --no-project tests/run_tests.py -q`, is the orchestrator's broad run (contract rule 2). For the *Done when* item: the reading that holds the rule before the merge is the case of *Scope* item 3, which reads `skills/implement/orchestration.md` in the tree. The later act that first applies it is the first IADD run under a plugin release that carries this work, of a work item whose *Why this way* gives fewer than three rounds and whose `## Removes` holds a row. The party that takes it is that run's orchestrator (G11) | 321d01d23 |

## Overlap with the release

Each other work item was read from its issue with `gh issue view <N> --json title,body,comments` on 2026-12-14. No frame of theirs was committed then (`git log` of each branch).

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1968, which test runs a party repeats at unchanged code | Its issue names the runs of the crafter, the proofer, the inspector and the broad run, whose orchestration stands in part in `skills/implement/orchestration.md`. Where its frame changes that file, both change one file | #1969 | This item's diff is a paragraph, a citation and a case, so it is likelier to be cleared first, and #1968 merges the base into its branch inside rounds it spends anyway |
| #1970, where the edits of a policy rule are written | Its issue weighs how a design's `## Rule changes` is written and read. This work's `## Rule changes` holds the no-change block, which any reader #1970 changes or adds reads | #1969 | An item that changes a check or a rule that reads every design's `## Rule changes` merges after the items whose sections it reads (`skills/implement/framing.md` *Order of work* step 2) |
| #1938, the records a party writes and reads | Its issue changes which sections each party reads, `agents/inspector.md` among them, and keeps the rows of *Judgments of the run*. The inspector reads the row of H1 at step 4. Where its frame changes `skills/implement/orchestration.md`, both change one file | #1969 | This item's diff is the smaller, and a change of what the inspector reads then reads the row of H1 as it stands |

#1926, the crafter's rules, was read the same way. Its issue changes `agents/crafter.md` and the texts the crafter opens, none of which this work changes, so it does not meet this work.

## Operational impact

The work changes the text of a skill and adds a case. It adds no dependency, no environment variable and no migration, and it does not carry the release's version move.

- **Failure direction.** The rule raises more items to the default of three. A wrong raise costs at most the rounds up to the third, which the orchestrator still weighs ending at each round where a signal shows. A missed raise is what the inspector withholds on, as on owlery#1133.
- **Prompt budget.** None: the reading puts no question to a person.
- **Platforms not tested.** None: the change is text read by the orchestrator, and its case reads a file.
- **What a gate reads.** No gate is added or changed.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-14 | What did the reading of the frame against #1969 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The reading read the frame at `9dfd51296` against #1969's body and its *Done when*: a work item whose `frame/design.md` `## Removes` holds a row is routed to the default of three rounds before its first round, or the orchestrator records why not in a row of *Judgments of the run*, and a case holds it. *Scope* item 1 reads `## Removes` before the first round and raises the route on a row that removes, moves or narrows an existing test, H1 writes the row that keeps it otherwise, and *Scope* item 3's case reads the tree. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
