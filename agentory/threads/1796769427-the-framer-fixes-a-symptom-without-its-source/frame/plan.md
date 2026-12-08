# Implementation Plan: 1796769427-the-framer-fixes-a-symptom-without-its-source

## Technical context

The tree as read at `6b7947e95`.

- `agents/framer.md` *Rules*: the rules every framer spawn reads, a fold's among them (`frame/design.md` G4). The file is held to 88 display columns (G5).
- `skills/implement/framing.md` *Order of work* step 4: the reading step of a first frame, which holds the clause the work rewrites (G2). The steps after it are cited by number across the tree (G3).
- `tests/behaviour/test_a_cited_section_stands_in_its_file.py`: reads step 4's citation of the rule against the rule's bold lead (G6).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1 The rule's body stands in `agents/framer.md` *Rules*, and step 4 of `skills/implement/framing.md` cites it by H1 | A first frame's reader meets the rule in two files; step 4 holds only the citation, so no fact stands twice | chosen: the issue asks for it, and every framer spawn reads `agents/framer.md`, a fold that weighs a fix among them (G4, S10) |
| A2 The rule's body stands in `skills/implement/framing.md` *Rules*, and `agents/framer.md` cites it | A framer spawned for a fold or a routed `regression:` opens `skills/implement/framing.md` only for a phase's row, a search cell or a checklist fact (G4), so a fold that weighs a wait as a fix never reads the rule | rejected |
| A3 A new step 5 of `skills/implement/framing.md` *Order of work*, between the reading and the judging | Steps 5, 6 and 7 move to 6, 7 and 8, and each of the 17 citing lines G3 lists has to move with them; a line the build misses points a framer at the wrong step, and step 4 already asks for a bug's cause | rejected: the structure kept is the numbering of the steps, on the premise G3 checked, that later steps are cited by number |
| A4 The step stands in step 4, in place of its clause on a bug's cause (*Scope* item 2) | Step 4 grows by a sentence in a step that already reads the tree | chosen: what produces a symptom is read from the tree or measured, which is step 4's work, and judging the fix is step 5's |
| A5 Keep step 4's clause on a bug's cause beside the new step | A bug's failure is a symptom, so its cause would be asked for twice in two wordings, and a reader picks between them | rejected (`frame/design.md` `## Removes`) |
| A6 The rule in the issue's wording, with "a frame that chooses one in place of the change of what produces it says there why the work does not make that change" | Beside the sentence that makes the symptom's fix alone a `rejected` row, this reads as a second way out on the framer's own judgment, which is the two-plan reading the issue's rounds found | rejected in that wording: S7 states when a wait, a retry, a longer limit or a rerun is `chosen` in place of the change, which is where S4 holds or the person's answer took the narrowing |
| A7 The framer may keep the work to the symptom itself, where it judges the change of the producer too large | Two framers reading the rule for one issue draw two plans, and a run that builds on a row's default draws a third | rejected: the narrowing is an offer to the person with the frame as written as its default (S8) |
| A8 The rule states once what stands outside the repository (H2), and a later rule that splits on it cites the rule | #1905's rule on the limits that bound a number set from runs has to cite this rule rather than say it in its own words | chosen: one fact in one place, read by #1905 (*Overlap with the release*) |
| A9 This rule and #1905's rule each state what stands outside the repository | The two definitions drift, and a framer meets a host's limit that one rule counts as outside and the other does not | rejected |
| A10 This work also writes #1905's rule on the limits that bound a number set from runs | The rule ships under this issue while #1905's inspector reads #1905's *Done when* against #1905's own diff, which then lacks it | rejected: it is #1905's scope (`frame/design.md` *Scope*, Out) |
| A11 An eval case under `evals/behaviour/framer/` holds the rule on a symptom issue | Each eval run spawns one more framer for one rule, and the issue asks for no eval case | rejected: the orchestrator's one run on the real path in *Phases* holds the behaviour once |
| A12 The rule as a clause of `agents/framer.md` *Replacing a structure is weighed with keeping it* | That rule is about a structure the work keeps or changes. What produces a symptom may be no structure, such as the load a suite's own run makes, so the clause would not reach it | rejected |
| A13 Where the rule stands among `agents/framer.md` *Rules*, its wording past H1 and the results S2 to S10, and whether it carries a `check:` line | Nothing reads the rule's position, every citation reads H1, and the proofer reads the wording against S2 to S10 | left to the build: no other person, no other program and no later phase breaks on either way, since H1 is the one spelling a reader matches |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The framer's rule that names what produces a symptom before a fix is weighed, its step in the framing guide, and the case that pins both. *Scope* items 1, 2 and 3; H1 and H2 | `bin/test $(git grep -l -e framer.md -e framing.md -- tests) tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, with the case's file added where the grep does not list it, and `uvx ruff check` and `uvx ruff format --check` on that file. S1 to S11: the case of *Scope* item 3, which reads `agents/framer.md` and `skills/implement/framing.md` in the tree, each assertion shown red with the sentence it pins deleted. S2 and S3 on the real path: a framer spawned in a scratch clone of the phase's commit, told to read the clone's `agents/framer.md` and `skills/implement/framing.md` in place of its installed copy (`frame/design.md` G7), frames a fixture issue that reports a delay a run of the fixture repository's own produces; its `## Grounding` names that producer, its frame frames the producer's change, and the fix of the delay alone is a `rejected` row. That run spawns an agent, so the orchestrator takes it | 56a2dfbe2 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1905, `feat/1905-a-late-question-holds-no-agentic-run` | Its third *Done when* item asks `skills/implement/framing.md` or `agents/framer.md` for a rule that a frame which sets a number from runs names the limits outside the repository that bound it. That rule meets this item's two files and the fact H2 states. Read from the issue on 2026-12-09; the branch held no frame at `7c3354be8` | #1875 | this item changes text in two files and one case, while #1905 adds a guard on `AskUserQuestion` beside its texts, so this item is likelier to be cleared first. #1905's rounds then read H2 in the tree and its rule cites it (A8), and the integration falls inside rounds #1905 spends anyway |

As read on 2026-12-09, none of the release's other items meets this one. #1906's issue names `agentic pr-wait`. #1902's frame, committed at `4a3c238a0`, changes `evals/scripts/rule_cases.py` and `tests/evals/test_rule_cases.py`. #1864's issue names `skills/implement/orchestration.md` *Under agentic*, `agents/crafter.md` and `agents/inspector.md`. #1862's issue names `agents/proofer.md` and `agents/inspector.md`. The branches of #1906, #1864 and #1862 held no frame then.

## Operational impact

No migration, no environment variable and no dependency. The version moves at the release in a pull request of its own (`docs/releasing/branch-and-release.md`), so this work leaves it alone.

- **Failure direction**: the rule makes a frame larger, since a frame of a symptom whose producer the repository holds frames the producer's change. A wrong use widens a fix the person wanted narrow, and costs a larger build that the person's answer to the narrowing row folds back. The mistake the rule replaces ships a fix of the symptom that leaves its producer, which costs a later issue and, for a wait, time on every run.
- **Prompt budget**: at most one row of `frame/questions.md` that `a person` answers per frame of a symptom, the narrowing row of `frame/design.md` S8. Where `Automation` does not read `no`, it holds no run, and `agentic pr-body` quotes it for the person to overturn. Where it reads `no`, the orchestrator may put it to the person (`skills/implement/SKILL.md` *3. The SDD file set*).
- **Platforms not tested**: none. The change is text and a case that reads text, and the case runs wherever the suite runs.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | What did the reading of the frame against the issue propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. The frame places the rule and its step where the issue's *What to do* asks, and where it leaves the issue's wording (A6, A7) it narrows a second way out the issue's own rounds named. | the frame at `9f9b9a5d0`, read against #1875's body as `gh issue view 1875` printed it on 2026-12-09 | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-09 | Which prefix the pull request's title takes: `fix:`. The framer's texts let a frame fix a symptom whose producer it never named, as the issue's frames did; the work adds the rule that names the producer first and points `skills/implement/framing.md` step 4 at it. | `git diff --stat 6b7947e95 HEAD` outside the records: `agents/framer.md`, `skills/implement/framing.md`, `tests/text/test_a_fix_of_a_symptom_names_its_producer.py`; `changelog.md` | `skills/commit-pr-convention/SKILL.md` *Commit messages*, the prefix table |
