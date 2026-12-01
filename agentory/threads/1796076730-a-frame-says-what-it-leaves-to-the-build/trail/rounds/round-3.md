# Review round 3: 1796076730-a-frame-says-what-it-leaves-to-the-build

```iadd
target: 59c23787e, fixes 418a59d57..59c23787e
```

This is a verifying round. It reviewed the range after round 2's target: the round 2 record at `135393379`, the framer's fold at `bc344977e`, the fix pass at `1ece70cc3`, the Status cell of `frame/plan.md` *Phases* row 3 at `d1e67f6be` and the close block at `59c23787e`. The range holds no merge of the base. The release branch's `2afb1ea03`, which this branch does not hold, changes `.claude-plugin/plugin.json` alone, as rounds 1 and 2 found. The round read `routing.md`, the three frame files, `gaps.md`, `changelog.md`, `pr.md` and both phase records whole at `59c23787e`. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English.

Facts carried from rounds 1 and 2 and not re-established: design *Grounding* F5 and F6 as executed at `109a2dfa7`; the two `## Rule changes` operations applying, since the range edits no file under `docs/` and leaves `## Rule changes` as it was; and `agentic pr-body` copying the Phases section whole and `gaps.md` `## Not done` whole, read at `skills/code-review/scripts/pr_body.py:15-25`. Round 2's finding 1 `evidence: executed` line was run again at the target, and its surviving verb mutant was written again from its `## Probes` row.

Each changed paragraph was weighed against the owner's test: no sentence of the changed files contradicts another or points its reader against the guide. Round 2's finding 1 holds as a home for every fix pass. The home it gives a pass that appends no close block, `gaps.md` `## Not done`, is a section the same file defines as what was not taken. That is the one finding below.

## Findings

### 1. A gap a fix pass filled goes to the section the closing memo keeps for what was not taken

```iadd
severity: should
location: `skills/implement/SKILL.md:196-198`, `skills/implement/SKILL.md:397`, `skills/implement/SKILL.md:445-449`, `templates/records/sdd-gaps.md:15`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:65`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:108`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md:38`
evidence: executed `git grep -n -F -e 'within reach and' -e '## Not done' -e 'Not done section' 59c23787e -- skills agents docs templates`; read `skills/implement/SKILL.md:186-205`, `skills/implement/SKILL.md:395-398`, `skills/implement/SKILL.md:439-456`, `templates/records/sdd-gaps.md:13-15`, `docs/layout/the-record-layout.md:110`, `skills/implement/fix-pass.md:120-136`, `skills/code-review/scripts/pr_body.py:15-25`
regression: round-2#1
```

Why it matters: the unit is the sentence of `skills/implement/SKILL.md` *The frame is judged before it is built to* on where a fix pass writes a gap, at lines 192-198, which `1ece70cc3` rewrote. Its last clause sends a gap the pass filled, "with what it took and who reads the result", to `gaps.md` `## Not done` where the pass appends no close block. The same file defines that section at lines 445-449: "Two things go in it", and the second is "What was within reach and deliberately not taken, with its grounds, in prose, because those are decisions rather than pending claims (`## Not done`)". A filled gap is a choice the pass took. So two sentences of one changed file contradict each other, which is what the owner's test refuses. The file's table row at line 397, the template's placeholder at `templates/records/sdd-gaps.md:15` and the policy root's row at `docs/layout/the-record-layout.md:110` state the same definition. `skills/code-review/scripts/pr_body.py:15-25` copies `## Not done` into the pull request body, so the owner and the inspector would read a choice the build made under the heading for what it did not do.

The frame chose this home, and the fix built it as the frame states it. Design *Scope* item 11 (line 65), the plan's `chosen` row at line 38 and *Phases* row 3 say a pass that appends none writes the gap in `gaps.md` `## Not done`. The fix wrote those words in the skill, and the defect came from the frame's choice. That choice took round 2's snippet and the order `skills/implement/fix-pass.md:129-136` gives the account of the range read. Neither weighed the section's definition. The account at `fix-pass.md:133-135` is the base's, outside this range, and is the same kind of instance: an account of a read is not "deliberately not taken" either.

The search above prints each statement of what the section holds: lines 397 and 447-449 of the skill, the template's line 15 and the policy root's line 110. It also prints the places that send something there: the new clause at line 198, the base's `skills/implement/SKILL.md:336` and `skills/implement/fix-pass.md:135-136` on what a builder or a pass did not finish, which the definition covers, and `skills/implement/orchestration.md:350` on what was deliberately left, which it covers too. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it.

The home is a decision of the frame, so the framer's fold settles it before the fix pass, as with round 2's finding 1. One reading keeps the home and widens the definition, so that one order still serves the gap and the account, as plan row 38 argues. Its cost is that the pull request body shows a filled gap under a heading that reads as work not done. The framer may instead choose another home, and the fix pass then rewrites the clause at lines 196-198, design line 65, plan line 38, both lines of `changelog.md` and the case's assertions at `tests/text/test_the_rules_have_one_owner.py:1392-1393`. The snippets below give the first reading.

`skills/implement/SKILL.md`, *4. The closing memo*, item 2 (lines 447-449):

```markdown
2. What was within reach and deliberately not taken, with its grounds, in
   prose, because those are decisions rather than pending claims
   (`## Not done`). A fix pass that appends no close block also writes
   here what a close block would have carried: the account of its read of
   the range (`skills/implement/fix-pass.md` *The narrow set, then the read
   of the range*) and each gap of the frame it filled (*The frame is judged
   before it is built to* above).
```

`skills/implement/SKILL.md`, the `gaps.md` row of the file set (line 397), its fourth cell:

```markdown
the closing memo — what went out unproved and who answers it, what was within reach and not taken, and what a fix pass that appends no close block would have written in one (below)
```

`templates/records/sdd-gaps.md`, the placeholder under `## Not done`:

```markdown
<what was within reach and deliberately not taken, with its grounds; for a fix pass that appends no close block, also the account of its read and each gap of the frame it filled; or "nothing">
```

`frame/design.md` `## Rule changes`, a third operation, since `docs/` is the policy root this work changes only through the settle (design G4):

```markdown
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: what was not verified and who answers it, and what was within reach and deliberately not taken
  to: what was not verified and who answers it, what was within reach and deliberately not taken, and what a fix pass that appends no close block would have written in one
```

The fold also adds the definition's rewrite to design *Scope* item 11 or an item of its own, with a *Phases* row that builds it, and a case that holds the new sentence of item 2, seen red with it removed. The `from:` text occurs once in `docs/layout/the-record-layout.md` at the target (executed, `git grep -c -F`).

```iadd
verdict: fixed 6e3d390d0
answer: Built as `frame/plan.md` *Phases* row 4, design *Scope* item 15, on the framer's fold at `3e447c956`, which keeps the home and widens the definition as the finding's first reading gives it. `skills/implement/SKILL.md` *4. The closing memo*, item 2, now says a fix pass that appends no close block also writes there what a close block would have carried: the account of its read of the range, citing `skills/implement/fix-pass.md` *The narrow set, then the read of the range*, and each gap of the frame it filled, citing *The frame is judged before it is built to*. The `gaps.md` row of the same file's *3. The SDD file set* table and the `## Not done` placeholder of `templates/records/sdd-gaps.md` say the same. A new case, `test_the_closing_memo_holds_what_a_fix_pass_with_no_close_block_writes`, reads the three in the tree; it failed on all five of its facts before the edit, and `agentic mutate` turned red each of the three mutants that cut item 2's new sentence, the row's clause and the placeholder's clause. The two sentences of `docs/layout/the-record-layout.md` are left to the settle, from the operations design `## Rule changes` now holds. The gap sentence of *The frame is judged before it is built to* and the existing case stand as they are, since the definition now holds what they send; `changelog.md` gains one sentence in the *Fixed* entry and one clause in the Process changes row on the widened definition, which the release ships. The evidence's `git grep`, run again at `f674b9389`, prints the four statements of the definition, of which the skill's item 2 and table row and the template now hold the fix pass's close, and `docs/layout/the-record-layout.md:110` and `:153`, which the settle rewrites; and the places that send something to the section, `skills/implement/SKILL.md:198` and `:336`, `skills/implement/fix-pass.md:135-136` and `skills/implement/orchestration.md:350`, each held by the widened definition. The other lines it prints, `skills/code-review/scripts/pr_body.py:23` and `:260` and `templates/setup/config.md:143`, name the heading and say nothing of what the section holds. The fix met no gap of the frame. The account of the pass's read of the range, from its hand-back, written here by the orchestrator. The read ran at `f674b9389`, the commit after the fix that fills row 4's Status cell. `agentic range agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build --from 59c23787e --out <scratchpad>/1796076730-a-frame-says-what-it-leaves-to-the-build/fix-3/range.md`, as typed, printed `59c23787e..f674b9389` and wrote 727 lines. The pass read that file at lines 15-74 (the `frame/design.md` hunks: F12, the *Scope* head, item 15, the *Out* line and the two new `## Rule changes` operations), 255-299 (the end of the `round-3.md` hunk, then the `skills/implement/SKILL.md` and `templates/records/sdd-gaps.md` hunks) and 700-727 (`gaps.md` and `changelog.md` whole at HEAD). It did not read lines 2-14 (the `changelog.md` hunk, which it wrote and read whole at 718-727), 74-155 (the `frame/plan.md` and `frame/questions.md` hunks, read in `git show 3e447c956` at the start of the pass), 155-254 (the finding, read whole with `sed`), 296-415 (the test hunk, which it wrote and ran) or 416-699 (`routing.md` and the three frame files whole). Statements HEAD contradicts in a frame line this pass does not write, named for the fold: the two `to:` texts of design `## Rule changes` for `docs/layout/the-record-layout.md`, which repeated the definition `skills/implement/SKILL.md` *4. The closing memo* states, as the chain check printed (`frame/design.md:126` and `:131`); the framer folded them at `c4af0e384`. The read named neither `frame/plan.md` *Phases* row 4's "stands on nothing" nor the grounds of the *Judgments of the run* row on round 3's finding, both of which lay in the frame files' whole text it did not read through the range file; round 4's findings 1 and 3 name them. The sample is the finding's evidence search, `git grep -n -F -e 'within reach and' -e '## Not done' -e 'Not done section' HEAD -- skills agents docs templates`, whose output and the reason each line stands are above.
```

## Confirmations

```iadd
confirms: round-2#1
```
What holds: a fix pass that appends no close block now has a home for a gap, and every place round 2's search listed states the same order. `skills/implement/SKILL.md:192-198` names the close block of the finding whose fix met the gap, then the last close block the pass appends, then `gaps.md` `## Not done`, with the repair an inspector's `withheld` verdict asks for as the pass that appends none. That pass is the one `skills/implement/fix-pass.md:120-125` names. Design *Scope* item 11 (line 65), S11 (line 95), the plan's `chosen` row (line 38) and both lines of `changelog.md` say the same. Executed: round 2's `git grep`, run again at the target, printed design line 65, plan line 38, the case's line 1387 and `agentory/threads/1795841830-find-leftovers-before-a-round/changelog.md:8`, as the close block says; the last is another work item's sentence on a missing suite command. Executed: `agentic mutate` with four mutants of the sentence turned each red under the case (Probes): the verb changed to "keeps", which survived round 2; both clauses cut; the last place sent to the hand-back; and `## Not done` changed to `## Not verified`. So the close block's claim that the new assertions were red before the rewrite holds for each clause they name. Finding 1 above is a new defect in the same sentence, and this confirmation does not reach it.

What matched: the fold at `bc344977e` and the Phases row it adds. Design line 29 says phase 3 is round 2's fix pass and rebuilds item 11's sentence. *Phases* row 3 delivers that sentence, names the places round 1's fix wrote it, stands on H4, whose *Read by* cell names phase 2's paragraph, and names `1ece70cc3` in its Status cell, which is the commit that changed the paragraph (read). Plan line 61 asks each *Delivers* cell to name what it stands on, and row 3 does. Plan row 49 chose two phases against one for the build, and plan row 34 provides that a fold may add a row for a rebuild. So a third row contradicts no sentence of the plan, and the quote of row 49 in `pr.md` stands word for word (read).

What matched: the frame's other files. `frame/questions.md:8` still cites the row on where a fix pass writes a gap, and the row is there. `gaps.md` is unchanged in the range and still holds the broad gate, the run on the real path and the framer eval as `## Not verified`, each with the orchestrator as its answerer, and no close block claims the broad gate passed (read).

What matched: the new assertions, read against their case. The four strings in `test_the_builder_reads_the_frames_silence_by_one_rule` hold the verb and the two clauses that design *Scope* item 11 states and that no earlier assertion held. They search the paragraph `builders_reading` flattens, so the wrap of the sentence across lines does not hide it. The modules that read `skills/implement/SKILL.md` passed at the target (Probes).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: full suite, repository-wide lint, format check (contract rule 2) | `gaps.md` `## Not verified`, row 1 | the orchestrator, after the last round |
| The issue's second and fourth *Done when* items: a framer spawned from the built definition frames #1705 in a scratch clone, read against design S1 to S5 | `gaps.md` `## Not verified`, row 2 | the orchestrator, after the last round |
| Design S12, the framer eval cases on the built tree against the merge base | `gaps.md` `## Not verified`, row 3 | the orchestrator, after the last round |
| The fix pass's account of its range read and its narrow set, which stand in the hand-back and not in the records | `trail/rounds/round-2.md`, the close block | the orchestrator, who received the hand-back |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/text/test_a_moved_rule_leaves_its_definition.py -q`, in a `git clone --no-local` at `59c23787e` | exit 0, 87 passed |
| `git grep -l -F 'implement/SKILL.md' -- tests`, its list run as `xargs bin/test -q`, in the same clone | exit 0, 528 passed across the 19 modules the list named |
| `bin/agentic mutate skills/implement/SKILL.md` with four mutants: "so it writes such a gap" to "so it keeps such a gap"; both new clauses cut; "and where the pass appends none, as in a repair an inspector's `withheld` verdict asks for, in `gaps.md` `## Not done`." to "and where the pass appends none, in its hand-back."; "in `gaps.md` `## Not done`. In a fix pass" to "in `gaps.md` `## Not verified`. In a fix pass"; `--tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist"`, in the same clone | baseline green; 4 mutants, 4 red; `git status --short` empty afterwards |
| `git grep -n -F -e 'close block of the finding whose fix met it' -e 'whose fix met it' 59c23787e -- . ':!agentory/threads/*/trail/rounds/*'` | design line 65, plan line 38, the case's line 1387, and `agentory/threads/1795841830-find-leftovers-before-a-round/changelog.md:8` |
| `git grep -c -F 'what was within reach and deliberately not taken' 59c23787e -- docs/layout/the-record-layout.md` | 1 |
