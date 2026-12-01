# Review round 1: 1796161677-a-fold-reaches-every-statement

```iadd
target: f84b2952e against 806484e08
```

The round reviewed the branch's range `806484e08..f84b2952e`: the rewritten paragraph of `skills/implement/orchestration.md`, the citation in `skills/code-review/gate-to-pull-request.md`, rule 40 of `tests/text/test_the_rules_have_one_owner.py`, and the work item's records at the target, the frame as the fold at `d4bb0a713` left it. This is the first round, so no fact is carried from an earlier record: every coordinate below was opened at the target.

## Findings

### 1. The paragraph binds every change of the orchestrator's own to a record statement, then lists the commits it means, and the list leaves out repairs the same section gives the orchestrator

```iadd
severity: should
kind: frame gap
location: `skills/implement/orchestration.md:178`, `skills/implement/orchestration.md:183`
evidence: read `skills/implement/orchestration.md:110`, `skills/implement/orchestration.md:178-186`, `skills/implement/orchestration.md:234-238`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:20`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:53`; executed `git grep -n -F -e "withheld\` verdict names" f84b2952e -- skills agentory/threads/1796161677-a-fold-reaches-every-statement tests`, `grep -n "framer's hand-back" skills/implement/orchestration.md`
```

Why it matters: the paragraph opens with a rule for every such commit, "Before the orchestrator commits a change of its own to a statement the work item's records hold, it searches" (`skills/implement/orchestration.md:178`). Its next sentence then names the commits: "Such a commit is a fold of a statement a crafter's hand-back names, a narrowing among them, or a repair it makes in a record that a round's finding or the inspector's `withheld` verdict names" (`:183-186`). The same section gives the orchestrator two more changes of its own to statements the records hold. One is the repair of `routing.md` or `pr.md` after a framer's hand-back: "A statement the framer's hand-back names in `routing.md` or `pr.md` is the orchestrator's to repair" (`:110-111`). The other is the correction of a *Judgments of the run* row "where the framer's hand-back, a round's finding or the inspector's verdict names a defect in it" (`:234-236`). By the opening sentence the orchestrator searches before either commit. By the list it does not, since neither source is a crafter's hand-back, a round's finding or a `withheld` verdict. So the orchestrator reads the rule two ways at exactly the commits where the issue says statements were missed.

The frame does not settle it. D2 (`frame/plan.md:20`) and A1 (`frame/design.md:53`) carry the same pair: a universal opening, "each commit of the orchestrator's own that changes a statement the work item's records hold", then a list that names two sources of a repair. The fold at `d4bb0a713` narrowed D2 from "a repair of a record the orchestrator writes" to the two sources, and no row says whether a repair after a framer's hand-back takes the search. The build took the frame's wording, so the choice shows in the shipped paragraph.

The `git grep` above printed the statements of the list: `skills/implement/orchestration.md:183-186`, `frame/design.md:53` (A1), `frame/plan.md:20` (D2), the *Process changes* row of `changelog.md:9`, and the pinned phrase of rule 40 at `tests/text/test_the_rules_have_one_owner.py:588-591`. A search on these words is a sample under contract rules 12 and 19, and a statement of the list in other words escapes it. The framer's answer reaches each of them.

```text
The choice the frame leaves open: which of the orchestrator's own commits to
a work item's records take the search. Either the list names every source of
such a commit the section gives the orchestrator (a framer's hand-back naming
a statement in routing.md or pr.md, and a defect named in a Judgments row,
besides a crafter's hand-back, a round's finding and a withheld verdict), or
the opening sentence names only the listed commits, so the paragraph has one
reading.
```

```iadd
verdict: fixed bcefceeb0
location: `skills/implement/orchestration.md:183-188`, `tests/text/test_the_rules_have_one_owner.py:587-595`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:3`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:9`
answer: Built to the framer's fold at 99b563e4e (A1, D2 and the new rejected row): the paragraph now reads "The search binds each such commit, whatever names the statement", gives the fold, the narrowing and a repair that a framer's hand-back, a round's finding or the inspector's verdict names as "examples of such a commit, not a closed list", and adds "A commit that only adds a row or a record changes no statement and takes no search"; the Fixed item and the Process changes row of changelog.md carry the same facts (row's duplicated Why cell corrected in 26dc100f4), and 29b4a5990 rewrapped the paragraph's last lines to the wrap limit. Rule 40 pins the three new sentences in place of the old list's two phrases; it was seen red against bcefceeb0's parent text (test_the_owner_states_the_rule[40 ...] named the eight new phrases missing), and `agentic mutate` turned "are examples of such a commit, not a closed list." into "are the commits it binds." and "takes no search" into "takes the search too", each red, no mutant survived. The finding's command rerun at 26dc100f4, `git grep -n -F -e "withheld\` verdict names" HEAD -- skills agentory/threads/1796161677-a-fold-reaches-every-statement tests`, prints only `trail/rounds/round-1.md:20` and `:47`, this record's quotes of the old text, which stand as what the round read; frame/design.md A1 and frame/plan.md D2 no longer hold the phrase after 99b563e4e.
```

### 2. A frame sentence the search prints during a repair has no route, and that is the issue's own case

```iadd
severity: should
kind: frame gap
location: `skills/implement/orchestration.md:188-193`
evidence: read `skills/implement/orchestration.md:107-134`, `skills/implement/orchestration.md:188-198`, `skills/code-review/gate-to-pull-request.md:178-186`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:19`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:54`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:22`; executed `git grep -n -F -e 'to a fix pass' f84b2952e -- skills/implement/orchestration.md agentory/threads/1796161677-a-fold-reaches-every-statement`
```

Why it matters: A2's *Verifiable how* cell gives the proofer this reading: "whether the routes agree with the paragraphs above". They do not agree in one case. The paragraph has the orchestrator correct a printed place "that it may change itself, by the paragraph opening **The framer writes a decision's fold** or by the file that gives it the repair" (`:188-190`). It sends "each other such place" to two routes only: "a handover or a `chosen` row to the framer, and a statement in a file the crafter writes to a fix pass" (`:191-193`). The body's reasons match those routes (`:197-198`).

Take a repair after a `withheld` verdict, which `skills/code-review/gate-to-pull-request.md:178-186` gives the orchestrator for "a phase record, the changelog fragment or `pr.md`". Suppose the search prints a sentence of *Scope*, *Phases* or *Technical context* in a frame file stating the same false fact. The paragraph opening **The framer writes a decision's fold** gives the orchestrator a frame fold only "of a statement a crafter's hand-back names" (`:127-128`), so the orchestrator may not change the sentence itself. D7 says the same (`frame/plan.md:22`), since the file that gives a repair after a `withheld` verdict names no frame file. The sentence is neither a handover nor a `chosen` row, and no crafter writes it, so neither listed route takes it. G4 (`frame/design.md:19`) is this case: the second statement the first repair missed was a sentence of `frame/plan.md`, corrected by `a0088b87` after the inspector withheld again. Under the new paragraph an orchestrator either corrects it without a rule that lets it, or holds it without a route, and the body's reason list has no entry for either act.

The frame does not settle it. A2 (`frame/design.md:54`) and D7 list the same two routes, and no row says where a frame sentence goes when the orchestrator meets it in a repair. The `git grep` above printed the route list at `skills/implement/orchestration.md:130`, `:193` and `:198`, `frame/design.md:54` (A2) and `:65` (H1), `frame/plan.md:22-23` (D7 and the row it rejected), `changelog.md:3`, and `trail/phases/phase-1.md:7`, a record no later step acts on. A search on these words is a sample under contract rules 12 and 19.

```text
The choice the frame leaves open: where a frame sentence outside a handover
and a chosen row goes when the search of a repair prints it. Either the
orchestrator corrects it in the repair's commit, which a rule must then give
it, or it goes to the framer as a decision before the next spawn, with the
body's reason "goes to the framer". The answer reaches the route list, the
reason list of H1 and the changelog fragment alike.
```

```iadd
verdict: fixed bcefceeb0
location: `skills/implement/orchestration.md:190-199`, `tests/text/test_the_rules_have_one_owner.py:596-603`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:3`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:9`
answer: Built to the framer's fold at 99b563e4e (A2, D7 and the new rejected row), which chose the second option: the paragraph names the three kinds of place the orchestrator may change itself, "a record it writes itself, which is `routing.md`, `pr.md` or one of its rows of `frame/plan.md` *Judgments of the run*", a statement the paragraph opening **The framer writes a decision's fold** gives it to fold, and in a repair a record the file giving the repair lets it change, then gives each other place one of two routes: "A place in a frame file goes to the framer as a decision: a handover, a `chosen` row, and a sentence of *Scope* or *Phases* that the search prints during a repair are among them", and a statement in a file the crafter writes to a fix pass. H1's reason "goes to the framer" already names that route, so the reason list stands. changelog.md's Fixed item and Process changes row carry the same routes. Rule 40 pins the list of the orchestrator's own records, the frame-file route and the repair's *Scope* or *Phases* sentence; seen red against bcefceeb0's parent text, and `agentic mutate` turned "A place in a frame file goes to the framer as a decision" into "...goes to a fix pass" and "`routing.md`, `pr.md` or one of its rows" into "`routing.md` or `pr.md`, not one of its rows", each red, no mutant survived. The finding's command rerun at 26dc100f4, `git grep -n -F -e 'to a fix pass' HEAD -- skills/implement/orchestration.md agentory/threads/1796161677-a-fold-reaches-every-statement`, prints: `skills/implement/orchestration.md:130`, the paragraph opening **The framer writes a decision's fold**, which states the fix-pass route for a file the crafter writes and is the rule the new sentence follows; `:199`, the new sentence; `changelog.md:3` and `:9`, rewritten here; `frame/design.md:54` (A2) and `:65` (H1) and `frame/plan.md:23` (D7) and `:25` (the rejected row on A2's old reading), the framer's, which now state the two routes; `trail/phases/phase-1.md:7` and `trail/rounds/round-1.md:42` and `:45`, records of what a party read, which stand.
```

### 3. The paragraph has trail/ places stay as they are, while the repair it binds rewrites a phase record under trail/

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:65`, `skills/implement/orchestration.md:198-200`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:3`
evidence: read `skills/implement/orchestration.md:183-200`, `skills/code-review/gate-to-pull-request.md:178-186`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:22`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:24`; executed `git grep -n -F -e 'what a party read' f84b2952e -- skills agentory/threads/1796161677-a-fold-reaches-every-statement tests`
```

Why it matters: the paragraph binds a repair after the inspector's `withheld` verdict (`skills/implement/orchestration.md:184-186`). The file that gives that repair names "a phase record" first among the records the orchestrator repairs (`skills/code-review/gate-to-pull-request.md:181-182`), and every phase record stands under `trail/phases/`. D7 (`frame/plan.md:22`) has the orchestrator correct in that commit each printed place the file giving the repair lets it change, a phase record among them. The paragraph then says of every place "under `trail/` or in `inspection.md`" that they "record what a party read and stay as they are" (`:199-200`). H1 says the same: "A place under `trail/` or in `inspection.md` records what a party read, stays, and is not named" (`frame/design.md:65`).

So when the inspector withholds on a claim of `trail/phases/phase-1.md`, and the search prints a second statement of the claim in the same phase record or in another one, the paragraph both has the orchestrator correct it and has it stay. An orchestrator that reads the last clause leaves it, and the inspector withholds again: the miss this work exists to stop. The fold at `d4bb0a713` wrote D7 and left H1 and D3's grounds (`frame/plan.md:24`, "`trail/` and `inspection.md` quote what a party read") unchanged.

The `git grep` above printed the clause at `skills/implement/orchestration.md:200`, `frame/design.md:65` (H1), `frame/plan.md:24` (D3), and `changelog.md:3`. It also printed `frame/design.md:18` (G3, a dated statement of the hook) and `routing.md:17`, which state other facts. A search on these words is a sample under contract rules 12 and 19. H1 is the framer's, and the paragraph and `changelog.md` follow it once the framer has written it. Rule 40 pins "outside `trail/` and `inspection.md` that the commit leaves unchanged, each with its reason", which the fix below keeps.

```markdown
<!-- skills/implement/orchestration.md, the sentence opening "It names no place the commit changed" -->
It names no place the commit changed, which `git show <commit>` shows, and
no place under `trail/` or in `inspection.md` that the commit leaves, which
record what a party read. A statement of the fact in a phase record that
the file giving the repair lets the orchestrator change is corrected in the
commit like any other such place.

<!-- frame/design.md H1, the last sentence of the Handover cell -->
A place under `trail/` or in `inspection.md` that the commit leaves records what a party read and is not named; a statement in a phase record that the file giving a repair lets the orchestrator change is corrected in the commit (D7)

<!-- changelog.md, the clause "outside `trail/` and `inspection.md`, which record what a party read" -->
outside `trail/` and `inspection.md`, which record what a party read, though a statement in a phase record the repair may change is corrected in the commit
```

```iadd
verdict: fixed bcefceeb0
location: `skills/implement/orchestration.md:205-209`, `tests/text/test_the_rules_have_one_owner.py:610-613`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:3`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:9`
answer: H1 and D3 are the framer's and were folded at 99b563e4e in its own words; the paste-ready fix was read against that fold and written in the fold's words, not pasted. The paragraph now reads "It names no place the commit changed, which `git show <commit>` shows, a statement of a phase record that a repair corrects among them. It names no place under `trail/` or in `inspection.md` that the commit leaves, since such a place records what a party read or did", and "stay as they are" is gone; that a repair corrects a phase record's statement is the D7 clause "in a repair, a record that the file giving the repair lets it change", so the paste-ready fix's second sentence is not written again. changelog.md's Fixed item names the trail clause with the same scope, and its Process changes row excepts "a place under `trail/` or in `inspection.md`" only from what the body names. Rule 40 keeps the pin "outside `trail/` and `inspection.md` that the commit leaves unchanged, each with its reason" and adds the two new clauses; seen red against bcefceeb0's parent text, and `agentic mutate` turned "that the commit leaves" after `inspection.md` into ", and those places stay" and "corrects among them" into "corrects aside", each red, no mutant survived. The finding's command rerun at 26dc100f4, `git grep -n -F -e 'what a party read' HEAD -- skills agentory/threads/1796161677-a-fold-reaches-every-statement tests`, prints: `changelog.md:3`, the new clause "records what a party read or did"; `frame/design.md:65` (H1) and `frame/plan.md:26` (D3), the framer's, now scoped to a place the commit leaves; `frame/design.md:18` (G3, dated, the hook's own rule) and `routing.md:17`, which state other facts; `trail/rounds/round-1.md:66`, `:69`, `:71`, `:79`, `:84` and `:86`, this record's quotes and paste-ready fix, which stand. `skills/implement/orchestration.md` no longer prints, since its clause reads "records what a party read or did" after a line break.
```

### 4. pr.md does not carry what the added step removes, which the contribution guide asks the body of a pull request that adds a rule to answer

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796161677-a-fold-reaches-every-statement/pr.md:3-8`
evidence: read `CONTRIBUTING.md:399-406`, `CONTRIBUTING.md:423-426`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:78`; executed `bin/agentic pr-body --body ../body.md --base 806484e08 agentory/threads/1796161677-a-fold-reaches-every-statement`, `git grep -n -i "removes\|prompt budget" -- 'agentory/threads/*/pr.md'`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* says "A pull request that adds a mechanism (a gate, a checker, a hook, a CI step, a rule) names the existing one it removes, or says why none can go, and with either answer what that one caught against what it costs", and that this is "answered in the pull request body or they are not answered" (`CONTRIBUTING.md:399-406`, `:423-426`). This repository's `CLAUDE.md` names that section as where its pull requests answer `skills/core/SKILL.md` *The rule a mechanism is kept against*. The work adds a step to a rule: a search and an account in the commit body before every such commit. Its own `## Removes` second row treats it as an addition: "nothing in return for the search and the account the work adds" (`frame/design.md:78`). The body `agentic pr-body` composed at the target holds no `## Removes` text: its records copy carries the changelog fragment, *Phases*, `gaps.md` and `frame/questions.md`. `pr.md` quotes the title prefix, D5 and Q1, and nothing of `## Removes`. So the owner reads a body that never says what the step costs or why nothing goes in return. Its one nearby sentence, the prefix grounds' "rather than adding a behaviour", points the other way. Other work items of this tree quote their `## Removes` in `pr.md`, as the `git grep` above printed for `1796017518-a-person-delegates-the-merge` and `1796092202-a-fix-pass-covers-the-class`.

The fix quotes the row as `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* shapes a quote: one line per cell, the naming cell first. The quoted words stand in `frame/design.md:78` as written.

```markdown
- "nothing in return for the search and the account the work adds" (`frame/design.md` *Removes*)
- "Nothing can go. The read after the commit is the one method of contract rule 12 that makes the list whole, and a search on words is a sample. Contract rule 19 binds every agent and not the orchestrator alone. The hook of G3 finds a copy in the same words, which the search does not replace at an edit. No record at hand counts what the read after the commit caught, and the row of `agentory/follow-up.md` that #1614 sent there has the next release's classification read the narrowing" (`frame/design.md` *Removes*)
```

```iadd
verdict: fixed a6171f152
answer: The orchestrator made the repair in a6171f152, which added the paste-ready fix's two lines to pr.md after the D5 lines, and its body holds the search the paragraph asks for: `grep -rn -i -e 'Removes' -e 'nothing in return' agentory/threads/1796161677-a-fold-reaches-every-statement/` with the places it left. This fix pass read pr.md at 26dc100f4 against `frame/design.md:78`: both quoted cells stand there word for word, the naming cell first, each tagged (`frame/design.md` *Removes*). No commit of this pass touches pr.md.
```

## Confirmations

What matched, A1 to A3 (executed and read): rule 40 of `tests/text/test_the_rules_have_one_owner.py:576-603` pins the paragraph's opening clause, the H2 command, both clauses of the commits bound, A2's correcting clause and A3's sentences with H1's places. `bin/test` over the module passed at the target. `git grep` at `806484e08` for four of the pinned phrases exited 1, so the case fails against the base text. The phase record's claim that the case was seen red (`trail/phases/phase-1.md:16`) agrees with that. Its mutation table (`:20-27`) is read and not re-run: each mutated phrase is one rule 40 pins whole, so the substring check fails on it by construction.

What matched, A4 (executed): "the second method of contract rule 12" and "a decision's fold is read by the framer that writes it" stand at `skills/implement/orchestration.md:201-204`. `test_a_decision_after_the_frame_is_folded_into_it` passed at the target.

What matched, A5 (executed and read): the citation at `skills/code-review/gate-to-pull-request.md:182-185` names the paragraph by its file and its bold opening, and states none of its rule. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` passed at the target, and rule 40's link to `GATE_TO_PR` passed.

What matched, A6 (executed): `git diff 806484e08..f84b2952e -- skills/implement/orchestration.md` prints one hunk, at the old line 175, and *Under agentic* opens at line 610. `tests/behaviour/test_waiver_decided_at_start.py` passed at the target.

What matched, H2 and the `chosen` rows (read): the command at `skills/implement/orchestration.md:182` is H2's word for word, with "one `-e <word>` for each" name or word. D1's order (search, correction in the commit, read after it), D3's account, D4 (neither of the two clauses written again), D5 (no line of *Under agentic* changed), D6 (`grep -rn -i`) and D7's two sources of what the orchestrator may change hold in the paragraph as the rows state them. H1 holds word for word too, apart from the phase-record clash finding 3 names in H1 itself.

What matched, the build's claims (read): the claimed departure in `trail/phases/phase-1.md:14` holds. The `#1692` row of *Overlap with the release* says the diff is "one sentence, one citation and one case", and HEAD rewrote one sentence as several. Its reader, who orders the two merges, would order them the same way, so the difference is no finding. The pr.md quote of D5's grounds holds: `git log -S'weighed on six signals'` printed `eb875c8e` at 2026-12-01T18:38:33+09:00, after the issue's `createdAt` of 2026-12-01T04:15:16Z.

What matched, the H1 reason list against dated statements (read): a place the search prints in *Grounding* or *Technical context*, dated to the commit the framer read, states that commit. The same paragraph says such a statement is not folded (`skills/implement/orchestration.md:172-173`), so its reason in the body is "states another fact", and the list needs no fourth reason for it.

What matched, the new test against its group (read): rule 40 is one row of the module's `RULES` table, run by the module's two parametrized tests. It pins the paragraph's new sentences, which no other case held. Its "the second method of contract rule 12" narrows the existing pin of "contract rule 12" in `test_a_decision_after_the_frame_is_folded_into_it` to the clause A4 names. No subject is added, and `agentory/config.json` declares no `File length` key and no `agentory/parity.json`.

What matched, the other carriers (executed): `git grep -n -i -e 'fold commit' -e 'states the present whole' -e 'commit of its own' -e 'One fold reaches' f84b2952e` outside the records printed `skills/implement/SKILL.md:329`, `skills/implement/fix-pass.md:214` and `skills/code-review/orchestration.md:141`. Each has the orchestrator fold in a commit of its own and cites *Orchestrator: the order inside a ticket* for how, so none restates the read the paragraph replaced. The search is a sample under contract rule 12.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, which the phase handed over `unverified` and `gaps.md` names | `agentory/threads/1796161677-a-fold-reaches-every-statement/gaps.md:7` | the orchestrator, after the rounds leave no finding open |
| A7's search over a records root under the common git directory, read only, as its *Verifiable how* cell asks; no run put a root there | `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:59` | the orchestrator, should it want the run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist` in a clone at `f84b2952e` | 176 passed, 1 warning naming `skills/code-review/SKILL.md:385`, a file the range does not change |
| `git grep -n -e 'The commit.s body is the account' -e 'Before the orchestrator commits a' -e 'It holds the command as the orchestrator ran it' -e 'a repair it makes in' 806484e08 -- .` | exit 1: none of the four phrases stands at the base |
| `bin/agentic pr-body --body ../body.md --base 806484e08 agentory/threads/1796161677-a-fold-reaches-every-statement` in the clone | exit 0; the body holds `pr.md`, the changelog fragment, *Phases*, `gaps.md` and `frame/questions.md`, and no `## Removes` text |
