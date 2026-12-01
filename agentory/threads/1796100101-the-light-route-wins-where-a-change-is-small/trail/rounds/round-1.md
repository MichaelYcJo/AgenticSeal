# Review round 1: 1796100101-the-light-route-wins-where-a-change-is-small

```iadd
target: 31ca40a4 against origin/release/next
```

The base is `origin/release/next` at `4c48fa80`, which holds #1727 and which the branch took in at `6587c90d`. This round reviewed the branch's own commits against that base (`git diff 4c48fa80...31ca40a4`, and `git log --no-merges 4c48fa80..31ca40a4`). That covers the new reader `lib/small_change.py`, the records arm of `skills/code-review/scripts/chain_check.py`, the verdict block of `lib/fields.py`, the docstrings of `lib/config.py`, the texts of all three phases, and the test modules the diff changes. It read the work item's records whole at `31ca40a4`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-1.txt`, `gaps.md`, `changelog.md`, the three phase records and the eval report `evals/inspector-phase-3.md`. No `pr.md` stands yet, and no `pr.<lang>.md`, since `Commit and pull request language` is English. There is no earlier round, so this round carries no coordinate and no verdict from one. The phase records' `seen red` and mutation accounts are claims, and this round re-ran none of them but the narrow modules below. The case numbered rule 38 in `trail/phases/phase-1.md` is rule 39 at the target, after the merge of #1727.

## Findings

### 1. The inspector takes the closes to confirm from the gate's run, which names no finding an earlier verdict block confirmed, so a second inspection writes no line for it and the ready pull request fails

```iadd
severity: must
kind: handover mismatch
location: `agents/inspector.md:168-172`, `tests/behaviour/test_the_inspector_inspects.py:425-465`
evidence: executed `bin/test tests/skills/test_tmp_round1_reinspection.py -q -p no:xdist -s` in the round's clone at `31ca40a4`, which passed with the owed line absent under `--inspecting` and present at a ready pull request; read `skills/code-review/scripts/chain_check.py:1531-1538`, `skills/code-review/scripts/chain_check.py:1636-1648`, `agents/inspector.md:168-189`, `agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small/frame/design.md:117`
```

Why it matters: H9 has the inspector read "for each finding of the last round record that reads `fixed <commit>`" (`frame/design.md:117`). Step 4 as built narrows that set to the check's output. It says, at `agents/inspector.md:169-172`: "Run `python3 skills/code-review/scripts/chain_check.py --baseline <base> --root <root> --inspecting` and take each finding it names in the words of `skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED`." The check builds that list from the newest verdict block of `inspection.md` that git already carries (`chain_check.py#confirmations`, line 1538, `found[-1]`). A finding that block confirms is not named (line 1637). Under `--inspecting` the run comes before this inspector writes, so the newest block is an earlier run's.

So the set the step hands the inspector differs from H9's whenever `inspection.md` already holds a block with a `confirms:` line. That happens after a `withheld` inspection that confirmed one close and withheld on another ground, which H9 itself allows ("A block holds the lines whatever its `Verdict:` reads", H7). The probe showed the path end to end. A first block reading `withheld` confirmed `round-1#1`. The gate's run under `--inspecting` then printed no owed line. A second block reading `cleared` with no `confirms:` line, as an inspector following step 4 writes it, made the check at a ready pull request print the line in the words of `CONFIRMATION_OWED` and exit 1. The check fails closed, so nothing unread reaches the base. The cost is a ready pull request that fails and one more inspection spawn.

The fix keeps the check's run and adds the findings the newest earlier block confirms, so the set is H9's. The other place it could go is the check, which could leave an earlier block's lines out under `--inspecting`. H8 says the check reads the newest block, so that change would need a fold of H8. The text fix needs none. A18's case pins the phrases of this paragraph, so the fix adds the new phrase to its pinned list.

```markdown
   A pass whose commits after the last record are small by count is
   yours too, in place of a verifying round. Run
   `python3 skills/code-review/scripts/chain_check.py --baseline <base>
   --root <root> --inspecting` and take each finding it names in the words of
   `skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED`, and each
   finding a `confirms:` line of the newest verdict block already in
   `inspection.md` names: the check reads that block, an earlier run's, and
   names no finding it confirms, and your block is the newest once written.
   Read
   each such close as a verifying round reads one, by
```

```python
            # The findings an earlier block confirmed, which the check's
            # run under `--inspecting` does not name.
            "finding a `confirms:` line of the newest verdict block already in "
            "`inspection.md` names",
```

The second block goes into the `pinned` list of `test_step_4_confirms_each_close_of_a_small_pass_or_withholds`. The phrase is matched against the flattened step, so it spans the wrapped lines.

```iadd
verdict: fixed 4e80f62c
answer: applied in the pass's own words, since the paste-ready text failed its reading: it has the inspector take each finding any `confirms:` line of the newest earlier block names, and where a round followed that inspection such a line names a finding of an earlier record, which an inspector that confirmed it again would write on a line `chain_check.py#records` refuses as naming no `fixed` finding of the last record. Step 4 of `agents/inspector.md` now takes each finding the check names in the words of `CONFIRMATION_OWED` "and each finding of the last record that a `confirms:` line of the newest verdict block already in `inspection.md` names", and says the check reads that earlier run's block while the inspector's own block is the one it reads next. `test_step_4_confirms_each_close_of_a_small_pass_or_withholds` pins that phrase, seen red with the step as `b1846740` holds it written over the file (`git show HEAD:agents/inspector.md`), failing at `assert missing == []` on that phrase alone, and green after. The class, every way a re-inspection or a block already present changes which closes the check names, was listed from `chain_check.py#records` and `#confirmations`, contract rule 12's second method: no `inspection.md`, no block, or a newest block with no `confirms:` line, where the check names every `fixed` finding of the small pass, the step's first clause; a newest block that confirms a finding of the last record, after a `withheld` verdict, a repair or a merge, where the check names none of it, the new clause; a newest block that confirms a finding of an earlier record, after a round followed the inspection, where the check names every `fixed` finding of the new last record and the stale line is a notice under `--inspecting`, which "of the last record" keeps the inspector from writing again; a tail no longer small, refused in the words of `VERIFYING_ROUND`, where the paragraph does not apply; and a finding fixed in the records alone, which owes no line and the step's earlier paragraph reads. The other texts that send a re-inspection, `skills/code-review/gate-to-pull-request.md` on a `withheld` repair and on the preflight and `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, spawn the inspector and name no set of closes, so they stand. No unit adds behaviour, so no mutation run is owed; the narrow set is in finding 5's `answer:`.
```

### 2. Four texts still say a commit after the last round costs a verifying round, which the check no longer holds where the commits after the last round are small by count

```iadd
severity: should
kind: promise not shown
location: `skills/implement/merge-order.md:32-37`, `skills/implement/orchestration.md:746-750`, `skills/implement/orchestration.md:764-767`, `skills/code-review/orchestration.md:252-256`
evidence: executed `git grep -n -i -E "costs? (a|the|its)( verifying)? round|owes? (a|the|its)( verifying)? round|gives to a round|round of its own" -- skills agents templates README.md CONTRIBUTING.md lib` at `31ca40a4`; executed `git show --stat c81160aa`, a version move of one file and two lines; read `tests/skills/test_chain_check.py:5068-5091`, `skills/core/SKILL.md:108`
```

Why it matters: *Scope* item 17 has each text outside the policy root that states what items 11 to 16 change rewritten in the commit that changes it. Item 13 changes when a commit after the last round record owes a verifying round. The four places above still say it always does, and the orchestrator acts on each of them:

- `skills/implement/merge-order.md:32-33`: "A move made after a work item's last round owes a verifying round of its own". The orchestrator then moves the version move to another item or spawns a round for it. A version move is one file and two lines (`c81160aa` changed `.claude-plugin/plugin.json` alone, 1 line added and 1 deleted), so it is small by count. Whether it passes the second judged clause is the orchestrator's and the inspector's to weigh, and this sentence leaves them nothing to weigh.
- `skills/implement/orchestration.md:748-750`: a `agentory/follow-up.md` row's commit "is one that `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* gives to a round".
- `skills/implement/orchestration.md:764-767`: "Its commit outside the work item's directory costs the verifying round" that page names.
- `skills/code-review/orchestration.md:253-254`: a follow-up row is a home "only where a round is still to come after the row's commit, because its commit after the last round costs a round".

The build's own case shows the opposite. `test_refuses_a_follow_up_row_after_the_last_record` (`tests/skills/test_chain_check.py:5068`) asserts that a commit adding one follow-up row after the last record passes under the default key, and is refused only under a `lines` of 1. An orchestrator that follows these sentences spends a round, or gives up a home, that the core's row (`skills/core/SKILL.md:108`) no longer owes. That spending is what #1725 removes. The two pages cited in the second and third places are the policy root, which takes the condition at the settle through this design's first `## Rule changes` operation. The sentences that cite them still say the round is always owed.

The search printed eleven lines. The other seven already defer to the core's row or say something else: `skills/code-review/orchestration.md:198`, `:231`, `:308`, `:316`, `:321` and `:376`, and `skills/implement/orchestration.md:339` ("a round trip"). The search is a sample under contract rules 12 and 19, since a statement in other words escapes it. No test pins any of the four sentences. Each fix makes the round conditional on the core's row, which already gives such a commit to the inspector, and rewraps to 88 columns:

```markdown
each other merge as each is cleared. A move made
after a work item's last round owes a verifying round of its own unless
the row *No fix that no round reads* of `skills/core/SKILL.md` *Judgment
is not licence to skip a party* gives it to the inspector, so where the
chosen item's rounds have already ended and the move would owe that
round, the move goes to another item that no plan orders after another
and whose rounds still read it, and where no such item is, the chosen
item takes the move and the verifying round it owes.
```

```markdown
**A row whose destination stands outside `agentory/threads/<work-item-id>/` is
committed before the round that reads it.** Such a row is a
`agentory/follow-up.md` row or a policy document written directly, and its
commit is one that `docs/checks/the-pull-request-check.md` *What the check
reads at the pull request* gives to a round, unless the row *No fix that no
round reads* of `skills/core/SKILL.md` *Judgment is not licence to skip a
party* gives it to the inspector. The orchestrator commits a
```

```markdown
**A row that first arises once no round is to follow is weighed.** Its
commit outside the work item's directory costs the verifying round
`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request* names, unless the core's row *No fix that no round reads* gives it
to the inspector, and a home that needs no such commit costs none. The homes
```

```markdown
to skip a party* gives to the inspector. Rung 3 is such a home as a new issue,
and as an `agentory/follow-up.md` row only where a round is still to come after
the row's commit or the core's row gives that commit to the inspector, since
its commit after the last round otherwise costs a round
(`skills/implement/orchestration.md` *Orchestrator: drain the rows before
the broad run, and keep the records*). A later row spends no round on
```

```iadd
verdict: fixed d26e14d9
location: `skills/code-review/gate-to-pull-request.md`, `README.md`, `README.ko.md`, `skills/config/SKILL.md`, `lib/config.py`
answer: applied the four paste-ready fixes as written, after reading each against the core's row and *Scope* item 17. The class, every sentence over the tree that states what follows a commit after the last round, was listed by `git grep -n -i -E "verifying round|after (the|its|a work item.s) last (round|record)|costs? (a|the|its)( verifying)? round|owes? (a|the|its)( verifying)? round|gives to a round|round of its own" -- . ':!agentory/threads' ':!tests' ':!evals' ':!CHANGELOG*'` at `b1846740`, which printed 89 lines, a sample under contract rules 12 and 19 since a statement in other words escapes it. Five more places beside the four stated the round as owed whatever the size, and this commit rewrote each, which is why they stand on this block's `location:`: the stated limit of `skills/code-review/gate-to-pull-request.md`, whose repair path now takes "a verifying round on its diff where the row *No fix that no round reads* ... gives it to a round"; the proofer paragraph of `README.md` and of `README.ko.md`, where the run's verifying round now stands "unless those fixes touched the records alone or are small by count, and the inspector reads them instead"; and the `Small change` bullet of `skills/config/SKILL.md` and the docstring of `lib/config.py`, whose "holds every last pass to a verifying round" a pass fixed in the records alone breaks, and which now read that the check "reads no last pass as small by count". Every other line the search printed cites the core's row or states the round's target, job or cost: `agents/proofer.md`, `agents/inspector.md`, `skills/code-review/SKILL.md`, the rest of `skills/code-review/orchestration.md` and `gate-to-pull-request.md`, `skills/implement/fix-pass.md`, `lib/fields.py`, `chain_check.py` and `templates/setup/config.md`; in the policy root `docs/running/the-run.md` defers to the core's row and `docs/checks/the-pull-request-check.md` takes the first operation of `## Rule changes`. The finding's search, run again at `0ef48642`, prints eleven lines: the four places, each now naming the core's row (`skills/implement/merge-order.md:33`, `skills/implement/orchestration.md:753` and `:770`, `skills/code-review/orchestration.md:255`), and the seven the round named, which stand for its reasons. No case pins any of these sentences, and the narrow set is in finding 5's `answer:`.
```

### 3. The Korean README still tells a person that `agentic` makes a two-line fix itself as under `direct`

```iadd
severity: should
kind: promise not shown
location: `README.ko.md:140-143`
evidence: executed `git grep -n "두 줄\|충분히 작" -- . ':!agentory/threads'` at `31ca40a4`, which printed `README.ko.md:141` alone; read `README.md:137-141`, `README.ko.md:136-143`
```

Why it matters: *Scope* item 3 rewrites "each statement outside that file of what `agentic` sends `direct`", and names `README.md` *Your first work item* among them. Phase 1 rewrote `README.md:137-141` to D12's condition. The Korean edition of the same paragraph still says, at `README.ko.md:140-143`, that a change judged small enough, such as a two-line fix that touches no gate or hook, is made by the session itself as under `direct`. Under D12 that change takes a work item. A person choosing the routing answer from the Korean README expects a route the orchestrator no longer takes. The search is a sample under contract rules 12 and 19. It printed this one line, and no case pins either edition's sentence.

```markdown
- **agentic** 은 세션이 작업 항목마다 이슈와 저장소를 읽고, 어떤 에이전트를
  돌릴지 고르는 길입니다. 문서의 오타처럼 코드도, 에이전트나 검사가 읽는
  글도 건드리지 않는 변경은 `direct` 와 같이 세션이 직접 고칩니다. 어떤 길을
  왜 골랐는지는 기록으로 남깁니다.
```

```iadd
verdict: fixed d26e14d9
answer: applied the paste-ready fix as written, read against `README.md:137-141`, whose condition it renders. The class, each statement of what `agentic` or `direct` takes in a Korean edition outside the policy root, was listed by `git ls-files '*.ko.md'` and `git grep -n "direct" -- '*.ko.md' ':!agentory/threads'`: `README.ko.md` is the only such edition, and its other two statements, at line 21 and in the `direct` bullet at line 150, say what `README.md` says at line 19 and line 148. The finding's search, run again at `0ef48642`, prints nothing.
```

### 4. *A small change* says each other text that needs the test cites it, and the core's row, the config skill's row and the check's docstring name the test without citing it

```iadd
severity: should
kind: promise not shown
location: `skills/implement/orchestration.md:559-561`
evidence: executed `git grep -n "small by count" -- . ':!agentory/threads' ':!tests'` at `31ca40a4`; read `skills/core/SKILL.md:108`, `skills/config/SKILL.md:52`, `skills/code-review/scripts/chain_check.py:1555-1558`, `lib/small_change.py:4-6`, `agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small/frame/design.md:41`
```

Why it matters: *Scope* item 1 states two things: "Each other text that needs the test cites the subsection and states no clause of it, and the row of item 14 reaches it as that item states" (`frame/design.md:41`). D21 says how the row reaches it: through the docstring of `chain_check.py#records`, whose reader `lib/small_change.py` cites the subsection (`lib/small_change.py:4-6`). The shipped sentence at `skills/implement/orchestration.md:560-561` keeps the first part and drops the second: "Each other text that needs the test cites this subsection and states no clause of it." So the subsection states a rule that the tree breaks at HEAD, in these places:

- `skills/core/SKILL.md:108`: "or is small by count and each close is confirmed", which cites the records arm and no heading.
- `skills/config/SKILL.md:52`: "the bound of the counted clause of the test of a small change", in a table row that cites nothing.
- `skills/code-review/scripts/chain_check.py:1555-1558`: "small by count by `lib/small_change.py#read`".

The orchestrator raised the core's row. A later proofer that holds the core to this sentence opens a finding whose fix `tests/lib/test_core.py::Test_module::test_the_trees_core_stays_under_the_harness_cap` refuses, since the core stands one character under the cap (D21). A writer who adds the citation meets the same refusal. The search printed the core's row, the inspector's step, the check, `lib/small_change.py` and `templates/setup/config.md`. The inspector's step and the template cite the subsection. The search is a sample under contract rules 12 and 19, since it misses the config skill's wording, which the read above found. The fix states the second part of *Scope* item 1 in the sentence, so the three places hold:

```markdown
**A change is small where three clauses hold, and this subsection is the
one statement of them.** Each other text that needs the test states no
clause of it, and cites this subsection or a text whose citation leads
here, as the row *No fix that no round reads* of `skills/core/SKILL.md`
reaches it through `skills/code-review/scripts/chain_check.py#records` and
`lib/small_change.py`. It stands outside *Under agentic*
below because the commits after the last round record are held to it
under every routing answer.
```

```iadd
verdict: fixed d26e14d9
answer: applied the paste-ready sentence, rewrapped. The class, each text that needs the test, was listed by `git grep -n -i -E "small by count|small change|counted clause|judged clause" -- . ':!agentory/threads' ':!tests' ':!evals' ':!CHANGELOG*' ':!docs'` at `b1846740`, a sample under contract rules 12 and 19, and each place it printed now holds under the sentence: `agents/inspector.md` step 4 and `skills/code-review/orchestration.md` cite the subsection; the core's row cites `chain_check.py#records`, whose docstring names `lib/small_change.py`, whose docstring cites the subsection; `skills/config/SKILL.md` and `templates/setup/config.md` cite `templates/setup/config.md` *Small change*, which cites it; `lib/config.py` names `lib/small_change.py`. The finding's search, run again at `0ef48642`, prints those places and one this pass wrote, `README.md:297` under finding 2, which cites `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, which cites the core's row. `git grep -n "cites this subsection" -- tests` printed nothing, so no case pinned the old sentence. The narrow set is in finding 5's `answer:`.
```

### 5. Three rows of `gaps.md` name the inspector's eval run as the run that answers them, and no case of that run exercises the sentences they name

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small/gaps.md:8`, `agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small/gaps.md:9`, `agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small/gaps.md:13`
evidence: executed `ls evals/behaviour/inspector/` and `git grep -l -i -E "confirms:|A name is not folded|departs from the issue|CONFIRMATION_OWED" -- evals` at `31ca40a4`, which printed five cases and no file; read `agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small/evals/inspector-phase-3.md:26-63`
```

Why it matters: the three rows ask what an inspector spawned under the branch's texts does with three new parts of `agents/inspector.md`. The first is the sentence that gives a name the fold leaves unfolded no `withheld` reason (row at line 8). The second is the `withheld` reason of a frame that departs from the issue (line 9). The third is the confirmation of a small pass, which the row calls #1725's second *Done when* item (line 13). Each row says its run is "the same three commands of `frame/plan.md` *Phases* row 3", the non-inferiority run of the eval harness. That run's suite holds five cases: `rule-inspector-cleared`, `-false-red`, `-no-gate`, `-stale-gate` and `-untrue-body` (`evals/inspector-phase-3.md:26-63`). No file under `evals` holds a `confirms:` line, the fold's paragraph, a departure from the issue or `CONFIRMATION_OWED`. So `Verdict: pass` shows the new texts did not degrade those five cases, and it shows nothing about the behaviour each row names. The orchestrator closes each row by the run it names. Closed on the eval's pass, each row would read as answered by a run that exercised none of its sentence. *Phases* row 3's *Verified by* cell gives the eval run as the suite `agents/inspector.md` falls in, which is a guard against regression, and the round finds nothing wrong there. The defect is the rows' claim that the same run answers them. The orchestrator's prompt says it is running the inspector on the real path for these three rows. This fix makes the rows name that run, so a row's close says what answered it. The builder keeps the rows and edits the three cells in place:

```markdown
... The eval run of `frame/plan.md` *Phases* row 3 holds no case that reaches this sentence, so the run that answers the row is an inspector spawned under the branch's texts on a work item that exercises it, taken on the real path | the orchestrator, which takes the run and closes this row, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
```

That sentence takes the place of "The run is the same three commands of `frame/plan.md` *Phases* row 3 that the row above names" (line 9), "that the rows above name" (line 13), and the three commands named in line 8. The rest of each row stands.

```iadd
verdict: fixed 0ef48642
answer: applied the paste-ready sentence to the three rows, each naming in place of "a work item that exercises it" the run the orchestrator took for it: the cases `rule-inspector-name-unfolded`, `rule-inspector-frame-departs` and `rule-inspector-small-pass`, generated through `evals/scripts/rule_cases.py` beside `rule-inspector-cleared` in a clone of the tree at `31ca40a4`, each run once by `python3 evals/scripts/noninferiority.py run --agent inspector --tree <the clone> --case "inspector rule-inspector-<case>" --runs 1` on the model `evals/scripts/rule_cases.py#MODELS` gives an inspector case. The rows stay open for the orchestrator to close with what each run showed. The row of the small pass also names the closes an earlier verdict block confirmed, which finding 1's fix adds to the step, and the blank line inside the table, weighed by the round under *Confirmations*, went in the same edit. The rows of #1723's first and second *Done when* items name runs of their own and stand. The finding's search, run again at `0ef48642`, prints nothing and exits 1, since the three cases stand in the orchestrator's clone and not in the tree, as the rows say; `git grep -n -E "same three commands|three commands of"` over the work item's records outside `trail/` prints nothing. Narrow set, from the *Verified by* cells of phases 1 and 3, whose paths the fixes changed, executed over the tree `0ef48642` holds: `bin/test <the 32 test files outside tests/text and tests/behaviour that name a changed path> tests/text tests/behaviour -q`, 4430 passed and 12 skipped; `uvx ruff check` and `uvx ruff format --check` on `lib/config.py` and `tests/behaviour/test_the_inspector_inspects.py`, exit 0; the search of phase 1 printed nothing and exited 0, and the search of phase 2 printed nothing and exited 1. The run on the real path that covers `agents/inspector.md` is the orchestrator's, held by the open row of the small pass. Range read: `agentic range agentory/threads/1796100101-the-light-route-wins-where-a-change-is-small --from 31ca40a4 --out <scratch>/fix-1/range.txt` printed `agentic range: 31ca40a4b66cd27bee454a577404fb90b3a48920..0ef48642a60741c5aaa5445d99ea7eb88e8a2e57`, `wrote: <scratch>/fix-1/range.txt, 1110 lines` and `bound: 40 lines, printed hunks cut at it: 2`, and the file was read whole, its two cut hunks, of `agents/inspector.md` and of the A18 case, through their changed lines. It made no correction, so no command printed a correction's hunk. The sample of other statements is the searches of findings 1 to 4's `answer:` lines and `git grep -n -E "holds every last pass|holds the last pass|say(s)? why at the refusal" -- . ':!agentory/threads'`, which printed nothing after the fix. The read found no frame statement HEAD contradicts; two `## Removes` rows of `frame/design.md` name fewer places than held their sentence, the row of the two-line fix leaving out `README.ko.md` and the row of a commit owing a round whatever its size leaving out the places finding 2 rewrote, and neither is contradicted, so the pass names them to the orchestrator and folds nothing. The citation of "H8 of #1725's work item" in `chain_check.py#records`, weighed by the round under *Confirmations*, stays as the pointer the round called it.
```

## Confirmations

What matched: each `from:` of `frame/design.md` `## Rule changes` stands in its file and section at `31ca40a4`, but the two operations on `docs/layout/one-root-by-lifetime.md` and its Korean edition. Their `from` is the `to` of #1727's operations (`agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md:102-111`), which the settle applies first, as G14 states. Executed: a Python read of the section's operations against each file, flattened, at `31ca40a4`.

What matched: the search of phase 1 printed nothing against `frame/keep-1.txt` and exited 0, and the search of phase 2 printed no line and exited 1, both run at `31ca40a4` as `frame/plan.md:81` and `frame/plan.md:87` write them (executed).

What matched: `lib/small_change.py` holds H2 and H3. `declared` refuses a non-object value, a `lines` that is a boolean, a fraction, a string or below 1, a `tests` that is not an array of non-empty strings, and a member or the key written twice. It names an unknown member as a notice (`lib/small_change.py:99-147`). `read` lists the tail with `rev-list --reverse --no-merges HEAD ^<commit> ^<base>`, the same commits `chain_check.py#follows` lists (`chain_check.py:1072-1074`). It reads each commit with `diff-tree --numstat -z --no-renames` under `:(exclude,literal)` for the item and `:(exclude,glob)` for each glob, and makes a binary entry not small (`lib/small_change.py:173-212`). Read.

What matched: the records arm holds H8 at `skills/code-review/scripts/chain_check.py:1541-1650`. The reading runs only where a `fixed` finding outside the records or a commit outside them follows the last record. Where the tail is small, `channel` passes every `fixed` finding and the `behind` line is dropped. A `rejected` finding is refused in the words of `VERIFYING_ROUND` whatever the count. Where the tail is not small, the refusal ends with the count or why there is none. The owed line and the refusal of a stray `confirms:` line go to `owed`, which `_checked` sends to the notices under `--inspecting` and to the problems otherwise (`chain_check.py:2492-2498`). Read.

What matched: `lib/fields.py` gives `confirms:` the multiplicity `ANY` in a verdict block only, and refuses a second line naming the same finding and a line out of the kind's order (`lib/fields.py:245-250`, `lib/fields.py:373-409`). The confirmation block of a round record keeps `ONE` (`lib/fields.py:221-229`). The other readers of a verdict block read `target:`, `original:` and `Verdict:` alone (`chain_check.py:1708`, `:1730`, `:1873`, `:1904`, `pr_body.py:685`, `stamp.py:1092`, `stamp.py:1357`). Read.

What matched: the texts of *Scope* items 1 to 10 and 14 to 16 state H1, H4, H5, H6, D11, D12, D13, D14, D19, D20 and D21 as the frame gives them, read in `skills/implement/orchestration.md:120-176`, `:284-320`, `:557-627`, `:713-718`, `agents/inspector.md:102-189`, `skills/code-review/orchestration.md:68-75`, `:134-145`, `:189-216`, `skills/verify/orchestration.md:165-246`, `templates/setup/config.md:636-698`, `skills/core/SKILL.md:105-119`, `templates/records/sdd-inspection.md:15-20` and `templates/records/sdd-plan.md:39`. Findings 1, 2 and 4 name where they do not.

What matched: the narrow modules of the code and texts the diff changes passed at `31ca40a4` in the round's clone. `bin/test tests/lib/test_small_change.py tests/lib/test_fields.py tests/skills/test_chain_check.py tests/lib/test_config.py tests/skills/test_broad_gate.py -q` gave 793 passed and 1 skipped. `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_waiver_decided_at_start.py tests/text/test_a_segment_feeds_the_flow_log.py tests/text/test_review_axes.py tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_the_set_a_work_item_always_has.py tests/lib/test_core.py -q` gave 219 passed, the case of the core's cap among them (executed).

Weighed and not a finding. `gaps.md:12` is a blank line inside the `## Not verified` table, before the phase-3 inspector row at line 13. `lib/gaps.py#parse_section` drops blank lines before it reads the rows (`lib/gaps.py:91`), so every script reads the row. Only `pr_body.py`'s verbatim copy renders it as a paragraph under the table, which reads badly and changes nothing its reader does. The fix pass that edits line 13 for finding 5 can drop the blank line in the same edit.

Weighed and not a finding. `chain_check.py#records`'s docstring cites "H8 of #1725's work item" (`chain_check.py:1555-1556`), a work item the settle removes. The docstring states the rule whole beside it, so the citation is a pointer rather than a read (`docs/layout/one-root-by-lifetime.md` *The dependency rule*).

Weighed and not a finding. A pull request can write `Small change` in its own `agentory/config.json`, for example a `tests` of `["**"]`, and make every last pass small by count. The check reads every key from the pull request's tree, and H2 makes the key the repository's. The inspector still reads each close and each commit no finding names. The Security axis turned up no other input.

Weighed and not a finding. `Test_records::test_refuses_a_rejected_finding_of_the_last_record_as_before` and the `rejected` assertion added to `Test_main::test_refuses_a_last_records_fixed_finding_owing_a_verifying_round` both hold A17's `rejected` half. The first runs the check's entry point over a small tail, as *Phases* row 3 asks of A11 to A17. The second calls `records` directly, so neither case duplicates the other.

## Not judged

| What | Location | Who answers |
|---|---|---|
| the broad gate, the full suite, the repository-wide lint and the format check: `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, after the rounds settle (contract rule 2) |
| what an inspector spawned under the branch's texts does with the three new parts of step 4, the runs on the real path of the three `gaps.md` rows that finding 5 names | `agents/inspector.md:102-189` | the orchestrator, whose run is in progress |
| #1723's first and second *Done when* items, the reading's row and the `--says` file with the rows of H6, the runs on the real path of `gaps.md:10-11` | `frame/plan.md:114`, `skills/verify/orchestration.md:243-246` | the orchestrator |
| the phase records' `seen red` and mutation accounts, carried as claims and re-run by no probe of this round | `trail/phases/phase-1.md:28-47`, `trail/phases/phase-2.md:25-43`, `trail/phases/phase-3.md:29-44` | the inspector, by `agents/inspector.md` step 3 |
| the core hook's whole output at a plugin root longer than `lib/core.py#ROOT_ROOM`, which the orchestrator measured at 10,045 characters for 146 and which prints `TOO_LONG` there as at the base | `skills/core/SKILL.md:105-119` | the orchestrator, by `frame/plan.md` D21 |
| Concurrency & atomicity: the records arm reads git and two files once per run and holds no state across a call, so the axis has nothing in this diff to judge | `skills/code-review/scripts/chain_check.py:1541-1650` | none owed |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round1_reinspection.py -q -p no:xdist -s` in the round's clone at `31ca40a4`. The probe builds `small_pass` from `tests/skills/test_chain_check.py` and commits a first verdict block reading `withheld` that confirms `round-1#1`. It runs the check with `--inspecting`, then commits a second block reading `cleared` with no `confirms:` line and runs the check at a ready pull request | 1 passed. Under `--inspecting` the check exited 0 and printed no line in the words of `CONFIRMATION_OWED`. At the ready pull request it exited 1 and printed `round-1.md:24  ### 1. ... the inspector's confirmation is owed, a confirms: round-1#1 line in the newest verdict block of inspection.md` |
