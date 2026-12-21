# Review round 1: 1797814042-a-fact-stands-in-one-record

```aicd
target: 55157c795 against 7616bad68
```

The round reviewed the whole range `7616bad68..55157c795` against issue #2065, which `gh issue view 2065` returned with its body as folded on 2026-12-21 and its comment. No round ran before this one, so no fact is carried from an earlier round. Every verdict below was reached at the target. In the commands quoted, `<clone>` is a `git clone --no-local` of the repository checked out at `55157c795` under the round's scratch directory, and `<item>` is a probe work item the round wrote under `<clone>/agentory/threads/zz-probe/`. That item holds a `routing.md` and a `frame/plan.md` whose `## Phases` table holds phases 1 and 2, and at first no `gaps.md`.

## Findings

### 1. Two refusal messages still tell the reader to write a memo opening by hand, which the rewritten rules replace with `agentic close-row` and `agentic open-row`

```aicd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/gate_records.py:141-145`, `skills/implement/scripts/close_row.py:137-143`, `tests/skills/test_close_row.py:305`, `tests/skills/test_close_row.py:350`, `tests/skills/test_close_row.py:368`
evidence: executed `python3 skills/verify/scripts/gate_records.py --base 7616bad68` in `<clone>`; executed `git grep -n -i -e 'respel' -e 'takes another opening' -e 'takes the opening' -e 'spelt in the opening' -e 'by hand' -- agents skills docs/running docs/forms lib templates`; read `skills/implement/before-the-preflight.md:29-47`, `skills/implement/before-the-preflight.md:77-84`, `skills/implement/SKILL.md:642-649`
```

Why it matters: the change rewrote what the orchestrator does with the two rows these messages refuse, but the messages say what the old text said. The orchestrator acts on the message that refuses its preflight or its close.

- The records arm refuses an open row spelt `before the preflight` with `BEFORE_PREFLIGHT`, which ends "or it takes the opening of its kind with what that kind owes". That is the old sentence of `skills/implement/before-the-preflight.md`, which said such a row "takes another opening only with what that kind owes". The rewritten paragraph at `skills/implement/before-the-preflight.md:29-47` has the orchestrator close the row `` recorded in `frame/plan.md` `` once the phase's *Verified by* cell gives the run to a later act, and open the promise's row again through `agentic open-row --answer later-act --phase <N>`. `skills/implement/SKILL.md:648` adds "No party spells an opening by hand." The round's run of the arm at the target printed this message for this work item's own `gaps.md:9`. An orchestrator that follows the message edits the cell in place, by hand.
- `agentic close-row`'s run form appends `BY_HAND` to each refusal of a run that starts in another work tree. It says "a run that has to stand in another repository's tree is closed by hand, as `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* states". That section no longer says so. At `skills/implement/before-the-preflight.md:77-84` it now gives `agentic close-row <item> --row <text> --taken-at <commit> ... -- <command>` for a run "taken in another repository's tree", and it says that form writes the opening "with no hand". The message cites the section for the rule that the section replaced. Three cases of `tests/skills/test_close_row.py` pin the old words.

The search above is a sample, as contract rules 12 and 19 call a search on words. It printed the two messages and the legacy-memo repair in `skills/code-review/gate-to-pull-request.md:427`. That repair respells a cell of a memo written before `agentic open-row`, which no command wrote, so it is no instance. Contract rule 14 asks that the new message text be pinned in the same commit.

```python
# skills/verify/scripts/gate_records.py
BEFORE_PREFLIGHT = (
    "the row is spelt `{opening}`, so it closes before the preflight: its "
    "answerer takes the run and closes it with `agentic close-row`, or, where "
    "the phase's *Verified by* cell gives the run to a later act, closes it "
    "on `frame/plan.md` with `agentic close-row --record` and opens it again "
    "with `agentic open-row --answer later-act`, as "
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on "
    "the real path* states"
)

# skills/implement/scripts/close_row.py, the comment above it says the same
BY_HAND = (
    "; a run that has to stand in another repository's tree closes through "
    "`agentic close-row --taken-at <commit>`, which runs nothing, as "
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on "
    "the real path* states"
)
```

The three assertions of `tests/skills/test_close_row.py` that read `"repository's tree is closed by hand" in err` change to read `"closes through `agentic close-row --taken-at" in err`. A case of `tests/skills/test_gate_records.py` pins the new `BEFORE_PREFLIGHT` words, beside the case at line 147 that formats the constant.

```aicd
verdict: fixed 4acc4e586
answer: The two refusals now name the commands, as the paste-ready text gave them, which read true against `skills/implement/before-the-preflight.md:29-47` and `:77-84`: `BEFORE_PREFLIGHT` names `agentic close-row`, `agentic close-row --record` and `agentic open-row --answer later-act`, and `BY_HAND` names `agentic close-row --taken-at <commit>` and the comment above it says the same; the module docstring of `close_row.py` and the test docstring at `tests/skills/test_close_row.py:336` that said the run was closed by hand were reworded in the same fix pass (the docstring in 4ca604776). The three assertions of `tests/skills/test_close_row.py` read `"closes through `agentic close-row --taken-at" in err`, and `Test_answerers.test_refuses_the_row_of_2a7d2e5c_spelt_before_the_preflight` of `tests/skills/test_gate_records.py` pins the new `BEFORE_PREFLIGHT` words and that "takes the opening" is gone. Shown red: `agentic red --from 361c19f90 --tests "bin/test tests/skills/test_close_row.py tests/skills/test_gate_records.py -q" skills/implement/scripts/close_row.py skills/verify/scripts/gate_records.py` gave 7 failed at 361c19f90's scripts and exit 0 at HEAD. The class is every refusal or docstring that tells a party to write or take an opening by hand: the finding's `git grep` rerun after the last fix still prints `agents/crafter.md:127` and `skills/implement/SKILL.md:649` (both say no party spells an opening by hand), `skills/implement/scripts/open_row.py:4` (the command's own purpose), `skills/implement/scripts/close_row.py:50` and `:79` (the words after `: exit 0`, which the run form takes by hand and `--words` writes for the other two forms), and `skills/code-review/gate-to-pull-request.md:427` (legacy-memo repair, as the round judged), and no other hit names a memo opening.
location: `tests/skills/test_gate_records.py`, `skills/implement/scripts/close_row.py`
```

### 2. H2 says no row of *Judgments of the run* names a leftover's home, and three shipped texts still have the orchestrator write one for a leftover that has no close block

```aicd
severity: should
kind: handover mismatch
location: `skills/implement/SKILL.md:742-748`, `skills/verify/orchestration.md:155-163`, `templates/records/sdd-plan.md:39`, `tests/text/test_the_rules_have_one_owner.py:1126-1150`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md:117-120`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md:222`, `agentory/threads/1797814042-a-fact-stands-in-one-record/changelog.md:7`
evidence: executed `git grep -n -F 'Judgments of the run' -- agents skills docs/running docs/forms docs/checks docs/layout templates hooks lib`; executed `git grep -n -i -e 'leftover' -e 'moved to' -e 'moves out' -- skills agents docs/running docs/forms templates`; read `docs/running/the-run.md:175`, `skills/verify/orchestration.md:88-96`, `skills/verify/failing-on-base.md:33-37`
```

Why it matters: H2 states a universal, "No row of *Judgments of the run* names a leftover's home". *Scope* item 5 and `changelog.md:7` say the same, and the changelog's sentence ships as the release note. The build kept it for findings alone. `docs/running/the-run.md:175` now reads "a leftover's home into its finding's close block". Two kinds of leftover have no close block, and the tree still sends their home to a row of the table.

- `skills/implement/SKILL.md:742-748`, the closing opening `` recorded in `<path>` ``, gives as its example record "the row of `frame/plan.md` *Judgments of the run* that names the issue an item moved to". That row is a leftover's home in the table.
- `skills/verify/orchestration.md:155-163` has the orchestrator write one row of the table for each file that fails at the base, its `Judgment` cell naming "which home the failure of that file at the base takes". Lines 88-96 of the same file call that home "the home `docs/running/the-run.md` *The run* gives a leftover finding". `skills/verify/failing-on-base.md:33-37` has the inspector open that row for its command.
- `templates/records/sdd-plan.md:39` dropped "a leftover's home" from the kinds of row the orchestrator writes, so the template lists neither of these rows.

An orchestrator holding H2 or the template writes no row for an on-base failure, and the inspector's step at `skills/verify/failing-on-base.md:33` then withholds for the missing row. An orchestrator holding `skills/verify/orchestration.md` writes the row, and an inspector holding H2 reads it as a home the handover forbids. A search on words is a sample, so another statement of the fact in other words may stand outside what the two searches printed. Neither leftover is the pair the issue removes, a memo row or close block beside a row that copies it. The gaps row cites the row, and the on-base failure has no other record in the work item. So the fix narrows the universal to findings, which is what the build already wrote in `docs/running/the-run.md:175`. The other way is to keep H2 whole and find these two homes another record, which needs a framer, since it changes what the inspector reads at `skills/verify/failing-on-base.md:33`.

```text
frame/design.md H2, the sentence that reads
  "No row of *Judgments of the run* names a leftover's home or answers a question after the batch,"
becomes
  "No row of *Judgments of the run* names the home of a finding moved out of the run or answers a question after the batch,"

frame/design.md *Scope* item 5's lead
  "**A leftover's home and an answer after the batch take no row of *Judgments of the run***"
becomes
  "**A leftover finding's home and an answer after the batch take no row of *Judgments of the run***"

changelog.md, *Changed*, the clause
  "and no row of *Judgments of the run* names a leftover's home or answers a question after the batch"
becomes
  "and no row of *Judgments of the run* names the home of a finding moved out of the run or answers a question after the batch"

templates/records/sdd-plan.md *Judgments of the run* placeholder, after "a regression's route, " insert
  "the home of a leftover that holds no close block, such as a file that fails at the base, as `skills/verify/orchestration.md` *The broad gate* gives its row, or an item of the memo moved to an issue, "
```

`skills/implement/SKILL.md:742-748` and `skills/verify/orchestration.md:155-163` then stand as they are. The case `tests/text/test_the_rules_have_one_owner.py#test_a_leftovers_home_and_an_answer_after_the_batch_take_no_row_of_the_plan` asserts at line 1149 that the template names no "a leftover's home", and its docstring says the template names no leftover's home. The fix narrows the docstring to a finding's home, and adds an assertion that the template names the home of a leftover that holds no close block. The frame's sentences are the orchestrator's to rewrite in place, and the changelog, the template and the case are the build's.

```aicd
verdict: fixed 4ca604776
answer: The frame side stood (design H2 and Scope item 5 narrowed to a finding's home at 361c19f90); the build side is three edits. `changelog.md:7` now ends "and no row of *Judgments of the run* names the home of a finding moved out of the run or answers a question after the batch". The placeholder of `templates/records/sdd-plan.md` *Judgments of the run* names "the home of a leftover that holds no close block, such as a file that fails at the base, as `skills/verify/orchestration.md` *The broad gate* gives its row, or an item of the memo moved to an issue". The case `test_a_leftovers_home_and_an_answer_after_the_batch_take_no_row_of_the_plan` has its docstring narrowed to a finding's home and asserts that the template names the home of a leftover that holds no close block; shown red with `agentic red --from 4acc4e586 --tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -k leftovers_home" templates/records/sdd-plan.md` (1 failed at the old template, exit 0 at HEAD). `skills/implement/SKILL.md:742-748` and `skills/verify/orchestration.md:155-163` stand unchanged, as the finding said. The nit rode the same commit: the `agentic open-row` row of `docs/running/what-a-script-gates.md` now refuses "a text an open row's Item cell holds or that holds an open row's Item cell", the words the orchestrator writes into operation 19's `to`. The finding's `git grep -F 'Judgments of the run'` was not rerun for hits beyond those the finding names, and the second grep's hits on `skills/implement/SKILL.md` and `skills/verify/orchestration.md` are the two that stand.
location: `docs/running/what-a-script-gates.md`
```

## Confirmations

What matched: whether the change does what *Asked* items 1, 3 and 4 ask. No correction row or `agentic correct` stands in a shipped text: the round's `git grep` for `correction row`, `agentic correct`, `correction\.py`, `Which frame statement this corrects` and `a person, Q` printed only the legacy paragraph `skills/implement/decisions-after-the-frame.md:62`, its citation at `skills/implement/SKILL.md:125`, the history sentence `docs/running/the-agent-set.md:292` and tests that assert absence. `skills/implement/scripts/correction.py` and `tests/skills/test_correction.py` are gone. `agentic open-row` writes the memo's open rows, and `agentic close-row` gains `--record` and `--taken-at`. The round ran each kind of open row and both new close forms in `<clone>`, then read the memo through `gate_records.answerers` and `gate_records.closings`, and both returned no refusal (executed, *Probes*).

What matched: whether what worked before still works. `agentic close-row`'s run form was refactored into `row_refusals`, `holding` and `closing` at `skills/implement/scripts/close_row.py:366-415`. Under break 1 below, the run form's cases of `tests/skills/test_close_row.py` passed: 88 passed, and only the four `--record` cases the break aimed at failed (executed). A memo of an earlier release holding `a person, Q<n>` is refused, and `skills/implement/SKILL.md` *A person's item is a row of `frame/questions.md`* gives the closing for it. A plan of an earlier release keeps its rows by `skills/implement/decisions-after-the-frame.md:62-65` (read).

What matched: whether the tests protect the change, with the seams broken. The seams the diff touches, listed from the diff, are these: `close_row.py` into `gate_records.py#Closings`; `open_row.py` into `gate_records.py#Coordinates`; `gate_records.py#Coordinates.__call__` into `lib/answerer.py#spelt`; and `agentic.py#TOOLS` into `open_row.py`. Each was broken in `<clone>` and a narrow module went red, as *Probes* gives (executed).

What matched: the suite's `unverified` label is honest. `gaps.md:7` gives the broad gate to the broad run, and `gaps.md:8` gives the Linux and Windows cases to the pull request checks of `.github/workflows/test.yml` (read).

Claimed and found: `trail/phases/phase-3.md:100` names `111cd3fa6` as the release branch's commit for its run of the records arm. `git rev-parse origin/release/next` prints `7616bad685f31dba7d89034c6369a924ab639892`, and `111cd3fa6` stands 14 commits before it. The round ran the arm at the target with `--base 7616bad68`. It judged this work item and refused only `gaps.md:9`, the orchestrator's own `before the preflight` row, which the builder had closed in its clone before its run. The arm's result for this work item does not change with that base. The phase record is no record a later step acts on, so the claim gives no finding.

The chain check run with `--worktree` printed notices at the lines of operations 1, 2, 6, 12 and 15 of `frame/design.md` `## Rule changes`. Each named a case that pins a citation the operation's `from` held, such as "`frame/plan.md` *Judgments of the run*" or "step 4 of `agents/inspector.md`". The documents still hold those citations in other sentences. The one longer pin, "names the home and the party" at `tests/text/test_the_rules_have_one_owner.py:1140`, asserts the words' absence. No notice names a pin of a rule's wording, so the round takes no finding from them.

The row at `gaps.md:10` gives the owner's run of the probe after the release to `a later act, phase 3`. `docs/running/the-run.md` *The run* calls "an act left for the person" an act withheld from the run, and the inspector's step 4 lets a later act name any party. The round read the row as a later act and not as a person's item of H2.

## Nits

| What differs | Location |
|---|---|
| Operation 19's `to`, and the row of `docs/running/what-a-script-gates.md` *The checks* it wrote, say `agentic open-row` refuses "a text an open row's Item cell already holds". H3, S10 and `skills/implement/scripts/open_row.py:427-429` refuse both directions, a text an open row holds and a text that holds an open row's. Phase 3's record names the difference for the orchestrator. | `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md` *Rule changes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether two records meet *Asked* item 2. Its lead is "A work item's leftovers stand in one list", and it says "One file holds each leftover once". The build keeps a person's item in `frame/questions.md`, every other open item in `gaps.md`, and a finding's home in its close block, as A7 chose, and `routing.md` reads the issue as leaving the file open. The split meets *Done when* item 1, since each leftover is written once. Whether "one file" meant a single file for every leftover is the issue owner's reading, and the round's binding definition gives the frame's word no weight where the issue may ask otherwise. | `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/plan.md` A7 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/agentic open-row <item> --row "S1 on the real path" --answer before-preflight --words '...'`, then the same with `--answer later-act --phase 2`, `--answer broad-run` and `--answer pr-checks --workflow .github/workflows/test.yml --words 'the job `windows`'`, in `<clone>` | each exited 0; the first began `gaps.md` from the template without `## Scope confirmation`, and the four cells opened as `lib/answerer.py` spells each kind |
| `bin/agentic open-row <item> --row "S4" --answer later-act --phase 3`; `... --answer pr-checks --workflow ../../etc/passwd`; `... --row "S1" --answer broad-run` | each exited 1: no phase 3, the path leaves the repository, and `S1` held by the open row `S1 on the real path` |
| `bin/agentic close-row <item> --row "S2 at the settle" --record frame/plan.md --words "..."`; `... --row "S1 on the real path" --taken-at 55157c79 -- bin/test <clone>/tests/skills/test_open_row.py -q`; `... --row "the suite" --taken-at 7616bad68 -- true` | each exited 0 and ran nothing; the cells read `` recorded in `frame/plan.md`: ... ``, `` ran `bin/test <root>/tests/skills/test_open_row.py -q` at `55157c79` `` and `` ran `true` at `7616bad68` ``. The base commit is accepted, since HEAD descends from it |
| `bin/agentic close-row <item> --row "the suite" --record ../../../README.md`; `... --record gaps.md`; `... --record routing.md --scratch <scratch>`; `... --taken-at 55157c79` with no command | exit 1 (leaves the work item's directory), exit 1 (the memo's own path), exit 2 (`--scratch` belongs to a form that names a command), exit 2 (give the command) |
| `gate_records.answerers` and `gate_records.closings` over `<item>`, through `sibling.load` in `<clone>` | both returned `[]` |
| Break 1: `Closings.record` made to return None first, `tests/skills/test_close_row.py -q -p no:xdist` | 4 failed, 88 passed: the three members of `test_refuses_a_path_the_records_arm_would_refuse` and `test_refuses_a_directory_in_place_of_a_file` |
| Break 2: `Coordinates.workflow` made to return None first, `tests/skills/test_open_row.py -q -p no:xdist` | 3 failed, 55 passed: the three workflow members of `test_refuses_a_coordinate_that_does_not_resolve` |
| Break 3: `opening=_code(a.spelt(found.opening, found.coordinate))` replaced by `opening=_code(found.opening)`, `tests/skills/test_gate_records.py tests/skills/test_open_row.py -q -p no:xdist` | 8 failed, 146 passed: the later-act and checks members of `Test_answerers` |
| Break 4: the `open-row` entry of `TOOLS` pointed at `close_row.py`, `tests/skills/test_agentic.py -q -p no:xdist` | 1 failed, 396 passed: `test_accepts_each_tool_and_hands_its_script_every_argument[open-row-...]` |
| `python3 skills/verify/scripts/gate_records.py --base 7616bad68` in `<clone>`, the breaks restored | exit 1, one line: `gaps.md:9`, the row spelt `before the preflight`, refused with `BEFORE_PREFLIGHT` |
