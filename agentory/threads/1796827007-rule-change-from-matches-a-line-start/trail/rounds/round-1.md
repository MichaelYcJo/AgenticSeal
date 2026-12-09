# Review round 1: 1796827007-rule-change-from-matches-a-line-start

```iadd
target: dfd9dd16b against release/next
```

A finding round over the whole build, `e8aac50f9..dfd9dd16b`. The range holds the frame at `e5cd1f93c`, the orchestrator's reading at `b16865584`, the clean merge of the base at `6b8837c15`, and phase 1, `59d1d1b1c` to `dfd9dd16b`. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` whole at the target. No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json` and no `File length` key, and the diff adds no case that drives a window or a process it does not own.

Carried, not re-established: the framer's probes G1, G3, G5 and G9 of `frame/design.md` (the scratch repository of the issue's case, the 147 of 188 operations that cover part of a line, the 22 later `from`s that land on text an earlier placement wrote, and the design's own operation placed by `apply_op`). G4 was re-derived in part, for the one settle it names, because the `chosen` row of `frame/plan.md` rests its count on it, and the count does not hold (finding 1).

The crafter's account was read as claims. Claimed in `trail/phases/phase-1.md:9-10`: `same_text(ops, read)` returns `[(earlier, later, file, line)]`, the timeline stores it under `same`, and both arms print it through `settle.py#same_text_lines`. Found: `skills/settle/scripts/rule_changes.py:805-838`, `skills/settle/scripts/settle.py:1571`, `:1604-1611`, `:1930-1931` and `:2054-2056` do exactly that (read). Claimed in `trail/phases/phase-1.md:13`: `_matches` joins the place's lines with their own line ends and `facts` with `\n`, and the two find the same matches. Found: `pattern` (`rule_changes.py:341-350`) joins words with `\s+`, so a line end of either kind reads as whitespace; the offsets are global to the document, so a section and its sub-section compare (read; the row *a sub-section* of `Test_same_text` holds it, executed). Claimed: the draft's `same text:` lines are read before the draft writes. Found: `timeline` builds `same` before `draft` runs, and `draft` only prints `g["same"]` (`settle.py:2054-2056`, read).

The new cases were read against their groups. `Test_same_text` is the one class of `tests/skills/test_rule_changes.py` that calls `same_text`, and each of its rows names a branch no other row reaches. `test_refuses_a_pair_in_a_document_not_in_the_tree` and the row *a place not there* reach one guard, `if not span`, through the two different returns of `section_lines`, the absent document and the absent heading. The four settle cases each hold one acceptance row the frame gives to the settle's suite: *A later design that restates the earlier one*, *An unordered pair*, *Local mode* and *The issue's case*. `bin/agentic layout --pairs` printed no pair that names a new case (executed).

Two things read and judged no finding. First, the name `test_refuses_a_pair_where_no_character_of_the_document_is_shared` (`tests/skills/test_rule_changes.py:618`) is wider than the reason of four of its rows, *one work item*, *no from*, *a from not found* and *a place not there*. Its docstring names each row's scenario, and the name is read only by the next editor of the case. Second, the `same text:` line is read from the working tree's documents, as H1 fixes. So a dry run run again after the settling session commits the draft no longer names a pair whose `from`s the draft replaced. Step 2's dry run and the draft's own output both print the line before anything is written, so the session at step 4 has it. A session resumed after that commit does not, which is a limit of the frame's chosen reading and not of the build.

Several shipped texts still headline the settle as writing each section as its group's latest decision: `skills/implement/SKILL.md:62`, `skills/settle/SKILL.md:7`, `:13` and `:27`, `skills/settle/named-directories.md:73`, `docs/releasing/release-checklist.md:61`, `agentory/README.md:7` and `templates/setup/agentory-README.md:7` (executed, `git grep -n -i "latest decision"`). The design's *Rule changes* operation keeps that headline in the bolded sentence of `docs/checks/the-fold.md` and adds the exception after it, and step 4 now states the exception. So these headlines agree with the policy as amended and are no finding.

## Findings

### 1. The frame says the chosen reading names five pairs over the past settles, and the build names seven pairs of work items in the one settle G4 found them in

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/plan.md:16`, `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/questions.md:11`, `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/design.md:20`
evidence: executed `python3 -I skills/settle/scripts/settle.py --root <scratchpad>/1796827007-rule-change-from-matches-a-line-start/round-1/old --released-at HEAD` with the branch's settle.py at dfd9dd16b, over a `git clone --no-local` checked out at `8b937562f^`; executed `git grep -n -i -w "five" -- agentory/threads/1796827007-rule-change-from-matches-a-line-start` at dfd9dd16b; read `docs/checks/the-pull-request-check.md:57` and the three `from`s at `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md:140`, `agentory/threads/1796125880-a-failure-only-under-load-is-not-new/frame/design.md:105` and `agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records/frame/design.md:129`, each at `8b937562f^`
```

Why it matters: the `chosen` row at `frame/plan.md:16` grounds its verdict on "Over 222 past operations it names five pairs, each a real overlap (G4)". That sentence says what the chosen work does. The inspector withholds its inspection on a frame sentence of that kind that HEAD contradicts (`agents/inspector.md` step 4), and the owner weighs Q1 by the same count (`frame/questions.md:11`: "the five such pairs of G4" and "Five pairs in 222 past operations").

Claimed: five pairs, all in the settle `8b937562f` (`frame/design.md:20`, G4). Found: the branch's dry run, run over the tree that settle started from, prints seven `same text:` lines. They name these pairs of work items:

- `1796088913-a-round-reads-the-plans-promises` and `1796100101-the-light-route-wins-where-a-change-is-small`, at `docs/running/the-agent-set.md:218`;
- `1796088912-a-range-reads-the-change` and `1796218692-the-closing-read-and-its-catches`, at `docs/running/what-a-script-gates.md:113`;
- `1796100101-the-light-route-wins-where-a-change-is-small` and `1796161678-a-merge-after-the-inspection-lapses-it`, at `docs/running/what-a-script-gates.md:92`;
- three pairs at `docs/checks/the-pull-request-check.md:57`, among `1796098499-a-new-subject-lives-in-its-own-module`, `1796125880-a-failure-only-under-load-is-not-new` and `1796268559-the-checks-clone-the-release-that-composed-the-records`;
- `1796339293-every-committed-screenshot-has-its-link` and `1796460291-the-run-section-draws-steps-and-lists-their-content`, at `docs/forms/the-inspection.md:69`.

Each pair of work items stands on at least one pair of operations, so G4's count of operation pairs is at least seven in that settle alone. The overlaps are real. At `docs/checks/the-pull-request-check.md:57`, `1796125880`'s `from` is the tail of the sentence that the two other `from`s quote whole: "below the block of every earlier run, and appends nothing where the last block names the same run." So G4's example was a merge of three designs, not two. Its conclusion holds: the settle merged a real overlap by hand. Only the count is wrong.

The count does not change which option Q1's owner would pick: seven or more pairs against 147 names still argue for the narrowed reading. But the inspector reads the sentence against HEAD, and HEAD's reading gives another number. The probe covered only the settle `8b937562f`. G4 found no pair in the other six settles, but its probe missed two pairs here, so its count for those settles is not established either. The `git grep` above printed the three places that state the count, `frame/design.md:20`, `frame/plan.md:16` and `frame/questions.md:11`. A search on the word is a sample under contract rules 12 and 19, since a statement of the count in other words escapes it.

The fix is the framer's fold (`skills/implement/fold-and-reframe.md`). The framer runs `rule_changes.py#same_text` at the target over the seven settles of G3 and writes the number it gives in place of the old count at all three places. The fix stays in the frame files. Below, `<N>` stands for the count of pairs of work items that run gives, and `<M>` for the count of operation pairs, where G4 keeps the operation unit.

```markdown
<!-- frame/design.md:20, G4, the first two sentences and the example -->
**G4, two `from`s that quote one text, `executed`.** `rule_changes.py#same_text`
at the build's commit, run over the same history, names <N> pairs of work
items, from <M> pairs of operations, whose `from`s match overlapping
characters of the pre-settle document. The settle `8b937562f` holds seven of
those pairs of work items. ... One of them is
`1796098499-a-new-subject-lives-in-its-own-module` and
`1796268559-the-checks-clone-the-release-that-composed-the-records` on
`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request*, where `1796125880-a-failure-only-under-load-is-not-new` quotes the
tail of the same sentence. ...

<!-- frame/plan.md:16, the verdict cell's last sentence -->
Over 222 past operations it names <N> pairs of work items, each a real overlap (G4).

<!-- frame/questions.md:11, the two statements of the count -->
... That case covers the issue's two `check:` designs and the <N> such pairs of G4. ...
**narrowed**: ... <N> pairs of work items in 222 past operations. ...
```

```iadd
verdict: fixed 9bf77e296
answer: The framer's fold at 9bf77e296 reran the branch's dry run (`settle.py --root <clone at the settle's parent> --released-at HEAD`) over each of G3's seven settles: only `8b937562f` prints `same text:` lines, seven, from seven pairs of operations, and a second probe calling `same_text` on every two operations of a group gives the same seven and none at the other six. G4 is rewritten whole to that count and command, with the old probe's figure marked a lower bound and why it missed two pairs, and the example widened to the three designs at `docs/checks/the-pull-request-check.md`; the `chosen` row of `frame/plan.md` and Q1 read "seven pairs of work items". Q1 stays open with its default, since the count does not change what either option implies. Read at 9bf77e296: `grep -rn -i -w -e five` over `frame/` prints nothing. The fold changes no code, so no case and no mutation run is owed.
location: `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/design.md`, `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/plan.md`, `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/questions.md`
```

## Confirmations

What matched: H1 word for word. `settle.py#SAME_TEXT` (`skills/settle/scripts/settle.py:905-909`, the constant's lines) opens `same text: `, names the earlier work item and then the later one in the group's merge order, and names `<file>:<line>`. The dry run prints it under its group after the operations and the `unordered:` lines (`settle.py:1927-1931`). `--draft` prints it after the `not placed` lines and before the count and `DRAFTED` (`settle.py:2054-2069`). `Test_main::test_two_designs_whose_froms_quote_one_text_are_named_and_both_drafted` and `Test_report::test_local_mode_names_two_designs_that_quote_one_text` hold both positions exactly (read, and executed below).

What matched: *Scope* item 1. `same_text` reads only operations with a `from`, finds each `from` with `pattern` in the lines `section_lines` gives for its place, reads every occurrence, compares two matches by shared characters with `s < f and t < e`, so texts that only touch share none, pairs only two work items of one document, and gives the line where the shared text begins as the later start of the two matches (`skills/settle/scripts/rule_changes.py:781-838`, read). The rows of `Test_same_text` hold each of these, and the crafter's mutation runs over them stand at `trail/phases/phase-1.md:15-32` (read as a claim; the cases pass, executed).

What matched: *Scope* items 2, 4, 5 and 6. The module docstring's paragraphs *The dry run is the timeline* and *`--draft` writes the released operations as they are written* say what is printed (`settle.py:44-59`, `:121-135`). Step 4 of `skills/settle/SKILL.md` *The settling session's procedure* (`:236-240`), the paragraph on judgment and the bullet *What it prints* of `skills/settle/draft.md` (`:26-29`, `:48-51`), and the bullet on `from` of `skills/settle/rule-changes.md` (`:43-46`) say what the items ask (read). *Scope* item 3 is the settle's to write, and `docs/checks/the-fold.md` is unchanged in the range (executed, `git diff --stat`).

What matched: the `chosen` rows that place the reading. The reading stands in `skills/settle/scripts/rule_changes.py` beside `unordered`, and only operations of two work items are paired (`if a == b`, `rule_changes.py:826`). `settle.py` holds only the wiring and the printing (read).

What matched: nothing the dry run or the draft exits with changes, and no check refuses a `from` that quotes another design's `to`, as the new bullet of `skills/settle/rule-changes.md` asks a framer to write. `chain_check.py#pins_and_copies_in` reads a `from` only for notices (`skills/code-review/scripts/chain_check.py:1531-1590`, read), and `git grep -n '\.old\b'` printed no other reader outside the settle (executed).

What matched: the run on the real path that phase 1's *Verified by* gives the build. `trail/phases/phase-1.md:34-41` quotes the `same text:` line of the dry run and of the draft and the drafted line `check: a.py c.py b.py`, run with `bin/agentic` from a scratch repository holding G1's two designs (read as the build's label). The branch's dry run over the clone's own two designs exited 0 and printed no `same text:` line, since the two share no file (executed).

What matched: the second *Done when* is given to a later act. The cell names the settle after the release and the settling session the owner runs, and `gaps.md:7` names the same act and party (read). The label of the broad gate is honest: `gaps.md:9` names the orchestrator for the full suite, the lint and the typecheck.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the narrowed reading of the issue's first *Done when* is what the issue meant; the build took the default | `agentory/threads/1796827007-rule-change-from-matches-a-line-start/frame/questions.md:11` | the owner, at Q1 |
| The settling session keeping what each `to` adds, on the real path | `agentory/threads/1796827007-rule-change-from-matches-a-line-start/gaps.md:7` | the settling session the owner runs, at the settle after the release that carries this work |
| The phase's cases on Linux and Windows | `agentory/threads/1796827007-rule-change-from-matches-a-line-start/gaps.md:8` | the pull request's CI |
| The suite over the whole tree, the repository-wide lint and the typecheck; this round ran three test files | `agentory/threads/1796827007-rule-change-from-matches-a-line-start/gaps.md:9` | the orchestrator, in the broad gate |

When the finding above is closed, what comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test -q tests/skills/test_rule_changes.py tests/skills/test_settle.py tests/text/test_settle_reads_before_it_removes.py`, in a `git clone --no-local` at dfd9dd16b | exit 0, `349 passed` |
| `bin/agentic layout --pairs`, in the same clone | exit 0; no printed pair names a case the range adds |
| `bin/agentic settle --released-at HEAD`, in the same clone | exit 0; two groups, no `same text:` line |
| `python3 -I skills/settle/scripts/settle.py --root <scratchpad>/1796827007-rule-change-from-matches-a-line-start/round-1/old --released-at HEAD`, the branch's script over a clone at `8b937562f^` | exit 0; 25 groups and seven `same text:` lines, at `docs/running/the-agent-set.md:218`, `docs/running/what-a-script-gates.md:113` and `:92`, three at `docs/checks/the-pull-request-check.md:57`, and `docs/forms/the-inspection.md:69` |
| `git grep -n -i -w "five" -- agentory/threads/1796827007-rule-change-from-matches-a-line-start`, at dfd9dd16b | three lines: `frame/design.md:20`, `frame/plan.md:16`, `frame/questions.md:11` |
| `git grep -n -i "latest decision"` and `git grep -n -i "from found\|to found\|order by content\|restates\|superseded\|latest decision" -- ':!agentory/threads' ':!tests'`, at dfd9dd16b | the places the prose above lists, none of which states the dry run's group lines or step 4's rule otherwise than the build now does |
