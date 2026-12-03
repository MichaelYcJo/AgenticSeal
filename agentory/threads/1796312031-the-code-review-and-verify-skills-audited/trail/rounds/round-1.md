# Review round 1: 1796312031-the-code-review-and-verify-skills-audited

```iadd
target: c112d37de against origin/release/next
```

The round read the branch against `origin/release/next` at `8452f2ae7`, the commit the branch was cut from, with no merge of the base in the range. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and `changelog.md` whole at `c112d37de`, then `trail/phases/phase-1.md` and `trail/phases/phase-2.md`. No earlier round exists, so nothing was carried from a round record. Of the frame's *Grounding*, the round opened again each fact a finding or a confirmation below stands on: the trigger of `templates/setup/hygiene.yml`, the homes table of `docs/running/the-run.md` *The run*, the cache paragraph of the module docstring of `skills/verify/scripts/mutation_check.py`, step 1 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* for the core, the paragraph of `skills/code-review/orchestration.md` on a records commit after the broad run, and the steps of `agents/inspector.md` *Order of work*. It carried G4's account of what the citation case reads, and ran the case. `agentory/parity.json` is not declared, and `agentory/config.json` sets no `Pact` and no `File length` key.

## Findings

### 1. "the check the plugin ships" reads as the chain check, which the next paragraph says also runs before the pull request

```iadd
severity: must
kind: promise not shown
location: `skills/code-review/orchestration.md:360`, `skills/code-review/orchestration.md:533-534`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/changelog.md:6`
evidence: read `skills/code-review/orchestration.md:172-176`, `skills/code-review/orchestration.md:357-370`, `skills/code-review/orchestration.md:466-476`, `templates/setup/hygiene.yml:48-49`; executed `git grep -n -F 'check the plugin ships' HEAD -- .`
```

Why it matters: F8 (`frame/design.md:58`) has the file name the chain check at its first use and say that "the check" after it means that script, apart from "the pull request's check". The build wrote that at `skills/code-review/orchestration.md:174-176`. Line 360, which builds F13, then says "the check the plugin ships runs on a pull request alone, so a push before the pull request starts none of it". By the file's own definition "the check" there is `skills/code-review/scripts/chain_check.py`, and lines 368-370 say that script refuses "in `agentic gate`'s preflight and broad run whatever the pull request's state". So line 360 has two readings: the `hygiene` workflow, which F13's last cell means, and the chain check, which the paragraph after it contradicts. S4 (`frame/design.md:112`) promises that a sentence a row of *Scope* item 4 names has the reading its last cell states "and no other". Line 534, which builds F14, gives the `hygiene` workflow the same words as a name, "the `hygiene` workflow, the check the plugin ships", beside "the pull request's check", which the file keeps for the chain check at a pull request (lines 466, 473, 476). So the reader also meets one more name for a thing the file already names. The words are the build's (L1, `frame/plan.md:36`), so the defect is the build's. The phase record says the name is the one `templates/setup/hygiene.yml` gives the workflow (`trail/phases/phase-1.md:27`); that file's header calls it "Pull-request checks for the IADD process". The search printed lines 360 and 534, `changelog.md:6`, and the frame's cells F13, F14 and F18 (`frame/design.md:63`, `:64`, `:68`), which state readings dated to the frame and need no change. A search on the fact's words is a sample under contract rules 12 and 19: a statement in other words escapes it.

```markdown
skills/code-review/orchestration.md, lines 358 to 362:

then.** Where `Destination` reads `open the pull request`, the
orchestrator may push the branch at any point while the work is built and
reviewed: the `hygiene` workflow the plugin ships starts only on a
`pull_request` event, so a push before the pull request starts none of
it, and what else a push starts is the repository's own. Under `stop
before the pull request`

skills/code-review/orchestration.md, lines 532 to 534:

result before it takes the broad run. A dispatched run cannot have a pull
request's merge commit, and it does not start the `hygiene` workflow,
which starts only on a `pull_request` event. A leg

changelog.md, line 6, the sentence on a push:

The reason a push before the pull request starts nothing is stated of the
`hygiene` workflow the plugin ships, and what else a push starts is the
repository's own.
```

```iadd
verdict: fixed 9e5313ee2
answer: The finding holds: F8's definition makes "the check" in `skills/code-review/orchestration.md` the chain check, and the build's two sentences gave the `hygiene` workflow that name. The fix applies the paste-ready text after reading it against F13, F14 and `templates/setup/hygiene.yml:48-49`, whose one trigger is `pull_request`: line 360 now says "the `hygiene` workflow the plugin ships starts only on a `pull_request` event", the dispatch paragraph says "it does not start the `hygiene` workflow, which starts only on a `pull_request` event" with no second name, and `changelog.md:6` states the push sentence of the `hygiene` workflow. Run again after the last fix commit `c9278f500`, `git grep -n -F 'check the plugin ships' HEAD -- .` prints no line outside `agentory/threads/`; it prints `frame/design.md:64`, `:65` and `:69`, the cells of F13, F14 and F18, which carry no definition of "the check" and name the workflow by G12, so the round left them; `trail/phases/phase-1.md:27`, a phase record that stated its commit, where it reads that the build names the workflow "the check the plugin ships", which HEAD replaces with "the `hygiene` workflow"; and the round record's own lines 11, 17, 20 and 178. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it, and the next round reads what it did not reach. `bin/test tests/text tests/behaviour tests/evals/test_noninferiority.py tests/lib/test_core.py tests/skills/test_chain_check.py tests/skills/test_gate_key.py tests/skills/test_mutation_check.py tests/skills/test_pr_merge.py tests/skills/test_session_cost.py tests/skills/test_settle.py -q` exited 0 at `c9278f500` with 2309 passed and 20 skipped (executed); no case holds the sentence's wording (A5 of `frame/plan.md`), and no unit adds behaviour, so no mutation run applies.
```

### 2. A repository whose test workflow declares no `workflow_dispatch` gets no act where another of its workflows declares one

```iadd
severity: must
kind: promise not shown
location: `skills/code-review/orchestration.md:526-541`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/changelog.md:6`
evidence: read `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/design.md:117`, `skills/code-review/orchestration.md:526-541`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/trail/phases/phase-1.md:27`
```

Why it matters: S9 (`frame/design.md:117`) promises that, given a repository whose test workflow declares no `workflow_dispatch`, the paragraph of F14 has its orchestrator name the platform risk in the hand-back and dispatch nothing. The build puts the two acts under two conditions that do not meet. Lines 527-529 dispatch where "that workflow", the one that runs the tests on the other platforms, declares the trigger. Lines 537-539 name the risk where "no workflow of the repository declares `workflow_dispatch`". A repository whose test workflow lacks the trigger while another workflow, a release or a deploy workflow, declares it meets neither condition, so the paragraph gives its orchestrator neither a dispatch nor a hand-back line, and the platform risk goes unnamed. That repository is S9's Given. A repository with no workflow that runs its tests on other platforms meets neither condition either, since "that workflow" names nothing there. The phase record claims the build splits off "a repository whose workflow declares no `workflow_dispatch`, where the orchestrator names the platform risk in its hand-back" (`trail/phases/phase-1.md:27`); lines 537-539 condition on every workflow of the repository instead. `changelog.md:6` says "where none does", which reads both ways. The `Operational impact` bullet of `frame/plan.md:67` states S9's reading and needs no change.

```markdown
skills/code-review/orchestration.md, lines 537 to 539:

*Orchestrator: the order inside a ticket*, step 2, places. Where the
repository has no such workflow, or that workflow declares no
`workflow_dispatch`, the orchestrator dispatches nothing and names the
platform risk in its hand-back. Under

changelog.md, line 6, the sentence on a dispatch:

Before the broad run, an orchestrator whose work carries a risk one
platform shows dispatches the repository's workflow that runs its tests on
the other platforms, where that workflow declares `workflow_dispatch`;
where the repository has no such workflow, or that workflow declares none,
it names the platform risk in its hand-back and dispatches nothing.
```

```iadd
verdict: fixed c9278f500
answer: The finding holds: the dispatch was conditioned on "that workflow" and the hand-back line on every workflow of the repository, so S9's Given met neither. The paste-ready text was read against the paragraph whole and against `skills/implement/orchestration.md:506`, where `Destination` takes `open the pull request` or `stop before the pull request` and nothing else, and it left one overlap the finding does not name: under `stop before the pull request` with a workflow that declares the trigger, the paragraph still had the orchestrator both push and dispatch and push nothing. So the fix pass wrote the fix in its own words, over `9e5313ee2`, `8df2669d5` and `c9278f500`: the paragraph at `skills/code-review/orchestration.md:525-544` states the `stop before the pull request` case first (push nothing, dispatch nothing, name the platform risk for whoever opens the pull request), then, under `open the pull request`, the dispatch where that workflow declares `workflow_dispatch`, and, under `open the pull request`, dispatch nothing and name the risk in the hand-back where the repository has no such workflow or that workflow declares no `workflow_dispatch`. The three conditions meet each repository and each `Destination` answer once. `changelog.md:6` follows: the dispatch is stated of an orchestrator whose `Destination` reads `open the pull request`, and the hand-back line of "the repository has no such workflow, or that workflow declares none". `trail/phases/phase-1.md:27` stays as it reads, a phase record of its commit; its claim that the build split off "a repository whose workflow declares no `workflow_dispatch`" was false of that commit, as the finding says, and HEAD now holds that split. F14's last cell in `frame/design.md:65` still reads "Where no workflow declares it", which HEAD no longer states; the crafter's hand-back names it for the orchestrator's fold. `git grep -n -i -E 'other platforms|platform risk|gh workflow run' -- skills docs agents templates`, a sample, printed the paragraph's own lines and `skills/code-review/gate-to-pull-request.md:66-69`, which cites the paragraph and states no condition, so it stands. The same narrow set as finding 1's close exited 0 at `c9278f500` (executed), and `tests/text/test_the_rules_have_one_owner.py#test_the_owner_names_the_dispatch_command` holds the command in the rewrapped text; `tests/behaviour/test_docs_line_wrap.py` failed on the first rewrite at a line past 88 columns before it was rewrapped (executed).
```

### 3. The verify skill's orchestrator file still says the inspector opens `skills/verify/SKILL.md`

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/orchestration.md:11-13`
evidence: read `skills/verify/SKILL.md:13-27`, `skills/verify/orchestration.md:9-13`, `agents/inspector.md` *Order of work* steps 1 to 7, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/design.md:102`; executed `git grep -n -i -E "crafter and the inspector|crafter's and the inspector's|inspector opens .*(verify|that one)|before it hands work back" -- . ':!agentory/threads'`
```

Why it matters: F19 rewrote the opening of `skills/verify/SKILL.md`, which said the inspector opens the file "for the conditions, the labels and the verdicts it audits against". The new opening says `agents/inspector.md` cites one section of it (`skills/verify/SKILL.md:22-23`), since no step of the inspector's definition opens the file; the round read the seven steps of `agents/inspector.md` *Order of work*, and none opens it. The other half of the same skill still states the old fact: `skills/verify/orchestration.md:11-12` reads "The crafter and the inspector open that one and never this one". Contract rule 19 has the commit that amends a fact correct every other sentence that states it, and *Scope*, Out, its last bullet (`frame/design.md:102`), has the commit that builds a row correct a sentence the row makes false. The orchestrator reads both files (`skills/verify/SKILL.md:24`, `skills/verify/orchestration.md:11`) and now finds two answers to whether the inspector opens the skill, a fact it acts on when it writes the inspector's spawn prompt. The search printed `skills/verify/SKILL.md:26`, which is right, `skills/verify/orchestration.md:11`, and a comment of a case named in the prose below the findings. The search is a sample under contract rules 12 and 19.

```markdown
skills/verify/orchestration.md, lines 9 to 13:

`skills/verify/SKILL.md` is the other half: the four conditions every claim
meets, the hand-back's labels, the scope rule and the counterfeits. The
orchestrator reads both. The agents are sent to sections of that one, as
its opening names them, and none opens this one, because contract rule 2
gives the broad gate to the orchestrator and contract rule 6 withholds
posting from every agent.
```

```iadd
verdict: fixed 1fe25c030
location: `skills/verify/orchestration.md:11-14`, `tests/text/test_a_segment_feeds_the_flow_log.py:56-57`
answer: The finding holds: no step of `agents/inspector.md` *Order of work* opens `skills/verify/SKILL.md`, and the file's own opening says so since F19. The paste-ready text says "The agents are sent to sections of that one", which the read of `skills/verify/SKILL.md:13-27` found too narrow, since the inspector's definition cites a section and is not sent to it; so the fix pass wrote it in its own words: "An agent is sent to a section of that one, or cites one, as its opening names them, and no agent opens this one", with the two contract rules as the reason. The same commit corrects the comment the round named under its confirmations, `tests/text/test_a_segment_feeds_the_flow_log.py:56-57`, which now calls the file `skills/verify/SKILL.md` in place of "the crafter's and the inspector's `SKILL.md`", a path the finding's `location:` does not name. Run again after `c9278f500`, `git grep -n -i -E "crafter and the inspector|crafter's and the inspector's|inspector opens .*(verify|that one)|before it hands work back" -- . ':!agentory/threads'` prints `skills/verify/SKILL.md:26` alone, which says the crafter and the inspector do not open `skills/verify/orchestration.md`, a fact that holds. The search is a sample under contract rules 12 and 19; the next round reads what it did not reach. The narrow set of finding 1's close exited 0 at `c9278f500` (executed), and `uvx ruff check` and `uvx ruff format --check` on the test file exited 0 (executed).
```

### 4. `skills/implement/orchestration.md` still says every commit after the broad run leaves `trail/gate.md` stale

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:848-851`
evidence: read `skills/verify/orchestration.md:170-175`, `skills/code-review/orchestration.md:505-515`, `skills/core/SKILL.md` the row *No inspection without the broad run*, `skills/implement/orchestration.md:843-851`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/trail/phases/phase-2.md:36`; executed `git grep -n -i "after the broad run\|between the broad run\|run is stale\|makes the run stale" -- docs agents skills templates`
```

Why it matters: F32 (`frame/design.md:82`) rewrote the rule in `skills/verify/orchestration.md:170-175` so that a commit changing only the work item's records may follow the broad run. `skills/implement/orchestration.md:848-851` still says "every commit after the broad run leaves `trail/gate.md` stale for the inspector". The core's row *No inspection without the broad run* has the inspector clear a tree the broad gate passed "at HEAD, or at a commit that only the work item's records follow", and `skills/code-review/orchestration.md:505-506` says such a commit owes no broad run. The phase record claims the sentence "is a statement about the record the inspector reads, not about the broad run's own staleness" (`trail/phases/phase-2.md:36`). The record the inspector reads is the one the core's row lets a records commit follow, so the sentence states the old fact F32 amended. Its reader is the orchestrator at the paragraph that moves rows out before the preflight (`skills/implement/orchestration.md:843-851`), where a row whose destination stands inside the work item's directory is such a records commit. Contract rule 19 has F32's commit correct the sentence. The file belongs to the part on `skills/implement/`, which has merged, and *Scope*, Out (`frame/design.md:100`), leaves the other skills to other parts, so the orchestrator may give the finding a home of `docs/running/the-run.md` *The run* in place of a fix on this branch. The search is a sample under contract rules 12 and 19.

```markdown
skills/implement/orchestration.md, lines 848 to 851:

such as an issue or a comment on one. The orchestrator opens the pull
request, and every commit after the broad run that changes a path outside
the work item's records leaves `trail/gate.md` stale for the inspector
(`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*).
```

```iadd
verdict: fixed 384d75e27
answer: The finding holds: the core's row *No inspection without the broad run* and `skills/code-review/orchestration.md:505-515` let a commit that changes only the work item's records follow the broad run, and the sentence said every commit leaves `trail/gate.md` stale. The fix pass read the paste-ready text against that row and that paragraph and applied it as written, on this branch, as the orchestrator's prompt gave it under *Scope*, Out, and contract rule 19. `trail/phases/phase-2.md:36` stays as it reads; its claim that the sentence spoke only of the record the inspector reads was false of its own commit, as the finding says, and HEAD now limits the sentence to a commit that changes a path outside the work item's records. Run again after `c9278f500`, `git grep -n -i "after the broad run\|between the broad run\|run is stale\|makes the run stale" -- docs agents skills templates` prints `skills/implement/orchestration.md:849`, the fixed sentence; `skills/verify/SKILL.md:184` and `skills/verify/orchestration.md:171` and `:173`, which state F32's rule as amended. Each stands. The search is a sample under contract rules 12 and 19; the next round reads what it did not reach. The narrow set of finding 1's close exited 0 at `c9278f500` (executed).
```

### 5. H2 and `## Removes` omit the lead and the clause that F21's rewrite took out

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/design.md:124`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/design.md:138`
evidence: executed a comparison of every heading and every bold lead of each file `git ls-files 'skills/code-review/*.md' 'skills/verify/*.md'` lists, `git show origin/release/next:<file>` against `git show HEAD:<file>`, and `git grep -n -F 'one inspection over the whole project' -- . ':!agentory/threads'`; read `skills/verify/SKILL.md:172-176`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/design.md:71`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/trail/phases/phase-2.md:28`
```

Why it matters: H2 (`frame/design.md:124`) holds that every other bold lead of the files of G1 stays as spelt, and that "The leads that go with their paragraphs are those of F23 and F38". The comparison found one more lead gone: under `skills/verify/SKILL.md` *The hand-back's labels carry the claims, and the one inspection is the inspector's*, the lead "The hand-back's labels carry the claims, and the one inspection over the whole project is the inspector's `inspection.md`." is gone while its paragraph stays (`skills/verify/SKILL.md:174-176`). F21's last cell (`frame/design.md:71`) asks for that, since the paragraph is to open "with its own fact and no copy of the heading", so H2 and F21 disagree, and the build followed F21. The same rewrite dropped the clause "neither is an inspection" (`trail/phases/phase-2.md:28`). R1 (`frame/design.md:138`) lists neither, while it lists the clause-level removals of other rows, the second clause of F28's lead and the clause of F35. Each other heading and lead the comparison printed is a spelling of H1 or a lead of F23 or F38. H2's column names the framer of the part on `skills/settle/` and the remaining skills, who reads H2 for which leads of this part's files stand, and `agentic pr-body` copies `## Removes` into the pull request body. No tracked file outside the records cites the lead (the search printed nothing), so no citation dangles today. The repair is a fold of the two cells.

```markdown
frame/design.md, H2, its last sentence:

The leads that go are those of F23 and F38, with their paragraphs, and
the lead of the paragraph F21 rewrites, whose paragraph stays and opens
with its own fact; no tracked file outside `agentory/threads/` cites any
of them.

frame/design.md, R1, its first cell, after "the paragraph of F23 but its
one sentence;":

the lead of F21's paragraph and its clause "neither is an inspection";
```

```iadd
verdict: fixed 0872170b4
location: `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/design.md`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/plan.md`
answer: The orchestrator's fold at `0872170b4` repaired the record: H2 now names the lead of the paragraph F21 names as one that goes while its paragraph stays, R1 names that lead and the clause "neither is an inspection", F21's last cell says the lead goes and the clause goes, G12 holds the search that printed no citation of the lead, and the *Operational impact* bullet and a row of *Judgments of the run* in `frame/plan.md` follow; the fix pass read each hunk of that commit in its range and changed no text for this finding. The account of the read of the range: at HEAD `c9278f500`, `agentic range agentory/threads/1796312031-the-code-review-and-verify-skills-audited --from c112d37de --out /private/tmp/claude-501/s/172839960510/scratchpad/1796312031-the-code-review-and-verify-skills-audited/fix-1/range3.txt --fix-pass` printed `agentic range: c112d37ded3998f20e769d0702b0271aa1084b2c..c9278f500ed4044f3aea42bea095bfba493240cb`, `wrote: …/fix-1/range3.txt, 451 lines`, `bound: 40 lines, printed hunks cut at it: 0` and the four `not printed whole` lines for `routing.md` and the three frame files. The read did not take that file line by line: it read `…/fix-1/range.txt`, written by the same command with `--out …/fix-1/range.txt` at `384d75e27`, from line 1 to its last line, 450, and in place of the lines of `range3.txt` it then read the output of `diff /private/tmp/claude-501/s/172839960510/scratchpad/1796312031-the-code-review-and-verify-skills-audited/fix-1/range.txt /private/tmp/claude-501/s/172839960510/scratchpad/1796312031-the-code-review-and-verify-skills-audited/fix-1/range2.txt` (`range2.txt` written with `--out …/fix-1/range2.txt` at `8df2669d5`) and of `diff /private/tmp/claude-501/s/172839960510/scratchpad/1796312031-the-code-review-and-verify-skills-audited/fix-1/range2.txt /private/tmp/claude-501/s/172839960510/scratchpad/1796312031-the-code-review-and-verify-skills-audited/fix-1/range3.txt` whole, which print the hunks of the corrections `8df2669d5` and `c9278f500` made. The `git grep` lines of the sample are those this record's close blocks of findings 1 to 4 quote, and `git grep -n -i 'workflow_dispatch' -- skills docs agents templates`, which printed the dispatch paragraph's three lines alone. Statements the read leaves standing: `routing.md` has no hunk in the range; the cells F13, F14 and F18 of `frame/design.md` keep "the check the plugin ships", which in the frame carries no definition of "the check" and names the workflow by G12, as finding 1 judged; F14's last cell, "Where no workflow declares it, the paragraph says that the platform risk is named in the hand-back", which HEAD now states as "where the repository has no such workflow, or that workflow declares no `workflow_dispatch`" under `open the pull request`, is a frame line the crafter does not write and its hand-back names it for the orchestrator's fold; `trail/phases/phase-1.md:27` and `trail/phases/phase-2.md:36` stay as the closes of findings 1, 2 and 4 say. A statement of `routing.md` or a frame file farther than the bound from every hunk is read whole by the round that follows. The search across the tree is a sample, and the part it did not reach, statements of the four facts in other words, stands for the next round. `gaps.md` holds no row this pass changes: its open row for the broad gate covers the tree at HEAD.
```

## Confirmations

What matched: each heading and bold lead the build changed in the files of G1 takes the spelling H1 states, word for word, and no other heading or lead changed but the three leads finding 5 names (executed, the comparison on finding 5's `evidence:` line). No tracked file outside `agentory/threads/` cites an old spelling of H1 (executed, `git grep -n -F` on each old spelling, printed nothing), and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` passed (S1).

What matched: S2 and S3 hold at `c112d37de`. `git grep -n -e '—' -- 'skills/code-review/*.md' 'skills/verify/*.md'` and the command of G7 over both skills each printed nothing, exit 1, and the module docstring of `skills/verify/scripts/session_cost.py` holds no em dash (executed, `ast.get_docstring` counted 0). The docstring of `skills/code-review/scripts/chain_check.py#records` holds no issue number and no "as before" (executed, same read), as F39 states.

What matched: S6 holds. `git log --first-parent --no-merges --oneline 9a76cb68d..HEAD -- agents skills/core skills/agent-contract` printed nothing, and `git diff --stat origin/release/next HEAD` over the same paths printed nothing (executed), so no preload changed.

What matched: H3 holds in the lines the diff adds under `skills/`. A search of those lines for an issue number, `bin/test`, `conftest`, `.github`, `CONTRIBUTING` and `run_tests` printed nothing (executed, `git diff origin/release/next...HEAD -- skills/ | grep '^+' | grep -E ...`).

What matched: the rows of *Scope* item 4 other than F13 and F14 hold the reading their last cell states, read against `c112d37de` (S4, S5). F19 holds in its own file, and finding 3 names the sentence elsewhere it made false; F32 holds in its own file and in the **Scope.** bullet, and finding 4 names the sentence outside the two skills that still states the old rule. In particular: F7's citation lands, since step 1 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states how the orchestrator holds the core; F12 names each row by its name in the core's table, and the four rows agree with `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*; F21's "verdict block" is the term every other file uses for a block of `inspection.md` alone (executed, `git grep -n -i "verdict block" -- skills agents docs templates lib`); F29's home is row 3 of the table under the paragraph of `docs/running/the-run.md` *The run* on a leftover finding; F34's `agentic cost` is the spelling `skills/verify/orchestration.md:180` gives the script; and F38's reason stands in the module docstring of `skills/verify/scripts/mutation_check.py` under **The cache that matters is the mutated file's, and only that one.**, while `skills/verify/agentic-mutate.md:67-68` keeps the sentence on every interpreter tag.

What matched: R2 and R3 hold. The case R2 names is gone, and `test_the_orchestrator_is_given_the_stamps_commands_and_the_runs_lines`, `test_the_policy_names_the_command_the_marker_and_the_command_to_draw` and `test_the_inspector_queues_the_stamp_once_and_draws_none` hold `agentic stamp --inspection` in `skills/code-review/gate-to-pull-request.md`, `docs/checks/the-stamp.md` and `agents/inspector.md` (read). The case of R3 holds the Probe row's citation of contract rule 7, and its `in` assertion fails where the phrase is absent, as phase 1's `seen red` claims (read).

What matched: the cases the build moved keep what they assert, and the narrow set over every test module the diff touched and the tree-wide checks of G11 passed: 704 passed, exit 0 (executed, the command in `## Probes`). The one warning is the near miss at `skills/code-review/SKILL.md:394`, "contract rules 12 and 19", which phase 2 records as standing at `8452f2ae7`.

What matched: the labels are honest. Claimed: `trail/phases/phase-2.md:46` reports `1545 passed and 20 skipped` at `c005da011` as executed; `gaps.md:7` gives the broad gate to the orchestrator, and no phase record calls the full suite run. The round did not re-run the crafter's command and ran the narrow set alone.

What matched: the chain check, `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, printed no notice at a line of `frame/design.md` before this record was written (executed).

A comment of a case, `tests/text/test_a_segment_feeds_the_flow_log.py:56-58`, still calls `skills/verify/SKILL.md` "the crafter's and the inspector's `SKILL.md`"; it is read by whoever next edits the case and no party at a step, so the round names it here and opens no finding. The opening of `skills/verify/SKILL.md` does not name `skills/implement/SKILL.md` or `skills/implement/fix-pass.md`, which send the builder to the same two sections steps 5 and 7 name, or contract rule 4, which sends every agent to the labels; a reader of the opening acts the same either way, so the round opens no finding. Several paragraphs of `skills/code-review/gate-to-pull-request.md` that phase 1 rewrote end lines short, as at lines 203 and 225; that is layout, which `tests/behaviour/test_docs_line_wrap.py` holds and passed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over `c112d37de`: the full suite, the repository-wide lint and the typecheck (contract rule 2), and the count `1545 passed and 20 skipped` the crafter reports for its phase set, which this round did not re-run | `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/gaps.md:7`, `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/trail/phases/phase-2.md:46` | the orchestrator, by its broad run once the review rounds have ended |
| What a proofer, a crafter and an orchestrator do under the rewritten texts, which no run of this work item starts an agent to show | `agentory/threads/1796312031-the-code-review-and-verify-skills-audited/frame/plan.md:66` | the owner, who declined an eval comparison for #1772 |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py tests/text/test_review_axes.py tests/text/test_broad_gate_rule.py tests/behaviour/test_a_probe_that_commits_says_so.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py tests/skills/test_session_cost.py tests/behaviour/test_the_pull_request_language_is_the_repositorys.py tests/text/test_the_record_is_written_in_words.py -q`, in a clone at `c112d37de` | exit 0, 704 passed, one warning: the near miss at `skills/code-review/SKILL.md:394` |
| `git grep -n -e '—' -- 'skills/code-review/*.md' 'skills/verify/*.md'` and `git grep -n -i -w -E 'you\|your\|yours\|yourself' -- 'skills/code-review/*.md' 'skills/verify/*.md'` | each printed nothing, exit 1 |
| `git log --first-parent --no-merges --oneline 9a76cb68d..HEAD -- agents skills/core skills/agent-contract` | printed nothing |
| the comparison of headings and bold leads of each file of G1 at `origin/release/next` and at `HEAD` | the H1 spellings, the leads of F23 and F38, and the lead of F21's paragraph (finding 5) |
| `git grep -n -F 'check the plugin ships' HEAD -- .` | `skills/code-review/orchestration.md:360`, `:534`, `changelog.md:6`, and `frame/design.md:63`, `:64`, `:68` |
| `git grep -n -i -E "crafter and the inspector\|crafter's and the inspector's\|inspector opens .*(verify\|that one)\|before it hands work back" -- . ':!agentory/threads'` | `skills/verify/SKILL.md:26`, `skills/verify/orchestration.md:11`, `tests/text/test_a_segment_feeds_the_flow_log.py:57` |
| `git grep -n -i "after the broad run\|between the broad run\|run is stale\|makes the run stale" -- docs agents skills templates` | `skills/implement/orchestration.md:849`, `skills/verify/SKILL.md:184`, `skills/verify/orchestration.md:170`, `:172` |
