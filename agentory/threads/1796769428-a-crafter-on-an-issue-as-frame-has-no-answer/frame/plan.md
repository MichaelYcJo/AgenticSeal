# Implementation Plan: 1796769428-a-crafter-on-an-issue-as-frame-has-no-answer

## Technical context

The tree as read at `6157e1c45`.

The work builds on `skills/implement/orchestration.md` *Under agentic*, *What the answer writes* and *Orchestrator: when a work item is required*; `skills/implement/SKILL.md` *3. The SDD file set*; `agents/crafter.md` *Order of work*; `agents/inspector.md` step 4; and `lib/routing.py`. The structural assumptions are the *Grounding* rows of `frame/design.md`: that every released crafter item held a plan, that #1886 and #1902 were framed by the session, that the eval scaffolds which declare a crafter hold a frame, that a spawned agent reads the last release's definitions, and that no size check reads the files the work grows.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The combination does not stand. An orchestrator that hands an item to a crafter draws the frame of H1 itself before the spawn, with `Planning` `the session`, whatever the item's rung, unless the **Planning** bullet calls for a framer | The session writes two files it would otherwise skip for a small item. #1886 and #1902 show both files short (`frame/design.md` *Grounding*), and the build still leaves the session's context, which was Owlery's reason for the crafter | chosen: the crafter writes the phase's Status cell and record and builds to its *Delivers* and *Verified by* cells (`agents/crafter.md` *Job* and *Order of work*), and the inspector's step 4, `agentic path` and the orchestrator's progress reading in `docs/running/the-run.md` *The handoff* each read that cell. That premise is checked in `frame/design.md` *Grounding* |
| The combination stands for an item whose issue is its frame, and the phase record carries what the Status cell holds | The crafter has no *Verified by* cell, so it picks its own suites and its own run on the real path, the gap `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* exists to close. The phase record would carry the commit, which `skills/implement/SKILL.md` *3. The SDD file set* gives to the Status cell alone. `agentic path` draws the phase with no commit. The inspector's check of a Status cell against its record reads nothing, so a crafter that leaves no record passes. `agents/crafter.md`, `agents/inspector.md` and `skills/implement/SKILL.md` each gain an exception for one route | rejected |
| The combination stands where `frame/plan.md` alone stands, its one phase citing the issue, with no `frame/design.md` | The plan's *Delivers* cell cites *Scope* items that no design holds. No `## Removes` names what the work takes out, so the inspector's reading of removals has no list to read. The mark that records who drew the frame stands at the foot of `frame/design.md`, which is absent | rejected |
| Replace the structure: drop the Status cell as the trace of the build, and read each phase's commit from its phase record or from git | `agentic path`, the inspector's step 4 and the orchestrator's reading of a running agent's progress each read the cell, so each would change and the progress reading would lose its one place | rejected: the premise that keeps the cell is those three readers, read in `frame/design.md` *Grounding* |
| The crafter stops at step 4 where its work item does not hold H1, whatever the `Planning` row reads | A crafter spawned with no frame spends one spawn's opening reads before it hands back | chosen: the stop comes before anything is built, and it reads the two files that step 2 already reads |
| A frame arm of `skills/code-review/scripts/chain_check.py` that refuses `Implementation` `crafter` without H1 at the pull request | The refusal comes after the build, when the only repair is a frame drawn to what was built, which `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* calls an account and no contract. Of 70 crafter items across 137 tags, none lacked a plan (`frame/design.md` *Grounding*), so the arm's code, cases and `docs/checks/` text would have caught nothing in the record | rejected |
| A `PreToolUse` hook on the `Agent` call that spawns `agentic:crafter`, denying the spawn where the work item does not hold H1 | The hook can find the work item only in the words of the spawn prompt, and `skills/core/SKILL.md` *The rule a mechanism is kept against* bars blocking on a reading guessed from words | rejected |
| The inspector's answer to a work item where `Implementation` reads `crafter` and H1 does not hold is a `withheld` reason naming the `Implementation` row | An orchestrator meets a `withheld` verdict after a build it cannot undo | chosen: the row of *Scope* item 1 says the combination does not stand, and step 4 already withholds where a declared crafter left no record, the same kind of departure from a definition |
| The inspector clears such a work item and notes the combination | A rule that says the combination does not stand beside a verdict that clears it gives a reader the two answers the issue's *Done when* asks to end | rejected |
| The rule holds under every mode: *Scope* items 3 and 4 carry it into *What the answer writes*, the ladder and `skills/implement/SKILL.md` *3. The SDD file set* | Three more places change beside *Under agentic* | chosen: the crafter's definition binds under every mode, and under `manual` box 2 writes `Implementation` `crafter` on an item the second rung gives no phase |
| The rule changes *Under agentic* alone | Under `manual`, a person's box 2 sends a crafter to an item with no phase. The crafter stops at step 4, and no text tells the orchestrator to draw the frame | rejected |
| Where the sentence of *Scope* item 4 stands in *Orchestrator: when a work item is required*: below the table, or in the second rung's cell | No reader breaks on either place, since each cites the row of *Scope* item 1, and the cases read the section whole | left to the build: no other person, program or later phase breaks on either way |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The routing rule says a crafter never builds without a frame and that the orchestrator draws one itself before the spawn. The crafter stops at its spawn where no frame stands, and the inspector withholds on such a routing. *Scope* items 1 to 8; H1 | `bin/test tests/text tests/behaviour -q`; `bin/test tests/lib/test_routing.py -q`; `bin/test tests/<file> -q` for each test file the phase adds or changes; `uvx ruff check lib/routing.py` and `uvx ruff format --check lib/routing.py`. Each new case shown red against `6157e1c45`, or with the sentence it pins deleted. The issue's first *Done when* item on the real path: the case of S1, reading `skills/implement/orchestration.md` in the tree. Its second item on the real path: the case of S2, reading `agents/inspector.md` step 4 and the row of *Scope* item 1 in the tree. A spawned `agentic:inspector` reads the last release's definition (`frame/design.md` *Grounding*), so no spawn runs the tree's text before the release, and the promise is what step 4 states | b77263063 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1905, `feat/1905-a-late-question-holds-no-agentic-run` | `skills/implement/orchestration.md` *Under agentic*, where #1905's *Done when* asks for text on a question after the opening batch (read from its issue on 2026-12-09; its branch held its `routing.md` alone at `7c3354be8`) | #1864 | this item's change in that subsection is one table row and one bullet, in text only, while #1905 adds a hook's guard beside text in the other files its *Done when* names. This item is likelier to be cleared first, and #1905's rounds, which it spends anyway, take in a change of one row |
| #1862, `fix/1862-a-window-case-acts-before-its-state` | `agents/inspector.md`, where #1862 has the inspector read a case that drives a window and this item changes step 4's paragraph on `Implementation` `crafter` (read from its issue on 2026-12-09; its branch held its `routing.md` alone at `cc265fe0b`) | #1862 | #1862 changes text in two agent definitions, a smaller diff than this item's *Scope* items 1 to 8, so it is likelier to be cleared first. The two changes stand in different paragraphs, and this item's rounds take #1862's merge in |

#1902, #1906 and #1875 change no file this item changes, and none changes a rule this item reads (read from their issues on 2026-12-09). #1902's frame, drawn by the session for a crafter at `043efef44`, holds H1, and the eval case its fixture fixes writes a frame, so the `withheld` reason of *Scope* item 6 reads neither as a departure.

## Operational impact

None: no migration, no variable and no dependency. The version moves at the release in a pull request of its own (`docs/releasing/branch-and-release.md`), so this work item leaves the version alone.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | What did the reading of the frame against the issue propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. The issue's *Done when* asks *Under agentic* to state which of its two answers holds, with its reason, and an inspector one answer: the frame takes the second answer with its reason (*Alternatives considered*, the first two rows) and gives the inspector `withheld`. | the frame at `1843856633d93a6ed418d464364aa02e2593ef4a`, read against #1864's body as `gh issue view 1864` printed it on 2026-12-09 | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
