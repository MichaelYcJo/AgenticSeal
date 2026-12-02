# Implementation Plan: a fold resumes or spawns the framer (#1786)

## Technical context

The tree as read at `bf9f3d7e3`.

The work rewrites text the orchestrator and the framer read, and one docstring: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* (G1 of `frame/design.md`), `skills/implement/fold-and-reframe.md` (G2), `agents/framer.md` *Rules* (G3), `tests/text/test_the_rules_have_one_owner.py` (G9), and adds a row to `agentory/follow-up.md` *Schedulable items with nowhere else to go* (H1). The readings the decision stands on are G4 to G8. The checks the files meet are G11.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. Every fold is a fresh framer spawn, with the decisions, the frame's last commit and `skills/implement/fold-and-reframe.md` named | A fold needs the framer's reading of the tree outside the frame, which a fresh spawn does not hold; it reads the coordinates again, or names the missing fact as a gap of the frame | chosen: at every fold read, a resumed framer carried 215,906 tokens or more into each call and wrote 197,859 or more to the cache again at the fold's first call (G5), while the one fresh fold began at the spawn's floor of 45,460 and ended at 106,382 (G6). The fold reads the three frame files whole either way (G2), so a resume keeps nothing a fold reads that a fresh spawn lacks, and a fresh framer cannot answer from memory, which two of #1751's seven folds did (G8). The failure scenario costs a read and leaves a record, where the resume's cost is silent |
| D2. Keep the structure: resume the framer while its session exists, as now | Each fold pays the framing's whole context at every call, after each build phase writes it to the cache again (G5), and grows the next fold's base. A resumed framer reads its own frame from memory and skipped the whole read twice in #1751's run (G8) | rejected: the premise that keeps the resume is that the framer's session holds what a fold needs and the frame does not. Checked: every fold reads the frame whole (G2); the decisions folded in #1751 cite frame rows and round records, and each fold commit changes 1 to 17 lines of a frame file (G8). The framer's hand-backs, which could show an answer resting on neither, are not on this machine (G8), and the rule does not turn on them: an answer that rested on the framer's memory is a fact the frame does not hold, which a fresh framer names as a gap where a resumed one hides it |
| D3. Resume below a bound, as a fix pass does | The bound needs an `agentic cost --segments` run before each fold and a number. #945's method for the fix pass, the largest context a fresh party reached (G4), gives 106,382 from the one fresh fold read (G6), below the last framing call of every framer read, 210,333 to 364,317 (G5) and #1751's 245,044, so the bound would choose a fresh spawn at every fold read, at the cost of a command per fold | rejected: the fix pass's premise, that the implementer's context holds the files it wrote and the tests it ran (G4), has no counterpart in a fold, which reads the frame whole by rule. A bound that never chooses the resume is the rule of D1 with a command added |
| D4. Resume for small folds and spawn for large ones, judged by the orchestrator | The orchestrator cannot see a fold's size before the framer reads the decision's coordinates; the resumed folds read ran 3 to 22 calls with no sign beforehand (G5) | rejected: the judgment has no reading to stand on, and at every size read the resumed fold's first call already carried more than the fresh fold's last (G5, G6) |
| D5. The reading at the spawn stays a message to the framer that framed | The framer answers proposals on the frame it has just written from memory | chosen: the issue asks about folds; the reading comes once per work item, straight after the framing, while the cache still holds the framing's context (G7), so it pays no rewrite of the cache and never grows across a run. `agents/framer.md` *An orchestrator's reading of the frame is answered in one exchange* stands as it is |
| D6. The choice is carried by a line `agentic cost` prints over a framer's transcript | A line that reads a bound has no bound to read under D1, and the transcript of a fresh fold is a segment of its own, which `agentic cost` already reads (G6) | rejected: it adds a printed line nothing acts on |
| D7. The choice is carried by a check that reads the fold rows of *Judgments of the run* | A fold row does not say whether the framer was resumed, so the check needs a new field in the row, which `skills/core/SKILL.md` *The rule a mechanism is kept against* weighs as a mark that has caught nothing; the transcript that would show a resume lies outside the tree | rejected: a script cannot read the fact exactly, and the sentence of *Scope* item 1 is what the orchestrator reads at the fold |
| D8. A fold spawns on a smaller model, such as Sonnet, for a fold of a few sentences | A fold judges what the work should be: it rejects decisions with grounds and rewrites a handover that departs from the issue, as #1751's fold after phase 4 rewrote H3 (G8). No reading of a smaller model's folds exists, so a miss shows only in a later round | rejected: no rule of the tree names a model for a party except `agents/inspector.md`, and a party's model is chosen for a run where the owner chooses one, as this work item's `routing.md` *Why this way* shows; a fixed model for every fold would override that choice. A fold spawn runs on the model the framer runs on in that run |
| D9. A separate agent type for folds | Adds a definition, its preload and its rules, and undoes the owner's decision that no frame-reviewer agent is added, for nothing a fresh instance of the framer does not give (the owner's second comment on the issue) | rejected |
| D10. Where in *Orchestrator: the order inside a ticket* the rule of *Scope* item 1 stands: in the paragraph G1 names or in a paragraph of its own beside it | | left to the build: the citations of the rule name the section, and `docs/running/the-run.md` cites the paragraph by opening words *Scope* item 1 keeps, so no reader breaks on either place |
| D11. A further place outside the policy root that states a fold may resume the framer, past the five G9's search printed | | left to the build: the search is a sample (contract rule 12); the proofer and the orchestrator read what the build took in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 5 and H1, with the work item's `changelog.md` | The pytest suite, by `bin/test <file> -q` over each test file that reads a file the phase changes, `tests/text/test_the_rules_have_one_owner.py` and the checks of G11 among them. The search of G9 run from the top level, `git grep --no-color --no-line-number -e "resumes the work item's framer" -e "spawned or resumed" -e "resumes you, or spawns you" -e "framer is resumed or spawned" -- skills agents tests docs templates evals README.md README.ko.md CONTRIBUTING.md`, prints no line and exits 1. On the real path: for the first *Done when* item, a case reading `skills/implement/orchestration.md` in the tree holds row A1, and cases reading `skills/implement/fold-and-reframe.md` and `agents/framer.md` in the tree hold row A2; for the second, the round reads `agentory/follow-up.md` in the tree for H1's row (A3), since a case pinned to the row would fail when the owner answers it. Row A4, the fold itself, spawns an agent, so the orchestrator takes it at its next fold on the changed tree, and H1's row reads the first run that folds three times or more | |

## Overlap with the release

Read on 2026-12-02: the spawn names #1787 and #1792 as the release's other work items, neither branched nor framed. The orchestrator has ordered the three one after another, each merged into the release branch before the next is framed, with this work item first. This work item carries no version move: the version moves at the end of the release in a pull request of its own.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1787 | `agentory/follow-up.md` *Schedulable items with nowhere else to go*: this work adds H1's row, and #1787's issue weighs the rows that ask the owner for the closing read's catches and its share of a crafter's tool results, so it may change or remove a row of the same table | #1786 | This work's diff is the smaller and adds one row at the table's end; #1787 is framed after it merges and reads the table as it then stands, so the integration costs no round |

#1792 changes the cases of `tests/skills/test_chain_check.py` and meets no file or rule this work changes.

## Operational impact

None for a deployer: no migration, environment variable, dependency or compatibility break. The change rewrites orchestration text and one docstring and adds a row to `agentory/follow-up.md`. It changes no gate, check, hook or CI step, so it has no failure direction and no platform to test, and it puts no question in front of a person. What it removes is `frame/design.md` `## Removes`. An orchestrator that runs the installed plugin of an earlier release keeps resuming the framer until it installs the release that carries this rule.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
