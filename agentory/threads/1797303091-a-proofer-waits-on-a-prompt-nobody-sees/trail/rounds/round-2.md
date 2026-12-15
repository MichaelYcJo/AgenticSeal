# Review round 2: 1797303091-a-proofer-waits-on-a-prompt-nobody-sees

```iadd
target: eca5875d, fixes a207f110..eca5875d
```

This is a verifying round. Its job is to answer round 1's two closes, and it reviews the fix diff `a207f110..eca5875d`. The fix's code is `8b52a23c`, which changes the second bullet of rule 23 in `skills/agent-contract/SKILL.md`, the policy paragraph of `docs/running/the-agent-set.md`, `FACTS[23]` and the docstring of `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, and `changelog.md`. The range also holds the orchestrator's records: `c54fdc26`, which adds two correction rows and rewrites the `to` of `## Rule changes`; `c1763ef1`, which repairs the reading row; and `eca5875d`, which commits round 1's record with its closes. The round read the plugin's `skills/`, `agents/`, `templates/` and `docs/` files in the worktree's tree, and not in the installed release's copy.

Carried from round 1, and not established again: where the tool list stood at `a207f110`, which is the eight lines of round 1's `## Probes` row for the `git grep`. Also carried are round 1's two `## Not judged` rows on whether a read prompts, which are repeated below. The round established again, at `eca5875d`, every verdict below.

## Findings

This round opens no finding.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the second bullet of rule 23 now sends a file outside the three directories to the `Read` tool alone. Where an agent's tools hold `Grep` or `Glob`, it may use them too. Where its tools hold neither, a search is a `Read` of the file, and no shell `grep`, `find` or `rg` names its path (`skills/agent-contract/SKILL.md:379-385`). This round's own spawn shows that the case is real. Its tools are `Bash`, `Read`, `Edit`, `Write`, `ToolSearch` and the hand-back tool, its deferred tools hold no `Grep` or `Glob`, and `agents/proofer.md:8` lists both. The close says the fix covers its class, and that holds. The round re-ran the finding's `evidence: executed` line at `eca5875d`. In shipped text it printed only the bullet's new conditional sentence at `skills/agent-contract/SKILL.md:382`. Its other hits are in the work item's records: `frame/design.md:89`, which is H2 and which the correction row at `frame/plan.md:61` corrects, that row itself, two lines of the phase record, which describe the phase at `cc7acde2`, and round 1's record. A search on the bare words `Grep` and `Glob` over `agents`, `skills`, `docs`, `templates` and `hooks` found three other kinds of hit. These are the `tools:` lists of the five definitions and two scripts of `docs/experiments/`, and none of them sends an agent to a tool. That search is a sample by spelling. The close claims the docstring and `FACTS[23]` now name one tool (`tests/text/test_the_agent_contract_holds_the_universal_rules.py:36` and `:118-120`), and both do. The close also says the pin `the `Read` tool` stands once in section 23's body, so its deletion case can still fail. That holds, by a search of the section from line 367. The fix replaces no mechanism, is no race fix, and carries no `recurs:` line, so the close owes none of the other lists that `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* names. Executed and read.

```iadd
confirms: round-1#2
```
What holds: the policy paragraph now gives the incident and its cost. It leaves what the rule bars, and where it sends the agent, to contract rule 23 alone (`docs/running/the-agent-set.md:26-34`). It matches the `to` of `frame/design.md` `## Rule changes` word for word, and that `to` is what the correction row at `frame/plan.md:62` states. The round ran `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree` at `eca5875d`, which is the finding's `evidence: executed` line. It printed no notice that the `to` repeats a passage. It printed four other things: round 1's two closes as owed a verifying round, which this record answers; the last round's target behind HEAD; and the missing gate record and inspection, which are the orchestrator's. Executed.

What matched: the change still does what the issue asks. The fix diff leaves rule 23's third and fourth bullets as they were (`skills/agent-contract/SKILL.md:386-392`). Those bullets keep a long output in the scratch directory by the command's own redirect and keep every tool away from a saved result, and so they meet the issue's *Done when*. During this round, one shell command's output was longer than the harness shows inline, and the harness saved it under its configuration directory. The round did not open the saved file. It ran the command again with its output in the scratch directory and read the output there, which is what the fourth bullet asks. That shows the rule can be followed. It does not stand in for S2 and S3, because this spawn did not run under the branch's tree. Read and executed.

What matched: what worked before still works. Rule 23's first bullet, its numbering and the framer's paragraph are outside the fix diff and unchanged. No case reads the policy paragraph's words: the case reads that file only for the paragraph that lists the retired numbers (`tests/text/test_the_agent_contract_holds_the_universal_rules.py:72-73`). A search of `tests` found no other case that reads the three-tool phrase. Executed and read.

What matched: the tests protect the seam the fix diff touches. That seam lies between rule 23's second bullet and `FACTS[23]`. The fix pass's close claims that `agentic mutate` broke the bullet's bold lead and turned `test_each_section_holds_its_rule[23]` red. The round read that claim against the tree. The replaced text holds the pin's one occurrence in the section body, and the tests command runs the module that holds both sides, so reading settles the claim and the round ran no break again. The policy paragraph and the `to` changed together, and no case on either side reads the paragraph's words. Read.

## Nits

| What differs | Location |
|---|---|
| The `### Fixed` entry still says "`docs/running/the-agent-set.md` states the rule". Since `8b52a23c`, that paragraph says the rule stands "in contract rule 23 alone" (`docs/running/the-agent-set.md:32-33`). The fix pass edited this line for finding 1 and left the clause. In place: "`docs/running/the-agent-set.md` gives the incident and cites the rule". | `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/changelog.md:3` |

Round 1's nit on the reading row is answered by `c1763ef1`. The row now reads "Asked 1 is design G1 to G4 and G6" (`frame/plan.md:60`).

## Not judged

| What | Location | Who answers |
|---|---|---|
| Scenarios S2 and S3: whether a background agent of the plugin, spawned under the branch's tree, keeps a long output in its scratch directory and opens no saved result. This is the run on the real path that phase 1's *Verified by* cell gives to the orchestrator. The `gaps.md` row names the orchestrator, as the cell does. | `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/gaps.md:7` | the orchestrator |
| Carried from round 1: whether a `Read` of a plugin file, or of the records root in local mode, prompts a background agent in a mode other than auto mode. That `Read` is outside the session's working directories. The fixed bullet now sends a search there to `Read` as well. `frame/plan.md:18` says a file-tool read outside the working directories prompts in Manual mode. | `skills/agent-contract/SKILL.md:379-385` | the orchestrator, by the run on the real path or by `frame/questions.md` Q1's measurement |
| Carried from round 1: whether the shell search that a harness builds into its `Bash` tool prompts on a path outside the working directories. That search is the `find`, `grep` and `rg` this round's spawn names, and the fixed bullet now forbids it there. | `skills/agent-contract/SKILL.md:382-385` | the orchestrator |
| The broad gate: the full suite, the repository-wide lint and the typecheck (contract rule 2). `gaps.md` labels it as the orchestrator's, and that label is honest. | `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/gaps.md:8` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| ``git grep -n -F '`Grep` or `Glob`' eca5875d -- .``, round-1#1's evidence run again | 10 lines: `skills/agent-contract/SKILL.md:382`, `frame/design.md:89`, `frame/plan.md:61`, `trail/phases/phase-1.md:10` and `:27`, and five lines of `trail/rounds/round-1.md`. No line of `docs/`, of `tests/` or of `changelog.md` |
| `git grep -n -w -E 'Grep\|Glob' HEAD -- agents skills docs templates hooks ':!agentory'` | 8 lines: the `tools:` lines of the five definitions, two scripts of `docs/experiments/2026-12-10-iadd-against-vanilla/`, and `skills/agent-contract/SKILL.md:382` |
| `python3 skills/code-review/scripts/chain_check.py --baseline ead72190 --root <root> --worktree`, round-1#2's evidence run again, before this record was written | exit 0. No notice of a repeated passage. It printed the two closes of round 1 as owed a verifying round, the last round's target behind HEAD, and the missing `trail/gate.md` and `inspection.md` |
