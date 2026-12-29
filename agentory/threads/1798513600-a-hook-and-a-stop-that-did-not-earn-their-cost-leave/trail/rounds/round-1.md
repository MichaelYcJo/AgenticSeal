# Review round 1: 1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave

```aicd
target: 627489e70a4f23307e0159510317549a1a7e1746 against origin/release/next
```

## Findings

### 1. The release note gives a lower bound as the number of notes that were acted on

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/changelog.md:3`, `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/frame/design.md:96`
evidence: executed `git grep -n -o -E '.{30}(were|was) acted on' -- agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave`, `gh issue view 2205 --comments`, `gh issue view 2208`
```

Why it matters: a user reads that 8 of 32 notes were acted on, and takes it that the other 24 were ignored. The reading does not say that. It counted a note where one of the next eight `Edit` calls changed a place the note named. It says under *Limits* that an edit made through a shell command was not counted, "so 8 of 32 is a lower bound". The body of #2208 says the same.

The command printed two places: the changelog's first entry, and the hook's row of `## Removes` in the frame, which `agentic pr-body` copies into the pull request body. The search is a sample. The fix pass writes the changelog, and the orchestrator rewrites the frame's row.

```markdown
changelog.md, in place of "It wrote 32 notes in the kept sessions read, and 8 of them were acted on.":

It wrote 32 notes in the kept sessions read. After 8 of them, one of the next eight `Edit` calls changed a place the note named. Edits made through a shell command were not counted, so 8 is a lower bound.

frame/design.md, in place of "8 of 32 notes were acted on.":

an `Edit` that followed was seen to act on 8 of 32 notes, a lower bound.
```

```aicd
verdict: fixed b18571687
answer: The finding holds: #2205's reading says under *Limits* that 8 of 32 is a lower bound. b18571687 writes the changelog's sentence as the paste-ready text has it, and bc4870f14 holds the frame's row. The evidence command, run after b18571687, prints only lines of `trail/rounds/round-1.md`, which quote the finding and its paste-ready fix and stay. Account of the read, for both findings: it ran at HEAD b18571687. `bin/agentic range agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave --from 627489e70a4f23307e0159510317549a1a7e1746 --out <scratch>/range.txt` printed `agentic range: 627489e70a4f23307e0159510317549a1a7e1746..b185716873c7197b638165a323a87a43a227d4a0`, `wrote: <scratch>/range.txt, 171 lines`, `bytes: 18628 in the file, 15314 in its hunks, 3104 in its records`, `bound: 40 lines, printed hunks cut at it: 0` and four `not printed whole:` lines for `routing.md` and the three frame files; the read reached line 171 of 171, and no statement was left to correct. The sample search was `git grep -n -E 'acted on 8|8 of (its |the )?32|32 notes|inspector to find|left by an' -- . ':!docs/experiments'`: `changelog.md`, `frame/design.md` and the *Failure direction* line of `frame/plan.md` hold the corrected sentences; the row of `frame/plan.md` *Alternatives considered* names the next round and no inspector, and stands; `trail/rounds/round-1.md` is the round's record; `skills/verify/scripts/mutation_copy.py`, `tests/run_tests.py` and `tests/test_run_tests.py` use `left by an` of something else. The sample did not reach a sentence that states either fact in other words. No case or code changed, so no suite ran; the `Fast checks` command exited 0.
location: `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/changelog.md:3`, `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/frame/design.md:96`
```

### 2. The release note says the inspector finds the copies an `Edit` left, and the inspector opens no record to look for them

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/changelog.md:3`, `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/frame/plan.md:29`
evidence: executed `git grep -n -o -E '.{60}inspector to find' -- agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave`, `git grep -n 'open no record to look for a note' -- agents/inspector.md`
```

Why it matters: the entry tells a user who still catches a copy now that the hook is gone, and one of the three parties it names does not look. The hook read a work item's records. `agents/inspector.md` *Rules*, the rule opening **A withhold names the change, and a record of the run is a note**, says of those records "You open no record to look for a note, except `user-flow.md`". The inspector reads the sentences of `changelog.md` alone against HEAD. #2208 names the party that changes the fact and the review, and no inspector.

The command printed two places: the changelog's first entry, and *The failure direction* of *Operational impact* in the plan, which `agentic pr-body` copies into the pull request body. The search is a sample. The fix pass writes the changelog, and the orchestrator rewrites the plan's sentence.

```markdown
changelog.md, in place of the entry's last sentence:

A copy left by an `Edit` is now for the writer's own search and the review round to find.

frame/plan.md, in place of "is for the writer's own search, the round and the inspector to find":

is for the writer's own search and the round to find
```

```aicd
verdict: fixed b18571687
answer: The finding holds: `agents/inspector.md` *Rules* has the inspector open no record to look for a note. b18571687 writes the changelog's last sentence as the paste-ready text has it, and bc4870f14 holds the plan's sentence. The first evidence command, run after b18571687, prints only a line of `trail/rounds/round-1.md`, which quotes the paste-ready fix and stays; the second prints the line of `agents/inspector.md` that states the rule, which stands. The account of the read is in the close block of finding 1.
location: `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/changelog.md:3`, `agentory/threads/1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave/frame/plan.md:29`
```

## Confirmations

What matched: the change does what #2208 asks. `hooks/hooks.json` holds no `PostToolUse` entry, so no hook runs after an `Edit` by a session or by a subagent. The search for the hook's name and its event prints nothing outside the records and `docs/experiments/`, where a dated measurement names the hook. The row #1612 sent has left `agentory/follow-up.md`, and each of the eleven rows removed there is one that the owner's comment on #2205 or #2206 says leaves.

What matched: the change does what #2209 asks. I read `skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md` and `skills/implement/decisions-after-the-frame.md` whole, and the parts of `skills/implement/SKILL.md`, `skills/code-review/orchestration.md`, `skills/code-review/the-rounds.md`, `agents/crafter.md`, `agents/framer.md` and `docs/running/the-agent-set.md` that route a finding or bind a builder. None has a fix pass or a builder wait because a part has no name in the frame. A finding goes to a framer where it leaves a design choice open, or by the regression table of `skills/code-review/the-rounds.md`. The item of `agentory/follow-up.md` that a builder does not build, in `skills/implement/SKILL.md` *1. Read the documents that outrank the code first*, is about added scope and not about a part a fix needs.

What matched: what worked before still works. `agentic replace` runs the same code as at the base, as the first probe shows. Compared word by word with the base, each paragraph that lost a clause keeps its other sentences, and each still has one reading. The rest of those hunks is rewrapping.

What matched: the tests protect the change. The breaks of the look and of the hook's registration under `## Probes` each turned a case red. They cover the links, the floor of a span, a word cut at an edge, a deletion, the order of the places and a second place in one record, which the removed test file held. The policy sentence phase 2 added is pinned too.

Cases that drive another program: none in `tests/lib/test_stale_copies.py` and `tests/skills/test_record_replace.py` (the changed cases call the module or the command's `main` in process), `tests/behaviour/test_chain_hooks_hardening.py` (reads `hooks/hooks.json` and the output of a `git ls-files` that has ended), `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `tests/text/test_a_later_round_resumes_its_agent.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_review_axes.py` and `tests/text/test_the_rules_have_one_owner.py` (the changed cases read documents)

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck | `gaps.md` `## Not verified`, row 1 | the orchestrator, by the broad run |
| The changed cases on Windows and Linux | `gaps.md` `## Not verified`, row 2 | the pull request checks |

## Probes

| Command | Result |
|---|---|
| `test_tmp_ast.py`, which parses `lib/stale_copies.py` and `skills/implement/scripts/record_replace.py` at `b88e0a926` and at the target, drops the docstrings and compares each top-level statement | the function `located` is the only difference, and it stands only at the base; `record_replace.py` has none |
| `git grep -n -i -E` over the words of R1 and R2 of `frame/design.md`, outside `agentory/threads` and `docs/experiments` | no line, exit 1 |
| `bin/agentic mutate lib/stale_copies.py` with 15 pairs, under `bin/test tests/lib/test_stale_copies.py tests/skills/test_record_replace.py -x -q -p no:xdist` | 15 red, 0 SURVIVED. The breaks: a link read as a record; a link at `threads/`, at the item and at the file not looked at; a linked root opened; the marker not asked; `trail/` and `inspection.md` accepted by `read_as`, and listed by `records`; each half of the span's floor; a cut word not joined before and after; the fallback of a deletion; one place for each record; the order reversed. The cases that failed stand in `Test_read_as`, `Test_records` and `Test_places` of `tests/lib/test_stale_copies.py`, each the one that names the behaviour broken |
| `bin/agentic mutate hooks/hooks.json`, a `PostToolUse` entry matched to `Edit` put back, under `bin/test tests/behaviour/test_chain_hooks_hardening.py -x -q -p no:xdist` | red, in `test_the_plugin_registers_its_hooks_and_writes_none_into_git` |
| `bin/agentic mutate docs/running/the-agent-set.md`, "A fix that needs a new part is no such case by itself." deleted, under `bin/test tests/text/test_the_rules_have_one_owner.py -x -q -p no:xdist` | red, in `test_a_gap_and_a_handover_the_build_could_not_keep_are_written_into_the_frame` |
