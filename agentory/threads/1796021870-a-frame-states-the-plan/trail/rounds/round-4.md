# Review round 4: 1796021870-a-frame-states-the-plan

```iadd
target: 5e5ed6aa8, fixes a28a1bf9f..5e5ed6aa8
```

This is the verifying round over round 3's fixes. The range from round 3's record `a28a1bf9f` to `5e5ed6aa8` holds the framer's sixth fold (`97c29f74e`, `6654428c3`), phase 6 (`d0b2d9416`, `ad1dd421e`, `d6a863817`, `49dfb1195`, `8778ca88b`), round 3's close blocks (`43045f686`) and the orchestrator's row of *Judgments of the run* (`5e5ed6aa8`). The range holds no merge (`git log --merges a28a1bf9f..HEAD` printed nothing, executed), and `origin/release/next` at `23aa4d68f` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, executed). The code the round reviewed is the diff of `skills/code-review/gate-to-pull-request.md`, `skills/implement/SKILL.md`, `skills/implement/orchestration.md` and the two test files over that range.

Carried from round 3, not established again: the coordinates of its four findings and the readers of the sections they name. Each of round 3's closes was re-derived at HEAD. Each finding's own search was run again, and each was run under other wordings as well, as *Confirmations* states.

The records step 3 of `agents/proofer.md` names were read whole at `5e5ed6aa8`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-6.md` and `trail/rounds/round-3.md`. No `pr.<lang>.md` is owed, since both language keys of `agentory/config.json` read English. Design F19 was read row by row against the places it names, and not taken from phase 6's record of the same read.

The owner's test was applied by reading each sentence phase 6 changed with the sentences around it: the order of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* with *Orchestrator: how the work is routed*, the batch bullet with `agents/framer.md` step 7 and the residue rule, `skills/implement/SKILL.md` *3. The SDD file set* whole, and `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* whole. Two sentences of that last section now take the broad run straight after a repair's round, where the repair path phase 6 rewrote takes the runs on the real path first: finding 1.

Each case phase 6 added was read against the other cases of its file. `test_the_order_places_the_runs_on_the_real_path_where_no_round_runs` holds the route with no round, which the case of the orchestrator's own order does not read. `test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` holds this file's two sentences, which the proofer's case of the same run does not read. `test_the_questions_row_holds_the_open_questions_and_names_both_writers` holds the *Holds* cell and the orchestrator as a writer, which `test_the_file_set_names_who_writes_each_file` does not read. Each holds a fact no earlier case of its group holds (read).

## Findings

### 1. Two sentences of the section still take the broad run straight after a repair's round, where phase 6 has the repair path take the runs on the real path first

```iadd
severity: should
location: `skills/code-review/gate-to-pull-request.md:67-69`, `skills/code-review/gate-to-pull-request.md:152-154`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:187`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:101-102`
evidence: read `skills/code-review/gate-to-pull-request.md:65-75`, `skills/code-review/gate-to-pull-request.md:91-98`, `skills/code-review/gate-to-pull-request.md:145-156`, `skills/code-review/gate-to-pull-request.md:166-186`, `skills/implement/orchestration.md:48-76`, `skills/implement/fix-pass.md:94-116`, `skills/verify/orchestration.md:30-36`, `skills/verify/orchestration.md:70-76`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:73-107`, `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md:187`, `agentory/threads/1796021870-a-frame-states-the-plan/changelog.md:4`; executed `git grep -n -i -E "(gate|broad run|broad gate)( runs)? again|run the gate|again afterwards|runs again" -- agents skills docs templates README.md CONTRIBUTING.md ':!skills/writing-style'`, a `perl -0777` search of the tracked Markdown files under `agents`, `skills`, `docs` and `templates`, `README.md` and `CONTRIBUTING.md`, without `skills/writing-style`, for `broad\s+(run|gate)\s+again`, `gate\s+again`, `repair\s+path`, `inspector\s+again` and `verifying\s+round\s+on\s+its\s+diff` across line breaks, `git blame -L 150,154 skills/code-review/gate-to-pull-request.md`
```

Why it matters: phase 6 rewrote the repair path of `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the sentence at `:177-184` on a repair that the row *No fix that no round reads* of `skills/core/SKILL.md` gives to a round. After the verifying round's record, that path now takes "the runs on the real path that `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places before the preflight, since the pass that made the fix can hand one back `unverified`, then run the broad gate again". Two other sentences of the same section still take the broad run straight after a repair's round.

- `:67-69`, the stated limit, restates that path. A defect that one platform shows, found once the pull request is open, "takes the repair path below: a verifying round on its diff, the broad run again, and the inspector again". The path below now holds a step between the round and the broad run, so this summary of it is short of that step. Before phase 6 the path took nothing between the round and the broad run, and the summary held. Phase 6's diff made it false.
- `:152-154`, the repair after a failing broad run, reads: "Review a repair that the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* gives to a round, and run the gate again." Its fix goes through the same fix pass, and `skills/implement/fix-pass.md:107-113` has that pass hand back `unverified` a run whose path the fixes changed. So the reason phase 6 gives holds here too. Before phase 6 this sentence and the repair path both went from the round to the gate. Now the section gives the two repairs two orders for the same case.

An orchestrator that follows either sentence meets the consequence round 3's finding 4 named. The inspector withholds over the run's open row, after a broad run the next fix will spend.

One reading would remove the disagreement: the sentence opening "You take them once" (`:93-98`) also holds every later run of the gate, and so covers both repairs. Phase 6 did not take that reading. Design F19 marks the repair path `disagrees` because "it takes the broad run again once that round's record is committed, and a fix pass can hand a run back before it" (`frame/design.md:102`), and phase 6 wrote the runs into it. By that row's measure, both sentences disagree. Text an agent reads has one reading (`skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다*), and the section now gives two.

Both sentences predate this work (`git blame` names `da7bd3968` of 2026-11-23 for `:152-154`). Phase 6's change to the repair path made them disagree with it. F19's sweep for fact (b) did not reach them: none of its searches holds "again" or "repair path", and its table lists two sentences of the section (`frame/design.md:101-102`). F19 calls itself a sample, so the record is not false, but it is incomplete at two places its own fact covers. Design *Scope* item 36 says "two sentences", so the frame names no edit of these. The changelog says the file "takes them again after a repair that a verifying round reads" (`changelog.md:4`). That holds of the repair path. It holds of the repair after a failing broad run only once that sentence takes the runs.

The `git grep` printed `:154` and `:183`. It also printed `skills/verify/orchestration.md:75`, whose "the broad gate runs again afterwards" leaves the timing to `skills/code-review/gate-to-pull-request.md`, as its section says at `:30-36`. It printed `skills/code-review/orchestration.md:337`, `:352` and `:414` and `skills/verify/SKILL.md:268` too. Those state what a merge or a later commit owes, as F19 marks them. The `perl` search printed `:68`, `:154` and `:182` of this file and the same lines of the other files. It also printed `inspector again` at `:69`, `:173`, `:190`, `:193` and `:197` of this file, at `skills/code-review/orchestration.md:376` and `:410`, and at `docs/running/the-run.md:124`. Each of those names when the inspector runs again and places no broad run. Both searches are samples under contract rules 12 and 19, since a statement in other words escapes them.

The stated limit, at `skills/code-review/gate-to-pull-request.md:67-69`:

```markdown
it takes the repair path below: a verifying round on its diff, the runs on
the real path, the broad run again, and the inspector again.
```

The repair after a failing broad run, at `skills/code-review/gate-to-pull-request.md:152-154`:

```markdown
Review a repair that the row *No fix that no round reads* of
`skills/core/SKILL.md` *Judgment is not licence to skip a party* gives to a
round, and once that round's record is committed take the runs on the real
path that `skills/implement/orchestration.md` *Orchestrator: the order
inside a ticket* places before the preflight, since the pass that made the
fix can hand one back `unverified`, then run the gate again.
```

The frame needs the fold first. Design *Scope* item 36 changes "two sentences" to four and names these two. F19 gains a row for each, marked `disagrees` and answered by item 36. The case `tests/text/test_the_rules_have_one_owner.py::test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path` reads both sentences as it reads the repair path, and the fix pass shows each guard red as contract rule 15 asks. The changelog sentence then stands as it reads.

## Confirmations

```iadd
confirms: round-3#1
```
What holds: the bullet at `skills/implement/orchestration.md:307-311` says a question whose answers would not change what gets built is the build's, as `agents/framer.md` step 7 states. It says the batch neither asks it nor writes it, and its last sentence says "Only where different answers change what gets built does the work actually have to wait". That is the class step 7 names at `agents/framer.md:185-187` and the residue rule at `:297-299`, so a question whose answers differ only in how the code is written has one fate (read). The finding's search, run again as written, printed `agents/framer.md:186`, `docs/releasing/branch-and-release.md:12` and `skills/implement/bootstrap.md:12`, as the close's answer states, and no line of `skills/implement/orchestration.md`. A wider search added "mean different", "what you build", "actually have to wait" and "have to wait". It printed the bullet as rewritten, `agents/framer.md:186` and `:298`, and `docs/releasing/branch-and-release.md:12`, which is about the version. In the records it printed the round records, which quote the old sentence, design *Scope* items 20 and 33 and the `## Removes` row, `trail/phases/phase-3.md:15` and `trail/phases/phase-6.md`, which agree (executed). The case holds "different answers change what gets built" among its facts and "mean different code" among the sentences gone (read).

```iadd
confirms: round-3#2
```
What holds: the `frame/questions.md` row of `skills/implement/SKILL.md` *3. The SDD file set* names "the open questions, each with who answers it and its default", the name `agents/framer.md:50` and `:65-66` give the rows. Its *Holds* cell says what stands open in a row: a question the tree and a probe could not settle, or a run on the real path or an act that leaves the machine, citing the value `a person`. Its *Written by* cell names the orchestrator for the rows the run adds, citing `docs/running/the-run.md` *The run*, which has the orchestrator write those rows (`docs/running/the-run.md:41-44`, `:86-87`). The sentence on a later row names "an open question" and points at the cell (read). The finding's first search, run again, printed the person's row in `agents/crafter.md:73`, `agents/framer.md:281`, `agents/inspector.md:123`, `skills/implement/fix-pass.md:112` and `skills/implement/orchestration.md:75`, which agree. It printed `skills/implement/SKILL.md:144`, a person's question, which stands, and `docs/layout/the-record-layout.md:109` and `:153`, which `## Rule changes` answers. Its second search printed `docs/layout/the-record-layout.md:109` and `skills/implement/orchestration.md:265` and `:329`, as the close's answer states. A wider search added "only a (human|person) (can|could)", "human can make" and "person can (make|decide)" over `README.md`, `README.ko.md`, `hooks` and `lib` too. It printed besides `agents/crafter.md:95`, `agents/framer.md:301`, `docs/method/iadd.md:15` and `skills/code-review/SKILL.md:33`, each on another fact. It also printed `docs/running/the-agent-set.md:50`, which `## Rule changes` answers (executed). Each of the four `from:` lines of design `## Rule changes` stands once in its document, the first wrapped across `docs/running/the-agent-set.md:55-56` (executed with `git grep -F`, and read).

```iadd
confirms: round-3#3
```
What holds: the value `a person` at `skills/implement/SKILL.md:329-334` names what the product should be, a value somebody has to be accountable for, a run on the real path that needs a platform no machine of the run has, citing the order, and an act that leaves the machine, which the run leaves for the person, citing `docs/running/the-run.md` *The run*. That section's paragraph on such an act writes its row with `a person` in the `Who can answer` cell (`docs/running/the-run.md:62-87`). So the value now names each kind of row the tree writes with it (read). The case reads the value's own sentence, ending before "Where the work item's `Automation` row", and holds the act and the citation (read).

```iadd
confirms: round-3#4
```
What holds: the sentence opening "You take them once" (`skills/code-review/gate-to-pull-request.md:93-98`) names first the runs on the real path that the order places before the preflight, citing the order's section, and then the changelog's state and the drained rows. That is the preflight condition the finding asked for. The finding's first search, run again, printed the lines the close's answer lists, `skills/code-review/gate-to-pull-request.md:93` and `:186` and `skills/implement/orchestration.md:50` and `:65` among them, and no line that gives another condition for taking the preflight. Its second search printed the two sentences of `skills/code-review/gate-to-pull-request.md` and no line of `skills/code-review/orchestration.md`, `skills/code-review/SKILL.md` or `skills/verify/orchestration.md` (executed). Finding 1 of this round names two other sentences of the same section, the stated limit's summary of the repair path and the repair after a failing broad run. Neither is the preflight's condition, and both are outside the finding's location, so this close holds for the defect the finding named. Finding 1 is a finding of its own, with no `reopens:` line.

What matched: design F19 against HEAD, row by row (read). The four rows of (a) on `skills/implement/SKILL.md` *3. The SDD file set* and the row on the batch bullet now agree, as *Confirmations* above states. The rows marked `agrees` and unchanged stand as each row says: `agents/framer.md` *Job* and the residue rule, `agents/crafter.md:64-75`, `skills/implement/fix-pass.md:94-116`, `agents/proofer.md:184-192`, `skills/code-review/SKILL.md:14-18`, the drain section at `skills/implement/orchestration.md:650-685`, `skills/verify/orchestration.md` *The broad gate*, `templates/records/sdd-questions.md`, `README.md:160-166` and the message at `hooks/ask-under-automation.py:192-198`. The rows on `docs/layout/the-record-layout.md:109` and `:153` and `docs/running/the-agent-set.md:50` still disagree at HEAD, and `## Rule changes` answers them through the settle (design *Scope* item 37). The `states less` row stands as *Scope*, Out, keeps it (`agents/inspector.md:5`, `docs/running/the-broad-gate.md:4` and `:12`, `README.md:42` and `:301`). Each place the table names agrees with its mark. Finding 1 names two places the table does not name.

What matched: the order's sentence of design *Scope* item 39 at `skills/implement/orchestration.md:50-61`, read with *Orchestrator: how the work is routed* (read). It places the runs once the last round leaves no finding open, or once `pr.md` is committed where `Review` reads `straight to the PR`, and before `agentic gate --preflight`. That agrees with `skills/code-review/orchestration.md:442`, where the orchestrator writes `pr.md` before the broad run when no round runs. The fix a failing run causes there is the build's, "unless the route is raised", and `skills/implement/orchestration.md:604-611` raises a `straight to the PR` route where its diff reaches what its grounds did not name or its inspector withholds on that. So the citation names a rule that stands. `skills/implement/orchestration.md:480-483` says `straight to the PR` turns off the reviewer alone, and `docs/running/the-review-and-parity-arms.md:46-53` says the same, so the place before the preflight is where the tree puts that route's broad run (design F21).

What matched: the *Holds* cell beside the value `a measurement` (read). The cell says a row holds "a question the tree and a probe could not settle", and the value says "a probe, a command or a count settles it". Read with design *Scope* item 30's last sentence and `agents/framer.md` *A question a command answers is answered by running it*, the cell names what the framer's own probe could not settle at framing time. The value names what settles the row later, as this work item's `frame/questions.md` rows 1 and 2 show. The two do not give one row two holders.

What matched: phase 6's record against HEAD (read). Its decision paragraphs name the sentences as HEAD holds them. Its claim that the case of item 39 first failed at an `index` call and then gained a presence assertion matches the case's first assertion. Its seen-red table was sampled once. Removing "once `pr.md` is committed" from the order went red at the guard the table names (*Probes*).

What matched: `changelog.md` and `pr.md` against HEAD (read). The six quotes of `pr.md` stand at the coordinates they name. The changelog's accounts of the batch's wait, the file set's row and value, and the order with and without rounds state what HEAD holds. Its sentence on the repairs is weighed in finding 1. `gaps.md` holds five rows under `## Not verified`, none closed, and phase 6 added none, since its cell gives no run beyond the cases (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the cases under `evals/behaviour/framer/` pass against the refactored definition | `frame/questions.md` row 1, `gaps.md` row 9 | the orchestrator, by its run of the eval harness |
| Whether the frame of #1704, written again under the built definition, states each fact once and holds no code detail, and holds as `frame/plan.md` *Phases* row 3 states; the round owes no finding on runs not yet taken | `gaps.md` rows 8 and 11 | the orchestrator, by its read of that frame and its run on the real path |
| Whether a framer and a crafter spawned from the built definitions name and label a run on the real path | `frame/questions.md` row 2, `gaps.md` row 10 | the orchestrator, by its run on the real path |
| The broad gate: the full suite, the repository-wide lint and the format check, which this round did not run (contract rule 2); the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator |
| Whether `skills/verify/orchestration.md:74-76`, "Back to the implement and review loop, and the broad gate runs again afterwards", should also name the runs. This round reads it as leaving the timing to `skills/code-review/gate-to-pull-request.md`, as its section says at `:30-36`, so no finding is opened | `skills/verify/orchestration.md:74-76` | the orchestrator, when it weighs finding 1's fold |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`, in a `git clone --no-local` of the branch at `5e5ed6aa8` | exit 0, 134 passed, 1 warning about `skills/code-review/SKILL.md:262`, which this work does not touch |
| `bin/agentic mutate skills/implement/orchestration.md --replace "or once \`pr.md\` is committed where" "or where" --tests "sh -c 'bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k where_no_round_runs > ../mutate.log 2>&1'"`, in the same clone | `red`, failing at the assertion "the order no longer names when the runs come where no round runs"; `git status --short` printed nothing after it |
| `git log --merges --oneline a28a1bf9f..HEAD` | printed nothing: the range holds no merge |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, before this record was written | exit 0; it named round 3's four closes as owing a verifying round, and printed no notice on a line of `frame/design.md` |
