# Review round 1: 1796769429-a-window-case-acts-before-its-state

```iadd
target: d444fe807 against origin/release/next
```

The round reviewed the branch against `origin/release/next` (`6b7947e95`), the commits `cc265fe0b` to `d444fe807`, in the worktree the spawn named. Stage 1 held the build to `frame/design.md` *Scope* items 1 to 4, S1 to S6, H1, and the `chosen` rows A1, A4, A6, A9 and A17 of `frame/plan.md`, and read the issue's two *Done when* items as `gh issue view 1862` printed them. Stage 2 read the new file and the two sentences for what a later proofer or inspector would misread. The diff holds no case that drives a window or a process, so the reading of `skills/code-review/when-a-case-acts.md` itself had no case to apply to.

Carried, not re-established: G3, G4, G5, G6, G8 and G10 of `frame/design.md` as coordinates. G7 was run again at the target (`git grep -n -E 'file-length\.md|merge-round\.md' -- ':!agentory' ':!tests'`), and it printed the same readers: `agents/proofer.md`, `docs/layout/the-record-layout.md` and `skills/code-review/orchestration.md`. This is the work item's first round, so no earlier verdict carries.

## Findings

### 1. The file's first reading drops the issue's "still" instance, so a press on an enabled control that is still moving reads as no member

```iadd
severity: must
kind: promise not shown
location: `skills/code-review/when-a-case-acts.md:27-32`, `tests/text/test_a_moved_rule_leaves_its_definition.py:1078-1100`
evidence: executed `gh issue view 1862 --json body` and `git grep -n -w -F still -- skills/code-review/when-a-case-acts.md agents/proofer.md agents/inspector.md`; read `agentory/threads/1796769429-a-window-case-acts-before-its-state/frame/design.md:52`, `agentory/threads/1796769429-a-window-case-acts-before-its-state/frame/plan.md:68`
```

Why it matters: the issue's first *Done when* item names the first reading's instances as "an element drawn, enabled and still; a chain rested". S3 at `frame/design.md:52` promises the same instances: "such as an element drawn, enabled and still, or a chain rested". The orchestrator's row at `frame/plan.md:68` claims that the three readings stand in S3 "with each instance it names". The build writes, at `skills/code-review/when-a-case-acts.md:27-30`, "A press on a control before the program drew or enabled it, a keystroke before the editor measured its lines, an act before a chain of earlier acts came to rest". Drawn, enabled and the rested chain are all there. Still is not: the `git grep` for the word `still` prints nothing in the file. "Still" is the one instance where the control exists and is enabled but is still moving, for example sliding into place or being laid out again. That is the case most likely to pass a reader who checks only for a wait on existence or enablement. A proofer who reads the list sees "drew or enabled" and clears a case that waits for `enabled` and then presses mid-animation. The inspector reads the file against the issue, and the issue names the instance. The S3 case at `tests/text/test_a_moved_rule_leaves_its_definition.py:1078-1100` pins only the three headline phrases. That is what S3's *Verifiable how* cell asks, so the case is no defect. It does mean nothing would stop a later edit from removing the instance again once it is restored. The search covers one word and is a sample: another spelling of the instance would escape it. I read the file whole, all 57 lines, and found no other wording for the instance.

```markdown
- **An act sent before the state it assumes is reached.** A press on a
  control before the program drew it, enabled it and let it stand still, a
  keystroke before the editor measured its lines, an act before a chain of
  earlier acts came to rest. The program drops the act or takes it at the
  wrong place, and the case's next read finds nothing wrong with the case.
  It fails on a machine where the program was one step behind.
```

The lines from "The program drops the act" to the end of the item stand as they are; only the first sentence changes. To pin the restored instance, the fix pass can add one assertion to `test_the_file_of_a_window_case_names_the_three_readings_and_the_cause`, after the loop over the three readings:

```python
    assert "enabled it and let it stand still" in text, (
        "the first reading does not name a control that is drawn and enabled "
        "but still moving, which the issue names"
    )
```

```iadd
verdict: fixed daeb047f8
answer: I took the paste-ready fix as written: the first reading of `skills/code-review/when-a-case-acts.md` now says "drew it, enabled it and let it stand still", so the issue's "still" is named. `test_the_file_of_a_window_case_names_the_three_readings_and_the_cause` pins "enabled it and let it stand still"; `agentic mutate` replaced it with "enabled it and let it" and the case went red. The wording shares no 15-word run with a definition, and `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py` passed. I read the range at `f624585f5` with `bin/agentic range agentory/threads/1796769429-a-window-case-acts-before-its-state --from d444fe807 --out <scratch>/range-fix.txt --fix-pass` (112 lines, read to the last; no hunk cut); the one statement HEAD made false in a record I write is the `gaps.md` row on the second Done-when item, which I corrected in `f624585f5`. The `phase-1.md` sentence "no round has read" is not in it; the Status cell still names the phase's own commit. The sample of `git grep -n -w -F still -- skills/code-review/when-a-case-acts.md agents/proofer.md agents/inspector.md` now prints the file's line 28 and `agents/proofer.md:172` outside step 4; it is a sample under rule 12, and a spelling of the instance in other words would not show in it.
```

### 2. The third reading gives no reason it fails on a slower machine, where *Scope* item 1 and S4 promise one for each reading

```iadd
severity: must
kind: promise not shown
location: `skills/code-review/when-a-case-acts.md:39-44`
evidence: executed `git grep -n -i -E "slower|one step behind" -- skills/code-review/when-a-case-acts.md`; read `skills/code-review/when-a-case-acts.md:27-44`, `agentory/threads/1796769429-a-window-case-acts-before-its-state/frame/design.md:31`, `agentory/threads/1796769429-a-window-case-acts-before-its-state/frame/design.md:53`
```

Why it matters: *Scope* item 1 at `frame/design.md:31` names the three readings "each as a form of that cause with the reason it fails on a slower machine". S4 at `frame/design.md:53` says the file "gives each reading the reason it fails on a slower machine". The phase record and the gaps row leave this judgment to this round's stage 1. The first reading ends "It fails on a machine where the program was one step behind" (`:31-32`). The second ends "On a slower one the state arrives after the deadline" (`:36-38`). The third reading at `:39-44` says the outside state moves only when the program has finished its act, and that a read between the program's own two steps sees a state that was never its result. It never says why the read passes on the agents' machine and fails on a slower one. The `git grep` prints `:19`, `:32` and `:36`, and no line between `:39` and `:44`. This is the reading behind owlery's read of the index between the chain's own `git add` and `git commit` (G2). It is also the one whose fast-machine pass is least obvious to a reader: on the agents' machine, the program has always committed before the case reads. Without that sentence, a proofer who sees the case pass locally has nothing in this item that tells it the pass is the machine's speed. The class paragraph at `:17-21` does say this for the class, but the frame owes it per reading.

```markdown
- **A state outside the program read before the program that changes it has
  answered the act that changed it.** What git, a file or a socket holds
  moves when the other program has finished its act, which the case's act
  returning does not say. On a fast machine the program has finished before
  the case reads, so the read finds the result. On a slower one the read
  lands while the program is still mid-act. A read between the program's own
  two steps, such as the index between an add and a commit, sees a state
  that was never the program's result.
```

No case pins this sentence, and none is owed: S4's *Verifiable how* cell gives everything other than the full-speed sentence to the round's stage 1 read.

```iadd
verdict: fixed daeb047f8
answer: I took the paste-ready fix as written: the third reading now says that on a fast machine the program has finished before the case reads, and that on a slower one the read lands while the program is still mid-act. I wrote no case for the whole sentence, as the finding says none is owed, but `test_the_file_of_a_window_case_names_the_three_readings_and_the_cause` holds "the read lands while the program is still mid-act", and `agentic mutate` replacing it with "the read lands while the program is done" went red. After the fix each of the three readings gives its reason (the first "one step behind", the second "arrives after the deadline", the third the new sentences), read at `skills/code-review/when-a-case-acts.md:27-47`. The narrow run `bin/test tests/text tests/behaviour -q` at `daeb047f8` gave 1140 passed, 22 skipped, and ruff check and format check on the test file exited 0. The last run was not repeated after the `gaps.md` commit, which touches no code.
```

## Confirmations

What matched: H1 holds word for word. `agents/proofer.md:35-38` reads "Where that diff adds or changes a case that drives a window or a process it does not own, open `skills/code-review/when-a-case-acts.md`". `agents/inspector.md:198-199` reads "Where a fix of either kind adds or changes a case that drives a window or a process it does not own". `skills/code-review/when-a-case-acts.md:5-6` reads "holds a case, new or changed, that drives a window or a process it does not own". So the issue's clause is the same in all three, and only the words around it differ. The file says what driving and owning mean at `:6-11`. Read.

What matched: S1 and *Scope* item 2. The sentence stands in step 4 of `agents/proofer.md` *Order of work*, the step that reviews the target in a finding round, a verifying round and a merge round (A4), and it states none of the three readings. Read at `agents/proofer.md:34-38`.

What matched: S5 and *Scope* item 3. The inspector's sentence stands at the end of step 4 (`agents/inspector.md:198-202`), after the reads of a pass small by count and of a commit no finding names, which is where A15 leaves the build its choice. It reads the case "under the first judged clause", and its `withheld` reason "names the case and says a verifying round reads the pass", as S5 states. The inspector reads no such case under `straight to the PR`, which matches *Scope* (out) and A6, and the changelog says so at `changelog.md:3`. Read.

What matched: S2. The first paragraph under the title (`skills/code-review/when-a-case-acts.md:3-11`) names the proofer at step 4 of `agents/proofer.md` *Order of work*, the inspector at step 4 of `agents/inspector.md` *Order of work*, and the condition, as the sibling files `file-length.md` and `merge-round.md` open (G4). Read.

What matched: S6. Neither definition states a reading: the three phrases that the S6 case looks for are absent from both, and so is any other wording of a reading. Executed by the narrow run below, and read in both definitions' step 4.

What matched: the issue's second *Done when* item, which `gaps.md:9` gives to this round. The file names the class by its cause (`:14-16`), says a pass at full speed is no ground to clear it (`:20-21`), and sends a form outside the three back to the cause (`:23-25`). It names no call a harness spells a wait or a press with. "Five seconds" at `:34` is an example of a deadline, not a spelling to match. The one gap against S4's per-reading reason is finding 2. Read.

What matched: the build's `seen red` claim at `trail/phases/phase-1.md:15-30`. Each mutant deletes a phrase that exactly one assertion of the four cases holds as a substring, so each goes red at that assertion. "first judged clause" appears nowhere else in the inspector's step 4, and no window_case case other than the one named reads the mutated text. The S6 case passes against the tree before the work, and its red was shown by a sentence added, which is the form contract rule 15 asks of a case that asserts an absence. Read, not re-run.

What matched: the narrow run. `bin/test` over the test modules that read the changed texts and the paste check exited 0, and `uvx ruff check` and `uvx ruff format --check` on the changed test file exited 0. The one warning names `skills/code-review/SKILL.md:397`, a file the diff does not touch. Executed.

What matched: the operation of `frame/design.md` `## Rule changes`, read before the merge as `gaps.md:8` and the phase's *Verified by* cell ask. Its `from` line stands whole at `docs/layout/the-record-layout.md:57`, and its `to` line puts the new file into that list in path order. The `gaps.md` row names the settle and the settling session as the cell does, so the open row is no finding. Read.

What matched: the tests against their group. `test_each_file_the_proofer_opens_names_its_reader_and_the_step` holds the opening of `merge-round.md` and `file-length.md` and lists neither the new file nor the inspector. The new cases hold the inspector's sentence, the file's opening including the inspector, and the three readings. None of that is already in the group, so no new case duplicates one. Read at `tests/text/test_a_moved_rule_leaves_its_definition.py:1006-1115`.

What matched: the labels. `gaps.md:7` labels the broad gate unverified and names the orchestrator, which is honest: the build ran `tests/text` and `tests/behaviour` and the ruff checks on the changed file, not the whole suite. `gaps.md:10` gives the agent-spawned run to no one, as A13 rejects it. Read.

The open findings are 1 and 2. After their fix pass, a verifying round reads the fix diff. Then come the orchestrator's runs on the real path and its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and after them the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at the target: the full suite, the repository-wide lint and the typecheck. Contract rule 2 keeps it from this round | `agentory/threads/1796769429-a-window-case-acts-before-its-state/gaps.md:7` | the orchestrator |
| Whether a proofer or an inspector given a diff that holds such a case opens the file and finds the case: no agent was spawned on such a diff, and `frame/plan.md` A13 owes none | `agents/proofer.md:35-38`, `agents/inspector.md:198-202` | the orchestrator, at the first diff of a window-driving suite that this text meets |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_review_axes.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_proofer_reads_a_merge_round.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_record_is_written_in_words.py tests/text/test_every_agent_reads_the_contract.py -q` | 183 passed, 1 warning, exit 0 |
| `uvx ruff check tests/text/test_a_moved_rule_leaves_its_definition.py` and `uvx ruff format --check` on the same file | exit 0 and exit 0 |
| `git grep -n -w -F still -- skills/code-review/when-a-case-acts.md agents/proofer.md agents/inspector.md` | one line, `agents/proofer.md:172`, outside step 4 and about the rounds; none in the file |
| `git grep -n -i -E "slower\|one step behind" -- skills/code-review/when-a-case-acts.md` | `:19`, `:32`, `:36`; no line in `:39-44` |
