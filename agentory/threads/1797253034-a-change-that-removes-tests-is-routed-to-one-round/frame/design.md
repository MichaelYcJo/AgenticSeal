# Design: a change that removes tests is routed to one round (#1969)

## Grounding

The tree as read at `b16c39a2f`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/orchestration.md` *Under agentic*, the **Review** bullet | A change that removes, moves or narrows an existing test keeps the default of three finding rounds and never goes `straight to the PR`, and *Why this way* says which route the item takes. That class is the trigger of *Scope* item 1, and the default of three is what the raise gives |
| `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it** | An item given one review takes the default of three "where its diff turns out" to remove, move or narrow a test, and each raise is a row of `frame/plan.md` *Judgments of the run* where a plan stands. It names no moment before the first round. *Scope* item 1 adds that moment here, beside the sentence that stays |
| `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* | The orchestrator reads a framer's frame before the first crafter spawn, or before its own first edit of the build, and so before any round. Its list of what it looks for names neither the route nor `## Removes`. *Scope* item 2 |
| `skills/implement/orchestration.md` *Orchestrator: how the work is routed*, the paragraph opening **The orchestrator writes the answer down before the first edit** | `routing.md` and its *Why this way* are written before the frame exists, so the route's number of rounds is a prediction at that time. `frame/plan.md` *Alternatives considered* keeps that structure and adds the reading once the frame stands |
| `docs/running/the-run.md` *The run*, the paragraph opening **The orchestrator ends the rounds when they stop paying**, with the `change` of it in `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/design.md` `## Rule changes` | The policy in force says an item routed for one review has its first finding round as the point where the orchestrator weighs ending the rounds, and that the **Review** bullet says which items those are. This work keeps that sentence true, so `## Rule changes` holds the no-change block |
| `skills/implement/SKILL.md` *Document layout* | `docs/` is the policy root. This work's subject is the text of a skill, which changes in the diff, and no policy document states the raise (G8) |
| `agents/inspector.md` step 4, the sentences that read the `Review` and `Implementation` rows of `routing.md` against the diff | The inspector reads the route against the diff by the paragraph opening **A route is raised when the work outgrows it**, and withholds where the route no longer fits. It stays the reader of a removal the frame did not name, and finds the paragraph by its opening words (H2) |
| `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes** | The work adds a rule, so `## Removes` names what goes or says why nothing can go |

**G1. What produced the one-round route on owlery#1133 (executed).** Read on 2026-12-14 from the records of owlery#1133's IADD run, in `<owlery-run>`, the measuring machine's clone of Owlery that #1940's run used, on its branch whose name holds `1133`, under `agentory/threads/1797206976-a-random-branch-name-is-never-replaced-from-the-first-commit/`. Commands: `git -C <owlery-run> log --format='%h %ad %s' --date=iso <that branch>`, and `git -C <owlery-run> show <commit>:<record>` for `routing.md`, `frame/design.md`, `frame/plan.md` and `inspection.md`.

- The orchestrator committed `routing.md` at 09:09 that day. Its *Why this way* gave one review because the change "removes, moves or narrows no existing test as expected".
- The framer's frame, committed at 09:19, held two `## Removes` rows: a case of `apps/desktop/test/daemon-reads-branches.test.ts` that goes, and an assertion of `apps/desktop/test/work-item-form.test.ts` that moves.
- The orchestrator's reading of the frame against the issue, committed at 09:20, proposed nothing and raised no route.
- Round 1's record was committed at 11:06, and the rounds ended there.
- The inspection committed at 11:22 withheld, and its reason (1) names the route: the diff removes and moves existing tests, as `## Removes` names them, and no row of *Judgments of the run* raises the route.
- The repair raised the route by a row of *Judgments of the run*, and a second round, a second broad run and a second inspection followed. #1940's reading counts the same cost (https://github.com/MichaelYcJo/AgenticSeal/issues/1940#issuecomment-7693329039, read with `gh api` on 2026-12-14).

**G2. Where the producer stands (read).** The fact the route needed stood in `frame/design.md` `## Removes` before the build. No text of the plugin has the orchestrator hold that section against the route between the frame and the first round. The route is written before the frame (the clause on **The orchestrator writes the answer down before the first edit**). The raise reads "where its diff turns out", which names no step. The reading at the spawn names no route. Under one review the first finding round is where the rounds may end (`docs/running/the-run.md` *The run*). So the producer is the plugin's own text in `skills/implement/orchestration.md`, in the repository, and it is what the issue asks to change: its title asks that "the route reads the frame's Removes section before the first round".

**G3. No script can read the number of rounds a route gives (read).** `lib/routing.py` reads two answers of the `Review` row, `through the review chain` and `straight to the PR`. One review and the default of three are both `through the review chain`, and *Why this way* says which in prose. A third answer was weighed and rejected by #1929 (`agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md` *Alternatives considered*, the row "A third answer of the `Review` row names the one review"), and that decision is not argued again here.

**G4. How often `## Removes` holds a row, and how often a row names a test (executed).** For each `agentory/threads/*/frame/design.md` at `b16c39a2f`, the table rows under `## Removes` were listed, leaving out the header and a row whose first cell reads `nothing`, and then those whose text holds `tests/`:
`awk '/^## /{f=($0=="## Removes")} f' "$d" | grep '^| ' | grep -v -e '^| Removes |' -e '^| nothing |'`, then `grep -c 'tests/'` on what it printed, for each design `$d`.
Of 16 earlier work items, 8 hold rows that name a removal. 5 of those hold a row naming a `tests/` path, and 3 hold rows that name none, such as a rule sentence or a copy. Three frames write a removal of nothing as a table row whose first cell reads `nothing` in place of the no-change block. A match on `tests/` is a reading of words, so which rows remove a test is a sample, and the orchestrator's reading of each row decides it.

**G5. The names other texts find the changed places by (executed).** `git grep -n -i -e 'outgrows' -e 'default of three' -e 'route is raised' -e 'removes, moves or narrows' -- . ':!agentory/threads'` at `b16c39a2f`, and `git grep -n 'The frame is read against the issue at the spawn' -- tests`. `agents/inspector.md` step 4 and `tests/behaviour/test_the_inspector_inspects.py` cite the paragraph by its opening **A route is raised when the work outgrows it**, and `tests/behaviour/test_waiver_decided_at_start.py` finds it by those words. Cases of `tests/behaviour/test_waiver_decided_at_start.py`, `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py`, `tests/text/test_a_language_section_of_writing_style_opens_alone.py` and `tests/text/test_the_rules_have_one_owner.py` find *The frame is read against the issue at the spawn* by its heading. H2 keeps both.

**G6. Other places that state or cite what the work changes (executed, the searches of G5).** Each holds as it stands:

- The **Review** bullet states the class and has *Why this way* say the route; the work adds no criterion to it.
- Step 2 of *Orchestrator: the order inside a ticket* says a fix is the build's "unless the route is raised", citing where raises stand.
- `skills/code-review/SKILL.md` *Probes and regression tests* reads a diff that removes, moves or narrows a test for the seams a round breaks, which is another fact.
- `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words*, the item **A test the work removes, moves or narrows.**, makes each such test a `## Removes` row whose last cell names the case that holds its behaviour. That is the row this work reads.
- The cases pinning the bullet and the paragraph assert words that *Scope* item 1 keeps.

**G7. The settle reads the rows by their `Judged against` cell (read).** `skills/settle/scripts/settle.py`, its docstring: every row of each released plan's *Judgments of the run* is listed, grouped by its `Judged against` cell, with its work item's round count. H1 gives the new row that cell.

**G8. No policy document states the raise (executed).** The search of G5 printed no file under `docs/`. `docs/method/iadd.md` and `docs/running/the-run.md` cite *Under agentic* and state no raise (read).

**G9. What the checks of the whole tree hold the commit to (read).** `tests/behaviour/test_docs_line_wrap.py` holds `skills/implement/orchestration.md` to 88 display columns (`LIMIT`). `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a passage of one document standing in a second. `Document token ceiling` of `agentory/config.json` binds only documents of the policy root (`templates/setup/config.md`, the key's row), so the size of `skills/implement/orchestration.md`, 81,547 bytes (`wc -c`, executed), meets no limit.

**G10. A frame the orchestrator draws has no reading at the spawn (read).** *The frame is read against the issue at the spawn* opens "Wherever a framer drew the frame". Under `Planning` `the session` the orchestrator draws the frame and builds, so *Scope* item 1 states the moment for both kinds of frame.

**G11. Nothing in the tree starts an orchestrator (executed).** `ls evals/behaviour` at `b16c39a2f` lists `crafter`, `framer`, `inspector` and `proofer`. A run in which an orchestrator follows the new sentence is a run under a release that carries this work (`frame/plan.md` *Phases*).

## Scope

In scope, numbered for `frame/plan.md` *Phases*:

1. **The route is read against `## Removes` before the first round.** `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it**, gains the reading. The paragraph's sentence on a diff that turns out to remove, move or narrow a test stays.
   - **Which items.** The reading binds an item whose *Why this way* gives it fewer rounds than the default of three: one review, or `straight to the PR`.
   - **What is read.** The orchestrator reads `frame/design.md` `## Removes` as it stands.
   - **When.** For a framer's frame, at the reading of *The frame is read against the issue at the spawn*. For a frame the orchestrator drew itself, before its own first edit of the build. In both cases this is before the first round.
   - **When again.** A decision may rewrite `## Removes` in place, as the paragraph opening **A decision made after the frame is committed stands as a correction row** of *Orchestrator: the order inside a ticket* has it. The reading is then taken again before the next round.
   - **After an interruption.** A run that reaches a round with no reading takes it before that round, or before it ends the rounds.
   - **What it yields.** The rows of *User scenarios & acceptance* give each case, and H1 gives the row it writes.
2. **The reading at the spawn names the route.** *The frame is read against the issue at the spawn* cites the paragraph of *Scope* item 1 for the route's reading, and states none of its rule.
3. **A case holds it.** A case reads `skills/implement/orchestration.md` in the tree. It fails where the reading of *Scope* item 1 is taken out of the paragraph, or where the citation of *Scope* item 2 is taken out of the section.
4. **The changelog fragment** of the work item states the change, as every work item's does.

Out of scope:

- **A refactor of wiring seen in the frame.** The **Review** bullet keeps it at the default of three too. But no line of the frame's forms names a wiring refactor the way a `## Removes` row names a test, so it stays a reading of the diff, as the raise paragraph reads it today. The issue names `## Removes` alone.
- **A removal the frame did not name.** A phase record names such a removal as a departure (`docs/running/the-agent-set.md` *What each party writes, and when*). The raise paragraph's diff reading and the inspector's step 4 hold it as they stand.
- **The inspector's definition.** Step 4 reads the route against the diff by the paragraph *Scope* item 1 extends. It reads the row of H1 as it reads every row of *Judgments of the run*, so its text does not change (H2).
- **The `Review` row's answers and `routing.md`'s form** (G3).
- **The reading's own row of *Judgments of the run*,** with its four numbers, keeps its form. `frame/plan.md` *Alternatives considered* weighs folding the route into it.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 A frame removes a test under one review | Given an item whose *Why this way* gives one review, when its frame's `## Removes` holds a row that removes, moves or narrows an existing test, then before the first round `frame/plan.md` *Judgments of the run* holds the row of H1 that raises the route to the default of three, and the third finding round is where the orchestrator weighs ending the rounds | The case of *Scope* item 3, and the later act of `frame/plan.md` *Phases* |
| S2 A frame removes no test | Given an item given one review, when `## Removes` holds rows and none of them removes, moves or narrows an existing test, then before the first round the row of H1 keeps the route and says why the rows leave one review, such as that each removes a rule sentence or a copy | The case of *Scope* item 3 |
| S3 A test row among others | Given an item given one review, when `## Removes` holds a row that removes a test beside rows that do not, then the route is raised, as in S1 | The case of *Scope* item 3 |
| S4 A frame that removes nothing | Given an item given one review, when `## Removes` holds the no-change block, or only a row that names no removal, such as one whose first cell reads `nothing` as earlier frames wrote it (G4), then no row is written for the route, and the route stands as routed | The case of *Scope* item 3 |
| S5 The default route | Given an item whose *Why this way* gives the default of three, whatever `## Removes` holds, then no row is written for the route | The case of *Scope* item 3 |
| S6 A frame removes a test under `straight to the PR` | Given an item routed `straight to the PR`, when `## Removes` holds a row that removes, moves or narrows an existing test, then before the build the route takes the review chain with the default of three, as the raise paragraph raises a route `straight to the PR`, and the row of H1 records it | The case of *Scope* item 3 |
| S7 A frame the orchestrator drew | Given `Planning` `the session`, when the orchestrator's own frame holds a `## Removes` row, then the reading of S1 to S6 is taken before its first edit of the build | The case of *Scope* item 3 |
| S8 `## Removes` rewritten after the reading | Given a reading that kept one review, when a decision rewrites `## Removes` in place and the new section holds a row that removes a test, then before the next round the route is raised by a row of H1 | The case of *Scope* item 3 |
| S9 A run that resumes past its first round | Given a run whose first round was taken with no reading of `## Removes`, such as one begun under an earlier release, when the orchestrator next spawns a round or weighs ending the rounds, then it takes the reading first | The case of *Scope* item 3 |
| S10 A removal the frame did not name | Given a frame whose `## Removes` names no test, when a phase record names a test the build removed, then the route is raised where the diff turns out so, as today, and the inspector withholds where no raise stands, as today | The cases of the raise paragraph and of `agents/inspector.md` step 4 that stand |
| S11 A frame with no `## Removes` | Given a frame whose `frame/design.md` holds no `## Removes` section, when the reading of *Scope* item 1 comes, then the missing section is a gap of the frame, as `skills/implement/SKILL.md` *The frame is judged before it is built to* defines one. It is filled before the build, by the framer at the reading at the spawn or by the orchestrator in a frame it drew, and the route is read once the section stands. `agentic pr-body` refuses a design with no such section, as it does today | The case of *Scope* item 3 |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The route's reading leaves one row of `frame/plan.md` *Judgments of the run*, written and committed before the first round, or before the next round in S8 and S9. Its `Judgment` cell asks whether the route is raised against `frame/design.md` `## Removes`, and answers raised to the default of three, or kept. Its `Grounds` cell names each `## Removes` row the answer stands on, by its first cell. Where it keeps the route, it says why those rows remove, move or narrow no existing test. Its `Judged against` cell reads `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it**. The row is the raise row the paragraph already asks for, so a raise writes no second row | The inspector at step 4 of `agents/inspector.md`, which reads the route against the diff and the rows that raise it; the settle's dry run, which groups the row by its `Judged against` cell (G7) |
| H2 | The paragraph of *Scope* item 1 keeps its opening **A route is raised when the work outgrows it, and never lowered.**, and *The frame is read against the issue at the spawn* keeps its heading | `agents/inspector.md` step 4, and the cases and texts G5 names, which find each by those words |

## Rule changes

- nothing
  why: no document of the policy root states the raise of a route (G8), and the sentence of `docs/running/the-run.md` *The run* in force, which says the **Review** bullet names the items with one review, stays true.

## Removes

- nothing
  why: the work adds a rule, and nothing can go. The inspector's reading of the route against the diff caught owlery#1133 (G1), and it stays the reader of a removal no frame names (S10). The sentence of the raise paragraph on a diff that turns out to remove a test stays for that same case. No case is removed, moved or narrowed: *Scope* item 1 keeps the words the cases of G5 pin.

Framed 2026-12-14 by framer, before the build.
