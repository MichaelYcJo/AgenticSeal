# Review round 2: 1797915868-the-frame-lists-each-statement-of-a-rewritten-fact

```aicd
target: 3ed46aeb9, fixes a58a71ce7..3ed46aeb9
```

This verifying round was made by the proofer of round 1, resumed. It worked in a new `git clone --no-local` of the branch at the target. It read round 1's record and its close block first, then the fix diff of a721b0c8a with the texts it calls, then the work item's records that the range changed (30afcd564, a721b0c8a and 3ed46aeb9). From round 1 it carried only where each statement stands. Every verdict below was reached again at the target.

## Findings

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the two sentences round 1 found now agree with the rewritten checklist item. `skills/implement/framing.md:134-144` makes a line that a search cell prints and the build changes a row of `## Statements of a rewritten fact`, plus a `## Removes` row where the build takes the line out. It keeps no run in `frame/grounding.md`. `templates/records/sdd-grounding.md:11` no longer lists the run of a search cell. The pass departed from the paste-ready fix: in its version the command stands in the cell and in each fact's fenced block. That holds against `framing.md:240-241`, because the checklist item's commands still stand in the section and the cell still names the search that `skills/verify/SKILL.md` has it run. The class reaches the sentence round 1 left to the pass. `skills/verify/SKILL.md:94-98` now names a kept line that a later phase changes by the `R<n>` that the phase's *Delivers* cell cites, and not by the phase's *Scope* items. This round re-ran round 1's `evidence: executed` line at the target, together with a wider search on the fact's words, listed under `## Probes`. Neither printed a sentence that still names a *Scope* item or `frame/grounding.md` as the home of a searched line or its run. The new case `tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py#test_a_search_cells_lines_stand_in_the_section_too` pins the three files. It is read against its group: no other case pins these sentences. The pass says it was seen red against 30afcd564 and that three mutants were red, and this round read that as a claim. Each assert names the sentence it guards, so reading settles the claim.

What matched: the fix diff changes text alone and touches no seam. The one behaviour a case held that it moves is where a searched line is named, and the new case holds the new home in place of the old wording.

## Nits

| What differs | Location |
|---|---|
| R1's fenced search, the item opening "another place that states" and its kin, does not print the three rows 30afcd564 and 3ed46aeb9 added. The template has each row name a statement the search printed, so the block lacks the search that found them, such as round 1's `evidence:` command. | `agentory/threads/1797915868-the-frame-lists-each-statement-of-a-rewritten-fact/frame/design.md` *Statements of a rewritten fact*, R1 |
| *Scope* item 2 names only the checklist item of `skills/implement/framing.md`. Through R1 the work now also rewrites the search-cell paragraph, `templates/records/sdd-grounding.md` and `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*. | `agentory/threads/1797915868-the-frame-lists-each-statement-of-a-rewritten-fact/frame/design.md` *Scope*, item 2 |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a framer started from a clone of the branch writes the section with its searches and statements (*Done when* 1, A2), the open row of the memo | `agentory/threads/1797915868-the-frame-lists-each-statement-of-a-rewritten-fact/gaps.md` *Not verified*, row 1 | the orchestrator |
| The full suite, the repository-wide lint and the typecheck of the `Broad gate` command, still labelled `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, at its broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -i -E 'account for each line\|named by a \*Scope\* item\|The run goes into\|holds no copy of them\|search cell' -- . ':!agentory/threads' ':!docs/experiments'` at 3ed46aeb9, round 1's evidence line | `agents/framer.md:143`, which names a search cell and no home for one; `skills/implement/framing.md:130`, `:134` and `:241`; `tests/text/test_a_frame_names_what_the_build_fills.py:137`; and lines 87, 101 and 103 of the new case. None names a *Scope* item or `frame/grounding.md` as the home |
| `git grep -n -i -E 'later phase changes\|phase.s \*Scope\* items\|by that phase\|grounding.md.{0,40}(search\|command\|run)\|(search\|command\|run).{0,40}grounding' -- agents skills docs templates CONTRIBUTING.md` at 3ed46aeb9 | `docs/forms/the-inspection.md:149`, on commits that changed the frame; `skills/implement/framing.md:144` and `:240`, the new home; `skills/verify/SKILL.md:86`, which names the lines and no home. No other statement of the fact |
