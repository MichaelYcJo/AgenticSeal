# Design: 1796769428-a-crafter-on-an-issue-as-frame-has-no-answer

## Grounding

The tree as read at `6157e1c45`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/orchestration.md` *Under agentic* | The subsection the issue's *Done when* names. Its table under **Three combinations do not stand** holds the row `crafter` building with no frame, and its **Planning** bullet writes no row where the item needs no frame. *Scope* items 1 and 2 change both. |
| `agents/crafter.md` *Job* and *Order of work* | The crafter writes a phase's Status cell and its phase record, and builds and verifies to the phase's *Delivers* and *Verified by* cells. The `chosen` row of `plan.md` *Alternatives considered* stands on this premise. Step 4 is where *Scope* item 5 puts the stop. |
| `agents/inspector.md` step 4 | Where `Implementation` reads `crafter`, the inspector withholds on a phase whose Status cell holds a commit and that has no record. It reads nothing where no plan stands. *Scope* item 6 adds the reading the issue asks for. |
| `skills/implement/SKILL.md` *3. The SDD file set* | The phase's Status cell is the trace that the build happened, and the phase record never holds the commit. The second `rejected` row of *Alternatives considered* fails on this. The `frame/plan.md` row's *When* cell gives the second rung a plan with no phases, which *Scope* item 4 qualifies. |
| `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show*, the paragraph opening **On the ladder's second rung** | It gives the second rung's work item a `frame/plan.md` of its title line and *Judgments of the run* alone, which an item a crafter builds does not hold. *Scope* item 4. |
| `skills/implement/orchestration.md` *Orchestrator: when a work item is required* | The second rung writes the closing memo and a plan holding its title and *Judgments of the run* alone, so an item on it has no phase for a crafter. *Scope* item 4. |
| `skills/implement/orchestration.md` *What the answer writes* | Under `complete` and `manual` the `Planning` row is `framer` where the first rung calls for a frame and absent otherwise, while box 2 of the routing question can still write `Implementation` `crafter`. *Scope* item 3. |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **The party that draws a contract is not the party that executes it** | A frame the session draws and a crafter builds keeps the drawer and the builder apart, so the `chosen` row breaks no policy. |
| `docs/running/the-run.md` *The handoff*, the paragraph opening **While an agent runs** | The orchestrator reads a running agent's progress from `frame/plan.md`'s Status column. A crafter with no plan leaves it nothing to read there. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A mechanism stays only while what it caught outweighs its cost. The rows that weigh a script arm and a hook against the crafter's stop stand on it. |

- **executed**: over the 137 tags `git tag -l 'v0.*'` lists, 612 routing files were read, and 70 distinct work item directories among them read `| Implementation | crafter |`. A loop of `git ls-tree` and `git cat-file -e <tag>:<dir>/frame/plan.md` printed no directory that lacked `frame/plan.md` at a tag where its `routing.md` stood. No released record of this repository shows a crafter that built with no plan, so no older record withholds under *Scope* item 6.
- **executed**: `git show 95d9ea578:agentory/threads/1796702507-current-branch-reads-the-full-ref/routing.md` reads `Planning` `the session` and `Implementation` `crafter`, and at the same commit that item's `frame/design.md` and `frame/plan.md` stand, the plan with one phase whose Status cell reads `50f4e29f1`. On 2026-12-09, `git show` of `agentory/threads/1796769426-the-cleared-case-leaves-a-status-cell-empty/routing.md` on #1902's branch read the same two rows, and `git ls-tree` listed that item's `frame/design.md`, `frame/plan.md` and `frame/questions.md` beside it, the plan with one phase row. The read names no commit, because a commit of #1902's branch opens in no clone once the branch is squashed. The practice the `chosen` row states is this repository's own for small items.
- **executed**: `gh issue view <N> --repo MichaelYcJo/owlery` for 963, 964 and 969 printed three `test:` issues. That Owlery routed them as Planning `the session`, Implementation `crafter` and Review `straight to the PR` with no frame, and that each inspector noted the combination and did not withhold, is #1864's account. No command here read Owlery's records, so the account stays `unverified`, and the repository owner answers it from Owlery's tree. No *Scope* edge stands on it beyond the issue's request.
- **read**: `skills/code-review/scripts/run_path.py`'s docstring. `agentic path` places a phase at the commit its Status cell names, and a phase with no such commit stays right after the step before it.
- **read**: this repository's `CLAUDE.md` says an agent spawned here receives the installed plugin's copy, the last release's. A spawned `agentic:crafter` or `agentic:inspector` reads the definitions as they stood at the last release, so the cases that read the files in the tree are the runs on the real path, as `plan.md` *Phases* states.
- **executed**: `git grep -n -F` at `6157e1c45`, outside `agentory/threads`, for `combinations do not stand`, `needs no frame`, `A framer and nothing more`, `left no record`, `fills its Status cell`, `framed the work itself`, `disagree. A`, `Status cell is the trace` and `build happened`. Each line it printed in the rule texts is named by a *Scope* item, except `skills/implement/SKILL.md` *3. The SDD file set*'s sentence that the Status cell is the trace that the build happened, which holds as it stands. The other lines it printed, in `skills/verify/scripts/gate_compare.py`, `tests/behaviour/test_the_inspector_inspects.py` and `tests/behaviour/test_release_hygiene.py`, use the words for other facts. A case of `tests/behaviour/test_waiver_decided_at_start.py` pins the **Planning** bullet's phrase `counting a document kept in two languages as one document`, which *Scope* item 2 keeps. This search is a sample, as `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words* says.
- **executed**: each scaffold under `evals/behaviour/` that declares `| Implementation | crafter |` writes `frame/design.md` and `frame/plan.md` (`git grep -l`, then `grep -c` on each), so *Scope* item 6 changes no expected verdict of an eval case.
- **executed**: `git grep` for a size limit over `agents/*.md` and `skills/implement/*.md` found none in `tests/text`, `tests/behaviour` or `tests/skills/test_payload_meter.py`. The `Document token ceiling` key of `agentory/config.json` is read by `skills/settle/scripts/fold_check.py` over the policy root alone, which this work does not change.

## Scope

In:

1. `skills/implement/orchestration.md` *Under agentic*, the row `crafter` building with no frame of the table under **Three combinations do not stand**. The row gives the answer of S1, with the reason the first `chosen` row of `plan.md` *Alternatives considered* gives, and cites the inspector's answer of S2 in `agents/inspector.md` step 4. It says that an issue standing as the frame is no frame, and that the session draws the frame unless the **Planning** bullet calls for a framer.
2. The same subsection's **Planning** bullet. No row is written only where the session builds an item that needs no frame. An item that `Implementation` `crafter` builds takes `framer` or `the session` by the bullet's own criterion (S3).
3. `skills/implement/orchestration.md` *What the answer writes*, the paragraph opening **The declaration has one more row, and nobody is asked about it**. Under `complete` and `manual`, where no rung calls for a frame and `Implementation` reads `crafter`, the row is written as the **Planning** bullet of *Under agentic* gives it, citing the row of *Scope* item 1 (S4).
4. `skills/implement/orchestration.md` *Orchestrator: when a work item is required*, and the *When* cell of the `frame/plan.md` row of `skills/implement/SKILL.md` *3. The SDD file set*. Each says, by citing the row of *Scope* item 1, that an item a crafter builds writes `frame/design.md` and `frame/plan.md` before implementing, whatever its rung (S4). The paragraph of `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* opening **On the ladder's second rung** gives its plan of a title line and *Judgments of the run* alone only to an item no crafter builds (S4).
5. `agents/crafter.md` *Order of work* step 4. A crafter whose work item does not hold H1 stops before building and hands back that the work item holds no frame, whatever `routing.md`'s `Planning` row reads (S5).
6. `agents/inspector.md` step 4, the paragraph opening `Where routing.md's Implementation row reads crafter`. Where the row reads `crafter` and the work item does not hold H1, that is a `withheld` reason naming the `Implementation` row and the file H1 misses (S2, S6).
7. `lib/routing.py`, the docstring passage that reads the `Implementation` and `Planning` rows as optional. Its example of one optional row answered and one absent, a session that framed the work itself and spawned `crafter`, goes, as `## Removes` names. Its sentence on who reads `Implementation` names the reading of *Scope* item 6 beside the one it names now.
8. The cases that pin *Scope* items 1 to 6, each shown red as contract rule 15 states.

Out:

- The `Implementation` criterion of *What the answer writes*. Owlery chose a crafter to keep slowed red and green runs out of the orchestrator's context, which is no diff size. The issue asks about the frame, and the criterion is a question for an issue of its own.
- The mark of a frame the session draws. #1886's frame, at the commit *Grounding* reads it, says `Framed <date> by the orchestrator`, while `skills/implement/SKILL.md` *3. The SDD file set* gives `the session` for `<who>`. The frame arm of `skills/code-review/scripts/chain_check.py` reads the mark only under `Planning` `framer`, so no reader breaks on either spelling.
- A script arm or a hook that refuses the combination. `plan.md` *Alternatives considered* weighs both.
- The repair the orchestrator makes after a `withheld` verdict of *Scope* item 6. No text states a repair for each `withheld` reason, and *Scope* item 5 stops the case before a build.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the rule has one answer | Given an item whose issue names the case, the cause and the fix, and an orchestrator that hands it to a crafter, when it reads *Under agentic*, then the table's row says the combination does not stand, gives the reason, and says the orchestrator draws the frame of H1 itself before the spawn, with `Planning` `the session` | a case reading `skills/implement/orchestration.md` in the tree, shown red at `6157e1c45` |
| S2 the inspector has one answer | Given a `routing.md` whose `Implementation` row reads `crafter` and a work item that does not hold H1, the Owlery case among them, when the inspector reads step 4, then step 4 gives a `withheld` reason naming the `Implementation` row, and the row of *Scope* item 1 cites that step | a case reading `agents/inspector.md` and `skills/implement/orchestration.md` in the tree, shown red at `6157e1c45` |
| S3 no Planning row only for the session's own build | Given an item that needs no frame, when the orchestrator writes `Planning` under `agentic`, then it writes no row only where the session builds the item | a case reading the **Planning** bullet in the tree, shown red at `6157e1c45` |
| S4 a lower rung, under every mode | Given an item no rung frames, with `Implementation` `crafter`, under `agentic`, `complete` or `manual`, when the orchestrator reads *What the answer writes*, the ladder and `skills/implement/SKILL.md` *3. The SDD file set*, then each says the item is framed before the build, citing the row of *Scope* item 1, and `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* gives the second rung's plan without phases only to an item no crafter builds | a case reading the ladder's section in the tree, shown red at `6157e1c45`; the round's reading of the other places this row names |
| S5 the crafter stops at the spawn | Given a crafter spawned on a work item that does not hold H1, whatever its `Planning` row reads, when it reaches step 4, then it builds nothing and hands back that the work item holds no frame | a case reading `agents/crafter.md` in the tree, shown red at `6157e1c45` |
| S6 a framed item is unchanged | Given `Implementation` `crafter` and a work item that holds H1, framed by the session, as *Grounding* reads #1886's and #1902's, or by a framer, when the crafter and the inspector read their steps, then neither stops nor withholds on the frame | the eval scaffolds and released records of *Grounding*, which all hold H1; the round's reading of step 4 of each definition |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | A work item holds a frame for a crafter where its `frame/design.md` stands and its `frame/plan.md` stands with a `## Phases` table holding at least one phase row. A crafter's phase spawn also needs the row of the phase it names. An issue, a spawn prompt or a phase record stands in for neither file. | the crafter at step 4 (*Scope* item 5); the inspector at step 4 (*Scope* item 6); the orchestrator through the row of *Scope* item 1 |

## Rule changes

- nothing
  why: the rules this work changes stand in `skills/implement/orchestration.md`, `skills/implement/SKILL.md`, `agents/crafter.md` and `agents/inspector.md`, outside the policy root `docs/`. No document of `docs/` states them, and `docs/method/iadd.md` *What IADD is*, where the crafter builds each phase against the frame, holds as it stands.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The stop that holds only where `routing.md` declares a framer, and the sentence that a missing `frame/design.md` is not evidence about the rung | `agents/crafter.md` *Order of work*, step 4 | replaced by the stop on H1 of *Scope* item 5, which holds whatever the `Planning` row and the rung read. A work item with no `frame/design.md` does not hold H1, so the new stop catches every item the old one caught. What the old stop caught: `git log --all -G'directory disagree' -- agentory` (executed) printed no commit whose records hold its hand-back, though a stop writes no record of its own, so a catch could also have gone unrecorded. What it cost: one step of `agents/crafter.md`, read on each crafter spawn, which the new stop takes over |
| The example that a session framed the work itself and spawned `crafter` with one optional row absent | `lib/routing.py#parse` | that state is the combination the row of *Scope* item 1 says does not stand; *Scope* item 7 |
| The clause that no row is written where the item needs no frame, as read for an item a crafter builds | `skills/implement/orchestration.md` *Under agentic*, the **Planning** bullet | narrowed by *Scope* item 2 to the session's own build |

The inspector's `withheld` reason of *Scope* item 6 takes no reason of step 4 away. The reason beside it, on a phase whose Status cell holds a commit and that has no record, reads a phase that was framed and built, which H1 does not read, so it stays.

Framed 2026-12-09 by framer, before the build.
