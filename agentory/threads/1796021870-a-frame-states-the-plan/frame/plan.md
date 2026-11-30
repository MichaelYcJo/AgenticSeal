# Implementation Plan: a frame states the plan and leaves the code to the build (#1702)

## Technical context

The tree as read at `4eaa7d1e2`.

The work is text that agents read, and cases that hold its citations. It builds on these files:

- `agents/framer.md`, whose *Rules* hold what a framer writes and whose *Job* already has a phase's Delivers cell cite the design's *Scope* items by number.
- `templates/records/sdd-design.md` and `templates/records/sdd-plan.md`, which every frame begins from.
- `skills/implement/orchestration.md` *The frame is read against the issue at the spawn*, which already has the orchestrator look for what would grow the review load, and send each reading as a proposal.
- `agents/inspector.md`, whose step on the parties against each other names a disagreement as a `withheld` reason, and whose *Never* bars re-judging the design.
- `skills/implement/fold-and-reframe.md`, the fold for a unit a fix needs.

Constraints: the headings, table headers and mark that design *Data & interfaces* names stay as they read. A file every spawn preloads carries no check line (`skills/settle/rule-changes.md` *A rule has one shape*), so the cases of design *Scope* item 8 find the new sentences by their own words.

Failure scenario of the chosen approach, six months on: a work item of several phases whose later phase calls a function the earlier phase wrote. The frame no longer names that function, so the later phase learns its name and arguments from the earlier phase's record, `trail/phases/phase-N.md`, and from the tree. A crafter that leaves the name out of that record costs the next phase a read of the diff. That is cheaper than a frame sentence the build proves wrong, which costs a finding, a fix pass and a fold.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The guide's home is one rule of `agents/framer.md`; the templates apply it section by section and the orchestrator's step cites it | the orchestrator opens the framer's definition for one rule at the read | chosen: every framer spawn preloads the file, and the issue's *Done when* names it. The cost falls once per work item, at a step that already reads the frame |
| The home is `skills/implement/SKILL.md` *3. The SDD file set* | every builder opens that file and pays for a rule only a frame's writer acts on | rejected, by design G1 |
| The home is a new file under `skills/implement/`, opened by the framer and the orchestrator | a first frame opens one more file at every spawn, for a rule every spawn needs | rejected, by design G1 |
| Keep *Data & interfaces*, narrowed to the formats that cross a boundary | a framer reads the old heading as an invitation to the code's interfaces | chosen. The premise that keeps it, checked: work items have such formats (design F5), and `skills/implement/fix-pass.md` reads the heading (design G7) |
| Replace *Data & interfaces*: rename it, or remove it and put boundary formats in *Scope* | a rename leaves the fix pass's stop and the fold citing a heading that earlier designs do not have; a removal leaves a field a check reads with no place of its own | rejected |
| A coordinate is the file, the heading where a document has one, and a unit of code only in `## Removes` | a claim about one function of a long file sends its reader to search the file | chosen: a `## Removes` row is confirmed gone by the inspector, which a file alone cannot show, and every other claim is found by opening the file |
| A coordinate is the file alone, `## Removes` among them | the inspector cannot confirm a removed unit from its file's name | rejected |
| The unit fold keeps the unit's name and states an interface only where the unit crosses a boundary | a fix pass builds the unit with arguments the framer would not have chosen | chosen: the fix pass's stop decides by name (design G7), and the round after reads the unit as it reads any fix |
| Leave the unit fold as it reads | *Data & interfaces* then means the code's interface in a fold and a boundary's format in a first frame | rejected |
| Drop the unit's name from the fold | the fix pass that follows finds no name in the frame and stops again | rejected |
| The orchestrator's existing read looks for the two things, in its one exchange | a read that finds neither still costs its reading | chosen: the step already reads the whole frame, before any build is spent |
| A proofer axis for a repeated fact or code detail in the frame | the finding arrives after the build, where each frame sentence costs a fix pass and a fold | rejected: the issue places the first reader where a frame costs least to change |
| A script or an eval case that reads a frame for either | it reports two wordings of one fact as different facts, or passes them | rejected, by design G2 |
| The inspector's case stands with its acts, and *Never* stays | an inspector reads the case as leave to judge a frame's length | chosen: the case names disagreement alone, and *Never* stands beside it |
| State the one-place rule in `docs/layout/the-record-layout.md` too | the settle and the framer's rule then state one fact in two files | rejected: design G3 already holds the rule between records, and this work's rule cites nothing of it a reader needs restated |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 8, built after the release branch is merged into this branch | each case of *Scope* item 8 red with the sentence it holds deleted, and green with it; `bin/test tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *What a contribution is asked for* names, which hold the test files of design F4; `bin/test tests/skills/test_chain_check.py -q`, which reads the design template; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed; *Command P1* below prints nothing | `0c0304d53` |

The repository has one suite that owns a file of the phase's set, `tests/` under `bin/test`. The eval harness under `evals/` owns none.

*Command P1*, run from the repository's top level. Its patterns are the two placeholders design `## Removes` names, over the whole tree, and it keeps no line.

```
git grep -n -F -e "by the code's coordinates" -e 'by file:line' -- . ':!agentory/threads/1796021870-a-frame-states-the-plan'
```

## Overlap with the release

The spawn names two other work items of the release, #1672 and #1682. #1672's build was read at `488c28b29` and #1682's frame at `39de55216`, both on 2026-11-30. Both meet this work in a file, and neither in a section.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1672 | `skills/implement/orchestration.md`: #1672 changes *What the answer writes*, and this work changes *The frame is read against the issue at the spawn* | #1672 | the owner's order of 2026-11-30, in the issue body. The two sections share no sentence |
| #1682 | `skills/implement/orchestration.md`: #1682 changes *What the answer writes* and *Under agentic*; and `tests/behaviour/test_waiver_decided_at_start.py`, where #1682 adds a case and design *Scope* item 8 may add one beside the case of the frame's reading | #1682 | the owner's order of 2026-11-30. This work is the smaller diff of text, and built last it writes its sentences over the file as both leave it |

Neither item's frame is rewritten to the guide (design *Scope*, Out).

## Operational impact

None for a deployer: no migration, variable, dependency or compatibility break. This pull request carries no version move.

A framer spawned from the installed plugin reads the installed release's definition, so the guide binds framers only from the release that carries this work. This work item's own frame and build run under the definition before it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-30 | Which model the framer of this work item runs on: Fable, not the session's model. | The owner said on 2026-11-30 that #1702 matters enough for Fable, since it rewrites the guide every later framer reads; a framer spawned on the session's model had begun and was stopped before it committed, and its uncommitted frame file was removed. | `docs/running/the-agent-set.md` *What a spawn costs* |
| 2026-11-30 | Which prefix the pull request's title takes: `fix:`. | A frame was meant to state the plan and came to hold a guide to the code, so the work corrects what the framer writes; it adds no behaviour a run did not have. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
