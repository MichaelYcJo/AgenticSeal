# Review round 3: 1796021870-a-frame-states-the-plan

```iadd
target: c06a28bdb against origin/release/next
```

The round read the range from round 2's target `629ebdaff` to `c06a28bdb`: round 2's record (`629385efd`), the framer's fifth fold (`eed7fcdfd`), phase 5, which was also round 2's fix pass (`442885cb2`, `7b3a3a41d`, `77e64c170`, `066eb0b58`), and round 2's close blocks (`c06a28bdb`). The range holds no merge (`git log --merges 629ebdaff..c06a28bdb` printed nothing, executed), and `origin/release/next` at `23aa4d68f` is an ancestor of HEAD (executed).

Carried from round 2, not established again: the coordinates of its findings, its result that the two merges of the release branch resolved nothing, and its list of the cases phases 1 to 4 added. Each finding round 2 closed was re-derived at HEAD, as *Confirmations* states, and each finding's search was run again under more wordings than the finding's own.

The owner's test was applied by reading `agents/framer.md` and `skills/implement/fix-pass.md` whole at HEAD, `agents/proofer.md` whole, and in `skills/implement/orchestration.md` and `skills/implement/SKILL.md` every section that holds a sentence phase 5 changed, with the sentences each is read with. Then the round searched the tree for each other statement of each fact those sentences state. It found four sentences that disagree with another or point a reader against the guide: findings 1 to 4. Finding 1 is the batch's last sentence, which the fix of round 2's finding 1 kept. Finding 2 is the statements of what `frame/questions.md` holds, finding 3 the value `a person` this work rewrote, and finding 4 the preflight's condition in `skills/code-review/gate-to-pull-request.md`. The frame disagrees with HEAD in design *Scope* items 29 and 30 and in an Out bullet, which findings 1 to 3 locate.

The three statements the caller named are judged here. The *Holds* cell of `skills/implement/SKILL.md` *3. The SDD file set* and `docs/layout/the-record-layout.md:109` now contradict sentences this work wrote, so they are finding 2. The value `a person` is a sentence this work rewrote, and the tree contradicts it, so it is finding 3. Each was already narrower than the tree before this work, as each finding says.

## Findings

### 1. The batch's bullet cites the step that gives the build a question whose answers differ only in how the code is written, and its last sentence makes the work wait on that question

```iadd
severity: should
location: `skills/implement/orchestration.md:302-306`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:134`
evidence: read `skills/implement/orchestration.md:288-306`, `agents/framer.md:175-187`, `agents/framer.md:290-299`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:134`, `agentory/threads/1796021870-a-frame-states-the-plan/trail/phases/phase-5.md:9`; executed `git grep -n -i -E "different code|differ only in how|change nothing built|changes nothing built|and continue" -- agents skills docs templates README.md CONTRIBUTING.md ':!skills/writing-style'`, `grep -rn -i -E "different code|differ only in how|mean different" agentory/threads/1796021870-a-frame-states-the-plan/`
regression: round-2#1
```

Why it matters: the unit is the bullet of `skills/implement/orchestration.md` *Orchestrator: what needs a person is asked in one batch, before the first edit* that `442885cb2` rewrote. Its lead now says a question whose answers would not change what gets built "is the build's, as `agents/framer.md` *Order of work* step 7 states". Step 7 gives that class its example: "such as one whose answers differ only in how the code is written" (`agents/framer.md:185-187`). The bullet's last sentence, which the fix kept, reads: "Only where different answers mean different code does the work actually have to wait." A question whose answers differ only in how the code is written is one whose different answers mean different code. So the bullet gives one question two fates. By its citation it is the build's, and the batch does not ask it. By its last sentence the work waits on it. The last sentence also states the test the guide replaced: code, where the guide asks what gets built. It points the orchestrator against *A frame states the plan and leaves the code to the build*, which the owner's test counts.

Before `442885cb2` the lead said "what you build", and the last sentence read with it. The fix took step 7's words, "what gets built", and cited step 7, as phase 5's decision paragraph records. Design *Scope* item 29 says the bullet "keeps its sentence that the work waits only where different answers mean different code", and round 2's paste-ready fix kept it too, so the fix did what the frame and the finding said, and the defect came from the frame. The fold of item 29 therefore comes before the fix pass.

The tree search printed `agents/framer.md:186`, step 7's example, and `skills/implement/orchestration.md:305`, this sentence. It also printed `docs/releasing/branch-and-release.md:12`, `skills/implement/bootstrap.md:12` and `skills/settle/SKILL.md:275`, which are about other facts and stand. The records search printed design *Scope* item 29 and two lines on step 7, design *Scope* item 20 and `trail/phases/phase-3.md:15`, which agree with step 7. Both searches are samples under contract rules 12 and 19, since a statement of the class in other words escapes them.

```markdown
- **A question whose answers would not change what gets built is not a
  question for the batch.** It is the build's, as `agents/framer.md`
  *Order of work* step 7 states, and the batch neither asks it nor writes
  it into `questions.md`. Only where different answers change what gets
  built does the work actually have to wait.
```

In design *Scope* item 29, "and keeps its sentence that the work waits only where different answers mean different code" becomes "and its sentence on when the work waits names the same class: only where different answers change what gets built". The case `tests/text/test_the_rules_have_one_owner.py::test_the_batch_neither_asks_nor_writes_a_question_that_changes_nothing_built` takes "different answers change what gets built" among its facts and "mean different code" among the sentences gone. The fix pass shows the case red as contract rule 15 asks.

```iadd
verdict: fixed d0b2d9416
answer: The framer's fold (`97c29f74e`) added design *Scope* item 33, and item 29 now cites it for the bullet's sentence on when the work waits. The sentence is rewritten in place as the paste-ready fix gives it: "Only where different answers change what gets built does the work actually have to wait", the class `agents/framer.md` *Order of work* step 7 names, so the bullet gives a question whose answers differ only in how the code is written one fate, the build's. Design `## Removes` names the sentence that went. The case `tests/text/test_the_rules_have_one_owner.py::test_the_batch_neither_asks_nor_writes_a_question_that_changes_nothing_built` takes "different answers change what gets built" among its facts and "mean different code" among the sentences gone, and each guard was shown red by `agentic mutate`, as `trail/phases/phase-6.md` states. The changelog's account of the batch names the wait. The finding's tree search, run again at `8778ca88b`, printed `agents/framer.md:186`, step 7's example, which the sentence now agrees with, and `docs/releasing/branch-and-release.md:12` and `skills/implement/bootstrap.md:12`, which state other facts and stand. It no longer prints `skills/implement/orchestration.md`. The records search printed design *Scope* items 20 and 33 and the `## Removes` row, `trail/phases/phase-3.md:15` on step 7, the lines of `trail/phases/phase-6.md` that name the mutation and the searches, and the round records, which quote the old sentence as their findings and answers. The fix also changed the case and the changelog, which the `location:` line names.
location: `tests/text/test_the_rules_have_one_owner.py`, `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 2. Two statements of what `frame/questions.md` holds give it decisions only a person can make, where this work has the framer write into it a person's row that holds a run

```iadd
severity: should
location: `skills/implement/SKILL.md:357`, `docs/layout/the-record-layout.md:109`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:151`
evidence: read `skills/implement/SKILL.md:314-360`, `docs/layout/the-record-layout.md:97-110`, `docs/layout/the-record-layout.md:153`, `agents/framer.md:275-282`, `skills/implement/orchestration.md:66-71`, `docs/running/the-run.md:62-91`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:135`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:151`, `agentory/threads/1795841830-find-leftovers-before-a-round/frame/design.md:115-140`; executed `git grep -n -i -E "questions\.md.{0,80}(decision|human|person)|(decision|human|person).{0,80}questions\.md" -- agents skills docs templates README.md CONTRIBUTING.md`, `git grep -n "decisions only\|decision only" -- skills/implement/SKILL.md docs/layout/the-record-layout.md skills/implement/orchestration.md docs/running/the-agent-set.md`, `git show origin/release/next:skills/implement/SKILL.md`, `git show origin/release/next:docs/layout/the-record-layout.md`, `grep -n "the-record-layout\|questions.md" agentory/threads/*/frame/design.md`
```

Why it matters: the *Holds* cell of the `frame/questions.md` row of `skills/implement/SKILL.md` *3. The SDD file set* says the file holds "decisions only a human can make — extracted so nothing ships on a silent assumption". The row of `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/* says the file answers "which decisions only a person could make, and how each was answered". This work puts a run in that file. `skills/implement/orchestration.md:68-71`, from phase 3, holds a run whose platform the orchestrator's machine lacks too "as a row of `frame/questions.md` that a person answers". `agents/framer.md:279-282`, from phase 5, has the framer write that row. The value `a person` at `skills/implement/SKILL.md:329-333` names it. Design *Scope* item 30 says what the row holds: "that row holds a question, and this one holds a promise's run". A run is no decision, so both statements now contradict sentences this work wrote. The *Holds* cell stands in the section the framer reads at step 3, a table below the value that names the run.

Both statements were narrower than the tree before this work. At `origin/release/next` the values `a measurement` and `the work` stood beside them, and since `523bbc6ee` so did the row `docs/running/the-run.md` *The run* writes for an act that leaves the machine. None of those is a decision only a person can make. So this work did not make the statements narrow. What it changed is that its own sentences are now among those the statements contradict, which the owner's test counts.

Design *Scope*, Out, keeps "`skills/implement/SKILL.md` *3. The SDD file set* outside items 22 and 30" out, on the reason that "What they say of the frame's files ... stands". At HEAD the *Holds* cell no longer stands, so that sentence of the frame is contradicted too. The fix needs the framer's fold first, because the frame keeps the cell out. The fold adds a *Scope* item for the cell, narrows the Out bullet to leave it, and writes a `change` for `docs/layout/the-record-layout.md` into `## Rule changes`. The fold writes that `change` because `docs/` is the policy root and this work's subject is the code, so the settle writes the policy root (`skills/implement/SKILL.md` *Document layout — two roots, three lifetimes*). Then a fix pass rewrites the *Holds* cell. No other unsettled design has an operation on that row: the operations of `1795841830-find-leftovers-before-a-round` on the same section change other lines.

The first search printed the person's row in `agents/crafter.md:73`, `agents/framer.md:281`, `agents/inspector.md:123`, `skills/implement/fix-pass.md:112` and `skills/implement/orchestration.md:70`, which agree with the run. It also printed three lines that stand:

- `skills/implement/SKILL.md:144`, a ticket that asks for what policy forbids, which is a person's question.
- `docs/layout/the-record-layout.md:153`, "What only a person could decide, and what was assumed in its place, is `frame/questions.md`'s". It names the one record of a fact and says nothing of what else the file holds.
- The two statements above.

The second search also printed three lines that stand:

- `skills/implement/SKILL.md:323`, "gains a row whenever a decision only a human can make appears later". It names when a row is added after the batch, and the table's *Written by* cell has the framer open rows.
- `skills/implement/orchestration.md:260` and `:324`, which name what the batch asks and where a later decision goes.

Both searches are samples under contract rules 12 and 19.

The *Holds* cell of the `frame/questions.md` row:

```markdown
| `frame/questions.md` | `templates/records/sdd-questions.md` | the framer opens the rows; each row's `Who can answer` cell names who closes it | each question the tree and a probe could not settle, and each act left for a person, with who answers it and its default — extracted so nothing ships on a silent assumption | one batch before the first edit, then as they arise |
```

In design `## Rule changes`:

```markdown
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: | `frame/questions.md` | which decisions only a person could make, and how each was answered |
  to: | `frame/questions.md` | which questions the tree and a probe could not settle and which acts were left for a person, who answers each, and how each was answered |
```

In design *Scope*, Out, the bullet's "outside items 22 and 30" also leaves out the new item. The fold names that item in *Scope* item 32's case list, or in a case item of its own, so a case holds the cell's words.

```iadd
verdict: fixed d0b2d9416
answer: The framer's fold (`97c29f74e`) added design *Scope* item 34 and its case item 38, narrowed the Out bullet to leave the cell, and wrote into `## Rule changes` the `change` on the `frame/questions.md` row of `docs/layout/the-record-layout.md`, with a `change` on that section's sentence opening "What only a person could decide" and one on `docs/running/the-agent-set.md` (design F19), which the settle writes (*Scope* item 37), so `docs/` is untouched here. The phase built item 34 in `skills/implement/SKILL.md` *3. The SDD file set*. The *Holds* cell names the open questions, each with who answers it and its default, says what stands open in a row (a question the tree and a probe could not settle, or what waits for a person to do: a run on the real path or an act that leaves the machine, as the value `a person` names them), and keeps that nothing ships on a silent assumption. The *Written by* cell names the orchestrator beside the framer for the rows the run writes, citing `docs/running/the-run.md` *The run*. The sentence on a row after the batch names an open question and points at the cell. The paste-ready cell was not taken as written: it set questions and acts apart, which would leave "the open questions" of `agents/framer.md` *Job* short of the rows that hold an act (`frame/plan.md` *Alternatives considered*, the two rows on the *Holds* cell). The case `tests/behaviour/test_the_set_a_work_item_always_has.py::test_the_questions_row_holds_the_open_questions_and_names_both_writers` holds the cell, its writers and the sentence, each guard shown red. The first search, run again at `8778ca88b`, printed the person's row in `agents/crafter.md:73`, `agents/framer.md:281`, `agents/inspector.md:123`, `skills/implement/fix-pass.md:112` and `skills/implement/orchestration.md:75`, which agree; `skills/implement/SKILL.md:144`, a person's question, which stands; and `docs/layout/the-record-layout.md:109` and `:153`, which `## Rule changes` answers. It no longer prints the *Holds* cell. The second search printed `docs/layout/the-record-layout.md:109`, answered the same way, and `skills/implement/orchestration.md:265` and `:329`, which name what the batch asks and where a later decision goes, and stand. It no longer prints `skills/implement/SKILL.md`. The search of the designs printed operations of `1795841830-find-leftovers-before-a-round` on other lines of the same section, and no other operation on the row. The fix also changed the case and the changelog, which the `location:` line names.
location: `tests/behaviour/test_the_set_a_work_item_always_has.py`, `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 3. The value `a person`, which this work rewrote, names a run left for a person and not an act that leaves the machine, which `docs/running/the-run.md` gives that value

```iadd
severity: should
location: `skills/implement/SKILL.md:329-333`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:135`
evidence: read `skills/implement/SKILL.md:329-345`, `docs/running/the-run.md:62-91`, `skills/code-review/orchestration.md:463-466`, `agentory/threads/1796016328-stops-only-for-what-leaves-the-machine/frame/design.md:34`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:135`; executed `git show origin/release/next:skills/implement/SKILL.md`, `git log --oneline -S "An act that leaves the machine waits for the person" -- docs/running/the-run.md`
```

Why it matters: the value now reads "**a person**: what the product should be, a value somebody has to be accountable for, or a run on the real path that needs a platform no machine of the run has". `docs/running/the-run.md` *The run* has the orchestrator leave an act that leaves the machine for the person "as one row of the work item's `frame/questions.md`: its `Who can answer` cell reads `a person`, its `Question` cell names the act". Its examples of such an act are a deployment, a publication and a push to another branch. `skills/code-review/orchestration.md:463-466` has `pr.md` quote such a row. An act is not what the product should be, nor a value somebody is accountable for, nor a run on the real path. So the value's definition leaves out a row the tree writes with that value.

The narrowness predates this work. At `origin/release/next` the value read "what the product should be, or a value somebody has to be accountable for". The act's row came with `523bbc6ee` (#1681, #1675), whose frame wrote the row (D4) and changed no value. But this work rewrote the value in place under design *Scope* item 30. It added one act a person takes, a run, and left out the other. The sentence is this work's, the tree contradicts it, and item 30 is in scope, so no Out bullet needs lifting. Item 30 says the value "names such a run beside what the product should be and a value somebody is accountable for", so the framer's fold of item 30 comes before the fix pass.

```markdown
**A row's `Who can answer` cell takes one of three values.** **a person**:
what the product should be, a value somebody has to be accountable for, a
run on the real path that needs a platform no machine of the run has
(`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*), or an act that leaves the machine, which the run leaves for the
person (`docs/running/the-run.md` *The run*).
```

In design *Scope* item 30, "names such a run beside what the product should be and a value somebody is accountable for" becomes "names such a run beside what the product should be, a value somebody is accountable for, and an act that leaves the machine (`docs/running/the-run.md` *The run*)". The case `tests/text/test_the_rules_have_one_owner.py::test_the_framer_writes_a_persons_row_for_a_run_no_machine_of_the_run_has` reads the value between "**a person**" and "**a measurement**", so it still holds after the fix. It takes the citation of `docs/running/the-run.md` *The run* among its facts, shown red.

```iadd
verdict: fixed d0b2d9416
answer: The framer's fold (`97c29f74e`) added design *Scope* item 35, and item 30 now cites it for what else the value names. The value `a person` is rewritten in place as the paste-ready fix gives it: what the product should be, a value somebody has to be accountable for, a run on the real path that needs a platform no machine of the run has (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*), or an act that leaves the machine, which the run leaves for the person (`docs/running/the-run.md` *The run*). The case `tests/text/test_the_rules_have_one_owner.py::test_the_framer_writes_a_persons_row_for_a_run_no_machine_of_the_run_has` takes the act and the citation among its facts. It now reads the value's own sentence alone: the sentence after it, on a row under `Automation`, already cites `docs/running/the-run.md` *The run*, and would have held the citation's guard green with the value's citation removed. Each guard was shown red. The changelog names the act among what the value answers. The fix also changed the case and the changelog, which the `location:` line names.
location: `tests/text/test_the_rules_have_one_owner.py`, `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 4. The orchestrator's file for the steps after the last round gives the preflight's condition and leaves out the runs on the real path the order puts before it

```iadd
severity: should
location: `skills/code-review/gate-to-pull-request.md:91-96`
evidence: read `skills/code-review/gate-to-pull-request.md:1-20`, `skills/code-review/gate-to-pull-request.md:91-112`, `skills/code-review/SKILL.md:14-19`, `skills/implement/orchestration.md:48-71`, `skills/implement/orchestration.md:656-662`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:146`; executed `git grep -n -i -E "then the (broad|inspector)|before the broad run|rounds settle|after the (last )?round|once the (last )?round|after the rounds" -- agents docs skills templates README.md CONTRIBUTING.md ':!skills/writing-style'`, `grep -n -i "real path\|the order inside a ticket" skills/code-review/gate-to-pull-request.md skills/code-review/orchestration.md skills/code-review/SKILL.md skills/verify/orchestration.md`
reopens: round-2#2
```

Why it matters: round 2's finding 2 named a text that gives the act after the last round without the orchestrator's runs on the real path. Its close rewrote the proofer's sentence, which holds as rewritten (`agents/proofer.md:189-192`). Its answer weighed `skills/code-review/gate-to-pull-request.md:90-93` and let it stand, because that text "names no act that comes before the preflight". This round reads the text's next sentence as naming that act's condition. `skills/code-review/SKILL.md:14-19` has the orchestrator open the file "once the last round record has no finding open". The file says four steps come before the pull request opens, "the preflight, the broad run, the pull request body, and then the inspector's spawn". Then it says: "You take them once the work item's `changelog.md` states what the work item ships and every row `skills/implement/orchestration.md` *Orchestrator: drain the rows before the broad run, and keep the records* names has reached its destination." The file names no run on the real path. A `grep` for "real path" and for the order's section printed no line of it, nor of `skills/code-review/orchestration.md`, `skills/code-review/SKILL.md` or `skills/verify/orchestration.md`. So the file gives the orchestrator the preflight as the step to take once its two conditions hold. `skills/implement/orchestration.md:50-58`, as this work wrote it, puts the runs first. An orchestrator that follows the file meets the runs nowhere in it. That is the sequence round 1's finding 1 named. The inspector then withholds over the run's open row, after a broad run the fix will spend.

Design *Scope*, Out, keeps out "The texts that place the broad run after the rounds and name no act as the one that comes due, which finding 2 of `trail/rounds/round-2.md` lists". That finding's body did not list this file. This sentence also names the condition of the act that comes due, so the Out bullet does not cover it. No *Scope* item names the file, so the framer's fold adds one before the fix pass edits it.

The search printed the lines round 2's finding 2 and its close named, and these besides, each of which stands:

- `CONTRIBUTING.md:104`, which places the full suite after the rounds and before the inspector.
- `README.md:301`, a person's overview, which design *Scope*, Out, keeps.
- `skills/verify/orchestration.md:16` and `:24`, which place the broad gate after the rounds settle and define that row.
- `skills/code-review/orchestration.md:414`, which places a broad run again after a round.

None of these gives a condition for taking the next act. The search is a sample under contract rules 12 and 19.

```markdown
**`trail/gate.md` and `inspection.md` are read at the pull request**, so four
more steps come before it opens: the preflight, the broad run, the pull
request body, and then the inspector's spawn. You take them once the runs
on the real path that `skills/implement/orchestration.md` *Orchestrator:
the order inside a ticket* places before the preflight are taken, the work
item's `changelog.md` states what the work item ships, and every row
`skills/implement/orchestration.md` *Orchestrator: drain the rows before
the broad run, and keep the records* names has reached its destination.
```

```iadd
verdict: fixed d0b2d9416
answer: The framer's fold (`97c29f74e`, `6654428c3`) added design *Scope* items 36 and 39 with F19 and F21. The sentence opening "You take them once" is rewritten in place as the paste-ready fix gives it: it names first the runs on the real path that `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places before the preflight, then the changelog's state and the drained rows. The fold's sweep found a second sentence of the same section, the repair a round reads, which took the broad gate again once that round's record was committed; it now takes those runs first, by the same citation, since the pass that made the fix can hand one back `unverified`. F21 found the order placing the runs by the last round alone, so the order's sentence now also places them, where `routing.md` answers `Review` with `straight to the PR` and no round runs, once `pr.md` is committed and before the preflight, and makes a fix a failing run causes there the build's unless the route is raised; `ad1dd421e` rewraps that sentence. The steps the paragraph lists stay as they read. The cases `tests/text/test_the_rules_have_one_owner.py::test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` and `::test_the_order_places_the_runs_on_the_real_path_where_no_round_runs` hold the two sentences of the file and the order's, each guard shown red. The first search, run again at `8778ca88b`, printed `CONTRIBUTING.md:104`, `README.md:301`, `skills/verify/orchestration.md:16` and `:24` and `skills/code-review/orchestration.md:414`, which the finding names as standing. It printed the places design F19 marks `agrees` or `states less`: `CONTRIBUTING.md:213`, `README.md:42` and `:184`, `agents/inspector.md:5`, `docs/running/the-broad-gate.md:4` and `:12`, `skills/agent-contract/SKILL.md:25`, `skills/config/SKILL.md:44`, `skills/verify/SKILL.md:209`, `templates/setup/config.md:225`, `skills/core/SKILL.md:108`, `skills/code-review/orchestration.md:442`, and `skills/implement/orchestration.md:650` and `:661`. It printed lines on other facts, each of which stands: `docs/checks/the-pull-request-check.md:65`, `docs/layout/the-record-layout.md:74`, `skills/code-review/orchestration.md:44`, `:87`, `:202`, `:327`, `:434` and `:476` to `:477`, `skills/implement/orchestration.md:8` and `:680`, `skills/implement/scripts/agentic.py:118`, `skills/verify/scripts/broad_gate.py:2` and `:2172`, and `skills/verify/orchestration.md:39`. It also printed `skills/code-review/gate-to-pull-request.md:93` and `:186` and `skills/implement/orchestration.md:50` and `:65`, the sentences this fix wrote and their neighbours. The second search now prints the two sentences of `skills/code-review/gate-to-pull-request.md` and no line of `skills/code-review/orchestration.md`, `skills/code-review/SKILL.md` or `skills/verify/orchestration.md`, none of which gives a condition for taking a step. The fix also changed `skills/implement/orchestration.md`, the cases and the changelog, which the `location:` line names.
location: `skills/implement/orchestration.md`, `tests/text/test_the_rules_have_one_owner.py`, `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

## Confirmations

```iadd
confirms: round-2#1
```
What holds: the lead "Assume, in writing" and the sentence "State the assumption in `questions.md` and continue" are gone from `skills/implement/orchestration.md`. The bullet at `skills/implement/orchestration.md:302-306` cites step 7 and says the batch neither asks such a question nor writes it into `questions.md` (read). The finding's search, run again, printed `agents/framer.md:298`, the residue rule, and `skills/implement/orchestration.md:302`, the bullet as rewritten. It also printed `skills/implement/SKILL.md:357`, whose "silent assumption" is about a row that holds a question, and lines of `skills/verify/scripts/session_cost.py` and `templates/setup/config.md:212` on other facts (executed). A second search, under the wordings finding 1 of this round names, found the bullet's last sentence, which finding 1 of this round names as a regression of this fix.

```iadd
confirms: round-2#3
```
What holds: `skills/implement/fix-pass.md:95-106` reads the suites' commands from the cells of the phases whose paths the fixes changed. It reads a promise's run on the real path from the cell of every phase. The sentence on a file whose suite no cell names now names the cells of the phases whose paths the fixes changed (read). The finding's search, run again under "phases whose paths", "cell of every phase", "whose run covers", "Verified by* cells", "every phase's", "fixes changed" and "path the fix", printed only the section itself in the tree. Crafter step 7, `agents/framer.md:246` and `:258`, `skills/implement/orchestration.md:52` and `skills/verify/SKILL.md:63`, `:206`, `:208` and `:235` name the cell of one phase, or the suites alone. In the records it printed design *Scope* items 26 and 28, the two plan rows on the finding, the changelog's second entry and the phase records, which agree (executed). Design S11 and `gaps.md` `## Not done` read unbounded, as item 28 states.

```iadd
confirms: round-2#4
```
What holds: `agents/framer.md:279-282` has the framer write the row of `frame/questions.md` that `a person` answers, where the run needs a platform its own environment lacks too, citing the order. The value `a person` names such a run (`skills/implement/SKILL.md:329-333`). Crafter step 7, `skills/implement/fix-pass.md:110-113`, the order and inspector step 4 name the same row (read). The finding's search, run again with the wordings "lacks too", "no machine", "machine of the run" and "platform your", printed those lines and no other statement of the run's platform (executed). Findings 2 and 3 of this round name two statements of `frame/questions.md` and one omission of the value that the close's answer left as out of scope. They are other facts than the row this finding asked for.

```iadd
confirms: round-2#5
```
What holds: the *Verified by* cell of `frame/plan.md` *Phases* row 2 names the orchestrator's read of the frame of #1704 for the issue's item on a fact in one place. It also says the eval harness runs no promise. `gaps.md` row 8 names that run and the orchestrator in the form design *Scope* item 22 gives. `trail/phases/phase-3.md:67` names the broad gate and the eval harness as the rows that keep their form (read). The finding's search, run again with "first frame a framer", "those runs" and "fact in one place", printed `frame/plan.md:85`, the rejected row, which states the alternative dropped. It also printed the changelog's "those runs", which are the orchestrator's runs, and the lines above, which agree (executed). `bin/agentic unverified` read this work item's `gaps.md` as 5 open and 0 closed, and the tree as 0 unreadable (executed).

```iadd
confirms: round-2#6
```
What holds: the chosen row on a probe in `frame/plan.md:58` ends "Design `## Rule changes` narrows G9's clause to a question the plan turns on". That agrees with G9's row and with the `change` in design `## Rule changes`, whose `from:` stands in `docs/running/the-agent-set.md:55-56` (read). The finding's search, run again with "clause is kept", "clause stays", "stays as it reads" and "G9", printed G9's row, item 10's row on the probe paragraph and the two plan rows, which agree (executed).

What matched: design *Scope* items 27 to 32 against HEAD, item by item (read). Item 27's sentence stands in `agents/proofer.md:189-192`, item 28's in `skills/implement/fix-pass.md:95-106`, item 29's in the batch apart from finding 1, and item 30's in the framer's paragraph and the value apart from finding 3. Item 31's two records stand as *Confirmations* states. Item 32's four cases stand in the files `trail/phases/phase-5.md` names. Each holds a fact no earlier case of its file holds. The case of item 28 holds the split that phase 4's case of the same sentence does not read (read).

What matched: the framer's paragraph says that where a cause holds, "the orchestrator takes the run where" the order "places it". Then it says the frame also holds a run whose platform the framer's environment lacks too as a person's row. The order places that run with the person. Read with its citation, the paragraph gives that run to the person and the rest to the orchestrator, so it gives no finding (read). The value's next sentence has `pr.md` quote a row that does not block the build "for the person to overturn". `skills/code-review/orchestration.md:463-466` has `pr.md` quote "a default the run took". A person's row for a run is a row whose default the run took, so the two agree (read).

What matched: phase 5's seen-red claim, sampled. The mutation that turns "platform your own environment lacks too" into "platform the build lacks" in `agents/framer.md` went red on the case of item 30, at the fact the phase's table names. The clone was clean after it (executed, *Probes*).

What matched: `changelog.md` and `pr.md` against HEAD (read). The six quotes of `pr.md` stand at the coordinates they name. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English. The changelog's entries state what HEAD holds. Finding 1 names a sentence the changelog does not restate.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the cases under `evals/behaviour/framer/` pass against the refactored definition | `frame/questions.md` row 1, `gaps.md` row 9 | the orchestrator, by its run of the eval harness |
| Whether the frame of #1704, written again under the built definition, states each fact once and holds no code detail; the round owes no finding on the run not yet taken, as its spawn states | `frame/plan.md` *Phases* row 2, `gaps.md` row 8 | the orchestrator, by its read of that frame |
| Whether a framer and a crafter spawned from the built definitions name and label a run on the real path | `frame/questions.md` row 2, `gaps.md` row 10 | the orchestrator, by its run on the real path |
| Whether the frame of #1704 written again under the definition phase 3 built holds as `frame/plan.md` *Phases* row 3 states | `gaps.md` row 11 | the orchestrator, by its run on the real path |
| The broad gate: the full suite, the repository-wide lint and the format check, which this round did not run (contract rule 2); the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_waiver_decided_at_start.py -q`, in a `git clone --no-local` of the branch at `c06a28bdb` | exit 0, 187 passed, 1 warning about `skills/code-review/SKILL.md:262`, which this work does not touch |
| `bin/agentic mutate agents/framer.md --replace "platform your own environment lacks too" "platform the build lacks" --tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k persons_row"`, in the same clone | `red`, failing at `tests/text/test_the_rules_have_one_owner.py:1094` on "your own environment lacks too"; `git status --short` printed nothing after it |
| `bin/agentic unverified` | exit 0; this work item's `gaps.md` read as 5 open and 0 closed, and the tree as 0 unreadable |
| `git log --merges --oneline 629ebdaff..c06a28bdb` | printed nothing: the range holds no merge |
