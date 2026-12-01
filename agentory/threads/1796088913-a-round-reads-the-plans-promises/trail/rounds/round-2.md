# Review round 2: 1796088913-a-round-reads-the-plans-promises

```iadd
target: 247ede47, fixes d7b21d9e..247ede47
```

This is a verifying round. Its code target is the diff from `d7b21d9e`, round 1's target, to `247ede47`. That diff holds the orchestrator's `pr.md` repair at `bbdd382f`, the fix pass's routing bullet at `c9e714b8`, the close blocks at `8bb39ef7` and the framer's fold at `247ede47`. The range holds no merge, and `release/next` still stands at `3ea40baa`. As round 1 did, this round runs the installed 0.44.0 proofer definition, so its blocks hold no `kind:` line (`frame/plan.md` D2).

The round read each of the work item's records whole at `247ede47`: `routing.md`, the three frame files, `gaps.md`, `changelog.md`, `pr.md`, both phase records and round 1. No `pr.<lang>.md` exists, since both language keys name English. It also read `skills/code-review/gate-to-pull-request.md` whole and `skills/code-review/orchestration.md` whole. That covers the parts round 1 lists under `## Not judged` as searched and not read end to end (lines 320 to 440 and from 545 at `d7b21d9e`). The fix moved them five lines down. `frame/plan.md` *Phases* row 2 asks a round to read each file of `skills/code-review/` whole, and this round has now done so.

Some facts are carried from round 1 and not re-established, because the fix diff touches none of the files that hold them. They are: H1 and H6 in `lib/fields.py`; H2's lead, records and keepers in `agents/proofer.md`; H3's row in `skills/verify/orchestration.md`; H4 and H5 in `skills/code-review/SKILL.md`; the `## Rule changes` `from` texts in the policy root; and the `git merge-tree` result against #1705's branch at `fceadb7b`.

## Findings

None. Both of round 1's closes hold, and the fix diff raises nothing new.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: claimed, the fix routes a finding of another kind, and a finding with no `kind:` line, by its `location:`. Found, the bullet at `skills/code-review/orchestration.md:92-98` does this. A finding located in a record that the bullet above it names takes that bullet's route (lines 79-91). That sends `routing.md`, *Judgments of the run*, `pr.md` and `pr.<lang>.md` to the orchestrator, which matches `skills/code-review/orchestration.md:538-541` and the base's own statement at `3ea40baa` line 506. A finding located elsewhere in a frame file goes to the framer's fold, the route `skills/implement/orchestration.md:95` gives "a round finding located in a frame file". Any other finding goes to the fix pass (read).

The fix pass says it did not apply the paste-ready bullet as written, because doing so would restate the routes for `routing.md` and `pr.md` a second time. Found: the fixed bullet cites the bullet above it and does not restate those routes (read). The fix pass named the route a gap of the frame. The framer folded it at `247ede47`. *Scope* item 10 (`frame/design.md:46`), `frame/plan.md` D16 with its rejected row (`frame/plan.md:53-54`) and the bullet state one route, clause by clause (read).

Round 1's evidence command, `git grep -n -F 'holds no `kind:`' 247ede47 -- . ':!agentory/threads'`, printed the fixed bullet at line 92 and the grader docstring `tests/evals/test_rule_cases.py:301`, which states no route (executed). A search on these words is a sample under contract rules 12 and 19. The fix pass reported `bin/test tests/text tests/behaviour -q` as 948 passed and 11 skipped, and this round got the same counts in the clone (executed).

```iadd
confirms: round-1#2
```
What holds: `pr.md` lines 9 to 16 now quote the first sentence of the `## Removes` lead, each of its five rows, and the two sentences of the first `## Rule changes` item that hold the catch record (8 of 17, #1615) and the cost (121 of 214). This is what round 1's paste-ready fix gave. The orchestrator says `bin/agentic pr-body` exited 0. This round ran `bin/agentic pr-body --body <scratch>/body.md --base 3ea40baa agentory/threads/1796088913-a-round-reads-the-plans-promises` in the clone at `247ede47` and got exit 0. The composed body holds each of those quotes above the attribution line (executed). `git grep -n -F 'takes out the rules below' 247ede47 -- agentory/threads/1796088913-a-round-reads-the-plans-promises` printed `frame/design.md:134`, where "below" is true, and lines of round 1 that quote the words. It printed no line of `pr.md` (executed).

What matched: the framer's fold at `247ede47` contradicts no other sentence of the frame. H1's *Read by* cell says the orchestrator "routes on it (*Scope* item 10)", and that still holds where item 10 routes two kinds by kind and the rest by location. The new row in *Judgments of the run* (`frame/plan.md:100`) gives the fix pass's account of `c9e714b8` in reported speech, as a dated row, so the rewritten item 10 does not contradict it (read).

What matched: `skills/code-review/gate-to-pull-request.md`, read whole, states nothing about what a round reads in a record, and no sentence of it contradicts *Scope* items 2 to 9. Line 174 gives a repair to a phase record, the changelog fragment or `pr.md` to the inspector, as the core's row *No fix that no round reads* does (read). `skills/code-review/orchestration.md` lines 200 to 564, read whole, say every round reads `pr.md` and `pr.<lang>.md` (lines 475 and 528-529), and H2 lists both. Line 207 names "a sentence of a record a later step acts on". Lines 316 to 322 send a regression to the framer, which item 4's `frame gap` route does not reach. None of these contradicts the branch's rule (read).

What matched: the search under `frame/plan.md` *Phases*, run from the top level at `247ede47`, printed no line and exited 1 (executed).

Two sentences still state the routing fact in a shorter form. One is the lead of the routing paragraph, "A round's findings go where their `kind:` line sends them" (`skills/code-review/orchestration.md:68`). The other is "the orchestrator sends a finding by it" (`skills/code-review/SKILL.md:294`). The orchestrator reads that file whole before round 1, and the bullet right under the lead gives the location route, so it does not misroute on either sentence. The proofer routes nothing. This is no finding.

No case pins the location route. `tests/text/test_review_axes.py:319` pins the `frame gap` and `acted-on record` clauses of the paragraph and nothing in its third bullet. The change is prose. The *Prose only* row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* says prose owes no case. So this round names the gap here and opens no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. This round ran the test modules that name `skills/code-review/orchestration.md`, the citation and words-only modules, `tests/text` and `tests/behaviour`, and `agentic rules --check`. The suite stays `unverified` | the tree at `247ede47` | the orchestrator, after its runs on the real path |
| `lib/fields.py`'s `kind:` key and the texts' cases on Linux and Windows | `agentory/threads/1796088913-a-round-reads-the-plans-promises/gaps.md:8` | the orchestrator, through the `tests` workflow's Linux and Windows legs |
| S8, S9 and S12: what a proofer spawned from the branch's definition writes, and the count by kind, from the eval run of `frame/plan.md` *Phases* row 2 | `agentory/threads/1796088913-a-round-reads-the-plans-promises/gaps.md:9` | the orchestrator, after the rounds |
| Q1: whether the kind stands inside the block, given the older pinned check. The build stands on its default | `agentory/threads/1796088913-a-round-reads-the-plans-promises/frame/questions.md:23` | a person, the owner |

This round leaves no finding open. Next come the orchestrator's runs on the real path, the eval run of *Phases* row 2 among them. Then comes its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives. The inspector's spawn follows.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py tests/text/test_broad_gate_rule.py tests/text/test_review_axes.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_record_is_written_in_words.py -q` in the clone at `247ede47` | exit 0, 238 passed, one warning at `skills/code-review/SKILL.md:345`, the near miss phase 2 names |
| `bin/test tests/text tests/behaviour -q` in the clone | exit 0, 948 passed, 11 skipped |
| `bin/agentic rules --check` in the clone | exit 0, "all 190 check lines in 69 rule files hold" |
| `bin/agentic pr-body --body <scratch>/body.md --base 3ea40baa agentory/threads/1796088913-a-round-reads-the-plans-promises` in the clone | exit 0; the body holds `pr.md`'s eight new quotes above the attribution line |
| `git grep -n -F 'holds no `kind:`' 247ede47 -- . ':!agentory/threads'` | `skills/code-review/orchestration.md:92` and `tests/evals/test_rule_cases.py:301` |
| the search under `frame/plan.md` *Phases*, at `247ede47` | no line, exit 1 |
| `python3 skills/code-review/scripts/chain_check.py --baseline 3ea40baa --root . --worktree` in the branch worktree, with this record in place | exit 0; lines only for `trail/gate.md` and `inspection.md` still to come; no line on a round record and no notice at `frame/design.md` |
