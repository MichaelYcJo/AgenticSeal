# Inspection: 1798208122-every-agent-carries-text-one-step-uses

The runs were made in a clone of the repository at the audited commit, with its own copy of the test environment, and the clone's status was empty before and after them. `<moved>` is `tests/text/test_a_moved_rule_leaves_its_definition.py`, `<contract>` is `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, `<inspects>` is `tests/behaviour/test_the_inspector_inspects.py`, `<declared>` is `tests/text/test_a_declaring_repository_takes_no_broad_run.py` and `<failed>` is `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`. Each `agentic mutate` call ran `bin/test` with `-x -q -p no:xdist` and the `-k` the claim gives.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The core's output stands 1,038 characters under the cap, from 9,846 characters before the work, and the hook prints 8,810 characters in this worktree | `trail/phases/phase-1.md` *The room under the cap (A1)* | `core.whole` over the core without its frontmatter, at a plugin root of 200 characters, at the base and at HEAD; `hooks/core-start.py` with `CLAUDE_PLUGIN_ROOT` set to `<root>` | holds: 8,962 characters at HEAD, 9,846 at the base, and 8,810 from the hook |
| The moved texts keep their words apart from the changes the records name | `trail/phases/phase-1.md`, `phase-2.md` and `phase-3.md`, *The comparison of A10*; `trail/rounds/round-1.md` *Probes* | a program of this audit that compares, word by word, each moved text at `21848ff7c` with its new file at HEAD | holds: the later inspection's rule has no difference; the gate's reading differs in "contract rule 2" and "go on to the writing"; the forms differ in "contract rule 17" and in the item on a link, which rule 22 now holds; the `Held by` cells differ in "round record", "`Test runner`" and the path of `skills/code-review/gate-record.md`; each cell on what an invariant protects is unchanged |
| The new and rewritten cases of phase 2 are red against the code before it | `trail/phases/phase-2.md` *Seen red* | `agentic red --from 8d9e816c1` with the claim's cases and paths | holds: 23 failed before, none at HEAD, among them each of the ten entries that name the file of the forms |
| The new and rewritten cases of phase 3 are red against the code before it | `trail/phases/phase-3.md` *Seen red* | `agentic red --from d6ae6c804` with the claim's cases and paths | holds: 22 failed before, none at HEAD |
| The cases of the fix pass are red against the code before it | `trail/rounds/round-1.md`, the answers of findings 1 and 2 | `agentic red --from a6bd8bfea --tests "bin/test <moved> <inspects> <declared> -q -p no:xdist" skills/agent-contract/SKILL.md docs/running/what-a-script-gates.md skills/code-review/gate-record.md` | holds: 4 failed before, one for each changed text, and none at HEAD |
| Four breaks of the section on what holds each invariant are red | `trail/phases/phase-1.md` *Seen red* | `agentic mutate docs/running/what-a-script-gates.md` with the claim's four breaks, the first spelt with "`Test runner`" as HEAD has it, over `<moved> <declared> <failed> <inspects>` | holds: 4 red |
| The core's citation of the section taken out is red | `trail/phases/phase-1.md` *Seen red* | `agentic mutate skills/core/SKILL.md` with the claim's break, over the same cases | holds: red on `test_the_core_keeps_each_invariant_and_says_where_its_mechanism_is_named` |
| A form taken out of the file of the forms, and its opening cut, are red | `trail/phases/phase-2.md` *Seen red* | `agentic mutate skills/agent-contract/another-commits-code.md` with each break, over `<contract>` and `<moved>` | holds: 2 red |
| The prohibition on a link reworded is red, and so is the exception for `agentic red` widened | `trail/phases/phase-2.md` *Seen red*; `trail/rounds/round-2.md` *Probes* | `agentic mutate skills/agent-contract/SKILL.md` with both breaks, over `<moved>` | holds: 2 red |
| The path of the forms taken out of a step is red | `trail/phases/phase-2.md` *Seen red* | `agentic mutate` over step 2 of `agents/proofer.md` and step 3 of `agents/inspector.md`, with `<moved>` | holds: red on `proofer-2` and on `inspector-5` |
| The inspector's two names of its files taken out, and the moved lead copied back, are red | `trail/phases/phase-3.md` *Seen red* | `agentic mutate agents/inspector.md` with the claim's three breaks, over `<moved>` | holds: 3 red |
| Breaks of the two files that left the inspector's definition are red | `trail/phases/phase-3.md` *Seen red* | `agentic mutate` over `skills/code-review/later-inspection.md` (2 breaks) and `skills/code-review/gate-record.md` (2 breaks), with `<moved>` and `<failed>` | holds: 4 red |
| No citation of a moved text was left at its old place | `trail/phases/phase-3.md` *The reads of the plan's last phase* | `git grep` for rule 22, the later inspection's rule, the gate's reading, the column and its rows, and each citation of `agents/inspector.md`, outside `agentory/threads`, `CHANGELOG.md` and `docs/experiments` | holds in this sample: each citation printed reaches its text, or names a part that stayed |
| A spawned proofer opens the forms before its first run in its clone; a first inspection opens the gate's record and not the later inspection's file; the resumed one opens that file in its first call | `gaps.md` rows 2 to 4 | a read of the tool calls in the two sessions' transcripts | holds: the calls stand in that order, and the proofer searched the environment for the worktree's path before its first run |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Direction*: rule 22 keeps its rule and its prohibitions, and its forms move to a file named for the step that runs another commit's code | `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes*; `skills/agent-contract/another-commits-code.md` | holds |
| *Direction*: the inspector's two parts move to files its order of work names on their conditions | `agents/inspector.md` *Order of work* steps 2 and 5; `skills/code-review/later-inspection.md`; `skills/code-review/gate-record.md` | holds: step 2 names a verdict block as the condition, and step 5 names `Test runner` reading `local` or absent |
| *Direction*: the *Held by* column moves to a document a person opens, and the table keeps each invariant and what it protects | `skills/core/SKILL.md` *Judgment is not licence to skip a party*; `docs/running/what-a-script-gates.md` *What holds each invariant* | holds |
| *Done when*: the core's hook output stands at least 1,000 characters under the cap | `lib/core.py#CAP` and `#ROOT_ROOM` | holds for the output the issue's figure of about 9,850 measures, the plugin's own core at a root of 200 characters: 1,038 under. Where a clone's core is printed and both paths are 200 characters long, it stands 826 under and is printed whole |
| *Done when*: each moved part is named at the step or the condition that needs it, and no rule is dropped | the steps of `agents/crafter.md`, `agents/framer.md`, `agents/proofer.md`, `agents/inspector.md`, `skills/verify/failing-on-base.md` and `skills/code-review/broad-run.md`; the comparison above | holds |
| *Done when*: each citation of rule 22, of the inspector's moved parts and of the table's column reaches its text | the search above; `docs/forms/the-inspection.md`, `docs/checks/the-pull-request-check.md`, `docs/method/aicd.md`, `README.md`, `README.ko.md`, `skills/code-review/dispatch-and-opening.md`, `skills/code-review/scripts/chain_check.py#records` | holds |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `gaps.md` row 2, whose closure says the fixture's refs "stood as before" | The two listings taken around that session differ in one ref: the fixture's work branch moved from `7dd38d5` to `1c603c0`, by the session's own commits after the round. No stash entry, no other ref and no worktree entry was added, so what the row asks holds |

```aicd
target: fe41b1715bec16aac8ec8341da0f4c6a3d6d1968 against 21848ff7c569628b1ea427ef5dae5434cd41183b
Verdict: cleared
```
