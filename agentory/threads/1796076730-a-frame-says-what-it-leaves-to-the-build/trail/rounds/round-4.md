# Review round 4: 1796076730-a-frame-says-what-it-leaves-to-the-build

```iadd
target: af1191509, fixes 59c23787e..af1191509
```

This is a verifying round. It reviewed the range after round 3's target: the round 3 record at `8d393912c`, the judgment row at `994173457`, the framer's fold at `3e447c956`, the fix pass at `6e3d390d0`, the Status cell of `frame/plan.md` *Phases* row 4 at `f674b9389`, the close block at `f74331a4b`, the framer's fold at `c4af0e384` and the judgment row at `af1191509`. The range holds no merge of the base. The release branch's `2afb1ea03`, which this branch does not hold, changes `.claude-plugin/plugin.json` alone, as rounds 1 to 3 found. The round read `routing.md`, the three frame files, `gaps.md`, `changelog.md`, `pr.md`, both phase records and round 3's record whole at `af1191509`. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English (read).

Facts carried from rounds 1 to 3 and not re-established: design *Grounding* F5 and F6 as executed at `109a2dfa7`, and the count of findings in each earlier record. Re-established this round rather than carried: all four `## Rule changes` operations apply to the policy root at the target, and `agentic pr-body` copies the Phases section and `gaps.md` `## Not done` whole (Probes). Round 3's finding 1 `evidence: executed` line was run again at the target.

Each changed paragraph was weighed against the owner's test: no sentence of the changed files contradicts another or points its reader against the guide. The widened definition holds where it stands and in its copies, and round 3's finding 1 is confirmed. Four sentences of the work item's records do not hold at the target, and each is a finding below. Two are in the frame files, one is in the orchestrator's judgment rows, and one is a close block with no account of its read.

Outside the findings: design F12 lists `skills/settle/SKILL.md` among the files whose lines its search prints for another subject, and the same search prints no line of that file at `994173457` or at the target (executed, `git grep` as F12 types it, at each commit). No reader acts on the entries of that list, which only say what the search printed and is not a copy, so the round opens no finding for it. The new case `test_the_closing_memo_holds_what_a_fix_pass_with_no_close_block_writes` holds design *Scope* item 15's fact, and no other case of `tests/text/test_the_rules_have_one_owner.py` or of the modules that read `skills/implement/SKILL.md` asserts the widened definition (read). The module declares no `TARGET`, so `agentic layout --pairs` names no pair for it.

## Findings

### 1. Phase 4 is said to stand on nothing, while the sentence it built cites the lead that handover H4 fixes

```iadd
severity: should
location: `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md:71`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:108`
evidence: executed `git grep -n -F 'It stands on' af1191509 -- agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build ':!*/trail/rounds/*'`, `git grep -n -F 'The frame is judged before it is built to' af1191509 -- skills agents templates`, `bin/agentic pr-body agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build --body ../body.md --base origin/release/next`; read `skills/implement/SKILL.md:447-453`, `skills/implement/SKILL.md:167`, `frame/design.md:35`, `frame/design.md:108`, `frame/plan.md:64-71`, `tests/text/test_the_rules_have_one_owner.py:1414-1471`
regression: round-3#1
```

Why it matters: the unit is the *Delivers* cell of `frame/plan.md` *Phases* row 4, which the framer's fold `3e447c956` wrote and whose row the fix pass's `f674b9389` completed with its Status. The cell says "It stands on nothing". The fix at `6e3d390d0` wrote item 2 of `skills/implement/SKILL.md` *4. The closing memo*, which ends at lines 452-453 by citing "(*The frame is judged before it is built to* above)". That is the lead of `skills/implement/SKILL.md:167`, which handover H4 (`frame/design.md:108`) keeps "as it is spelt at `109a2dfa7`" so that later text can cite it. The new case pins that citation as text, and a mutant that cut it turned the case red (Probes). Design *Scope* item 4 (`frame/design.md:35`) asks each phase's cell to cite "each handover of an earlier phase that it builds on, or reads `nothing`", and plan line 64 has the *Delivers* cell carry that while the table keeps four columns. Row 3 (line 70), which rebuilt a sentence under the same lead, says "It stands on H4". So the two rows of one table read the same dependence two ways. H4's *Read by* cell lists each text that cites one of the two leads and does not list item 2. A later fold that weighs renaming the lead reads that cell and misses the citation. `agentic pr-body` copies the Phases section into the pull request body, so the owner and the inspector read the false cell too (Probes).

The frame said phase 4 stands on nothing. The fix built round 3's snippet, which cites the lead. The defect came from the fold writing the cell before that citation was weighed. The fix pass's read of the frame files after its commit did not name the cell, which finding 4 takes up.

The first search prints lines 28, 68, 69, 70 and 71 of `frame/plan.md`. Line 71 is the only one this finding touches: row 1 stands on nothing and is right, rows 2 and 3 name H4, and line 28 is an *Alternatives considered* row. The second search prints `agents/crafter.md:43` and `skills/implement/orchestration.md:98` and `:246`, which H4's cell names already. It does not print item 2's citation, which is written without the file's path. Both searches are a sample under contract rules 12 and 19, since a statement in other words escapes them. H4 is a handover, so the fold is the framer's (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*).

`frame/plan.md` *Phases* row 4, its *Delivers* cell:

```markdown
design *Scope* item 15. It is built as round 3's fix pass. It stands on H4, whose lead in `skills/implement/SKILL.md` the new sentence of *4. The closing memo* item 2 cites
```

`frame/design.md` *Data & interfaces* H4, its *Read by* cell:

```markdown
phase 2's paragraph, which the guide phase 1 writes already cites; item 2 of `skills/implement/SKILL.md` *4. The closing memo*, which phase 4 writes; `agents/crafter.md` step 3, the design template, the unit fold and the orchestrator's read, which cite one of the two today
```

```iadd
verdict: fixed f67a1256a
answer: The framer's fold at `f67a1256a` takes the finding's reading. `frame/plan.md` *Phases* row 4's *Delivers* cell now reads "design *Scope* item 15. It is built as round 3's fix pass. It stands on H4, whose lead in `skills/implement/SKILL.md` the new sentence of *4. The closing memo* item 2 cites". H4's *Read by* cell in `frame/design.md` *Data & interfaces* now names "item 2 of `skills/implement/SKILL.md` *4. The closing memo*, which phase 4 writes" beside phase 2's paragraph. The framer's search `git grep -n -F -e 'stands on nothing' -e 'one document' -e 'worded in one'` over the frame directory (executed) printed *Phases* row 1, which stands on nothing as it says, and a `rejected` row's failure scenario, which uses the words of another option. No round reads this fix: the *Judgments of the run* row on round 4 judges the run excessive, and the fix changes the work item's records alone, so the inspector reads it (`skills/core/SKILL.md` *Judgment is not licence to skip a party*, row *No fix that no round reads*).
```

### 2. Design *Scope* item 15 says the definition is worded in one document after naming its copies in two

```iadd
severity: should
location: `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/design.md:70`
evidence: executed `git grep -n -F -e 'worded in one' -e 'one document' af1191509 -- agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build ':!*/trail/rounds/*'`; read `frame/design.md:70`, `skills/implement/SKILL.md:397`, `skills/implement/SKILL.md:447-453`, `templates/records/sdd-gaps.md:15`, `frame/plan.md:40`
```

Why it matters: item 15 names the places that state the definition of `gaps.md` `## Not done` outside the policy root: item 2 of `skills/implement/SKILL.md` *4. The closing memo*, the `gaps.md` row of *3. The SDD file set* in the same file, and the placeholder of `templates/records/sdd-gaps.md`. The fold at `c4af0e384` then closes the item's next sentence with "so the definition is worded in one document". At the target the skill words it at lines 397 and 447-453, and the template words it at line 15, in a sentence of its own: "for a fix pass that appends no close block, also the account of its read and each gap of the frame it filled". So the item contradicts itself, and a reader who takes the closing clause at its word reads the template's placeholder as a copy to remove. The plan's `chosen` row at line 40 says what the fold meant: "the policy root's two copies cite it in place of restating it". The search prints line 70 alone, a sample under contract rules 12 and 19. The sentence is the framer's, since the fold that wrote it is.

`frame/design.md` *Scope* item 15, the sentence on the policy root:

```markdown
The two copies in the policy root are `## Rule changes`'s: each stops restating the definition and cites item 2 for it, so no document of the policy root words the definition.
```

```iadd
verdict: fixed f67a1256a
answer: The framer's fold at `f67a1256a` rewrites the policy-root sentence of design *Scope* item 15 to "The two copies in the policy root are `## Rule changes`'s: each stops restating the definition and cites item 2 for it, so no document of the policy root words the definition." The item names the copies in the skill and the template as copies, and no sentence of it says the definition is worded in one document. No round reads this fix: the *Judgments of the run* row on round 4 judges the run excessive, and the fix changes the work item's records alone, so the inspector reads it (`skills/core/SKILL.md` *Judgment is not licence to skip a party*, row *No fix that no round reads*).
```

### 3. Two judgment rows rest on grounds the round records and #1702's design contradict

```iadd
severity: should
location: `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md:93`, `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/frame/plan.md:94`
evidence: executed `grep -c '^### ' trail/rounds/round-1.md trail/rounds/round-2.md trail/rounds/round-3.md`, `grep -n 'F19\|F22' agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md`; read `frame/plan.md:93-94`, `skills/code-review/orchestration.md:166-176`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:73`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:120`, `agentory/threads/1796021870-a-frame-states-the-plan/trail/rounds/round-4.md:19`
```

Why it matters: `frame/plan.md` *Judgments of the run* is read by `agentic settle`'s dry run, and the settle rewrites guidance from what each judgment cost and caught (`skills/core/SKILL.md` *A judgment stands on a source document, and is written down with both*). Its grounds are facts the next reader takes as true.

Row 94 says "Each finding round has had one finding fewer (5, 1, 1)". The parenthesis contradicts the sentence: round 1 has five finding headings, and rounds 2 and 3 have one each. `skills/code-review/orchestration.md:174` lists "a round finds as many findings as the one before it, or more" first among the signals that a run is not converging. Round 3 shows that signal, and the row's grounds state the opposite. The decision itself stands on the row's other ground, a regression's fix pass owed its verifying round, so only the sentence on the count is wrong.

Row 93 says one sweep of the definition's copies "is what ended that pattern in #1702 (its design F19)". #1702's design F22 (`agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:120`) records that its round 4, after F19, found two sentences "F19's searches for fact (b) hold none of the words" of, and swept again. Its rounds go on to `round-6.md`. So F19 did not end the pattern there. The row also opens "Round 1 to round 3 each found a defect in the sentence the previous fix wrote", and round 1 reviewed the build, which no fix preceded. The rows are the orchestrator's, which writes them (`skills/implement/SKILL.md` *3. The SDD file set*, the `frame/plan.md` row).

`frame/plan.md` *Judgments of the run*, the *Grounds* cell of the row on round 3's finding:

```markdown
Round 2 and round 3 each found a defect in the sentence the fix before it wrote. In #1702 one sweep of a fact's copies (its design F19) was followed by a round that found a sentence the sweep's words had not reached, and a second sweep (its F22), so a sweep narrows the pattern and the round after it reads what the sweep missed
```

`frame/plan.md` *Judgments of the run*, the *Grounds* cell of the row on round 4, its second sentence:

```markdown
Round 1 had five findings and rounds 2 and 3 one each, so round 3 found as many as round 2, which `skills/code-review/orchestration.md` *You end the rounds when they stop paying* names a signal that the run is not converging, and the fold swept every copy of the definition the last finding named (design F12), so what round 4 can catch is the diff of that fix and that fold
```

```iadd
verdict: fixed ee6f1886a
answer: The orchestrator's fold at `ee6f1886a` rewrites the grounds of both rows in place. The row on round 3's finding now says that round 2 and round 3 each found a defect in the sentence the previous fix wrote, and that #1702's sweeps (its design F19 and F22) found copies at once though its rounds went on to round 6 after them. The row on round 4 now gives the counts 5, 1 and 1, names the equal last two as the signal `skills/code-review/orchestration.md` *You end the rounds when they stop paying* names, and says the orchestrator weighed it and went on to one round. The same commit adds the row that judges the run excessive from round 4 on. No round reads this fix: the *Judgments of the run* row on round 4 judges the run excessive, and the fix changes the work item's records alone, so the inspector reads it (`skills/core/SKILL.md` *Judgment is not licence to skip a party*, row *No fix that no round reads*).
```

### 4. Round 3's close block carries no account of the fix pass's read of the range, and the read missed a frame cell HEAD contradicts

```iadd
severity: should
location: `agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build/trail/rounds/round-3.md:70`
evidence: executed `grep -n -F -e 'agentic range' -e 'answer:' trail/rounds/round-1.md trail/rounds/round-2.md trail/rounds/round-3.md`; read `skills/implement/fix-pass.md:120-136`, `skills/implement/SKILL.md:303-347`, `trail/rounds/round-3.md:68-71`, `frame/plan.md:71`
regression: round-3#1
```

Why it matters: the unit is the `answer:` of round 3's close block, which the fix pass's `f74331a4b` appended. `skills/implement/fix-pass.md:120-136` has the orchestrator write the account of the pass's read into that `answer:`. `skills/implement/SKILL.md:339-347` says what the account holds. It names the commit the read ran at, quotes as typed the `agentic range` line with the lines the command printed, and quotes each `git grep` of the sample. Then it gives each statement the read leaves standing, with why. The `answer:` quotes no `agentic range` line and none of its output. It describes a re-run of the finding's `git grep` "at `f674b9389`" and ends "The fix met no gap of the frame". No record of the work item holds the `agentic range` line; the search prints none in any round's close block.

The read is not a formality here. `skills/implement/SKILL.md:323-329` has the read name each statement HEAD contradicts in a frame line the builder does not write. After `6e3d390d0`, HEAD contradicts the cell of finding 1, and the read of `frame/plan.md` whole holds that cell. The account names neither it nor the row of `frame/plan.md:93`, which stood before the pass, with the grounds finding 3 shows false. The frame's row 4 asks for the case red and green and the narrow runs, and leaves the read to `skills/implement/fix-pass.md`. The fix ran the case and the runs, and the close block reports the read only through the finding's search. So the account reads as a whole read when it shows a sample. Round 3 put round 2's account under *Not judged* as standing "in the hand-back and not in the records". That reading leaves the records without what `skills/implement/fix-pass.md:129-134` sends into them, so this round does not carry it.

What to write is the account of a read the record does not hold, so the snippet gives its shape. The orchestrator fills each line from the read's output, in the hand-back where it stands, or from a read taken again at the commit it names. Append to round 3's `answer:`:

```markdown
The read ran at `6e3d390d0`. `agentic range 1796076730-a-frame-says-what-it-leaves-to-the-build --from 59c23787e --out <file>`, as typed, printed: <each line it printed>. Statements HEAD contradicts in a frame line this pass does not write, named for the fold: <each, with its coordinate and the fact HEAD gives, `frame/plan.md` *Phases* row 4's *Delivers* cell among them>. The sample: <each `git grep` as typed, with what it printed>. Each statement the read leaves standing, with why, and where the part the sample did not reach stands: <each>.
```

The next fix pass writes its own account the same way in the `answer:` of the close block it appends.

```iadd
verdict: fixed ae06c9345
answer: The orchestrator's fold at `ae06c9345` appends to the `answer:` of round 3's close block the account of the fix pass's read, from its hand-back: the commit it ran at (`f674b9389`), the `agentic range` line as typed with what it printed, the line ranges of the range file the pass read and those it did not, with where it read each part instead, the statements it named for the fold, and that it named neither `frame/plan.md` *Phases* row 4's cell nor the judgment row's grounds, which round 4's findings 1 and 3 name. Rounds 1 and 2 are not reopened: their passes were read by the verifying rounds that followed them, and the finding names round 3's block alone. No round reads this fix: the *Judgments of the run* row on round 4 judges the run excessive, and the fix changes the work item's records alone, so the inspector reads it (`skills/core/SKILL.md` *Judgment is not licence to skip a party*, row *No fix that no round reads*).
```

## Confirmations

```iadd
confirms: round-3#1
```
What holds: the definition of `gaps.md` `## Not done` now holds what a fix pass that appends no close block writes there, so the gap sentence of `skills/implement/SKILL.md:192-198` no longer sends a filled gap to a section defined as what was not taken. Item 2 of *4. The closing memo* (`skills/implement/SKILL.md:447-453`) adds the account of the read and each gap of the frame, citing `skills/implement/fix-pass.md` *The narrow set, then the read of the range* and *The frame is judged before it is built to*. The `gaps.md` row of the file set (line 397) and the placeholder at `templates/records/sdd-gaps.md:15` say the same, and the row points below to item 2 for what "would have written in one" holds. Executed: round 3's evidence search, run again at the target, prints the skill's lines 397 and 447-449, the template's line 15, the policy root's lines 110 and 153, and the places that send something to the section, as the close block says (Probes). Executed: `agentic mutate` turned red each of five mutants, one per fact the new case asserts (Probes), so the close block's claim that the case failed on each fact without the fix holds for each. Executed: the two new `## Rule changes` operations, with the two before them, apply once each to the policy root at the target (Probes). Finding 1 and finding 4 above are new defects in the units this fix pass made, and this confirmation does not reach them.

What matched: the fold at `3e447c956` and `c4af0e384`. Design line 30 says item 15 is phase 4's, and *Phases* row 4 delivers item 15 and names `6e3d390d0`, the commit that changed the skill and the template, in its Status cell (read). F12's list of the definition's copies matches what its search prints at the target, with the one entry named above the findings (executed). `frame/questions.md:8` cites the row on the definition of `gaps.md` `## Not done`, and plan line 40 is that row (read). Plan lines 41 and 42 are the alternatives dropped, each with its failure scenario (read). The chain check printed no notice at a line of `frame/design.md`, before this record was written and after (executed).

What matched: `changelog.md`. The *Fixed* entry's new sentence says the closing memo's `## Not done`, as the skill and the template define it, holds what a pass with no close block would have written in one: the account of its read and each gap it filled. The Process changes row adds the same clause. Both match item 2 and the template (read). `pr.md` quotes no line the range changed, and `agentic pr-body` composed the body at the target with exit 0 (executed).

What matched: `gaps.md` is unchanged in the range. Its `## Not verified` rows hold the broad gate, the run on the real path and the framer eval, each with the orchestrator as its answerer, and no close block claims the broad gate passed. Its `## Not done` reads `nothing`, which holds, since round 3's pass appended a close block (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: full suite, repository-wide lint, format check (contract rule 2) | `gaps.md` `## Not verified`, row 1 | the orchestrator, after the last round |
| The issue's second and fourth *Done when* items: a framer spawned from the built definition frames #1705 in a scratch clone, read against design S1 to S5 | `gaps.md` `## Not verified`, row 2 | the orchestrator, after the last round |
| Design S12, the framer eval cases on the built tree against the merge base | `gaps.md` `## Not verified`, row 3 | the orchestrator, after the last round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py -q`, in a `git clone --no-local` at `af1191509` | exit 0, 68 passed |
| `git grep -l -F -e 'implement/SKILL.md' -e 'sdd-gaps' -e 'the-record-layout' -- tests`, its list run as `xargs bin/test -q`, in the same clone | exit 0, 661 passed across the 25 modules the list named |
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`, in the same clone | exit 0, 5 passed |
| `uvx ruff check` and `uvx ruff format --check` on `tests/text/test_the_rules_have_one_owner.py`, in the same clone | exit 0 and exit 0 |
| `bin/agentic mutate skills/implement/SKILL.md` with three mutants: "also writes here what" to "never writes here what"; the clause "the account of its read of the range" cut; the row's clause ", and what a fix pass that appends no close block would have written in one" cut; `--tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k closing_memo_holds"`, in the same clone | baseline green; 3 mutants, 3 red |
| `bin/agentic mutate skills/implement/SKILL.md` with item 2's citation "(*The frame is judged before it is built to* above)" cut, the same `--tests` | red |
| `bin/agentic mutate templates/records/sdd-gaps.md` with the placeholder's clause on a fix pass cut, the same `--tests` | red, on the template's fact; `git status --short` empty after the three runs |
| `test_tmp_rule_changes_apply.py`, in the round's scratch directory, run once from the clone's root: `rule_changes.parse` on `frame/design.md` and `rule_changes.apply_op` for each operation on the policy root | 4 operations, none refused; the `gaps.md` row of `docs/layout/the-record-layout.md` reads "what was not verified and who answers it, and what its `## Not done` section holds, which `skills/implement/SKILL.md` *4. The closing memo — only what the diff cannot show* defines" |
| `bin/agentic pr-body agentory/threads/1796076730-a-frame-says-what-it-leaves-to-the-build --body ../body.md --base origin/release/next`, in the same clone | exit 0; the body's *How it was built* copies *Phases* row 4 with "It stands on nothing" |
| `git grep -n -F -e 'within reach and' -e '## Not done' -e 'Not done section' af1191509 -- skills agents docs templates` | `docs/layout/the-record-layout.md:110` and `:153`, `skills/code-review/scripts/pr_body.py:23` and `:260`, `skills/implement/SKILL.md:198`, `:336`, `:397`, `:447` and `:449`, `skills/implement/fix-pass.md:135-136`, `skills/implement/orchestration.md:350`, `templates/records/sdd-gaps.md:13` and `:15`, `templates/setup/config.md:143` |
| F12's `git grep`, at `af1191509` and with `skills/settle` named at `994173457` | at the target, lines in the files F12 lists, and none in `skills/settle/SKILL.md`; at `994173457`, no line of `skills/settle/SKILL.md` |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, the plugin's copy and the tree's, before the record was written | exit 0 from each; round 3's finding owes a verifying round, the gate record and the inspection are not yet written; no notice at a line of `frame/design.md` |
