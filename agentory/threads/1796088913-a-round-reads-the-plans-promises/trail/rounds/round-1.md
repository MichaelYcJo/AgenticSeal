# Review round 1: 1796088913-a-round-reads-the-plans-promises

```iadd
target: d7b21d9e against release/next
```

The first round, so the whole branch against the merge base `3ea40baa` is the target, and no earlier round carries a coordinate or a verdict here. This round runs the installed 0.44.0 proofer definition, as `frame/plan.md` D2 has it, so its finding blocks hold no `kind:` line. The branch's new texts were reviewed as the diff, never applied to this round.

## Findings

### 1. A finding with no `kind:` line is sent to the fix pass even where it stands in a frame file or in `pr.md`

```iadd
severity: should
location: `skills/code-review/orchestration.md:92-93`
evidence: read `skills/code-review/orchestration.md:68-93`, `skills/code-review/orchestration.md:527-536`, `skills/implement/orchestration.md:88-104`, `agentory/threads/1796088913-a-round-reads-the-plans-promises/frame/plan.md:25`; executed `git grep -n -F 'holds no `kind:`' d7b21d9e -- . ':!agentory/threads'`
```

Why it matters: the third bullet of the new routing paragraph sends "a finding whose block holds no `kind:` line" to the fix pass, whatever file the finding is located in. Such findings are not rare. D2 (`frame/plan.md:25`) says the records the tree holds, a work item in flight when a repository updates, and this item's own rounds hold no such line, and that a proofer that leaves it out is refused by nothing. Two rules the base already holds route a round finding by where it stands, and the bullet contradicts both:

- `skills/implement/orchestration.md:95` counts "a round finding located in a frame file" among the decisions folded "before the next crafter spawns or is resumed". By that rule the framer gets it before the fix pass. Under the bullet it reaches a crafter that does not edit frame files (`skills/code-review/orchestration.md:127-128`), and it comes back in the hand-back to be folded after the pass.
- `skills/code-review/orchestration.md:533-536` makes a round finding located in `pr.md` or `pr.<lang>.md` the orchestrator's repair, "since no crafter writes either", committed before the fix pass. Under the bullet it goes to a crafter that writes neither file.

An orchestrator that follows the bullet takes the wrong route for every finding of an older-release round that is located in a frame file or in `pr.md`. *Scope* item 10 routes only the six kinds ("A finding of another kind goes to the fix pass as that file states at this commit"). It names no route for a block with no kind, so the build chose this one. The repair keeps the routes the base gives such a finding, so it changes no handover and no `chosen` row. The search on the bullet's words printed `skills/code-review/orchestration.md:92` and a test docstring about the eval grader (`tests/evals/test_rule_cases.py:301`), which states no route. That search is a sample under contract rules 12 and 19, because it misses the same route stated in other words. No case pins the bullet's third line, so the fix owes no test edit.

```markdown
- A finding of any other kind goes to the fix pass, as this section
  states. A finding whose block holds no `kind:` line, as a record written
  before the field holds, goes where its `location:` sends it: one located
  in a frame file to the framer's fold, as `skills/implement/orchestration.md`
  *Orchestrator: the order inside a ticket* sends a round finding located
  in a frame file; one located in `routing.md`, `pr.md` or `pr.<lang>.md`
  to the orchestrator, which commits the repair before the fix pass; and
  any other to the fix pass.
```

```iadd
verdict: fixed c9e714b8
answer: The finding holds. *Scope* item 10 sends a finding of another kind to the fix pass "as that file states at this commit", and at `3ea40baa` that file sends a finding located in `pr.md` or `pr.<lang>.md` to the orchestrator, while `skills/implement/orchestration.md` sends one located in a frame file to the fold; the bullet built in phase 2 dropped both routes for a block with no `kind:` line. The paste-ready bullet was read against the frame and not applied as given: it restated, for routing.md and pr.md, the routes the bullet above already gives a record H2 names, which is a second statement of one fact. The fix, in its own words, routes a finding of another kind and a finding with no `kind:` line by its `location:`: one located in a record the `acted-on record` bullet names goes as that bullet sends it, one located elsewhere in a frame file goes to the framer's fold as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* sends a round finding located in a frame file, and any other goes to the fix pass. The fix covers a finding of another kind too, since a finding located in a frame file outside H2's sections met the same route. The evidence command, `git grep -n -F 'holds no `kind:`' -- . ':!agentory/threads'`, run again at `c9e714b8`, prints `skills/code-review/orchestration.md:92`, the fixed bullet, and `tests/evals/test_rule_cases.py:301`, a docstring about the grader that states no route; it is a sample under contract rules 12 and 19. No case pins the bullet, and the fix adds no case: the route is no promise of *User scenarios & acceptance*. `bin/test tests/text tests/behaviour -q` passed 948 and skipped 11, and `bin/test tests/skills/test_chain_check.py tests/skills/test_pr_merge.py -q`, the other test files that name the changed file, passed 298 (executed).
```

### 2. The pull request body says the work "takes out the rules below", and nothing below names those rules or what they caught

```iadd
severity: must
location: `agentory/threads/1796088913-a-round-reads-the-plans-promises/pr.md:8-9`
evidence: executed `bin/agentic pr-body --body body.md --base 3ea40baa agentory/threads/1796088913-a-round-reads-the-plans-promises` in the clone at `d7b21d9e`, the body written to the round's scratch directory; executed `git grep -n -F 'takes out the rules below' d7b21d9e -- agentory/threads/1796088913-a-round-reads-the-plans-promises`; read `CONTRIBUTING.md` *What a change to a gate must carry*, `agentory/threads/1796088913-a-round-reads-the-plans-promises/frame/design.md:16`, `agentory/threads/1796088913-a-round-reads-the-plans-promises/frame/design.md:134-142`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* asks a pull request that adds a mechanism to name the mechanism it removes, "and with either answer what that one caught against what it costs". It also says the two items no suite reports on, the prompt budget and what a change removes, "are answered in the pull request body or they are not answered". The frame's Grounding row on that section (`frame/design.md:16`) gives `## Removes` the job of holding these grounds "for `pr.md` to quote". `pr.md:9` quotes the first two sentences of the `## Removes` lead, and the second ends "In return it takes out the rules below." The body that `agentic pr-body` composes at `d7b21d9e` copies no part of `frame/design.md`. Below that quote come the attribution line and the records' copy: the changelog fragment, *Phases*, `gaps.md` and `frame/questions.md`. So the body promises a list of removed rules and never gives it. The five `Removes` rows (`frame/design.md:138-142`) and the lead's third sentence, the catch record against the cost, are on no line of the body. `pr.md:8` ends "What the work removes in return is `frame/design.md` `## Removes`", which also points the reader outside the body. The changelog fragment in the body names two of the five removals, the rule on every record and the four axis rows, and gives the 121 of 214 cost. It gives no catch record. The issue cites #1681, whose round 1 raised this same omission in a `pr.md` as a `must`. The search on the quoted words printed `frame/design.md:134` and `pr.md:9`. In `frame/design.md` "below" is true, so the fix leaves that line as it is. The search is a sample under contract rules 12 and 19.

The quotes below replace line 9. Each one is a `Removes` cell, or a sentence of the first `## Rule changes` item that holds the catch record and the cost. As a probe, the lines were put into the clone's `pr.md` and `bin/agentic pr-body` composed the body with exit 0. That shows each quote's words stand in the file its path names once whitespace is collapsed. Line 8 can stay, since the list now stands above it in the body.

```markdown
- "The work adds one field with its shape, one row of the run's table and one grader." (`frame/design.md` *Removes*)
- "The rule that every sentence of the work item's records that the target contradicts is a finding located in the file that holds it" (`frame/design.md` *Removes*)
- "The finding on the method of the implementer's account of its read, raised even where every instance was fixed" (`frame/design.md` *Removes*)
- "The rows *Record against the code*, *Record against record*, *Record against another work item's frame* and *Figure against its text*, and the paragraph under the table that says which records they are walked over" (`frame/design.md` *Removes*)
- "The sentence that stage 1 governs the phase records and `gaps.md` as the implementer's account" (`frame/design.md` *Removes*)
- "The policy paragraph that a round compares the work item's records with the code, with each other, with the other work items' frames and with their own figures" (`frame/design.md` *Removes*)
- "In releases 0.0.2 to 0.0.4 of that repository, 8 of the 17 findings a first round missed compared a record with a fact or with another record (#1615), which is why the bound keeps the records a reader still acts on." (`frame/design.md` *Rule changes*)
- "One release of a repository that runs the chain left 214 findings in its round records, and 121 of them were located in the work items' own records, which that release's settle then rewrote or removed (#1703)." (`frame/design.md` *Rule changes*)
```

```iadd
verdict: fixed bbdd382f
answer: The finding holds, and `pr.md` is the orchestrator's to repair, since no crafter writes it (`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*). The orchestrator committed the repair at `bbdd382f` before this pass: line 9 now quotes the first sentence of the `## Removes` lead, each of its five rows, and the two sentences of the first `## Rule changes` item that hold the catch record and the cost, as the paste-ready fix gave them, and the orchestrator reports that `bin/agentic pr-body` exited 0 on it. This pass read the commit's hunk in the range and did not re-run `agentic pr-body`. The evidence search, `git grep -n -F 'takes out the rules below' -- agentory/threads/1796088913-a-round-reads-the-plans-promises`, run again at `c9e714b8`, prints `frame/design.md:134`, where "below" is true, and lines of this round record, which quote the words; it prints no line of `pr.md` (executed).
```

## Confirmations

What matched: H1 and H6 stand in `lib/fields.py:78`, `lib/fields.py:97-104` and `lib/fields.py:162-168`. There is one `kind:` key that takes one of the six values, spelt and ordered as H1 gives them, `AT_MOST_ONE`, and a refusal that names the six. `templates/records/sdd-round.md:13` shows the line second, as H1 asks. The six reader cases, the two refusal cases, the no-kind case, the chain check case and the body case pass (executed, below). Phase 1's mutation table was read and not re-run.

What matched: H2's lead, its records and the keeper of each stand word for word in `agents/proofer.md:125-172`. That includes the citation of `skills/implement/SKILL.md` *3. The SDD file set* and of *Orchestrator: the order inside a ticket*, the reader-would-act-wrongly bound, and the dated-frame reading kept as it stood at `3ea40baa` (read). The keepers agree with the `Written by` cells of `skills/implement/SKILL.md` *3. The SDD file set* (read).

What matched: H3's row stands after the `Location` row in `skills/verify/orchestration.md:241` and names no command. H4's two leads and H5's headings stand in `skills/code-review/SKILL.md` (read). `stage 2` stood nowhere at `3ea40baa`, so H5 keeps nothing there that the branch could lose.

What matched: *Scope* items 2 to 9 stand in `skills/code-review/SKILL.md:22-94`, `skills/code-review/SKILL.md:150-156` and `skills/code-review/SKILL.md:243-302`. The `kind:` precedence there follows H1's order, and the refusal sentence names the two lines the reader counts as `ONE`, as phase 2's record says of `0fd513a8` (read). *Scope* items 10, 11 and 13 stand in `skills/code-review/orchestration.md:68-93`, `skills/code-review/orchestration.md:173`, `skills/code-review/orchestration.md:202`, `agents/inspector.md:148-149`, `agentory/follow-up.md:47` and `skills/implement/orchestration.md:583-585` (read). D15's routes for a `frame/questions.md` row and a keep file stand at `skills/code-review/orchestration.md:84-91`, as the fold at `22d0f646` states (read).

What matched: the phase 2 claim that the search under `frame/plan.md` *Phases* prints no line. Run at `d7b21d9e`, it exited 1 with no line, and at `3ea40baa` it found the 11 lines G6 counts across five files (executed). The claim that `chain_check.py --worktree` prints no repeat notice at `frame/design.md` holds at `d7b21d9e` as well. The run printed only the lines for the rounds, the gate record and the inspection still to come, and exited 0 (executed).

What matched: the three `## Rule changes` `from` texts stand in the policy root as written. They are `docs/running/the-agent-set.md:216-223` and `docs/forms/the-round-record.md:14` and `docs/forms/the-round-record.md:21` (read). No other unsettled design in the tree rewrites those sentences. The rule changes of `1796076730-a-frame-says-what-it-leaves-to-the-build` on the same section already stand in `docs/running/the-agent-set.md:204` (executed `git grep`).

What matched: the changelog's statement of the compatibility break and its two remedies. `agentic pr-checks` takes `install` and `remove`, and `templates/setup/hygiene.yml:9-12` says the pin moves by an edit or by remove and install (executed `bin/agentic pr-checks --help`; read).

What matched: the existing eval graders read a finding block by its `severity:` opener and a `location:` line anywhere, so a `kind:` line second breaks none of them (`evals/scripts/behaviour.py:81-84`, the `truth-` graders of `evals/behaviour/proofer/rule-proofer-one-finding/graders/`, read). `shape-kind.md` matches the generator's output, and `tests/evals/test_rule_cases.py` passes (executed).

`frame/plan.md` *Overlap with the release* says that the one file this work and #1705 may both touch is `skills/implement/orchestration.md`. #1705's branch at `fceadb7b` does not change that file. It does change `tests/text/test_a_moved_rule_leaves_its_definition.py`, which this branch changes too, in another hunk. `git merge-tree` of the two tips in the clone exited 0, so the row's ground, a merge that "brings no conflict into this branch's files", holds, and so does its order. The sentence speaks of #1705 as framed on 2026-12-01, and the target holds none of #1705's work, so this is no finding.

The name of `tests/text/test_review_axes.py:303`, `test_the_review_skill_says_once_what_a_round_does_not_review`, claims that the paragraph is stated once. The case pins only that the paragraph is present. The case holds the S6 fact it names, and no reader acts on "once", so this round names the gap here and opens no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. This round ran the changed test modules, the citation, rule-owner and words-only text modules, and `agentic rules --check`; the suite stays `unverified` | the tree at `d7b21d9e` | the orchestrator, once the rounds settle |
| Phase 1's and phase 2's phase-boundary sets (2495 and 2373 passed) and phase 2's `bin/test tests/text tests/behaviour tests/evals -q` (1137 passed), each a claim this round did not re-run | `agentory/threads/1796088913-a-round-reads-the-plans-promises/trail/phases/phase-1.md:34`, `agentory/threads/1796088913-a-round-reads-the-plans-promises/trail/phases/phase-2.md:53-55` | the orchestrator's broad run |
| The `kind:` key and the texts' cases on Linux and Windows | `agentory/threads/1796088913-a-round-reads-the-plans-promises/gaps.md:8` | the orchestrator, by the `tests` workflow's legs |
| S8, S9 and S12: what a proofer spawned from the branch's definition writes, and the count by kind, by the eval run of `frame/plan.md` *Phases* row 2 | `agentory/threads/1796088913-a-round-reads-the-plans-promises/gaps.md:9` | the orchestrator, after the rounds |
| Q1, whether the kind stands inside the block given the older pinned check; the build stands on its default | `agentory/threads/1796088913-a-round-reads-the-plans-promises/frame/questions.md:23` | a person, the owner |
| `skills/code-review/gate-to-pull-request.md` whole, and `skills/code-review/orchestration.md:320-440` and from line 545, were searched for the old read and not read end to end; the Phases row 2 cell has the round read each file of `skills/code-review/` whole | those files at `d7b21d9e` | the orchestrator, which weighs whether a later round reads them |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_fields.py tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/evals/test_rule_cases.py tests/text/test_review_axes.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_segment_feeds_the_flow_log.py -q` in the clone at `d7b21d9e` | exit 0, 556 passed |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_rules_have_one_owner.py tests/text/test_the_record_is_written_in_words.py -q` in the clone | exit 0, 135 passed, one warning at `skills/code-review/SKILL.md:345`, the near miss phase 2 names |
| `bin/agentic rules --check` in the clone | exit 0, "all 190 check lines in 69 rule files hold" |
| `python3 skills/code-review/scripts/chain_check.py --baseline 3ea40baa --root . --worktree` in the branch worktree | exit 0; lines only for the rounds, `trail/gate.md` and `inspection.md` still to come; no notice at `frame/design.md` |
| the search under `frame/plan.md` *Phases*, run at `d7b21d9e` and, as `git grep -c`, at `3ea40baa` | no line and exit 1 at the target; 11 lines in five files at the base |
| `bin/agentic pr-body --body body.md --base 3ea40baa agentory/threads/1796088913-a-round-reads-the-plans-promises` in the clone, then again with finding 2's quotes put into the clone's `pr.md`, which `git checkout` then restored | exit 0 both times; the first body holds no line of `frame/design.md` `## Removes` below the quote that says "below" |
| `git merge-tree --write-tree --name-only d7b21d9e fceadb7b` in the clone, after fetching #1705's branch into it | exit 0, no conflict |
