# Review round 2: 1796686613-old-code-runs-without-git-stash

```iadd
target: f0a2809e8, fixes 8239a01ae..f0a2809e8
```

This is a verifying round. Its target is `f0a2809e8`, the branch's head, and the fixes it reviews are `8239a01ae..f0a2809e8`. The range holds four commits and no merge of the base (`git log --merges` printed nothing), so `skills/code-review/merge-round.md` does not apply. `a3c3d613a` adds round 1's record. `d8aa8eae4` is the framer's fold of `round-1#2` and changes `frame/design.md` and `frame/plan.md` alone. `b65410f39` is the fix pass and changes `agents/crafter.md`, `skills/agent-contract/SKILL.md`, the case file `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py`, `gaps.md` and `changelog.md`. `f0a2809e8` adds round 1's close blocks. The round worked in a `git clone --no-local` checked out at `f0a2809e8` under its scratch directory, and every run below ran there. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md` whole at the target. No `agentory/parity.json` is declared. `agentory/config.json` holds no `File length` key, and the fix diff does not change that file.

Carried from round 1, as coordinates and not as verdicts: where rule 22 stands in the contract, the places of *Scope* items 2 to 5 that cite it, and round 1's probe of the git a run in place calls (round 1, *Probes*, row 1), which `frame/design.md` G18 now states from the fold's own probe. The round did not run that probe again; G18's first part reads the same facts. Round 1's confirmations of S1 to S5 were reached at `8239a01ae` on code the fix diff does not touch, apart from the paragraph of rule 22 and the crafter's citation this round reads below.

The implementer's account was read as claims, each against the code.

- The fix pass claimed the narrow set printed `125 passed, 1 warning`. The round ran `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_every_tracked_file_meets_every_census.py -q` at the target. It printed `125 passed, 1 warning` and exited 0. The warning names `skills/code-review/SKILL.md:397`, which stood before this work. `uvx ruff check` and `uvx ruff format --check` over the case file exited 0.
- It claimed a mutant red for `round-1#1`. The round ran it again with a second mutant beside it (Probes, row 1), and both were red.
- It claimed that a mutant deleting the limit's last sentence survived. The round ran it again with a second mutant that empties the limit's examples (Probes, row 2), and both survived. The round weighs this under the confirmation of `round-1#2`.
- It claimed `git grep -n "contract rule [0-9]" -- agents` printed nothing after the fix. The round ran it at the target, and it printed nothing (exit 1).
- It left `trail/phases/phase-1.md:24` quoting the crafter's old assertion `as contract rule 22 states`. That sentence is the build's account of its mutation runs, dated to the commit phase 1's Status cell names. No later step acts on it, so it is no finding.

The fold was read as a record a later step acts on. The clause it adds to H1 (b) (`frame/design.md:77`) and the sentences the fix pass added to rule 22 (`skills/agent-contract/SKILL.md:289-293`) say the same: git the run calls reads HEAD and the worktree's own index, and a run whose code reads git takes the clone. The `chosen` row on the run in place (`frame/plan.md:20`) now reads "chosen, for a run whose code reads no git", which the target holds. The new rejected rows at `frame/plan.md:21-23` state no fact the target contradicts. The claim at `frame/plan.md:23`, that a case asserting the run's git reads HEAD's entries fails only where S2's assertion fails, matches the case file: `Clone.faults` compares `git ls-files --stage` of worktree a after the restore from the commit, inside the run, with what it read before (`tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:141-143`).

## Findings

None. The fix diff adds no unit of code. It removes one case, adds one assertion to an existing case, rewords one citation and adds two sentences of prose to rule 22. The round found no defect in any of them.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `agents/crafter.md:149` reads "as rule 22 states", as H1 (`frame/design.md:77`) has `agents/` cite the rule. The contract's own opening paragraph says the agent definitions cite a rule as `rule <N>` (`skills/agent-contract/SKILL.md:14`). The case `test_the_crafter_runs_a_new_file_at_the_base_as_rule_22_states` asserts the bare citation and the absence of `contract rule 22` in the paragraph (`tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:244-245`). The absence is of a spelling the contract forbids in an agent definition, so the assertion pins a fact a reader acts on, as `docs/running/what-a-script-gates.md` *The checks* allows a prose case to. The class is every citation of a contract rule in `agents/`. `git grep -n "contract rule [0-9]" f0a2809e8 -- agents` printed nothing, so no other instance stands. The fix replaces no mechanism, is no race, and the finding carries no `recurs:` line, so no further list was owed. Executed: Probes, row 1, and the search above.

```iadd
confirms: round-1#2
```
What holds: rule 22 now says that git the run calls still reads HEAD and the worktree's own index, and sends a run whose code reads git to the clone (`skills/agent-contract/SKILL.md:289-293`). That matches the clause the fold added to H1 (b) (`frame/design.md:77`). The other statements of the fact were updated in the same range: the `to` of `## Rule changes` (`frame/design.md:96-99`), the `chosen` row and the `:/` row of `frame/plan.md` (`frame/plan.md:20`, `frame/plan.md:26`), the out-of-scope bullet (`frame/design.md:56`), `gaps.md:13` and `changelog.md:3` and `:9`. `git grep -n -i -E "reads git|read git|reads no git" -- skills agents docs <the work item>` and `git grep -n -E "scratch index|GIT_INDEX_FILE" -- skills agents` at the target listed these places and no other place that states the way in place. Both searches are samples by contract rules 12 and 19, in the spellings of their patterns.

The fix pass ran a mutant that deletes the limit's last sentence, and it survived. The round ran it again with a second mutant that empties the limit's examples, and both survived (Probes, row 2). So no case holds the sentence. `skills/implement/fix-pass.md` *A mutant that survives in a fix pass is closed before the hand-back* asks for a red case or grounds of equivalence before a `fixed` close, and the close gives neither. The round still confirms the close, on four grounds. First, the mutated text is prose that no program parses, and `skills/verify/SKILL.md` *The narrow command still has to be able to fail* says of prose only that often nothing parses it, "and then there is no proof to earn here". Second, `skills/verify/agentic-mutate.md` names "a sentence a case pins" as the prose unit a mutation run asks about, and this sentence is pinned by no case by the frame's decision. Third, the sentence names git commands only as examples and holds no spelling an agent copies into a shell. A case that held it would pin its wording, and `docs/running/what-a-script-gates.md` *The checks* says a prose case that pins wording goes. Fourth, the frame decides it: `frame/plan.md:23` rejects a case of its own, and the row on the prose of H1 leaves the sentence's wording to the build. The fact the limit stands on, that the worktree's own index holds HEAD's entries during the run, is held by S2's case (`tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:141-143`). The mutation run was not one condition 2 of `skills/verify/SKILL.md` owed, so its survival hands no defect on. Read, with the mutation run executed.

```iadd
confirms: round-1#3
```
What holds: the S6 row of `gaps.md:8` now names in its `Who must answer` cell the later act of phase 1's *Verified by* cell and its party: "that crafter shows the case red under the release that carries this work and writes how it ran the old code in its phase record, which that run's proofer reads". The cell at `frame/plan.md:41` names the same act and party: "a crafter spawned under the release that carries this work shows a case red against another commit's code", and "The party that takes the act is that crafter, which writes how it ran the old code in its phase record, read by that run's proofer". The row's `Item` cell says the act applies the promise first. The cell names a reading that holds the rule before the merge, the case of *Scope* item 6. No party can take the act before the pull request, since it needs the release that carries this work. So the row is of the kind `agents/inspector.md` step 4 clears. Read.

```iadd
confirms: round-1#4
```
What holds: `test_the_forms_read_from_the_contract_carry_the_scratch_index` is gone from the case file. `git grep` at the target names it only in round 1's record. `SCRATCH_INDEX` stays in use by `without_scratch_index` (`tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py:59-60`), which `test_forms_without_the_scratch_index_are_caught` calls (`:209-215`). No docstring or comment of the file still refers to the removed case. Round 1's probe showed that every state in which the removed case failed also fails a case of the file, and each of those cases still stands. Executed: the narrow run above, 125 passed.

What matched: the changelog. `changelog.md:3` says a run whose code reads git "takes the clone instead. Instead, an agent may run the code in a `git clone --no-local`". The two uses of "instead" read awkwardly, but the second sentence names the same clone, so a reader takes no other way. That is no finding. The process row at `changelog.md:9` links `eedd4bfde`, the build's commit, while its clause on a run whose code reads git came in `b65410f39`. The link still opens the commit that brought in rule 22, so the reader of the release notes is not misled. Read.

What matched: the broad gate's label. `gaps.md:7` names the orchestrator for the full suite, the repository-wide lint and the typecheck. This round ran only the narrow command and the mutation runs above. `gaps.md:9` leaves the Linux and Windows legs to the pull request's CI runs. On a Windows leg whose shell is `cmd.exe`, the run cases skip. Whoever closes that row reads a skip there, not a pass. Read.

This round leaves nothing open. What comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether H2's forms behave the same under a Git older than 2.50.1, as round 1 left it. `git restore` exists from Git 2.23, and the frame, the build and both rounds ran 2.50.1 alone | `skills/agent-contract/SKILL.md:274-279` | the orchestrator, through the Git of the pull request's Linux CI leg |
| The full suite, the repository-wide lint and the typecheck, which contract rule 2 keeps from every agent | the branch at `f0a2809e8` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate agents/crafter.md --replace "as rule 22 states, before" "as contract rule 22 states, before" --replace "as rule 22 states, before" "as rule 22 states and as contract rule 22 states, before" --tests "bin/test tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py -q -p no:xdist -k crafter"`, run once in the clone at `f0a2809e8` | The baseline passed. `mutant 1: red (exit 1)` and `mutant 2: red (exit 1)`; the command printed `2 mutants, 2 red, 0 SURVIVED`. The first mutant lacks "as rule 22 states", so the presence assertion is the one it breaks; the second keeps that text and adds `contract rule 22`, so the absence assertion is the one it breaks. The clone's status printed nothing afterwards. |
| `bin/agentic mutate skills/agent-contract/SKILL.md --replace " A run whose code reads git takes the clone below." "" --replace "run's code calls git, as a listing of the tracked files, a status or a diff" "run's code calls git, as nothing does" --tests "bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q -p no:xdist"`, run once in the clone at `f0a2809e8` | The baseline passed. `mutant 1: SURVIVED` and `mutant 2: SURVIVED`; the command printed `2 mutants, 0 red, 2 SURVIVED` and exited 1. The clone's status printed nothing afterwards. |
