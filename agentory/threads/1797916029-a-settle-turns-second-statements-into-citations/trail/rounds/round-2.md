# Review round 2: 1797916029-a-settle-turns-second-statements-into-citations

```aicd
target: bd1353672, fixes e702bcd6e..bd1353672
```

This is a verifying round by the proofer of round 1, resumed. It reviewed the fix diff `e702bcd6e..bd1353672` in a new `git clone --no-local` at the target, written `<clone>` in the commands. The fixes are the frame's fold at `d7fac8562`, the fix at `d2e7c166d`, the changelog at `86f4ef6cd`, and `bd1353672`, which commits round 1's record with its closes. Carried from round 1 as coordinates and not re-derived: a rule file is what `skills/settle/scripts/rules.py#rule_files` lists, and the settle's procedure cases stand in `tests/text/test_settle_reads_before_it_removes.py`. Every verdict below was reached again at the target.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: step 8 now opens "Read the facts steps 4 and 5 read for a fact that more than one rule file states" (`skills/settle/SKILL.md:328-329`). That sentence and the step's list of those facts, which names each decision a promoted document adds (`:332-335`), now say the same thing. Step 12 says the read started from "the facts steps 4 and 5 read, the released work items' decisions and those of each promoted document, so a copy of any other fact was not read" (`:406-408`), which agrees with step 8. The two pins and the docstring of `tests/text/test_settle_reads_before_it_removes.py` (`:342-378`) follow. The changelog entry (`changelog.md:3`) names promoted documents. Round 1's `evidence:` search, run again at the target, prints only lines of round 1's own record. A second search on the wrapped and possessive forms (row 2 of `## Probes`) prints no narrow statement in the shipped files, the tests or the changelog. It does print one in the orchestrator's *Judgments of the run* row, which is a nit. Both searches are a sample under contract rules 12 and 19.

```aicd
confirms: round-1#2
```
What holds: in `frame/design.md`, A1 (`:60`) now reads the facts "steps 4 and 5 read, as row A2 gives them", H1 (`:82`) names promoted documents in the same words as step 12, and `## Removes` (`:112`) says "Step 8 reads only the facts steps 4 and 5 read (row A2)". So A1, A2, H1 and `## Removes` agree. The fold also rewrote the same fact in `frame/plan.md` *Alternatives considered* and *Phases*, `frame/questions.md` Q1 and `frame/grounding.md`, and each of those now names promoted documents. The fold left the orchestrator's *Judgments of the run* row alone, and that row is a nit. Round 1's `evidence:` search prints no frame line.

```aicd
confirms: round-1#3
```
What holds: step 8 now chooses the home "one of the rule files in which the search printed a line that states the fact" (`skills/settle/SKILL.md:348-350`). It ranks those files by the tests of row A4 (`:350-358`). Where a test names a file that states none of the fact, the step takes one of those files as a default (`:358-359`). So every citation points to a statement, and no branch of the home test leaves the fact stated nowhere. The fix replaced the home test, a mechanism, so this round read the close's list against the replaced lines. They handled the acting party's file, the file two parties share, the index's document, the default, two statements that disagree, and asking nobody. Each is kept, the first four now applied only among the files that state the fact. The item dropped, a home in a file that states none of the fact, is the defect round 1 found. The citation now names "the heading the home's statement stands under" (`:339-341`), and step 12's list of the home with its heading (`:403`) agrees. The frame's A3 and A4 (`frame/design.md:62-63`) and the dropped alternatives of `frame/grounding.md` state the same choice. The new pins of the candidate set and of the heading are in `tests/text/test_settle_reads_before_it_removes.py:355-357`. Their `agentic mutate` runs are a claim in the close, and this round accepts it on reading, because each pinned sentence is text that `e702bcd6e` does not hold.

What matched: whether what worked before still works at the seams the fix diff touches. The diff changes prose and two text cases. It wires in no call and removes no behaviour a case held, so no seam break was owed. `docs/checks/the-fold.md:79-80` now gives the later step's purpose, which matches the second row of `## Rule changes` and closes round 1's first nit. The modules that read `docs/checks/the-fold.md`, the procedure's step numbers and the docs' line wrap pass at the target, and every `check:` line holds (rows 1 and 3 of `## Probes`).

## Nits

| What differs | Location |
|---|---|
| The new sentence about the paste check's catch cites `b8e1ebaf7` as the repair of #2104. That commit is on no branch, so `git branch -a --contains b8e1ebaf7` prints nothing, and a fresh clone or the owner reading the body copied by `agentic pr-body` cannot open it. The repair reached the release branch as #2104's squash commit `9d4ce01cf` | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md` *Removes* |
| The *Phases* row's Delivers cell says "this phase rebuilds the home to row A4", and its Status cell still names `7b0d1b092`. That is the commit the same cell says let the home be any one file. The rebuild is round 1's fix at `d2e7c166d` | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/plan.md` *Phases* |
| The orchestrator's row of 2026-12-22 says the read "starts from the released work items' decisions". The fold had every other statement of that fact name promoted documents too, as steps 4 and 5 read them | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/plan.md:55` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a settle may start its read from the decisions steps 4 and 5 read, where the issue's *Asked* 1 says a settle reads the policy root. The build stands on Q1's default | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/questions.md` Q1 | the owner, through the orchestrator |
| Whether the next settle's pull request lists each fact it found stated twice, its home and its citations, which is the issue's *Done when* 1 | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/gaps.md` row 1 | a later act: the settling session of the first settle after the release that carries this work |
| The full suite, the repository-wide lint and the typecheck | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/gaps.md` row 2 | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F -e "released work items decided" -e "none of them decided" -- .` in `<clone>` at bd1353672 (round 1's `evidence:` line) | 16 lines, each in `trail/rounds/round-1.md`; none in the shipped files, the tests, the changelog or the frame |
| `git grep -n -E "released( work items?)?$\|released work items'? (decided\|decisions)" -- skills/settle/SKILL.md docs/checks/the-fold.md docs/releasing/release-checklist.md tests/text/test_settle_reads_before_it_removes.py <item>/changelog.md <item>/frame` in `<clone>`, `<item>` being the work item's directory | step 8's read is printed at `skills/settle/SKILL.md:407`, `frame/design.md:82`, `frame/grounding.md:10` and Q1 of `frame/questions.md`, and each of those names promoted documents beside the released work items. `frame/plan.md:55`, the *Judgments of the run* row, still names only "the released work items' decisions" (a nit). The other lines are about something other than step 8's read |
| `bin/test tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_whether_a_line_is_live_is_asked_by_what_the_line_does.py tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py -q` in `<clone>` | exit 0, 132 passed |
| `bin/agentic rules --check` in `<clone>` | exit 0, "all 236 check lines in 81 rule files hold"; its `not read` line names `skills/agent-contract/SKILL.md`, which this work item does not change |
| `git log -1 b8e1ebaf7` in `<clone>`, then `git branch -a --contains b8e1ebaf7` in the worktree | the clone does not know the commit; the worktree's repository holds it, but no branch contains it |
