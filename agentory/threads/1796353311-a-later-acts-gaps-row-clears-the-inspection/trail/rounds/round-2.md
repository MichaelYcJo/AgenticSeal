# Review round 2: 1796353311-a-later-acts-gaps-row-clears-the-inspection

```iadd
target: fe23d852d, fixes ddcfaa22e..fe23d852d
```

This verifying round reads the diff of the fix pass, `ddcfaa22e..fe23d852d`: `b665c2dae`, which changes `skills/implement/framing.md` and `gaps.md`, and `fe23d852d`, which writes round 1's two close blocks. Two facts are carried from round 1 and not re-established: where the paragraph stands (`skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path*), and which case pins its phrases (`test_each_party_that_writes_or_reads_the_row_of_a_later_acts_promise_says_so`). Each verdict below is this round's own, reached at `fe23d852d`.

## Findings

None. The fix diff adds no new unit of code, only prose in one skill paragraph and one record row, and this round found no defect in either.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `skills/implement/framing.md:160-181` no longer says two causes "alone" excuse the build. It now says the two causes give a run to the orchestrator. It then says a promise that a later act first applies "excuses the build from its run too, and gives the run to no party of the run". "A third kind of promise" is gone. The paragraph still names the three things of H1: the reading that holds the rule before the merge, the later act, and the party that takes it. It keeps the definition of a later act and says no row of `frame/questions.md` is written for it. Every line of the paragraph is now within 80 columns, so round 1's 133-column line is gone. The `answer:` says the search for the old count was a sample, and that is true. This round widened the class search from the count's words to the verb: `git grep -n -i "two causes\|causes alone\|third kind\|excuse\|cause alone\|only two\|two reasons" -- agents skills docs templates`. Outside `framing.md:160-168`, it printed only `agents/crafter.md:77` ("not one you excuse", which is about a run the cell gives the crafter) and the settle's and the fold's own sense of "excused" lines, none of which counts the causes. The search is still a sample by contract rule 12. Running the case and the paste check passes (see `## Probes`). Executed.

```iadd
confirms: round-1#2
```
What holds: `gaps.md:8` is now closed in place. Its `Item` cell opens with `closed`, and it names the same item, *Done when* item 2, the role bundle's inspector. So the line diff shows one row reworded, not a row that left. Its second cell names what answers it: design *Scope* Out, `routing.md` *Why this way*, and MichaelYcJo/owlery#802 for the role bundle's side. The cell's claim that the plugin's side is item 1's case, run in phase 1, matches `trail/phases/phase-1.md:10` and `frame/plan.md:31`. Step 4 of `agents/inspector.md` now has no open row of this work item to withhold on except the suite's row, which the orchestrator closes by its broad run. `bin/agentic unverified` over the work item prints `1 open · 1 closed`, and the open row is the suite's. Executed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the typecheck. This round ran four modules only, and the suite is `unverified` | the whole tree at `fe23d852d` | the orchestrator, by its broad run after this round |

This round leaves no finding open. What comes due is the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` at `fe23d852d` | 166 passed, exit 0 |
| `bin/agentic unverified agentory/threads/1796353311-a-later-acts-gaps-row-clears-the-inspection` at `fe23d852d` | exit 0, `1 open · 1 closed`, the open row the suite's |
| `git grep -n -i "two causes\|causes alone\|third kind\|excuse\|cause alone\|only two\|two reasons" -- agents skills docs templates` at `fe23d852d` | `framing.md:160-168`, `agents/crafter.md:77`, and lines of the settle and the fold about excused lines; no other statement of the count |
