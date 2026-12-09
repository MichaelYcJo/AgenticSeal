# Review round 3: 1796769425-a-late-question-holds-no-agentic-run

```iadd
target: 08a9e4fe9, fixes 4eb2d624b..08a9e4fe9
```

This is the verifying round over round 2's fix pass. The range holds four commits and no merge of the base. The fold `6e6bd6f27` adds G20, *Scope* item 14, S18 and A28 to A31. The fix `1f8754276` changes `templates/records/sdd-plan.md`, `skills/implement/framing.md` and `tests/text/test_a_frame_names_what_the_build_fills.py`, and the changelog fragment. `74e9f74eb` sets the Status cell of *Phases* row 3. `08a9e4fe9` writes round 2's two close blocks. The round read each commit's diff, the work item's records whole at the target, and the units the fix changed at the target. It reviewed no code outside the fix diff.

Carried from rounds 1 and 2 as coordinates only: where the checklist of `skills/implement/framing.md` *Rules* stands, that `_item` in `tests/text/test_a_frame_names_what_the_build_fills.py` finds an item by its lead on one line, and the commits phase 1 and phase 2 closed at. Every verdict below was reached this round.

## Findings

### 1. The plan says the template cell is built after the commit phase 3's Status cell names, and that commit is the one that builds it

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md:65`
evidence: executed `git log -L65,65:agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md 4eb2d624b..08a9e4fe9`, `git show 6e6bd6f27:agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md`, `git grep -n -o -E ".{0,80}(fix pass of round 2|Status cell names).{0,80}" -- agentory/threads/1796769425-a-late-question-holds-no-agentic-run ':!*/trail/rounds/*'`; read `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md:65`
regression: round-2#1
```

The unit is the *Verified by* cell and the Status cell of *Phases* row 3, at `frame/plan.md:65`. The fold `6e6bd6f27` wrote into the *Verified by* cell: "The template's cell of *Scope* item 14, which the fix pass of round 2 builds after the commit the Status cell names: the case of S18". The Status cell then named `f14f08dab`, phase 3's reflow, so the sentence was true. The fix pass's commit `74e9f74eb` moved the Status cell to `1f8754276f91143e761e44bdb49e3e2699bf055e`, the commit that builds the cell, and left the *Verified by* sentence as it stood. The frame's *Scope* item 14 and phase 3's *Delivers* cell put the template cell in phase 3. The fix built it there and named its commit as the phase's close, and the defect came from the Status edit, which did not reread the sentence beside it that named the old commit by role.

Why it matters: the sentence says what the work did, and when. At the target it says that the template cell was built after `1f8754276`, and `git log` shows that `1f8754276` itself built it. Step 4 of `agents/inspector.md` withholds the inspection on a frame sentence that says what the work does and that HEAD contradicts. A reader who checks out the Status commit to find the phase's work would look past it for the template cell.

The `git grep` printed this cell and two sentences of `frame/design.md` that speak of a Status cell in general, at lines 34 and 89, which hold. The answer to round 2's finding 1 says the Status cell names the commit that builds the item, which agrees with the fix below. The search is a sample on the sentence's words, since a statement of the timing in other words escapes it.

```markdown
The template's cell of *Scope* item 14, which the fix pass of round 2 builds at the commit the Status cell names: the case of S18, reading the cell in the tree.
```

The line replaces the sentence of the same opening in the *Verified by* cell of *Phases* row 3. The other sentences of the cell and the Status cell stay.

```iadd
verdict: fixed b70964f62
answer: Closed by the framer's fold `b70964f62`, not by the finding's paste. The paste kept the clause and said the fix pass of round 2 builds the template cell "at the commit the Status cell names"; the fold dropped the clause, so the *Verified by* cell of *Phases* row 3 now reads "The template's cell of *Scope* item 14: the case of S18, reading the cell in the tree.", with no statement of when it was built, which the Status cell `1f8754276f91143e761e44bdb49e3e2699bf055e` already states. The fold also rewrote the `left to the build` row on phase 3's leads to say "after those items", which no later Status edit makes false. The builder changed no code or text for this finding. Read of the range, run after the last commit `f544bcb65`: `bin/agentic range agentory/threads/1796769425-a-late-question-holds-no-agentic-run --from 201d1451d --out <scratch>/crafter-3/range4.txt --fix-pass` printed `agentic range: 201d1451d8b04a64a06a14ce3db0990f7ba2e31e..f544bcb65b9d3441067e23e84d01e74ab09dd685` and `wrote: ..., 116 lines`; read all 116 lines, which hold the fold's hunks of `frame/plan.md`, the `gaps.md` hunk and `gaps.md` and `changelog.md` whole. Sample: `git grep -n -I -e "builds after the commit" -e "it of a plugin agent" -- . ':!agentory/threads/*/trail'` printed nothing; the two phrases stand only in the round records (round-2.md:112, round-3.md:23), which keep what they said. Also repaired in its own commit `f544bcb65`: the answerer cell of the first row of `gaps.md` `## Not verified` now reads "at that first spawn of a plugin agent: it lists `<git-common-dir>/agentic-session-marks/` and says in its report whether its session's mark stands". No test ran: the pass changes a frame cell and a memo cell no case reads.
location: `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md`
```

## Confirmations

```iadd
confirms: round-2#1
```
What holds: the cell of `templates/records/sdd-plan.md` *Overlap with the release*, at line 27, now says that what another item has branched, framed or merged is stated with the date it was read at, as contract rule 19 states. It says that a commit is named beside the date only as the item **A commit the work item's own branch does not hold.** of `skills/implement/framing.md` *Each fact of the checklist is stated, or left to the build in so many words* allows. That lead stands on one line at `skills/implement/framing.md:254`. The diff of `1f8754276` changes that one sentence of the cell and keeps the others, so the cell holds S18 as `frame/design.md:90` states it and A28 as `frame/plan.md:45` chooses it. The fix replaced no mechanism and is no race, and the finding's block holds no `recurs:` line, so the close owes none of the lists of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*. The class is each text that tells a framer how to date a read of another item. Round 2's `git grep` on the offer's words, run again at the target, printed no offer outside the work item's records. It printed the checklist item, the new case's absence assertion, and lines on another subject in `skills/settle/SKILL.md:124`, `skills/settle/scripts/settle.py:1314` and `tests/text/test_the_rules_have_one_owner.py:1324`, as G20 names them. A wider search for "read at" and "it was read" beside "commit" or "date" over `skills`, `agents`, `templates` and `docs` printed no other such text. `agents/framer.md:183-186` asks a commit named in *Overlap with the release* to be read by command first, and does not contradict the cell. The case `test_the_plan_templates_overlap_cell_offers_a_commit_only_as_the_checklist_item_allows` asserts the date sentence, the citation by path, section and lead, and the absence of the old offer, and finds the lead through `_item`. Its `seen red` claim holds by reading: the cell at `4eb2d624b` lacks the date sentence the first assertion reads. The cases G20 names, in `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_the_set_a_work_item_always_has.py`, ran green. Executed and read.

```iadd
confirms: round-2#2
```
What holds: the item **A number set from runs, and the limits outside the repository.** at `skills/implement/framing.md:242-252` now finds the number "by reading each number the frame states, in *Scope*, a handover, a row of *Alternatives considered* and a cell of *Phases* among other places". That is the finding's paste, word for word, and the lead stays on one line. The class is each statement of the finding method. `git grep` at the target on the old words "a *Verified by* cell or a handover states" and "each number that *Scope*" printed only round 2's own record. The changelog fragment at `changelog.md:5` now states the method in the item's words. S15 at `frame/design.md:87` words no method, so no frame sentence is left behind. The two assertions the finding asked for stand in `test_a_number_set_from_runs_names_the_limits_outside_the_repository`. Their `seen red` claim holds by reading: the item at `4eb2d624b` holds neither string. Executed and read.

What matched: the fold `6e6bd6f27` beside the fix. G20 at `frame/design.md:35` names the search it ran and what it printed, and that search, run again, prints the same subjects. *Scope* item 14, S18, A28 to A31 and the `left to the build` rows at `frame/plan.md:56-57`, which the fold extends to the cell of S18, agree with the cell and the case at the target. `## Removes` at `frame/design.md:126` says the cell is a sentence changed in place, which the diff shows. *Phases* row 3's *Delivers* cell names *Scope* items 11, 13 and 14. The process row at `changelog.md:12` names the template cell beside the checklist. The Judgments row at `frame/plan.md:102` routes round 2's findings as the fold and the fix took them. Read.

What matched: the records of this work item at the target, read whole. `gaps.md` is unchanged by the range, and its row on a framer acting on phase 3's items covers no act a *Verified by* cell gives to a later party for the cell, since row 3 gives the cell to the case of S18 alone. *Overlap with the release* of this frame dates each read and names no commit of another branch, so it already follows the new cell. Read.

One text the round does not weigh as a finding: the case of round 2's finding 2 asserts "a row of *Alternatives considered*" and not "a cell of *Phases*", at `tests/text/test_a_frame_names_what_the_build_fills.py:194-195`. The frame states no finding method, so the case holds no fact the frame states there.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The harness firing the `Agent` entry and writing the mark in a real session, and the same session's late call then refused | `gaps.md` `## Not verified`, first row | the orchestrator of the run that loads the release carrying this work |
| A framer acting on the two checklist items of phase 3 | `gaps.md` `## Not verified`, the row on phase 3's items | the orchestrator, at the first frame it spawns under the release carrying this work |
| The new hooks, modules and cases on Linux and Windows | `.github/workflows/test.yml` | the pull request's CI |
| The suite over the whole tree, the repository-wide lint and the typecheck: `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, at the broad gate (contract rule 2) |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_frame_names_what_the_build_fills.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_cited_commit_outlives_the_squash.py -q`, in the worktree at `08a9e4fe9` | exit 0, 190 passed, 1 warning: `skills/code-review/SKILL.md:397` read as a contract citation in a spelling the citation check does not read, a file this branch does not change |
| `uvx ruff check` and `uvx ruff format --check` over `tests/text/test_a_frame_names_what_the_build_fills.py` | exit 0 for each |
| `git log --merges --oneline 4eb2d624b..08a9e4fe9` | printed nothing: the range holds no merge of the base |
