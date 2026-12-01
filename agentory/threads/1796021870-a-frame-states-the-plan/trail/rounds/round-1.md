# Review round 1: 1796021870-a-frame-states-the-plan

```iadd
target: c832d566b against origin/release/next
```

The round reviewed the branch from its merge base `523bbc6ee` to `c832d566b`: both phases, the four commits of the second fold and item 16, and the records. No earlier round exists, so nothing was carried. Since the merge base, the release branch has taken #1672's merge commit `198d5d89d`, which changes another paragraph of `skills/implement/orchestration.md` and `docs/running/the-run.md`. `git merge-tree --write-tree HEAD origin/release/next` exited 0 (executed), and neither change meets a sentence this work writes.

The owner's three questions are answered by findings 1 to 8. Of the sentences that point a framer the other way from the guide, the round found two. One is a kept sentence of *`questions.md` is the residue, not a collection* (finding 3). The other is the design template's *Scope* placeholder, which asks again for the results that *User scenarios & acceptance* holds (finding 4). Six facts are stated in two ways: findings 1, 2 and 5 to 8. Of item 10's fates, one row does not hold at HEAD, the kept residue paragraph, whose kept sentence finding 3 names. The rest hold, as *Confirmations* says. On the real-path rule, the framer's paragraph, the plan template, the crafter's steps 7 and 10 and the orchestrator's sentence agree on the two causes and on the timing. They leave one run with no party to take it, a run the crafter or a fix pass hands back `unverified` (finding 2).

During the round, the orchestrator sent its measurement of the built definition, in issue #1702's comment 7272434520. A framer spawned from `agents/framer.md` at `84f4952b2` framed #1704 in a scratch clone, and the orchestrator named three places that framer found open. The round read the scratch frame's `design.md` and `plan.md` itself, and read each place against the definition at HEAD. The comment is the orchestrator's claim, and its counts were not re-run. Findings 10 and 11 take the first two places. Finding 12 takes the orchestrator's question on how long *Grounding* stayed. The third place is weighed under *Confirmations* and gives no finding.

## Findings

### 1. The orchestrator's run stands as a sentence beside the order it belongs to, where design *Scope* item 16 has the order's sentence rewritten in place

```iadd
severity: must
location: `skills/implement/orchestration.md:50-61`, `agentory/threads/1796021870-a-frame-states-the-plan/trail/phases/phase-2.md:21`
evidence: read `skills/implement/orchestration.md:44-61`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:108`, `agentory/threads/1796021870-a-frame-states-the-plan/trail/phases/phase-2.md:21`; executed `git diff origin/release/next...HEAD -- skills/implement/orchestration.md`
```

Why it matters: design *Scope* item 16 says the step "is written where that section orders the inspector's spawn, rewriting the sentence there in place". The issue's *Rewritten in place, not added to* states the same rule for the whole work. At HEAD the sentence that orders the acts, "The proofer's rounds follow, then `agentic gate --preflight` ... then the inspector, and then the pull request opens", reads as it did at the merge base. The diff adds a second sentence after it: "The orchestrator spawns the inspector only once it has taken, after the build's last phase has handed back, each run on the real path ...". An orchestrator that reads the sequence meets no run in it. The added sentence places the run only between the last phase and the inspector. That leaves open whether the run comes before the rounds, which a fix pass can then make stale, or after them. Phase 2's record claims that "the sentence that orders the inspector's spawn ... gains the orchestrator's step". The diff shows a new sentence beside it, and the record names no departure from item 16. The two sentences agree today. What fails is the frame's own instruction, and the issue's ask that a rule be written into the text it amends.

The fix takes the run into the sequence. Its place is after the last round and before the broad run. Item 14 and the framer's paragraph allow it ("after the build and before it spawns the inspector"), it covers every fix pass's change, and a fix that a failing run causes is then read by a round and passes the broad run like any other. Phase 2's record then states the sentence as rewritten.

```markdown
   before the first round. The proofer's rounds follow, then each run on
   the real path a phase's *Verified by* cell gives the orchestrator, as
   `agents/framer.md` *A phase is verified by its suites, and each promise
   by a run on the real path* states, taken once the last round leaves no
   finding open, then `agentic gate --preflight` and `agentic gate
   --record`, both run by the orchestrator, then `agentic pr-body`, which
   the orchestrator runs to write the pull request body from `pr.md` and
   the records, then the inspector, and then the pull request opens
   (`skills/code-review/orchestration.md` *Orchestrator: the pull request
   opens once the work item is cleared* owns when). Until the orchestrator
   has taken such a run, a claim of its promise stays `unverified`, and the
   inspector is not spawned. Once the pull request is open,
```

In `trail/phases/phase-2.md`, the paragraph opening "Design *Scope* item 16": "The sentence that orders the inspector's spawn ... gains the orchestrator's step" becomes "The sentence that orders the acts of step 2 is rewritten to place the orchestrator's runs on the real path after the last round and before the broad run".

```iadd
verdict: fixed aeed0771c
answer: The sentence that orders the acts of step 2 is rewritten in place: the proofer's rounds follow; once the last round leaves no finding open, the orchestrator takes its runs on the real path; then come `agentic gate --preflight` and `agentic gate --record`, `agentic pr-body`, the inspector and the pull request. The sentence that stood beside the order is gone, as the last row of design `## Removes` names. The framer's paragraph and the plan template's *Phases* now cite that section for when the orchestrator takes a run, and state no timing of their own. Phase 2's record states the departure and phase 3's rewrite in its paragraph on item 16, written in `f7fe5fdf7`. `git diff origin/release/next...HEAD -- skills/implement/orchestration.md` now holds no line with "spawns the inspector only once" (executed). The case is `tests/text/test_the_rules_have_one_owner.py::test_the_orchestrator_takes_its_runs_on_the_real_path_after_the_rounds_and_before_the_broad_run`.
location: `agents/framer.md`, `templates/records/sdd-plan.md`
```

### 2. A run the crafter or a fix pass hands back `unverified` has no party to take it before the inspector, and the orchestrator's run leaves no record a later party reads

```iadd
severity: should
location: `skills/implement/orchestration.md:56-61`, `agents/crafter.md:66-70`, `agents/crafter.md:76-84`, `agents/framer.md:251-254`
evidence: read `agents/framer.md:236-254`, `agents/crafter.md:61-84`, `skills/implement/orchestration.md:44-61`, `agents/inspector.md`; executed `git grep -n -F "unverified\`" -- agents/crafter.md skills/implement/orchestration.md skills/implement/fix-pass.md`, `grep -n -i "unverified\|closing memo\|memo" agents/inspector.md`
```

Why it matters: the framer's paragraph says that "two causes alone excuse the build from a run", and gives such a run to the orchestrator. Crafter step 7 adds a third outcome: "A run the cell gives you that you cannot take is not one you excuse: its promise goes back `unverified`". Step 9 has a fix pass follow `skills/implement/fix-pass.md` "in place of step 7's run", so a fix that changes the path a promise's run covers hands that promise back `unverified` under step 10. The orchestrator's sentence takes only "each run on the real path a phase's *Verified by* cell gives it". So a run the cell gave the crafter and the crafter could not take, or one a fix pass made stale, has no taker. The inspector is spawned with it unrun. That is the owlery #474 path the issue names, where the first real run was the inspector's. The search printed `unverified` at crafter step 7, crafter step 10 and the orchestrator's sentence, and in no line that names who takes such a promise.

The orchestrator's sentence also names no record of the run it takes. `agents/inspector.md` reads no row of `gaps.md` `## Not verified` (the search printed only its line 211, on its own re-runs). This work item's own `gaps.md` names the orchestrator for its last two rows, and nothing says where those rows close. An inspector that cannot see the run was taken can only take it itself or pass it unread.

The sentence below goes after finding 1's sentence, or after the present sentence where finding 1 is not taken. `skills/implement/SKILL.md` *3. The SDD file set* names the builder as the writer of `gaps.md`, so the fix pass amends that row's *Written by* cell too, or picks another home for the run's record. Where it picks another home, it names that home in place of `gaps.md` below.

```markdown
   A run a phase or a fix pass hands back `unverified` is the
   orchestrator's to take at the same place, and the orchestrator closes
   the `gaps.md` `## Not verified` row of each run it takes, naming the
   command it ran and the commit it ran at.
```

Crafter step 7, last sentence: "A run the cell gives you that you cannot take is not one you excuse: its promise goes back `unverified`, and the orchestrator takes it as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states."

```iadd
verdict: fixed aeed0771c
answer: The order's sentence has the orchestrator take, at the same place as the runs a *Verified by* cell gives it, each run a phase or a fix pass handed back `unverified`, and take a run again once the round that reads the fix it caused leaves no finding open. The record of each run is the promise's row of `gaps.md` `## Not verified`: the builder writes it, and the orchestrator closes it in the form `skills/implement/SKILL.md` *4. The closing memo — only what the diff cannot show* gives, naming the command it ran and the commit it ran at. A run whose platform the orchestrator's machine lacks too is a person's row of `frame/questions.md`. Crafter step 7 writes the row and names who takes the run. The file set's `gaps.md` row names the orchestrator beside the builder, so the record kept its home. Inspector step 4 reads those rows and withholds over one left open, except a person's row. This work item's `gaps.md` names the orchestrator for its two rows of runs in that form, in `f7fe5fdf7`. Rerun, `git grep -n -F "unverified\`" -- agents/crafter.md skills/implement/orchestration.md skills/implement/fix-pass.md` prints `agents/crafter.md:70`, which writes the row and names who takes the run; `agents/crafter.md:87`, step 10's label, which leaves the taker to step 7; and `skills/implement/orchestration.md:55` and `:68`, the run taken and the label it keeps until its row is closed. `grep -n -i "unverified\|closing memo\|memo" agents/inspector.md` still prints only line 219, since step 4 names the rows as `gaps.md` `## Not verified`, which the pattern does not match (executed). No step has a fix pass write the row of a run it hands back; `gaps.md` `## Not done` names that, since design *Scope*, Out, keeps `skills/implement/fix-pass.md` out of this work.
location: `skills/implement/SKILL.md`, `agents/inspector.md`, `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md`
```

### 3. The kept residue paragraph tells a framer to write down an assumption that changes nothing built, which the guide and *Order of work* step 7 leave to the build

```iadd
severity: should
location: `agents/framer.md:269-271`, `agents/framer.md:164-166`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:97`
evidence: read `agents/framer.md:36-39`, `agents/framer.md:154-166`, `agents/framer.md:262-271`; executed `git grep -n -F "write the assumption" -- agents skills docs templates`
```

Why it matters: *`questions.md` is the residue, not a collection* ends: "Where different answers would not change what gets built, write the assumption down and continue." The guide decides each sentence by "whether another person or another program breaks when what the sentence states changes", and leaves to the build a sentence whose change breaks nobody. An assumption whose answers do not change what gets built is such a sentence. Step 7 states the rule the other way: "A question whose answers differ only in how the code is written is the build's, and gets no probe and no row." A framer that meets both writes the assumption into a file of the frame, which the guide forbids, or chooses between the two sentences. Design *Scope* item 10 keeps the paragraph and says it "is the guide's row on open questions with their defaults". That holds for its other sentences and not for this one. The search printed this one line, so no other text states the sentence. Item 10's row says a kept paragraph keeps its sentences, so the fix departs from it. The fix pass sends the change to the framer as a fold of that row, or names the departure in the fix's record.

```markdown
**`questions.md` is the residue, not a collection.** Every row owes a reason
the tree could not answer it and no probe could either, in its own words,
and names who can answer it,
one of the three values of `skills/implement/SKILL.md` *3. The SDD file set*.
The head of the file names each judgment
the ticket left open that the tree did answer, one line each, pointing at the
`frame/design.md` `## Grounding` row or the `plan.md` Alternatives row that
holds its grounds and restating neither, so nobody reopens them. A question
whose answers would not change what gets built is the build's, as step 7
states, and is written nowhere in the frame.
```

```iadd
verdict: fixed aeed0771c
answer: The residue rule's last sentence now reads "A question whose answers would not change what gets built is the build's, as step 7 states, and is written in no file of the frame." Step 7 names the same class in the same words, with a question whose answers differ only in how the code is written as its example, so the two sentences state one class once. The framer's third fold rewrote item 10's row on the paragraph to cite item 20, so the change is no departure from item 10. Rerun, `git grep -n -F "write the assumption" -- agents skills docs templates` prints nothing (executed).
```

### 4. The design template asks for the results a person sees in *Scope* and again in *User scenarios & acceptance*

```iadd
severity: should
location: `templates/records/sdd-design.md:15`, `templates/records/sdd-design.md:21`
evidence: read `templates/records/sdd-design.md:13-21`, `agents/framer.md:56-61`; executed `git grep -n -F "a person or another program sees" -- templates agents skills`
```

Why it matters: the *Scope* placeholder asks for "what a person or another program sees once the work is built, stated so a test can hold it". The *User scenarios & acceptance* row asks for "a result a person or another program sees, the cases of failure, ... among them". A framer, or a session that frames from the template alone (design F6), fills both, and states each result twice. The issue names this pair as one of its places of repetition ("*Scope*, the scenario table, ..."). The same placeholder then asks that "each fact stands in one place". The search printed the two template lines and two lines of `agents/framer.md`. The guide's row at line 45 names the kind of fact. The *Job* bullet at line 57 lists results among what `frame/design.md` holds and names no section, so neither framer line needs a change. The scenario table is the section with a *Verifiable how* column, and the framer's paragraph on a promise reads its rows. So the results stand there, and *Scope* cites them.

```markdown
<what is in, and what is out with why, citing by its row of *User scenarios & acceptance* each result a person or another program sees rather than stating it again. A sentence stays where another person or program breaks when what it states changes, and each fact stands in one place, as `agents/framer.md` *A frame states the plan and leaves the code to the build* states; the names and arguments of functions, internal constants, timers and the full text of messages are the build's>
```

```iadd
verdict: fixed aeed0771c
answer: The *Scope* placeholder of `templates/records/sdd-design.md` reads as the paste-ready fix: it cites by its row of *User scenarios & acceptance* each result a person or another program sees, rather than stating it again, and the request for what a person sees once the work is built is gone. Rerun, `git grep -n -F "a person or another program sees" -- templates agents skills` prints `templates/records/sdd-design.md:15`, the citation, and `:21`, the scenario row that holds each result; and `agents/framer.md:45` and `:57`, which name the kind of fact and no section, and stand for the reasons the finding gives (executed).
```

### 5. The guide allows a unit of code in two places only, and a parity frame's `## Grounding` must give each item of the original's output surface its coordinate, which the tracer opens by file and line

```iadd
severity: should
location: `agents/framer.md:46`, `agents/framer.md:80-86`, `skills/legacy-parity/SKILL.md:85-92`, `agents/tracer.md:21`
evidence: read `agents/framer.md:42-50`, `agents/framer.md:80-86`, `agents/framer.md:119-122`, `skills/legacy-parity/SKILL.md:83-103`, `agents/tracer.md:19-45`; executed `git grep -n -i -F -e "two places" -e "only in a \`## Removes\` row" -- agents/framer.md agentory/threads/1796021870-a-frame-states-the-plan`
```

Why it matters: the coordinate paragraph says a frame coordinate "holds no line number", and that "two places name a unit of code": a `## Removes` row and the fold for a unit a fix needs. The table's row says the same: "a unit of code outside the two places named below". *Order of work* step 4 sends the framer of a migration to `skills/legacy-parity/SKILL.md` *The original's coordinates*, "whose list of the original's output surface your `## Grounding` holds". That section says that "each item carries its coordinate at the baseline". `agents/tracer.md` opens "the coordinates the design's Grounding cites" and reports "the coordinates the design had wrong", working "with `file:line` coordinates". Under the guide, that framer can name only a file for each response field, so the list's coordinates cannot be opened at the field, and the tracer reports every one as wrong or useless. The guide's reason does not reach the case: the original at the baseline is code that already exists and that the build does not change. A third place in the coordinate paragraph resolves it. The search printed the framer's two lines and the records that state "two places": design *Scope* item 4 and item 10's row on `## Removes`, plan *Alternatives considered* rows on a coordinate, phase 1's decision and the changelog's first entry. The fix pass owes the records' statements too, by the fold for the frame's and by its own edit for the changelog's. The search is a sample under contract rule 12, since another wording of the fact escapes it.

```markdown
| The cases of failure, concurrent runs, interruption and older builds | A line number, and a unit of code outside the places named below |
```

```markdown
A coordinate in a frame names the file a claim stands in, as its
backticked path, followed by the heading in italics where the claim stands
under a document's heading. It holds no line number. Three places name a
unit of code: a `## Removes` row, as `path#unit`, because the inspector
confirms there that the unit is gone, which the file's path alone cannot
show; a fold for a unit a fix needs, which writes the unit's name or
path as `skills/implement/fold-and-reframe.md` states; and, where
`agentory/parity.json` is declared, each item of the original's output
surface in `## Grounding`, as `path#unit` at the baseline, because the
original is code the build does not change and the tracer opens each item
there (`skills/legacy-parity/SKILL.md` *The original's coordinates*).
```

```iadd
verdict: fixed aeed0771c
answer: The table row reads "A line number, and a unit of code, outside the places named below", and the coordinate paragraph names three places. The third is, where `agentory/parity.json` is declared, each item of the original's output surface in `## Grounding`, whose coordinate at the baseline, a line number among it, is the one `skills/legacy-parity/SKILL.md` *The original's coordinates* gives. The paragraph does not write it as `path#unit`, as the fix proposed: the framer's third fold rejected that form in `frame/plan.md` *Alternatives considered*, since a response field that is no named unit has no such coordinate, and design *Scope* item 21 gives the section's form. `skills/legacy-parity/SKILL.md` and `agents/tracer.md` are unchanged, as design *Scope*, Out, states. The changelog's first entry names the third place, in `f7fe5fdf7`. Rerun, `git grep -n -i -F -e "two places" -e "only in a \`## Removes\` row" -- agents/framer.md agentory/threads/1796021870-a-frame-states-the-plan` prints no line of `agents/framer.md`. Among the records it prints design *Scope* item 5 and the changelog's first entry, each on a fact stated in two places, which is another fact. It prints phase 1's decision, which records what phase 1 built at its close, while design *Scope* item 4 now names the place item 21 adds. It prints phase 3's seen-red row on this mutation, and this record's own lines (executed).
location: `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md`
```

### 6. The policy has the framer probe any question a read-only command answers, and the refactored step 7 gives a question about the code no probe, while `## Rule changes` says the clause stays

```iadd
severity: should
location: `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:31`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:147-150`, `docs/running/the-agent-set.md:54-59`
evidence: read `docs/running/the-agent-set.md:45-60`, `agents/framer.md:154-166`, `agents/framer.md:206-208`, `skills/implement/SKILL.md:59`; executed `grep -rn -F "G9" agentory/threads/1796021870-a-frame-states-the-plan/`
```

Why it matters: `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* is policy (`skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* names `docs/` the policy root). It says: "The readiness and decomposition questions belong to the frame ... So does a question whose answer is a behaviour, a time or an output a read-only command gives: the framer runs that probe outside the tree before it writes anything down". The sentence states which questions belong to the frame, and it names any question a read-only command answers. Step 7 now says that "a question whose answers differ only in how the code is written is the build's, and gets no probe and no row". The guide's second column holds the issue's own example of such a question: "how a dependency parses its input". Design G9 reads the clause as one that "governs a question a frame asks" and leaves "which questions a frame asks" to this work. The clause's words do not bear that reading, since they say which questions the frame asks. The policy outranks the definition, so a framer that reads both probes what the guide leaves to the build. Design `## Rule changes` says that G9's clause "stays as it reads". The search printed G9's row, item 10's row on the probe paragraph, the *Out* bullet on the two documents, the `## Rule changes` reason, and two plan *Alternatives considered* rows. The fix pass owes the G9 row and the *Out* bullet a fold to match the block below. The two plan rows stand as they read. The section has no `.ko.md` edition in `docs/README.md`'s index, so the operation has no edition's operation.

```markdown
## Rule changes

- change
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  from: So does a question whose answer is a behaviour, a time or an output a read-only command gives:
  to: So does a question the plan turns on whose answer is a behaviour, a time or an output a read-only command gives:
```

```iadd
verdict: fixed 8d88306cb
answer: The framer's third fold made the fix, and phase 3 built nothing for it. Design `## Rule changes` holds the operation as the fix gives it, and narrows the clause of `docs/running/the-agent-set.md` to a question the plan turns on. G9's row says the clause names any question a read-only command answers and that `## Rule changes` narrows it. Item 10's row on the probe paragraph cites G9 for a question the plan turns on, and design *Scope* item 24 leaves the operation to the settle, since this work item does not edit the policy root (design G4). Rerun, `grep -rn -F "G9" agentory/threads/1796021870-a-frame-states-the-plan/` prints design G9's row and item 10's row on the probe paragraph, both as the fold left them, and no *Out* bullet. It also prints the two rows of `frame/plan.md` *Alternatives considered*, which the finding left standing, and this record's own lines (executed).
```

### 7. *Job* says each of the framer's writes is begun from its template, and lists among them the keep files, which have no template

```iadd
severity: should
location: `agents/framer.md:52-69`
evidence: read `agents/framer.md:52-71`, `skills/implement/SKILL.md:355`; executed `git grep -n -F -e "begun from" -e "no template" -- agents/framer.md skills/implement/SKILL.md`
```

Why it matters: the paragraph opens "Your writes are the frame's files under `agentory/threads/<work-item-id>/frame/`, each begun from its template and each holding its rows of the table's first column". Its fourth bullet is the keep files. `skills/implement/SKILL.md` *3. The SDD file set* says a keep file starts from "no template". A keep file also holds lines `git grep` prints, which are no row of the guide's first column. Before the refactor the paragraph said the keep files were "each begun from no template". Item 10's row merged that paragraph and kept "the files written, their templates". So the merge dropped the statement and left the lead stating the reverse. A framer reading the lead looks for a keep file's template and finds none. The search printed the lead and the file set's row, and no other sentence on a keep file's template.

```markdown
Your writes are the frame's files under
`agentory/threads/<work-item-id>/frame/`. The three below are each begun
from their template and each hold their rows of the table's first column:
```

```markdown
The keep files that `skills/verify/SKILL.md` *An absence claim is only as
good as the search behind it* has the framer write before the build are
your writes too, begun from no template, in the form that section gives.
```

The second block replaces the fourth bullet and stands after the list.

```iadd
verdict: fixed aeed0771c
answer: Both blocks stand as given: the lead says the three files below are each begun from their template, and the paragraph after the list says the keep files are begun from no template, in the form `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* gives. Rerun, `git grep -n -F -e "begun from" -e "no template" -- agents/framer.md skills/implement/SKILL.md` prints `agents/framer.md:70`, the keep files' paragraph, and `skills/implement/SKILL.md:355` and `:358`, the file set's rows for a keep file and for `pr.md`. The lead holds its words across a line break at `agents/framer.md:53-54`, so the search does not print it (executed). No sentence gives a keep file a template.
```

### 8. *Judgments of the run* says `agents/crafter.md` has a labels paragraph that is rewritten in place, and design F14 and HEAD say it has none

```iadd
severity: should
location: `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:104`
evidence: read `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:104`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:51`, `agents/crafter.md:61-93`; executed `grep -rn -F "labels paragraph" agentory/threads/1796021870-a-frame-states-the-plan/`
```

Why it matters: the row's *Judgment* cell says that "the scope gains `agents/crafter.md`, whose labels paragraph is rewritten in place". Design F14 says that "`agents/crafter.md` has no paragraph of its own on labels", and that its labels stand in the step that runs the phase's set and in the hand-back step. The build rewrote steps 7 and 10. The row says what the work does, so it is read against HEAD (design G4), and HEAD has no such paragraph. The inspector case this work adds to `agents/inspector.md` step 4 withholds where `frame/design.md` and `frame/plan.md` state one fact in two places that disagree. This pair is such a case. The search printed this one cell. `pr.md` quotes the row's first sentence, which stays as it reads.

```markdown
The scope gains `agents/crafter.md`, whose two *Order of work* steps that hold its labels are rewritten in place (design F14), and the real-path run is written into the *Verified by* paragraph the refactor already rewrites, not beside it.
```

```iadd
verdict: fixed e0df84b59
answer: The orchestrator's records commit rewrote the row's *Judgment* cell: the scope gains `agents/crafter.md`, "whose steps that run the phase's set and hand back are rewritten in place (design F14)", which agrees with design F14 and with crafter steps 7 and 10 at HEAD. Rerun, `grep -rn -F "labels paragraph" agentory/threads/1796021870-a-frame-states-the-plan/` prints only this record's own lines (executed).
```

### 9. A blank line inside `gaps.md`'s `## Not verified` table cuts its last two rows out of the table that `agentic pr-body` copies into the pull request body

```iadd
severity: should
location: `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md:9`
evidence: read `agentory/threads/1796021870-a-frame-states-the-plan/gaps.md:5-11`, `skills/code-review/scripts/pr_body.py:880-886`; executed `bin/agentic unverified`
```

Why it matters: line 9 is empty, between the second and third rows. Markdown ends a table at a blank line, so the rows of lines 10 and 11 render as a paragraph of pipes. `pr_body.py#_gaps` copies the section as it stands into the pull request body, where a person reads the two runs the orchestrator owes as broken text. `bin/agentic unverified` reads all four rows as open, so the check does not see the cut. Phase 2 added the line in `df8337ff1`.

```markdown
| Whether a framer spawned from the release that carries this work writes frames that state each fact in one place and hold no code detail. No case can hold it, since it is a reader's judgment (design G2), and this work item's own frame ran under the definition before it (`frame/plan.md` *Operational impact*) | the orchestrator, at its read of the first frame a framer of the next release writes (`skills/implement/orchestration.md` *The frame is read against the issue at the spawn*) |
| Whether the cases under `evals/behaviour/framer/` pass against the refactored `agents/framer.md`. A run of the eval harness spawns agents, which no agent of the build can do (contract rule 6), so `frame/questions.md` row 1 holds it | the orchestrator, by a run of the eval harness, as `frame/questions.md` row 1 states |
```

```iadd
verdict: fixed f7fe5fdf7
answer: The blank line is gone, and the five rows of `## Not verified` stand under the table's header with none between them: the four this finding read, and phase 3's row for its run of #1704. The two rows of runs on the real path name the orchestrator in the form design *Scope* item 22 gives. Rerun, `bin/agentic unverified` reads this work item's `gaps.md` as 5 open and 0 closed, and the tree as 0 unreadable (executed).
```

### 10. The real-path rule does not say what the run is for a promise that a file states something, so one frame gives it to a suite case and another to a spawned agent

```iadd
severity: should
location: `agents/framer.md:245-254`, `templates/records/sdd-plan.md:17`
evidence: read `agents/framer.md:236-254`, `templates/records/sdd-plan.md:17`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/plan.md:71`, the scratch frame of #1704 named in issue #1702's comment 7272434520, `plan.md` *Phases*
```

Why it matters: the paragraph defines the run as "the product's own entry point, its real dependencies, and the inputs a person gives it". For a plugin whose product is text an agent reads, the paragraph does not say whether a promise such as "`agents/framer.md` ... state[s] the guide" is held by a case that reads the tree's own file, or by an agent spawned under it. This work's own plan reads it the first way ("a *Done when* item of the issue that says what a file states is run by the suite's cases above, which read the tree's own files and no copy"). The measured framer of #1704 read it the second way. Both of its phases' cells name an orchestrator session started on a clone of the branch, and the paragraph gives that session to the orchestrator, since it spawns an agent. Two readings of one sentence cost a spawned session per phase where a case could hold the promise. Under *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다*, that cost makes it a defect. The plan template restates the paragraph, so the fix pass owes the same clause there.

```markdown
A
promise is a *Done when* item of the issue, and where the issue lists none,
a row of the design's *User scenarios & acceptance*. Where a promise is
what a file of the tree states, the run on the real path is a case that
reads that file in the tree and no copy of it; where it is what a party or
a program does under that file, the run starts that party or program.
```

In `templates/records/sdd-plan.md` *Phases*, after "one run on the real path with no stand-in.": "Where the promise is what a file of the tree states, that run is a case reading the file in the tree."

```iadd
verdict: fixed aeed0771c
answer: The framer's paragraph *A phase is verified by its suites, and each promise by a run on the real path* says that where a promise is what a file of the tree states, its run on the real path is a case that reads that file in the tree and no copy of it, and that where a promise is what a party or a program does under that file, the run starts that party or program. The plan template's *Phases* carries the same two clauses, for a session that frames from the template alone. The case is `tests/text/test_the_rules_have_one_owner.py::test_a_promise_a_file_states_is_run_by_a_case_that_reads_the_file_in_the_tree`, and the changelog's second entry states the clause, in `f7fe5fdf7`.
```

### 11. *Overlap with the release* reads only the work items the spawn prompt names, so an order the issue itself states falls outside it

```iadd
severity: should
location: `agents/framer.md:135-145`, `templates/records/sdd-plan.md:25`
evidence: read `agents/framer.md:123-145`, `templates/records/sdd-plan.md:23-25`, the scratch frame of #1704 named in issue #1702's comment 7272434520, `plan.md` *Overlap with the release*
```

Why it matters: step 5 reads "the release's other open work items your spawn prompt names". The plan template's placeholder bounds the set the same way: "as the spawn names them". #1704's issue states an order, after #1702 and before #1703. The measured framer wrote that "the spawn names no other work item of the release", then noted the issue's order beside that sentence. It read neither item for where the works meet, and wrote no row stating which merges first. An order the owner set in the issue is the decision *Overlap with the release* exists to hold, and the step leaves it to whether the orchestrator repeats it in the prompt. The sentence predates this work. Phase 2 moved it from old step 4 into step 5 unchanged. Design *Scope* item 10 rewrites that step, so the round reads the sentence as part of this diff. The fix pass may instead defer it to its own issue. Where it does, it names that home in the close block.

```markdown
   - the release's other open work items your spawn prompt names, and each
     work item the issue orders this work against: each one's issue, and
     its frame where it stands, committed on its branch or merged on the
     release branch. Two items meet where both change the
```

In the plan template's placeholder, "as the spawn names them" becomes "as the spawn names them and as the issue orders this work against them".

```iadd
verdict: fixed aeed0771c
answer: Design *Scope* item 17 narrowed the reading and moved the other work items into step 4, the sources read for every work item, so the fix stands there: "each other open work item of the release that your spawn prompt names or the issue orders this work against", with the one definition of when two items meet. The plan template's *Overlap with the release* reads "as the spawn names them and as the issue orders this work against them", cites step 4 for when two items meet, and has its last sentence say where neither the spawn nor the issue names one. The case is `tests/text/test_the_rules_have_one_owner.py::test_the_framer_reads_the_bounded_sources_for_every_work_item_and_the_rest_for_a_question`.
```

### 12. Steps 4 and 5 say what each source gives the frame, and no sentence says where a source that gives nothing goes, so the measured *Grounding* held a reading log

```iadd
severity: should
location: `agents/framer.md:101-145`, `agents/framer.md:186-187`
evidence: read `agents/framer.md:101-187`, `templates/records/sdd-design.md:7-11`, the scratch frame of #1704 named in issue #1702's comment 7272434520, `design.md` *Grounding*
```

Why it matters: the orchestrator asked whether step 4 still leads a framer to read every source whatever the work. It does, and design *Scope*, Out, decides that each source stays ("Dropping one is weighed against what it caught"). So the reading is the frame's choice and is no finding. What the round finds is where the reading lands. Steps 4 and 5 name each source "for" what it gives the frame. No sentence says that a source that gave nothing is written in no file of the frame. Step 10's report line, "What you read against what you only skimmed", is that read's home. The measured *Grounding* holds such entries as facts: F2 (`routing.md` stands), F3 (a `git log` showing the tree holds #1702), F8 (`agentory/follow-up.md` holds no row for this work) and F9 (the process changes hold no row on the subject). Its policy table also holds rows for clauses every work item is held to, such as contract rules 12 and 19. By the guide's question, no person or program breaks when any of these changes, so the guide leaves them out. The template asks for "each fact a *Scope* edge, a verdict of the plan or the order of the phases stands on". That asks for the right thing, but the definition's steps do not say it. The fix is one sentence closing step 5, which steps 4 and 5 both reach.

```markdown
   A source of steps 4 and 5 that gives the frame none of these, and a
   clause every work item is held to whatever its subject, such as a
   contract rule, is named in your report's line on what you read
   (step 10) and in no file of the frame.
```

```iadd
verdict: fixed aeed0771c
answer: The sentence closes step 6, not step 5. Design *Scope* item 17 left steps 4 and 5 as the reading for every work item and for a question the plan turns on, and step 6 as the reading of the tree, so the last reading step carries it. It opens with design *Scope* item 18's condition: what steps 4 to 6 read goes into `## Grounding` only where a *Scope* edge, a decision or a phase's order stands on it. The sentence the fix gives then follows, for a source that gave none and a clause every work item is held to. The *Grounding* placeholder of `templates/records/sdd-design.md` asks the same of its table, citing step 6, and of its facts line. The sentence in step 4 that sent the spawn's line on the ticket's comments into `## Grounding` in every case is gone, and phase 3's record names that departure. The case is `tests/text/test_the_rules_have_one_owner.py::test_grounding_holds_only_what_the_plan_stands_on`.
location: `templates/records/sdd-design.md`
```

## Confirmations

What matched: design *Scope* item 10, read row by row against `agents/framer.md` at HEAD and at `6d984086a`. These paragraphs keep their sentences: the sentence under the title; *Job*'s opening paragraph; steps 1 to 3; *Never*; *You ask nobody anything*; *A row only a person can answer is reproduced in full in the report*; the mark; *An orchestrator's reading of the frame is answered in one exchange*; and the fold pointer. *Bound each call, not the reading* changed only "wide reading" and "step 4" to "steps 4 and 5", which item 9's two reading rows give (read). The description is rewritten as its row says. Old step 4 is now steps 4 and 5, and the sentence that ranked the policy over the ticket is gone, as its `## Removes` row says. Old step 5 and *What the tree can answer, you answer* are now steps 6 and 7. The library-version assumption is gone, and the assumptions on what the tree already does and on a bug's cause stay. The probe, search and *Verified by* paragraphs are rewritten as their rows say. The kept steps are now 8 to 10, as phase 2's record states. Each paragraph the table keeps after *Replacing a structure is weighed with keeping it* stands unchanged, apart from the sentence finding 3 names (read).

What matched: each sentence the search paragraph lost stands in `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*: the pathspec, the exclusion of the work item's directory, the reason a file name or a narrowed pattern hides a line, the reasons `frame/design.md` gives for a kept line's kind, and what each command prints when the phase is done. The section's first paragraph says whether a search can fail (read).

What matched: design *Scope* items 11 to 15 against the templates, `skills/implement/fold-and-reframe.md` and crafter steps 7 and 10 (read). Both templates keep their headings and table headers. The citations of steps 4 and 5 resolve. `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, with the ten other test modules that read the changed paths, passed 230 under `bin/test` (executed, *Probes*).

What matched: the real-path rule states the two causes, and the orchestrator's timing "after the build and before it spawns the inspector", in the same terms in `agents/framer.md`, `templates/records/sdd-plan.md` *Phases`*, crafter step 7 and the orchestrator's sentence (read). The plan template restates the framer's paragraph beside its citation, which design *Scope* item 14 and the issue's last *Done when* item ask the template to carry for a session that frames from it alone (design F6). The two statements agree.

What matched: `agents/inspector.md` step 4, `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* and the unit fold of `skills/implement/fold-and-reframe.md` state design *Scope* items 5 to 7 (read). `docs/running/the-agent-set.md` *What each party writes, and when* says the inspector re-judges neither the frame nor the code's quality. That agrees with the step's last sentence, which gives no finding for agreeing repetition or code detail.

What matched: `changelog.md`, `pr.md` and both phase records against HEAD (read), apart from phase 2's claim that finding 1 names. `pr.md`'s six quotes stand at the coordinates they name. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English.

The third place the measured framer named was weighed, and it gives no finding. It asked how an optional key that blocks nothing meets *A mark is not the answer to a blocked step*. The paragraph's first sentence is not conditioned on blocking. It binds "a design that adds a mechanism", with its list given as "such as", and asks `## Removes` for what goes in return, or for why nothing can. Whether a configuration key is a mechanism is the judgment that `skills/core/SKILL.md` *The rule a mechanism is kept against* leaves to the framer, and a frame that judges it states the grounds in `## Removes`. The scratch frame's `## Removes` holds rows (read). The paragraph is kept unchanged by design *Scope* item 10, and its words bear one reading.

The scratch frame's F5 quotes a `git grep -n` result as "`skills/implement/orchestration.md` 482", which is a line number. The coordinate paragraph states plainly that a frame coordinate "holds no line number". That is a lapse of the one run and no sentence of the definition, so it gives no finding.

The new cases were read against their groups. Rule 36's entry, the guide-in-*Job* case, the crafter's case and the orchestrator's case each hold a fact no earlier case of their file holds (read). Phase 2 names one step number that no case holds, the citation of steps 4 and 5 in *Bound each call, not the reading*, at `agents/framer.md:309`. The citation resolves at HEAD. It holds no fact the frame states, so it is no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the cases under `evals/behaviour/framer/` pass against the refactored definition | `frame/questions.md` row 1 | the orchestrator, by its run of the eval harness |
| Whether a framer and a crafter spawned from the built definitions name and label a run on the real path as design *Scope* items 14 and 15 state | `frame/questions.md` row 2 | the orchestrator, by its spawn in a scratch clone |
| How the orchestrator takes a run that needs a platform the build's machine lacks, where the orchestrator runs on that machine too: the framer's paragraph gives it such runs and names no means | `agents/framer.md:251-254` | the orchestrator, and the owner where no means stands in the tree |
| The broad gate: the full suite, the repository-wide lint and the format check, which this round did not run (contract rule 2) | `agentory/config.json` `Broad gate` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/behaviour/test_waiver_decided_at_start.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_every_agent_reads_the_contract.py tests/text/test_review_axes.py tests/text/test_the_handoff_before_round_one.py tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py -q` | exit 0, 230 passed, 1 warning about `skills/code-review/SKILL.md:262`, which this work does not touch |
| `bin/agentic unverified` | exit 0; this work item's `gaps.md` read as 4 open, 0 closed, and the tree as 0 unreadable |
| `git merge-tree --write-tree HEAD origin/release/next` | exit 0: the branch merges cleanly with the release branch at #1672's merge |
