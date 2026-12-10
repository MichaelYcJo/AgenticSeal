# Review round 3: 1796827005-agents-inherit-no-mcp-tools

```iadd
target: d00efde9e, fixes a7115d8df..d00efde9e
```

A verifying round over the diff since round 2's target, `a7115d8df..d00efde9e`. The range holds the framer's fold `b4c17861f`, the orchestrator's routing row `e4c10704c`, the fix pass `3a8f23e20` and `7a007be64`, and the commit of round 2's record with its close, `d00efde9e`. The range holds no merge of the base: `git log --merges a7115d8df..d00efde9e` printed nothing. The base is `origin/release/next` at `29025d4f6`, which is also the merge base of the branch. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md`, `trail/rounds/round-1.md` and `trail/rounds/round-2.md` whole at the target. The repository declares no `agentory/parity.json` and no `File length` key. The fix diff changes two prose units and no case, so it adds no case that drives a window or a process.

Carried from rounds 1 and 2, not re-established: the framer's probes G2 to G9 of `frame/design.md`, the coordinates of the shape case and of the README sections, and the readers of a definition's frontmatter. Also carried: the coordinates round 2 gave for the spawns of the inspector, which this round opened again with the same search. Every verdict below is this round's own.

The fix code reviewed is the two hunks of `3a8f23e20`. The paragraph at `skills/code-review/gate-to-pull-request.md:130-144` now names the issue body file in every spawn of the inspector the run makes. It lists three: the spawn it makes, each spawn again that the gate section gives, and the spawn after a merge from the base, which it cites from `skills/code-review/orchestration.md`. It writes the file before each such spawn where the spawning session's scratchpad lacks it. The sentence at `skills/code-review/orchestration.md:538-542` now names the file and cites the gate paragraph for it. The records in the range are the fold of `frame/design.md` *Scope* item 8 and H3, three rows of `frame/plan.md`, and `changelog.md` lines 6 and 14. The round read each of them against those two hunks.

## Findings

None.

## Confirmations

```iadd
confirms: round-2#1
```
What holds: an inspector spawned after a merge of the base, or by a later session, is now named the issue body file wherever `gh` cannot read the issue. Claimed in the close: the gate paragraph names the file in every spawn the run makes, the merge spawn among them, and writes it where the spawning session's scratchpad lacks it, while the merge sentence cites the gate paragraph. Found: `skills/code-review/gate-to-pull-request.md:133-140` reads "name `<scratchpad>/<work-item-id>/issue.md` in every spawn of the inspector the run makes: this one, each one again that this section gives, and the one after a merge from the base". It then reads "Before each such spawn, write the issue body there, as the session read it, where the scratchpad of the session that spawns does not hold the file, as before the first spawn and in a later session that resumes the run". `skills/code-review/orchestration.md:539-541` reads "spawns the inspector where one is owed, naming the issue body file" that the gate section *Orchestrator: from the preflight to the open pull request* gives (read). Both cited headings stand, at `skills/code-review/gate-to-pull-request.md:10` and `skills/code-review/orchestration.md:398` (executed, `grep -n '^#'`).

The round compared this with H3 at `frame/design.md:229` word for word. H3 asks for the file in each spawn of the run, a spawn again after a repair or after a merge from the base among them. It asks for a write before each spawn where the spawning session's scratchpad lacks the file, as before the first spawn and in a later session. It asks for no file where `gh` reads the issue. The paragraph holds each of these. The chosen rows at `frame/plan.md:53-54` place the write in the gate paragraph and the merge spawn's citation in a clause of its own sentence, and the build holds both (read).

The class the fix owed is the set of spawns of the inspector in the tree. The fix replaces no mechanism, the defect is no race, no mutation run is claimed, and round 2's finding carries no `recurs:` line, so no further list was owed. Round 2's search, run again at the target, printed the spawns again of the gate section at `skills/code-review/gate-to-pull-request.md:240`, `:253`, `:259`, `:262` and `:266`, which the paragraph's "each one again that this section gives" reaches. It also printed the merge spawn at `skills/code-review/orchestration.md:539`, which now names the file (executed, under *Probes*). A wider search printed one more passage that owes the inspector again, `skills/code-review/orchestration.md:559-564`. That passage covers a commit to the records after the verdict, and it sends its reader to the gate section for the spawn and the body's write, where the paragraph stands (executed, under *Probes*; read). The other lines it printed say a spawn is owed, place it in the order, or describe it, and make no spawn of their own. The search is a sample under contract rules 12 and 19: a spawn of the inspector worded without the words it searched for escapes it.

What matched: the records a later step acts on, against the fix. The fold of *Scope* item 8 at `frame/design.md:191-204` names the merge sentence of `skills/code-review/orchestration.md` as a unit, and the fix changed only the units item 8 names (executed, `git diff --stat a7115d8df d00efde9e`). `changelog.md:6` states the spawn after a merge from the base, a later session's write and the citation, and the `### Process changes` row at `changelog.md:14` states the write where the scratchpad lacks the file. Both agree with the two hunks (read). The *Judgments of the run* row at `frame/plan.md:110` routes round 2's finding to the fold and then the fix pass, and the range holds that order: `b4c17861f`, then `e4c10704c`, then `3a8f23e20` (read).

What matched: `gaps.md:13`, A9's row, still names the act that applies the promise first, the first spawn of the inspector in a run whose session reads its ticket through a connector or has no tracker. It also names that act's party, as A9's *Verifiable how* leaves the real path to that run. The row says round 1's fix pass changed the two units and does not name round 2's change to `skills/code-review/orchestration.md`. Its reader, the orchestrator of that run, would do nothing differently at that spawn, so the difference is no finding (read).

What matched: the round 2 close's claim that the suites over the changed files pass. The narrow modules that read the two changed files, with the shape case and the passage and line-wrap cases, passed at the target (executed, under *Probes*).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The real-path runs of `frame/design.md` A1 to A5 and the trial of A7, under the list with `NotebookEdit` | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:7-9` | the orchestrator, in its runs on the real path after the last round |
| A9 on the real path: the first spawn of the inspector in a run whose session reads its ticket through a connector or has no tracker | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:13` | the orchestrator of that run, at that spawn |
| The suite over the whole tree, the repository-wide lint and the typecheck: still `unverified`, which is the label the hand-back gives it | `agentory/threads/1796827005-agents-inherit-no-mcp-tools/gaps.md:14` | the orchestrator, in the broad gate |

This round leaves nothing open. What comes due is the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the spawn of the inspector after them.

## Probes

| Command | Result |
|---|---|
| `bin/test` over `tests/behaviour/test_docs_line_wrap.py`, `test_the_broad_gate_row_is_asked_for_and_runs_as_written.py`, `test_the_inspection_is_made_once_by_the_inspector.py`, `test_the_inspector_inspects.py`, `test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `test_waiver_decided_at_start.py`, and `tests/text/test_a_moved_rule_leaves_its_definition.py`, `test_a_parallel_agent_names_its_scratch_after_the_work_item.py`, `test_broad_gate_rule.py`, `test_review_axes.py`, `test_the_rules_have_one_owner.py`, `test_the_settings_have_a_front_door.py`, `test_no_passage_is_pasted_into_a_second_file.py`, `test_every_agent_reads_the_contract.py`, with `-q`, in the round's clone at d00efde9e. The modules are those `git grep -l` lists under `tests` as reading either changed file, with three added | `374 passed`, exit 0 |
| `git grep -n -i -E 'spawn(s\|ed\|ing)? (the )?.?inspector\|inspector again\|inspector.{0,20}spawn\|spawn of the inspector' -- skills agents docs hooks bin lib README.md README.ko.md CONTRIBUTING.md` at d00efde9e | the gate section's spawns at `skills/code-review/gate-to-pull-request.md:130`, `:133`, `:240`, `:253`, `:259`, `:262` and `:266`; `skills/code-review/orchestration.md:539`, `:546` and `:563`; and lines that say a spawn is owed or describe one |
| `git grep -n -i -E 'inspector' -- skills/code-review/orchestration.md skills/code-review/merge-round.md skills/code-review/gate-to-pull-request.md docs/running skills/verify/orchestration.md skills/implement/orchestration.md`, its lines filtered for `again\|owed\|owes\|spawn\|resum\|later session`, at d00efde9e | no spawn of the inspector beyond the first search's, and `skills/code-review/orchestration.md:559-564`, which cites the gate section |
| `git log --merges --oneline a7115d8df..d00efde9e` | nothing printed |
