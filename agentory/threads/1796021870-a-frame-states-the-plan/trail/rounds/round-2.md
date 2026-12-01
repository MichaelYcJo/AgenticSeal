# Review round 2: 1796021870-a-frame-states-the-plan

```iadd
target: 629ebdaff against origin/release/next
```

The round read the range from round 1's target `c832d566b` to `629ebdaff`: the framer's third and fourth folds (`8d88306cb`, `d56a18abd`), phase 3, which was also round 1's fix pass (`aeed0771c`, `f7fe5fdf7`), round 1's close blocks (`1aecea08d`), phase 4 (`46f1ec3c1`, `3065aad6f`, `629ebdaff`), and the orchestrator's records commits. The two merges of the release branch, `05df59d7a` (#1672) and `4e6d6044a` (#1682), resolved nothing: `git show --ignore-submodules=none` printed no combined diff for either (executed). The round reviewed none of the text they brought in, and held this work item's diff and records against the merged tree. Of the files this work edits, the release branch changed only `skills/implement/orchestration.md`, in *What the answer writes* and *Under agentic*, which share no sentence with this work (`git diff --stat 523bbc6ee 23aa4d68f -- agents skills/implement templates/records docs/running`, executed).

Carried from round 1, not established again: the coordinates of its findings, its list of the cases phase 1 and phase 2 added, and its reading of design *Scope* item 10's rows against `agents/framer.md` at `6d984086a`. Each finding round 1 closed was re-derived at HEAD, as *Confirmations* states. Round 1's merge-tree result is superseded by the two merges.

The owner's test was applied by reading `agents/framer.md`, `agents/crafter.md`, `agents/inspector.md`, `skills/implement/fix-pass.md`, `skills/implement/orchestration.md`, `skills/implement/SKILL.md` and both design templates whole at HEAD. Then the round searched the tree for every other statement of each rule the range rewrote. The round found four pairs of sentences that disagree: findings 1 to 4. Finding 1 is the residue rule's twin in the orchestrator's batch, which round 1's search missed. Finding 2 is the proofer's statement of what comes due after the last round. Finding 3 is phase 4's sentence, which is narrower than the frame's own scenario S11. Finding 4 is a run whose platform no machine of the run has, which `skills/implement/orchestration.md` gives a row of `frame/questions.md` that no text has the framer write. The frame disagrees with itself in two places: findings 5 and 6. The new range has no departure from the guide's table: no new sentence asks a frame for code detail.

## Findings

### 1. The orchestrator's batch tells it to write into `questions.md` an assumption that changes nothing built, which the framer's definition writes in no file of the frame

```iadd
severity: should
location: `skills/implement/orchestration.md:302-304`, `agents/framer.md:185-187`, `agents/framer.md:294-296`
evidence: read `skills/implement/orchestration.md:288-304`, `agents/framer.md:175-187`, `agents/framer.md:287-296`, `skills/implement/SKILL.md:349-354`; executed `git grep -n -i -e "would not change what" -e "assumption" -e "Assume, in writing" -- agents skills docs templates README.md CONTRIBUTING.md`
reopens: round-1#3
```

Why it matters: round 1's finding 3 removed the framer's sentence "Where different answers would not change what gets built, write the assumption down and continue". Its grounds said that no other text states the sentence. Its search was a sample of one wording, `write the assumption`, and the close's answer ran the same search again. The fact stands in other words in `skills/implement/orchestration.md` *Orchestrator: what needs a person is asked in one batch, before the first edit*: "**Assume, in writing, whatever would not change what you build.** State the assumption in `questions.md` and continue." At HEAD, `agents/framer.md` step 7 says such a question "is the build's, and gets no probe and no row". The residue rule says it "is written in no file of the frame". `frame/questions.md` is a file of the frame, and the batch is how that file starts (`skills/implement/SKILL.md` *3. The SDD file set*). So the orchestrator writes into the frame the row that the framer's definition leaves to the build. The changelog's first entry tells the reader the work leaves "no assumption written into the frame", and HEAD contradicts it at this line. The orchestrator acts on the line in every batch, so the close of round 1's finding 3 does not hold.

The search printed `agents/framer.md:295`, the residue rule; `skills/implement/orchestration.md:302-303`, this bullet; `skills/implement/SKILL.md:354`, whose "so nothing ships on a silent assumption" is about a question only a person can answer and stands; `templates/setup/config.md:212` and four lines of `skills/verify/scripts/session_cost.py`, which are about other things. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it. The fix rewrites the bullet in place and cites step 7, which owns the class.

```markdown
- **A question whose answers would not change what you build is not a
  question for the batch.** It is the build's, as `agents/framer.md`
  *Order of work* step 7 states, and the batch neither asks it nor writes
  it into `questions.md`. Only where different answers mean different code
  does the work actually have to wait.
```

```iadd
verdict: fixed 442885cb2
answer: The bullet is rewritten in place, as design *Scope* item 29 states: a question whose answers would not change what gets built is not a question for the batch, it is the build's as `agents/framer.md` *Order of work* step 7 states, and the batch neither asks it nor writes it into `questions.md`; the sentence that the work waits only where different answers mean different code stays. The lead says "what gets built" where the paste-ready fix said "what you build", so the bullet names the class in step 7's words. Design `## Removes` names the lead and the sentence that went. The changelog's first entry says the batch cites the step and writes no such question, in `7b3a3a41d`. The case is `tests/text/test_the_rules_have_one_owner.py::test_the_batch_neither_asks_nor_writes_a_question_that_changes_nothing_built`. Rerun after the last fix commit, the finding's `git grep` prints `agents/framer.md:298`, the residue rule; `skills/implement/orchestration.md:302`, the bullet as rewritten; `skills/implement/SKILL.md:357`, the file set's row, whose "silent assumption" is about a person's question and stands; and `templates/setup/config.md:212` and four lines of `skills/verify/scripts/session_cost.py`, which are about other things (executed). A wider `git grep -i -E` for "assum", "would not change what", "change nothing built", "differ only in how", "different answers", "different code" and "in writing," over `agents`, `skills`, `docs`, `templates`, `README.md` and `CONTRIBUTING.md` also printed `CONTRIBUTING.md:392`, "a default assumed in writing", which is a default taken in place of asking a person, and `docs/layout/the-record-layout.md:153`, "what was assumed in its place" of a person's decision; both state another fact and stand (executed). Both searches are samples under contract rule 12: a statement of the class in words none of these patterns holds escapes them.
location: `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 2. The proofer's hand-back names the broad run as what comes due once a round leaves nothing open, where the order now puts the orchestrator's runs on the real path first

```iadd
severity: should
location: `agents/proofer.md:189-190`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:135`
evidence: read `agents/proofer.md:184-190`, `skills/implement/orchestration.md:50-62`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:122-123`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:135`; executed `git grep -n -i -E "no finding open|leaves nothing open|leaves no finding|comes due" -- agents skills docs templates ':!skills/writing-style'`, `git grep -n -i -E "then the (broad|inspector)|before the broad run|rounds settle" -- agents docs skills/code-review skills/verify/SKILL.md skills/implement templates README.md CONTRIBUTING.md`
```

Why it matters: `agents/proofer.md` *The broad gate is not yours, and its label is* ends: "When your round leaves nothing open, say so: what comes due is the orchestrator's broad run, and the inspector's spawn after it." Since `aeed0771c`, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* puts another act at that moment: "Once the last round leaves no finding open, the orchestrator takes its runs on the real path", and only "Then come `agentic gate --preflight` and `agentic gate --record`". So the two texts state the act after the last round in two ways. The orchestrator reads the proofer's hand-back at the moment it chooses its next act, and the hand-back names the broad run. That is the reading round 1's finding 1 named in the order's own sentence: a sequence in which an orchestrator meets no run. Design *Scope*, Out, puts `agents/proofer.md` out of the work, but its reason, that the builder still judges the frame before building, does not reach this sentence. Under contract rule 19 the change that moved the order owes it too. The fix therefore needs the framer's fold of that Out bullet before the fix pass edits the definition.

The first search printed `agents/proofer.md:189`, this line; `skills/implement/orchestration.md:51` and `:57`, the order; `skills/code-review/SKILL.md:19`, which opens `skills/code-review/gate-to-pull-request.md` at that moment and stands, since that file's steps follow the runs; and `skills/verify/orchestration.md:25`, which defines "after the rounds settle" and stands. The second printed lines that place the broad run after the rounds settle: `CONTRIBUTING.md:104`, `docs/running/the-broad-gate.md:4` and `:12`, `agents/inspector.md:5`, `skills/verify/SKILL.md:209` and `README.md:42` and `:184`. Each still holds, since the broad run still follows the rounds, and none but the proofer's names the act that comes due. `README.md:184`, "Once the rounds settle, the session runs the broad gate", is a person's overview; the fix pass weighs it and says in its answer whether it stands. Both searches are samples under contract rules 12 and 19.

```markdown
conversation. When your round leaves nothing open, say so: what comes due
is the orchestrator's runs on the real path and then its broad run, in the
order `skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives them, and the inspector's spawn after them.
```

In design *Scope*, Out, the bullet's `agents/proofer.md` becomes "`agents/proofer.md` outside its sentence on what comes due after the last round".

```iadd
verdict: fixed 442885cb2
answer: The framer's fold `eed7fcdfd` added design *Scope* item 27 and narrowed the Out bullet to "`agents/proofer.md` outside item 27". The proofer's sentence now reads as the paste-ready fix: what comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them. The changelog's second entry names it, in `7b3a3a41d`. The case is `tests/text/test_the_rules_have_one_owner.py::test_the_proofer_names_the_runs_on_the_real_path_before_the_broad_run`. Rerun after the last fix commit, the first search prints `agents/proofer.md:189`, the sentence as rewritten; `skills/implement/orchestration.md:51` and `:57`, the order; `skills/code-review/SKILL.md:19`, which opens `skills/code-review/gate-to-pull-request.md` at that moment; and `skills/verify/orchestration.md:25`, which defines "after the rounds settle" (executed). The second prints the lines the finding lists, and also `skills/code-review/orchestration.md:327` and `:442`, a merge's verifying round and `pr.md` where no round runs, each placed before the broad run and naming no act as the one that comes due, and `skills/implement/orchestration.md:8`, `:60`, `:645` and `:675`, the order and the drain (executed). Each stands, since the broad run still follows the rounds and none but the proofer's names the act that comes due. `README.md:184`, a person's overview, stands as design *Scope*, Out, states. `skills/code-review/gate-to-pull-request.md:90-93` lists the steps that produce the records read at the pull request, from the preflight on, and names no act that comes before the preflight, so it stands. Both searches are samples under contract rules 12 and 19.
location: `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 3. A fix pass retakes only the runs in the cells of the phases whose paths its fixes changed, so a promise of another phase whose run covers a changed path is never run again

```iadd
severity: should
location: `skills/implement/fix-pass.md:95-103`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:127`
evidence: read `skills/implement/fix-pass.md:93-111`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:127`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:157`, `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md:4`, `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md:15`, `skills/implement/orchestration.md:50-57`
```

Why it matters: the sentence opens "the fix pass takes what the *Verified by* cells of the phases whose paths the fixes changed give the builder", and among those it lists "the run on the real path of each promise whose run covers a path the fixes changed". A promise is in the cell of the phase that delivers it. A run on the real path starts the product, so it covers paths that later phases change. Take a promise of phase 1 whose run starts a command that phase 2's module serves, and a fix to that module. The fix changed phase 2's paths. Phase 1's cell is not among the cells the sentence reads, and the fix pass does not retake the promise's run. The orchestrator retakes only the runs a cell gives it and the runs handed back `unverified`, so nobody runs that promise again, and the inspector reads a promise whose last run predates the fix.

The frame states this two ways. Design S11 is unbounded: "Given a fix pass whose fix changes a path that a promise's run on the real path covers, ... then it took that run". So are the changelog's second entry ("take each such run whose path its fixes changed") and `gaps.md` `## Not done` ("each run on the real path a *Verified by* cell gives the builder"). Design *Scope* item 26 bounds it to "those *Verified by* cells", the cells of the phases whose paths the fixes changed, and the phase built item 26 as written. The fix needs the framer's fold of item 26 to S11, then the sentence below. The phase 4 case keeps holding, since the phrase it reads stands.

```markdown
Once the fixes are committed, the fix pass takes what the *Verified by*
cells give the builder. From the cells of the phases whose paths the fixes
changed, it takes the command of each suite that owns a file of the set the
*Review rounds 1..n* row of `skills/verify/SKILL.md` *Scope: cheap and
often, broad and once* names. From the cell of every phase, it takes the
run on the real path of each promise whose run covers a path the fixes
changed. Where a file of the set belongs to a suite that none of the cells
of those phases names, the fix pass runs the file under that suite and
names the missing command in the `answer:` of the close block of the
finding whose fix changed it.
```

In design *Scope* item 26, "each run on the real path that those *Verified by* cells give the builder for a promise whose run covers a path the fixes changed" becomes "each run on the real path that any phase's *Verified by* cell gives the builder for a promise whose run covers a path the fixes changed".

```iadd
verdict: fixed 442885cb2
answer: The framer's fold `eed7fcdfd` added design *Scope* item 28, which item 26 now defers to for the cells a fix pass reads. The sentence is rewritten in place: the suites' commands come from the cells of the phases whose paths the fixes changed, and a promise's run on the real path from the cell of every phase, with the reason that a run on the real path starts the product and so covers paths a phase other than the one delivering the promise changed. The sentence after it, on a file whose suite no cell names, said "those cells"; after the split it names the cells of the phases whose paths the fixes changed, so it points at one set. The sentences on what goes back `unverified` and when the row is written are unchanged. The changelog's second entry says a fix pass reads the runs from the cell of every phase, in `7b3a3a41d`, and `gaps.md` `## Not done` already said "a *Verified by* cell" with no bound, so it stands. Phase 4's case still holds the run's phrase, and the new case is `tests/text/test_a_moved_rule_leaves_its_definition.py::test_a_fix_pass_reads_a_promises_run_from_every_phases_cell`. `trail/phases/phase-4.md` records the sentence as phase 4 built it and stays as that phase's record; `trail/phases/phase-5.md` names the rewrite. A `git grep -i -E` for "phases whose paths", "cell of every phase", "whose run covers" and "Verified by* cells" over `agents`, `skills`, `docs`, `templates`, `README.md`, `CONTRIBUTING.md` and this work item's records outside `trail/rounds/` printed, beside the section itself, design *Scope* items 26 and 28 and the two rows of `frame/plan.md` *Alternatives considered* that name this finding, which agree with it; the changelog's second entry and `gaps.md` `## Not done` as above; `trail/phases/phase-4.md`, which stays as phase 4's record; crafter step 7 and the framer's paragraph, which name the cell of the phase being built; and `skills/verify/SKILL.md`, whose *Phase boundary* row names the cell of the phase at its boundary (executed). None states which cells a fix pass reads in another way. The search is a sample under contract rule 12.
location: `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 4. A run whose platform the orchestrator's machine lacks too needs a person's row of `frame/questions.md`, which no sentence has the framer write, and the file set's values make it a measurement's

```iadd
severity: should
location: `agents/framer.md:275-279`, `skills/implement/orchestration.md:68-71`, `agents/inspector.md:120-123`, `skills/implement/SKILL.md:329-339`
evidence: read `agents/framer.md:227-242`, `agents/framer.md:257-279`, `skills/implement/orchestration.md:50-71`, `agents/inspector.md:116-123`, `skills/implement/SKILL.md:329-342`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:123`; executed `git grep -n -i "real path" -- . ':!agentory' ':!tests'`
```

Why it matters: `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* says: "A run that needs a platform the orchestrator's machine lacks too is a person's: the frame holds it as a row of `frame/questions.md` that a person answers, and its `gaps.md` row names that person." `agents/inspector.md` step 4 lets such a `gaps.md` row stand open only where `frame/questions.md` "holds [it] as that person's row", and withholds over every other open row. The frame's writer is the framer. `agents/framer.md` *A phase is verified by its suites, and each promise by a run on the real path* ends: "Where one holds, the cell says which, and the orchestrator takes the run". No sentence of the definition has the framer write the row. The framer's probe rule names "a CI leg on another platform" as a row it writes, and `skills/implement/SKILL.md` *3. The SDD file set* gives a row that "a probe, a command or a count settles" the value `a measurement`, where "a person is the wrong instrument". So a framer writes no row for such a run, or writes it as `a measurement`. Either way the inspector finds no person's row and withholds over a run nobody in the run can take. That is the dead end round 1's *Not judged* row on this run asked about. Design *Scope* item 22 decided that "the frame holds it as a person's row", and the phase built the decision into the orchestrator's and the inspector's texts but not into the framer's or the file set's. The search printed every statement of the run on the real path outside the records and the tests; none but the three above names the person's row. This is a sample under contract rule 12.

The snippet assumes the framer works in the environment the orchestrator works in, as a subagent does. Where it does not, the orchestrator folds the row before the build, and the fix pass names that limit in its answer.

```markdown
build's machine lacks. Where one holds, the cell says which, and the
orchestrator takes the run where `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* places it. Where it needs a
platform your own environment lacks too, the frame also holds it as a row
of `frame/questions.md` that `a person` answers, with that reason, as that
section states.
```

In `skills/implement/SKILL.md` *3. The SDD file set*, the value **a person** reads: "what the product should be, a value somebody has to be accountable for, or a run on the real path that needs a platform no machine of the run has (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*)."

```iadd
verdict: fixed 442885cb2
answer: Design *Scope* item 30, added by the framer's fold `eed7fcdfd`, holds the decision. `agents/framer.md` *A phase is verified by its suites, and each promise by a run on the real path* now ends as the paste-ready fix gives it: where the run needs a platform the framer's own environment lacks too, the frame also holds it as a row of `frame/questions.md` that `a person` answers, with that reason, as the order's section states. The value **a person** of `skills/implement/SKILL.md` *3. The SDD file set* reads as the fix gives it, and keeps the sentences after it on a row that does not block the build under `Automation`. The limit the finding names stands in design *Scope* item 30, not in the definition: the framer's environment stands for the orchestrator's machine because the orchestrator spawns the framer on it, and where the two differ the row comes by a fold before the build. The changelog's second entry and its process change name the framer's row, in `7b3a3a41d`. The case is `tests/text/test_the_rules_have_one_owner.py::test_the_framer_writes_a_persons_row_for_a_run_no_machine_of_the_run_has`. Rerun after the last fix commit, the finding's `git grep` prints `agents/framer.md:267`, `:271` and `:275`, the paragraph; `agents/proofer.md:190`, finding 2's sentence; `agents/crafter.md:63`, `:86` and `:87`; `agents/inspector.md:117`; `skills/implement/SKILL.md:331`, the value, and `:359`; `skills/implement/fix-pass.md:100` and `:101`; `skills/implement/orchestration.md:54`; `templates/records/sdd-plan.md:17`; `docs/running/the-run.md:140`, which forbids a machine's absolute path in a record; and lines of `lib/` and `skills/*/scripts/` that use "real path" for a resolved file path (executed). Of the statements of the run, the framer's paragraph, the order, the inspector, crafter step 7 and the fix pass name the person's row or its `gaps.md` row, and the plan template cites the framer's paragraph for it. Three statements outside this work's scope read `frame/questions.md` more narrowly than the tree uses it, as they did before this fix: the file set's row says it holds "decisions only a human can make", `docs/layout/the-record-layout.md:109` says "which decisions only a person could make", and the value **a person** names no act that waits, which `docs/running/the-run.md` *The run* gives that value. Design *Scope*, Out, keeps them out of this work; `trail/phases/phase-5.md` names them. The search is a sample under contract rule 12.
location: `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 5. The frame gives the issue's promise that a frame states each fact in one place no run before the pull request, and its records read that promise's row two ways

```iadd
severity: should
location: `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:86`, `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md:8-9`, `agentory/threads/1796021870-a-frame-states-the-plan/trail/phases/phase-3.md:67`
evidence: read `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:86-87`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/questions.md:24-25`, `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md:5-11`, `agentory/threads/1796021870-a-frame-states-the-plan/trail/phases/phase-3.md:65-67`, `agents/framer.md:266-279`, `agents/inspector.md:116-123`; executed `gh issue view 1702 --json body --jq .body`, `grep -rn -F -e "rows 1 and 2" -e "next release" agentory/threads/1796021870-a-frame-states-the-plan/`
```

Why it matters: the issue's fourth *Done when* item is "A frame written after the change states each fact in one place", and it says the item is a reader's judgment. The work's own rule, in `agents/framer.md`, gives each promise one run on the real path, taken before the broad run, and `agents/inspector.md` step 4 withholds over an open row of such a run. `frame/plan.md` *Phases* row 2 says: "A *Done when* item that says what a framer or a crafter then does is run only by an agent spawned from the built definitions ...; `frame/questions.md` rows 1 and 2 hold those runs, the orchestrator takes them". Neither row holds the fourth item. Row 1 asks whether the eval cases pass, and row 2 asks whether a framer names a run on the real path and a crafter labels it. `gaps.md` row 8 holds the item, and gives it to "the orchestrator, at its read of the first frame a framer of the next release writes", which comes after this pull request. `trail/phases/phase-3.md` says that row 8 and the eval row 9 "are no run on the real path of a promise", while the plan cell counts row 1 among "those runs". So the orchestrator at its runs cannot tell whether it owes the eval harness and the fourth item before the broad run. The inspector cannot tell whether rows 8 and 9 standing open are `withheld` reasons. The search printed the plan cell and row 8, and no other statement.

A run that holds the item already stands in the frame: phase 3's run frames #1704 again under the built definition, and the orchestrator reads that frame. The framer folds the plan cell to name it, and the builder then rewrites `gaps.md` row 8 to the form *Scope* item 22 gives. The framer may name another run, and the cell then states which.

In `frame/plan.md` *Phases* row 2, the sentence from "A *Done when* item that says what a framer or a crafter then does" to the cell's end becomes:

```markdown
A *Done when* item that says what a framer or a crafter then does is run only by an agent spawned from the built definitions, which no party of the build can take (contract rule 6), and the orchestrator takes each run: the items on the run on the real path as `frame/questions.md` row 2 states, and the item on a frame that states each fact in one place by its read of the frame of #1704 that phase 3's run writes, for a fact stated in two places and for a sentence of code detail. The builder labels their claims `unverified`. The eval harness of `frame/questions.md` row 1 runs no promise
```

`gaps.md` row 8, the builder's:

```markdown
| The issue's promise that a frame written after the change states each fact in one place: whether the frame of #1704 that phase 3's run writes states each fact once and holds no code detail. The run spawns a framer, which no agent of the build can do (contract rule 6), and the judgment is a reader's (design G2) | the orchestrator, by its read of that frame once the last round leaves no finding open and before the broad run, closing this row with the command it ran and the commit it ran at, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
```

```iadd
verdict: fixed 7b3a3a41d
answer: The framer's fold `eed7fcdfd` rewrote the *Verified by* cell of `frame/plan.md` *Phases* row 2: the item on a frame that states each fact in one place is run by the orchestrator's read of the frame of #1704 that phase 3's run writes, and the eval harness of `frame/questions.md` row 1 runs no promise, so its row of `gaps.md` is no promise's row. Design *Scope* item 31 gave the builder its two records. `gaps.md` row 8 now names the issue's promise, the run that cell names for it, and the orchestrator, who reads that frame once the last round leaves no finding open and before the broad run and closes the row with the command it ran and the commit it ran at, as the paste-ready row gives it. `trail/phases/phase-3.md` line 67 now names the broad gate and the eval harness as the rows that keep their form, citing the plan cell. `bin/agentic unverified` reads this work item's `gaps.md` as 5 open and 0 closed, and the tree as 0 unreadable (executed). Rerun after the last fix commit, the finding's `grep` prints `frame/plan.md:85`, the rejected row of *Alternatives considered*, which states the alternative the fold dropped and stands, and this round's and round 1's own lines; it prints neither row 8 nor phase 3's line any longer (executed).
```

### 6. *Alternatives considered* says G9's clause is kept, and design `## Rule changes` changes it

```iadd
severity: should
location: `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:56`
evidence: read `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:56-57`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:30`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:167-173`; executed `grep -rn -F -e "clause is kept" -e "clause stays" -e "stays as it reads" agentory/threads/1796021870-a-frame-states-the-plan/`
```

Why it matters: the chosen row on a probe ends "G9's clause is kept". Design `## Rule changes` holds a `change` of that clause, from "So does a question whose answer is ..." to "So does a question the plan turns on whose answer is ...", and design G9 says `## Rule changes` "narrows it". `agents/inspector.md` step 4, as this work builds it, withholds where `frame/design.md` and `frame/plan.md` state one fact in two places that disagree. A reader of the row meets "kept" beside an operation that rewrites the clause. Round 1 let the row stand; this round reads "kept" against the operation, and the row tells the settle's reader the clause is unchanged. The search printed only this row of the work item's records.

```markdown
| A probe is run for a question the plan turns on | a framer judges a question to be the build's, and the build meets it with no row | chosen: the builder decides it in its phase record, as `skills/implement/SKILL.md` *3. The SDD file set* has it decide a row of the work's. G9's clause is kept, narrowed to a question the plan turns on by design `## Rule changes` |
```

```iadd
verdict: fixed eed7fcdfd
answer: The framer's fold made the fix, and phase 5 built nothing for it. The chosen row on a probe of `frame/plan.md` *Alternatives considered* now ends "Design `## Rule changes` narrows G9's clause to a question the plan turns on", which agrees with design G9's row and with the operation in design `## Rule changes`. Rerun after the last fix commit, the finding's `grep` prints no line of `frame/plan.md`, only this round's and round 1's own lines (executed).
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `skills/implement/orchestration.md:50-62` places the orchestrator's runs inside the sentence that orders the acts, once the last round leaves no finding open and before `agentic gate --preflight`. The sentence that stood beside the order is gone: `git diff origin/release/next...HEAD -- skills/implement/orchestration.md` holds no line with "spawns the inspector only once", and `git grep -F "spawns the inspector only once"` prints only the negative assertion of `tests/text/test_the_rules_have_one_owner.py:831` (executed). `agents/framer.md:278-279` and `templates/records/sdd-plan.md:17` cite the section and state no timing of their own (read). Phase 2's record states the departure and phase 3's rewrite (read). Finding 2 of this round names the proofer's statement of the same moment, which is a different sentence in a file the fix did not touch.

```iadd
confirms: round-1#2
```
What holds: the order's sentence has the orchestrator take each run a phase or a fix pass handed back `unverified`, and names the row of `gaps.md` `## Not verified` as the run's record, written by the builder and closed by the orchestrator (`skills/implement/orchestration.md:54-68`). Crafter step 7 writes the row and names who takes the run (`agents/crafter.md:66-74`). The file set's row names the orchestrator beside the builder (`skills/implement/SKILL.md:356`). Inspector step 4 reads the rows (`agents/inspector.md:116-123`). All four were read. Rerun, the finding's `git grep` prints `agents/crafter.md:70` and `:87`, `skills/implement/fix-pass.md:105` and `skills/implement/orchestration.md:55` and `:68`, and the inspector search prints line 219 alone (executed). The close's last sentence, that no step had a fix pass write the row, was true at `aeed0771c`. Phase 4 has since written that step into `skills/implement/fix-pass.md`, whose scope finding 3 of this round names.

```iadd
confirms: round-1#4
```
What holds: the *Scope* placeholder of `templates/records/sdd-design.md:15` cites by its row of *User scenarios & acceptance* each result a person or another program sees, and the request for what a person sees once the work is built is gone (read). Rerun, the finding's search prints the template's lines 15 and 21 and `agents/framer.md:45` and `:57`, which name the kind of fact and no section (executed).

```iadd
confirms: round-1#5
```
What holds: the guide's row reads "A line number, and a unit of code, outside the places named below" (`agents/framer.md:46`), and the coordinate paragraph names three places, the third being the original's output surface in `## Grounding` with the coordinate `skills/legacy-parity/SKILL.md` *The original's coordinates* gives, a line number at the baseline among it (`agents/framer.md:83-96`). The legacy-parity section asks for the same (`skills/legacy-parity/SKILL.md:85-95`, read). Rerun, the finding's search prints no line of `agents/framer.md`; it prints design *Scope* item 5 and the changelog's first entry on another fact, phase 1's decision, phase 3's seen-red row and round 1's own lines (executed).

```iadd
confirms: round-1#6
```
What holds: design `## Rule changes` holds the `change` of `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* as the fix gave it, and its `from:` text stands in the section at HEAD across lines 55 and 56 (read). G9's row says the clause names any question a read-only command answers and that `## Rule changes` narrows it. The only unsettled design with an operation on that document, `1795841829-skill-descriptions`, holds a no-change block on it (executed: an `awk` over every `frame/design.md` `## Rule changes`). Rerun, `grep -rn -F "G9"` prints G9's row, item 10's row on the probe paragraph and the two plan rows (executed). Finding 6 of this round reads one of those plan rows against the operation.

```iadd
confirms: round-1#7
```
What holds: the lead of `agents/framer.md:52-54` says the three files below are each begun from their template, and `agents/framer.md:68-70` says the keep files are begun from no template, in the form `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* gives (read). Rerun, the finding's search prints `agents/framer.md:70` and `skills/implement/SKILL.md:355` and `:358` (executed).

```iadd
confirms: round-1#8
```
What holds: the *Judgments of the run* row says the scope gains `agents/crafter.md`, "whose steps that run the phase's set and hand back are rewritten in place (design F14)" (`frame/plan.md:121`), which agrees with design F14 and with crafter steps 7 and 10 at HEAD (read). Rerun, `grep -rn -F "labels paragraph"` prints only round 1's own lines (executed).

```iadd
confirms: round-1#9
```
What holds: `gaps.md` `## Not verified` holds its five rows under the header with no blank line between them (`gaps.md:5-11`, read). Rerun, `bin/agentic unverified` reads this work item's `gaps.md` as 5 open and 0 closed, and the tree as 0 unreadable (executed).

```iadd
confirms: round-1#10
```
What holds: `agents/framer.md:270-274` says that where a promise is what a file of the tree states, its run is a case that reads that file in the tree and no copy, and that where it is what a party or a program does under the file, the run starts that party or program. `templates/records/sdd-plan.md:17` carries both clauses (read). The case `tests/text/test_the_rules_have_one_owner.py::test_a_promise_a_file_states_is_run_by_a_case_that_reads_the_file_in_the_tree` passed (executed, *Probes*).

```iadd
confirms: round-1#11
```
What holds: step 4's last entry reads each other open work item "that your spawn prompt names or the issue orders this work against", with the one definition of when two items meet (`agents/framer.md:132-144`). The plan template's *Overlap with the release* reads "as the spawn names them and as the issue orders this work against them", cites step 4, and has a sentence for where neither names one (`templates/records/sdd-plan.md:25`). Both were read.

```iadd
confirms: round-1#12
```
What holds: step 6 closes with the condition that what steps 4 to 6 read goes into `## Grounding` only where a *Scope* edge, a decision or a phase's order stands on it, and with the sentence on a source that gave none, named in the report's line of step 10 (`agents/framer.md:169-174`). The *Grounding* placeholder cites step 6 in its table and asks the same of its facts (`templates/records/sdd-design.md:9-11`). The step 4 sentence that sent the spawn's line into `## Grounding` is gone, and design `## Removes` now names it (`frame/design.md:193`). All were read.

What matched: design *Scope* items 17 to 26 against HEAD, item by item (read). Item 17's sources stand in steps 4 and 5, and item 20's wording stands in step 7 and the residue rule. Item 21's place stands in the coordinate paragraph. Item 22's order, record, file-set row, crafter step 7 and inspector read stand where the item names them, and item 23's clauses stand in the framer's paragraph and the plan template. Item 26's sentence stands in `skills/implement/fix-pass.md`, apart from the scope finding 3 names. Each `## Removes` row's words are gone from the tree outside this work item's directory: a `git grep -F` for five of their phrases printed only the negative assertion named under round 1's finding 1 (executed).

What matched: the read of the eight files the owner's test names, as each one's reader. Inside each file, and between the framer's definition, the crafter's steps 7, 9 and 10, `skills/implement/fix-pass.md`, the orchestrator's step 2 and inspector step 4, the round found no pair of sentences that disagree beyond findings 1 to 4. These agree: the two causes that excuse a run, the crafter's run it cannot take, the label of each claim, who writes and who closes a run's row, the row a fix pass writes only where no open row stands, and where the orchestrator takes each run. The framer's description, "it reads what outranks the code, what the work meets and the tree", summarises steps 4 to 6 and does not say that every source is read for every work item, so it gives no finding (read).

What matched: `changelog.md` and `pr.md` against HEAD (read). The six quotes of `pr.md` stand at the coordinates they name. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English. The changelog's two entries state what HEAD holds, apart from the two places findings 1 and 3 name, where HEAD's text and not the changelog's is wrong.

What matched: phase 4's seen-red claim, sampled. The mutation that turns the fix pass's citation into *Orchestrator: how the work is routed* went red on the citation line of the phase 4 case, and the clone was left clean (executed, *Probes*). The cases phase 3 and phase 4 added were read against their groups in `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_review_axes.py`, `tests/behaviour/test_the_inspector_inspects.py` and `tests/behaviour/test_a_phase_hands_the_next_one_a_record.py`, and each holds a fact no earlier case of its file holds (read).

What matched: no other work item's frame in the tree changes a section this work's records cite with an unsettled operation. Searches for this work's sections over the other `frame/design.md` files printed only frames already merged, whose `## Rule changes` on `docs/running/the-agent-set.md` is a no-change block (executed).

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the cases under `evals/behaviour/framer/` pass against the refactored definition | `frame/questions.md` row 1, `gaps.md` row 9 | the orchestrator, by its run of the eval harness |
| Whether a framer and a crafter spawned from the built definitions name and label a run on the real path; the round owes no finding on the run not yet taken, as its spawn states | `frame/questions.md` row 2, `gaps.md` row 10 | the orchestrator, by its run on the real path |
| Whether the frame of #1704 written again under the definition phase 3 built holds as `frame/plan.md` *Phases* row 3 states | `gaps.md` row 11 | the orchestrator, by its run on the real path |
| The broad gate: the full suite, the repository-wide lint and the format check, which this round did not run (contract rule 2); the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_rules_have_one_owner.py tests/text/test_review_axes.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_waiver_decided_at_start.py -q`, in a `git clone --no-local` of the branch at `629ebdaff` | exit 0, 203 passed, 1 warning about `skills/code-review/SKILL.md:262`, which this work does not touch |
| `bin/agentic mutate skills/implement/fix-pass.md --replace` the citation of *Orchestrator: the order inside a ticket* before "places it" with *Orchestrator: how the work is routed* `--tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k fix_pass_takes_the_runs"`, in the same clone | `red`, failing at line 460 on the citation with "where" and "places it"; `git status --short` printed nothing after it |
| `bin/agentic unverified` | exit 0; this work item's `gaps.md` read as 5 open and 0 closed, and the tree as 0 unreadable |
| `git show --ignore-submodules=none 05df59d7a` and `git show --ignore-submodules=none 4e6d6044a` | each printed its header and no combined diff: neither merge resolved a conflict |
