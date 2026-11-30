# Review round 5: 1796021870-a-frame-states-the-plan

```iadd
target: f3ebcb083, fixes 3324ba569..f3ebcb083
```

This is the verifying round over round 4's fix. The range from round 4's record `3324ba569` to `f3ebcb083` holds the framer's seventh fold (`ea1d2f259`), phase 7's build (`b09ac39e7`), its records (`6f19c1487`, `9cce583c0`) and round 4's close block (`f3ebcb083`). The range holds no merge (`git log --merges --oneline 3324ba569..HEAD` printed nothing, executed), and `origin/release/next` at `23aa4d68f` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, executed). The code the round reviewed is the diff of `skills/code-review/gate-to-pull-request.md`, `skills/verify/orchestration.md`, `tests/text/test_the_rules_have_one_owner.py` and `tests/text/test_broad_gate_rule.py` over that range.

Carried from round 4, not established again: the coordinates of its finding, the readers of the section it names, and its reading of the other files its searches printed. The close was re-derived at HEAD. The finding's own search was run again, and the class was searched again under other wordings, as *Confirmations* states.

The records step 3 of `agents/proofer.md` names were read whole at `f3ebcb083`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-7.md` and `trail/rounds/round-4.md`. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English. Design F22 and the rows of F19 it marks were read against the places they name, and not taken from phase 7's record of the same read.

The owner's test was applied by reading each sentence phase 7 changed with the sentences around it. `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* was read whole. `skills/verify/orchestration.md` *The broad gate* was read from its opening through the paragraph opening "Nothing edits between the broad run and the PR". No sentence phase 7 changed contradicts another, and no record phase 7 wrote is false at HEAD. The round has no finding.

Each case phase 7 added was read against the other cases of its file. The extended `test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` now holds the stated limit's summary and the repair after a failing broad run, which no other case of `tests/text/test_the_rules_have_one_owner.py` reads. `test_the_new_word_cites_the_owner_of_when_the_gate_runs_again` holds the bullet on `new` alone. `test_the_broad_gate_section_cites_the_owner_of_its_timing` reads the section's citation for the first run, which stands outside the bullet, so it stays green with the bullet's citation gone. Each holds a fact of design *Scope* items 40 and 41 that no earlier case of its group holds (read). `tests/text/test_broad_gate_rule.py` declares no `TARGET`, so `agentic layout --pairs` names no pair for it.

The `## Removes` paragraph of the design says of *Scope* items 40 and 41 that "the step it gains is the one *Scope* item 36 added". The bullet of item 41 gains a citation and no step, so the clause has nothing to name there. The paragraph's point, that phase 7 adds no mechanism, holds. The clause reads loosely and states nothing false a party acts on, so it is no finding (`frame/design.md`, *Removes*).

## Findings

None.

## Confirmations

```iadd
confirms: round-4#1
```
What holds: the stated limit, at `skills/code-review/gate-to-pull-request.md:67-70`, now lists "a verifying round on its diff, the runs on the real path, the broad run again, and the inspector again". That is the order of the repair path it sums up at `:180-187`, which holds the citation of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*. The repair after a failing broad run, at `:152-157`, now takes the runs once that round's record is committed. It cites the same section, gives the reason that the pass that made the fix can hand a run back `unverified`, and then runs the broad gate again. That is the repair path's order in the repair path's words. So the section gives a repair that a round reads one order at each of the three places that order one (read).

The finding's `git grep`, run again as written at HEAD, printed `skills/code-review/gate-to-pull-request.md:69`, `:157` and `:186`, the three sentences that now take the runs. It also printed `skills/verify/orchestration.md:78`, the bullet's citation. It printed `skills/code-review/orchestration.md:337`, `:352` and `:414` and `skills/verify/SKILL.md:268`, on what a merge or a later commit owes. The remaining lines are on other facts, as the close's answer lists them (executed). The close's account of that search holds line for line.

A `git grep -n -F` for the old wordings, "and run the gate again", "a verifying round on its diff, the broad", "runs again afterwards" and "the broad run again, and the inspector again", printed no line of the tree outside this work item's records. The exceptions are the summary as rewritten at `skills/code-review/gate-to-pull-request.md:69` and the case's negative assertion at `tests/text/test_broad_gate_rule.py:69` (executed).

Two searches under other wordings went across line breaks, over the tracked Markdown files of `agents`, `skills`, `docs` and `templates`, `README.md`, `README.ko.md` and `CONTRIBUTING.md`, without `skills/writing-style`. The first was a `perl -0777` search for a sentence holding `fix` or `repair`, then `round`, then `broad run`, `broad gate`, `run the gate` or `gate again`. It printed the stated limit, the bullet on `new`, and a cell of the table in `docs/running/what-a-script-gates.md`, which names who judges what and orders no step. The second was a `perl -0777` search for `round` followed within one sentence by `broad run`, `broad gate`, `gate again` or `agentic gate`. Outside the three sentences the finding concerns and the bullet, it printed the following places:
- `agents/proofer.md:189`, which names the runs before the broad run;
- `skills/code-review/orchestration.md:310-311`, `:327` and `:391`, on a merge of the base;
- `skills/implement/orchestration.md:680`, the drain table's row on an item done within the pull request;
- other places that name a record or a step and order no fix.

Each of these places a round before the broad run as a bound ("before the broad run", "after the verifying round's record is committed"), and none lists the steps between them as the old summary did. Design F19 marks each `agrees`, and phase 7 changed none of them (executed and read). A `git grep` for "repair's round" and "after the repair" printed the bullet and `skills/implement/orchestration.md:82`, which removes a scratch directory and orders no run (executed). These searches are samples under contract rules 12 and 19, since a statement in other words escapes them.

`bin/agentic mutate` in a clone of the branch at `f3ebcb083` removed "once that round's record is committed" from the repair after a failing broad run, as phase 7's table row 4 does. The case went red at "the repair after a failing broad run no longer waits for its round's record", the guard that row names (*Probes*).

What matched: the bullet on `new` at `skills/verify/orchestration.md:74-78` (read). It sends the work back to the implement and review loop. It cites `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* for what follows the repair's round and when the broad gate runs again, and gives no order of its own. The cited section answers both, at `:152-157`. That section hands what the orchestrator does at each word to this bullet (`:145-147`), and the bullet hands back the steps after the repair's round. The two halves meet without overlap. The section's paragraph on who owns the run (`:30-36`) still cites the same section for the first run, so both runs have one owner.

What matched: design F22 and its rows of F19 at `frame/design.md:103-107`, against HEAD (read).
- The two rows marked `disagrees` and answered by *Scope* item 40 now agree, as the confirmation above states.
- The row on the bullet, answered by *Scope* item 41, agrees as the paragraph above states.
- The row on the other sentences F22's search printed stands as marked `agrees`. The row of exit 1 in the table of `agentic pr-wait` names a repair and no step after it. The stated limit's sentences from "Once the repair's broad run is committed" on follow the broad run. The sentences of the paragraph opening "Commit `inspection.md`" repair a record or spawn the inspector again. The sentence on a run taken straight after the fix says why that run is refused.
- The sentences of the paragraph opening "The preflight is yours" run the preflight again after a verifying round or after a record's repair. The verifying round makes no fix, and the runs were taken before the first preflight under the sentence opening "You take them once". So the preflight run again owes no run, as F22's reason says.
- The row on the paragraphs opening "Three returns and stop" and "Nothing edits between the broad run and the PR" stands: those paragraphs are at `skills/verify/orchestration.md:115-123` as the row describes them.

F22's statement that a search of `tests`, `evals` and `docs` for the words of the three sentences printed nothing at `3324ba569` was run again: `git grep -n -F` for those words at that commit exited 1 (executed).

What matched: `changelog.md:4` against the section as phase 7 leaves it (read). The file "takes the preflight only once those runs are taken", which is the sentence opening "You take them once". "It takes them again after each repair that a round reads, before the broad run is taken again", which holds at each of the three places the section orders such a repair. The row of exit 1 orders no step of its own. The defect it finds is the one the stated limit sends down the repair path. `skills/verify/orchestration.md` *The broad gate* "cites it for when the broad run comes again after the repair of a file that run names `new`", which the bullet does. The sentence states neither more nor less than the section.

What matched: the other records phase 7 and the seventh fold wrote, against HEAD (read).
- *Scope* items 40 to 42, S14, item 36's pointer to item 40, and the opening of *Scope* agree with each other and with the code.
- The rows of `frame/plan.md` *Alternatives considered* that name round 4 (`frame/plan.md:98-102`) agree with them, and *Phases* row 7 names `b09ac39e7`, the build commit.
- *Technical context*'s seventh fold names the two files, and *Overlap with the release* names the seventh fold's `git ls-remote`.
- `frame/questions.md` points round 4 at F22, items 40 and 41 and the rows that name round 4.
- `trail/phases/phase-7.md` names the sentences as HEAD holds them. Its mutation table names guards the cases hold, one of which this round showed red again.
- Its searches name lines that stand at `b09ac39e7` as it says. Its count of `gaps.md` rows, 5 open and 0 closed, matches the file.
- `pr.md`'s six quotes stand at the coordinates they name, and phase 7 changed none of them.
- `gaps.md` holds five rows under `## Not verified`, none closed. Phase 7 added none, since it delivers no *Done when* item of its own.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the cases under `evals/behaviour/framer/` pass against the refactored definition | `frame/questions.md` row 1, `gaps.md` | the orchestrator, by its run of the eval harness |
| Whether the frame of #1704, written again under the built definition, states each fact once, holds no code detail, and holds as `frame/plan.md` *Phases* row 3 states | `gaps.md` | the orchestrator, by its read of that frame and its run on the real path |
| Whether a framer and a crafter spawned from the built definitions name and label a run on the real path | `frame/questions.md` row 2, `gaps.md` | the orchestrator, by its run on the real path |
| The broad gate: the full suite, the repository-wide lint and the format check, which this round did not run (contract rule 2); the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator |
| The inspection of the work item | `inspection.md`, not yet written | the inspector, after the orchestrator's broad run |
| The sentences outside phase 7's diff that place a round before the broad run as a bound: a merge's round at `skills/code-review/orchestration.md:310-311`, `:327` and `:391`, a later commit at `:414`, and the drain table's row at `skills/implement/orchestration.md:680`. F19 marks them `agrees`, and this round opens no finding outside the fix diff | those coordinates | the orchestrator, should a later run weigh them |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/text/test_broad_gate_rule.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`, in a `git clone --no-local` of the branch at `f3ebcb083` | exit 0, 136 passed, 1 warning about `skills/code-review/SKILL.md:262`, which this work does not touch |
| `bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace "round, and once that round's record is committed take the runs on the real" "round, and take the runs on the real" --tests "sh -c 'bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k wait_for_the_runs_on_the_real_path > ../mutate.log 2>&1'"`, in the same clone | `red`, failing at "the repair after a failing broad run no longer waits for its round's record"; `git status --short` printed nothing after it |
| `git log --merges --oneline 3324ba569..HEAD` | printed nothing: the range holds no merge |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, before this record was written | exit 0; it named round 4's close as owing a verifying round and the last record's `target:` as behind HEAD, and printed no notice on a line of `frame/design.md` |
