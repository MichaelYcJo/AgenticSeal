# Review round 1: 1796889181-proofer-reads-the-issue-and-code-first

```iadd
target: 78f1a1f4c against release/next
```

A finding round over the whole build, `7937740c6..78f1a1f4c`. The base is `origin/release/next` at `7937740c6`, which is also the merge base, so the range holds no merge of the base. The round ran under the installed release's proofer definition (`frame/design.md` G12), and it read the branch's texts for what a proofer under them would do. It read issue #1924 first, with `gh issue view 1924 --json title,body,comments`: Asked 1 to 3, *Done when*, and the owner's comment of 2026-12-10 that places the second *Done when* item at the re-measurement of #1922. It then read the diff of `agents/proofer.md`, `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md`, `templates/records/sdd-round.md`, `README.md`, `README.ko.md` and the three test modules. After that it read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, each whole at the target. No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json` and no `File length` key. The new cases read files and run nothing, so they drive no window and no process the case does not own.

Carried, not re-established: G6 (a `## Nits` section changes no output of `chain_check.py` or `run_path.py`), G12 (agents spawned here receive the installed release), and G14 and G15, the framer's reads of the release branch and of #1923 and #1929.

**What the issue asks, and what the texts do.** Asked 1: `agents/proofer.md:33-56` puts the issue and `routing.md` at step 3, the review of the target as stage 1 at step 4, and the work item's other records at step 6. `skills/code-review/SKILL.md:39-60` makes stage 1 the three questions of Asked 1, with the policy documents, the original, the axes and the unforeseen defects. Stage 2 is the frame and the records, and a departure from the frame is a finding only where it changes behaviour (`skills/code-review/SKILL.md:61-73`). Asked 2: the rule at `skills/code-review/SKILL.md:235-252` lists the seams from the diff, breaks each one at a time, and breaks no logic of a unit the diff adds. Asked 3: `skills/code-review/SKILL.md:421-437` defines the nit and its row, and `skills/code-review/orchestration.md:112-129` has the orchestrator correct it with no round. A field a check reads exactly leaves the round's read (`skills/code-review/SKILL.md:138-142`). The issue lets a script take a check of records against records "where one can read it exactly". The frame's `rejected` row on a new script argues that no such comparison reads exactly, and the round finds no catch record against that. The texts do what Asked 1 to 3 ask, with the two exceptions of findings 2 and 3.

**What stood before, where the frame keeps it.** **A promise is read four ways** keeps its four readings (`skills/code-review/SKILL.md:75-94`). The `gaps.md` row whose act or party differs from the plan's cell is now a nit, which is *Scope* item 5. The proofer still cites step 4 for `skills/code-review/when-a-case-acts.md` and step 7 for `chain_check.py` and `skills/code-review/file-length.md`. This was confirmed with `git grep` over the citations of the proofer's steps. `skills/legacy-parity/SKILL.md` still finds the label `stage 1` (H4). What it asks of that stage is finding 3. The orchestrator's row for a frame that departs from the issue stays (`skills/code-review/orchestration.md:80-84`). The placement rule the frame keeps (`frame/questions.md` Q1) is contradicted by the new stage 2. That is finding 2.

**The implementer's account, checked against the code.**

- Claimed in `trail/phases/phase-1.md:15`: the cases fail with the sentence they pin removed. Found: this round wrote its own 13 mutants over the three changed texts, and all 13 were red (*Probes*). That says the cases are tested, never that the texts are right.
- Claimed in `trail/phases/phase-1.md:17`: three absence pins were removed in `2a9e7b273`, with `docs/running/what-a-script-gates.md` *The checks* as the grounds. Found: `git show 2a9e7b273 -- tests` removes the assertions that "a field a check reads", "whatever the frame's other readers would do with it" and "reads no issue" are absent. The row of that table for the cases under `tests/text/` has such a pin go where no rule of the text forbids the sentence. No rule of these texts forbids them, so the removal holds. A mutant that puts one of those sentences back now survives, and nothing is meant to catch it.
- Claimed in `trail/phases/phase-1.md:19`: the boundary set failed only on `test_chain_hooks_hardening.py`, for this work item's `gaps.md`, before `d87b89a17` wrote it. Found: that module passes at the target (executed).
- Claimed in the same record: the step numbers that other files cite were kept. Found: they were (read and executed, above).

The universal at `skills/code-review/SKILL.md:138-142` says the check that reads a field "refuses it where it is malformed, at the pull request at the latest". It is true of each refusal `docs/running/what-a-script-gates.md` *The checks* lists. A line a check names as not read and does not refuse is the orchestrator's at the preflight, by the same table's last column. The paragraph on a `Pact` key keeps the one case that a round still owns. So the round opens no finding on it.

Each new case was read against its group in `tests/text/test_review_axes.py`. The ten cases under the heading comment `#1924` each pin a sentence no older case of the module pins. The two older cases they narrow, `test_the_proofer_names_each_record_a_later_step_acts_on_and_its_keeper` and `test_the_review_skill_says_once_what_a_round_does_not_review`, now pin the new sentence and not the removed member. The new texts' only seam of the kind *Scope* item 3 names is the three narrowed or removed assertions above. Each held a sentence this work removes on purpose, so there was no behaviour left to break.

## Findings

### 1. Both `add` operations of `## Rule changes` paste a passage of the review skill, so the settle that applies them turns the paste check red

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:99`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:119`, `skills/code-review/SKILL.md:64-65`, `skills/code-review/SKILL.md:424-426`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 7937740c6 --root <the branch worktree> --worktree`; executed the probe `test_tmp_settle_copies.py` (*Probes*), which applies both `to` values to the clone's `docs/running/the-agent-set.md` and `docs/forms/the-round-record.md` and runs `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist`; executed the probe `test_tmp_fixed_tos.py` with the fix below; read `tests/text/test_no_passage_is_pasted_into_a_second_file.py:1-56`, `skills/settle/scripts/passages.py:44`
```

Why it matters: `## Rule changes` is a record a later step acts on. The settle copies each `to` into the policy root. The chain check prints two notices at these lines:

- `frame/design.md:99  this `to` repeats a passage of `skills/code-review/SKILL.md`: 1 of its runs of 15 words stand there, one of them "a difference between the build and the frame is a finding only where it changes"`
- `frame/design.md:119  this `to` repeats a passage of `skills/code-review/SKILL.md`: 1 of its runs of 15 words stand there, one of them "a sentence of a record that the target differs from where no reader acting on"`

Each `to` repeats a passage the review skill keeps after the settle, which `agents/proofer.md` step 7 makes a finding. The shared run of 15 words is the part that shows. Behind it, each `to` restates the whole rule the skill holds. The `add` to `docs/running/the-agent-set.md` states the three questions, the breakage one at a time, the mutation the round does not run and the frame rule, which are `skills/code-review/SKILL.md:39-73` and `:235-252`. The `add` to `docs/forms/the-round-record.md` states the nit's three classes, the inspector's withholding, the row's form and the orchestrator's correction, which are `skills/code-review/SKILL.md:421-437` and `skills/code-review/orchestration.md:112-129`. The probe shows what follows. With both `to` values applied as the settle applies them, `tests/text/test_no_passage_is_pasted_into_a_second_file.py::test_no_pair_of_rule_documents_shares_a_run` fails, naming both pairs: "docs/forms/the-round-record.md and skills/code-review/SKILL.md share 1 runs of 15 words" and "docs/running/the-agent-set.md and skills/code-review/SKILL.md share 1 runs of 15 words". The settling session would meet a red suite and have to rewrite the rule there, without the frame's reasoning. After any rewrite that only breaks the run, the two documents would still state one rule twice. A later change to the skill's stage 2 would then leave the policy root's copy standing.

The fix keeps in each `to` what its section owns: the rule's lead, the measurement behind it, and a citation of the skill for the method and the form. The probe `test_tmp_fixed_tos.py` put the two lines below in place. The chain check then printed no copy notice, and the paste check passed with both applied. It does not change the `check:` lines, so H3 holds. Finding 2's fix touches the frame rule that the first `to` no longer restates, so with this fix that `to` needs no change for finding 2.

```markdown
<!-- frame/design.md:99, the `to` of the `add` to docs/running/the-agent-set.md -->
  to: **A round reads the change against the issue and the code before it opens the work item's frame, and it aims its breakage at the seams the diff touches.** In the measurement of 2026-12-10 (`docs/experiments/2026-12-10-iadd-against-vanilla.md`), a round that held a build to its frame cleared a build that had removed the cases of a module's wiring, because the frame had sorted those cases as cut, and a reviewer given the issue and the code alone found the gap (#1924). The order of the reading is `agents/proofer.md` *Order of work*'s, and what each stage asks, which seams a round breaks and when a departure from the frame is a finding are `skills/code-review/SKILL.md` *Two stages, in order* and *Probes and regression tests*.

<!-- frame/design.md:119, the `to` of the `add` of the nit to docs/forms/the-round-record.md -->
  to: **A nit is a row of `## Nits`, and it is no finding.** `skills/code-review/SKILL.md` *The record* gives the class of differences a nit names and the form of its row. It holds no `iadd` block, so no check reads it and it takes no close block, and it holds no round open: `skills/code-review/orchestration.md` gives its correction to the orchestrator, in a commit the inspector reads in place of a round. In the round records of a repository that runs the chain, read on 2026-12-10, 37% of the findings stood in records alone, and five of the six `must` findings stood in code (#1924). A field a check reads exactly in a record is that check's to refuse, and no round reads a record for it.
```

```iadd
verdict: fixed bc2d661e1
answer: The framer's fold `bc2d661e1` replaced both `to` values with the lines of the paste-ready fix, each keeping its lead and its measurement and citing `skills/code-review/SKILL.md` for the method and the form, and this pass changed no code for it. Executed at `1bd89ec92`: `python3 skills/code-review/scripts/chain_check.py --baseline 7937740c6 --root . --worktree` exited 0 and printed no copy notice at `frame/design.md:100` or `:120`; and `bin/agentic mutate` applied each folded `to` alone under its section heading, of `docs/running/the-agent-set.md` and of `docs/forms/the-round-record.md`, with `--tests "bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist"`, and the paste check passed against each (`5 passed`, which the command reports as `SURVIVED`, the result sought here, and it restored both files from its copy). The two were applied one at a time, not together as the round's probe applied them.
location: `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:100`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:120`
```

### 2. Stage 2 makes every departure from the frame that changes no behaviour a nit, while the placement rule the frame keeps makes such a departure a finding

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/SKILL.md:61-73`, `skills/code-review/SKILL.md:96-103`, `skills/code-review/SKILL.md:427-428`, `agents/proofer.md:198-206`, `tests/text/test_review_axes.py:916-944`
evidence: executed `git grep -n -i -E "finding only where it changes|changes no behaviour|a nit otherwise|changes nothing a person or another program gets|is a finding where it changes behaviour" HEAD -- . ':!agentory/threads/*/trail'`; read `agents/proofer.md:198-206`, `skills/code-review/SKILL.md:61-73`, `skills/code-review/SKILL.md:96-103`, `skills/code-review/SKILL.md:421-428`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/questions.md:15`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/plan.md:75`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:67`
```

Why it matters: a proofer under the branch reads two rules that give opposite answers for one case. `skills/code-review/SKILL.md:64-69` says: "A difference between the build and the frame is a finding only where it changes behaviour ... A difference that changes none of it is a nit, located at the frame's sentence". The handover rule at `:101-103` says the same of a `chosen` row: "a nit otherwise". The nit bullet at `:427-428` lists "a difference between the build and the frame that changes no behaviour". `agents/proofer.md:203-206`, which this work leaves as it stands, says: "Logic of the subject that the diff adds to another subject's class or file, where the frame placed the subject apart, is a finding, and a `chosen` row places in the other file only the unit it names". Logic placed in the wrong file changes no output, message, failure or effect on files. So by the skill it is a nit, and by the definition it is a finding. The work item decided which one holds. `frame/questions.md` Q1 was answered **keep the placement finding**, and the orchestrator's row at `frame/plan.md:75` gives the reason: "logic put in another subject's file stands in the code, which the round now reads first, and a nit would leave it there with no fix pass". `frame/design.md` *Scope*, *Out*, leaves the placement rule unchanged. The skill's universal sentence does not carry that decision. A proofer that follows the skill writes the placement as a row of `## Nits`. The orchestrator then "corrects the record the row names" (`skills/code-review/orchestration.md:117-118`), which is the frame and not the code. The logic stays in the other subject's file, which is the outcome Q1's answer was given to prevent.

The search above is a sample under contract rules 12 and 19, since a statement in other words escapes it. In the shipped texts it printed `skills/code-review/SKILL.md:65` and `:97`, and the test at `tests/text/test_review_axes.py:918`, `:929` and `:936`. The nit bullet at `:427-428` wraps across lines, and the round found it by reading. In the work item's records the search printed `changelog.md:5`, `frame/design.md:46`, `:50`, `:79`, `:99` and `:119`, `frame/plan.md:32`, and the phase record, which is a record of the build and is not corrected. The snippet covers the skill and the case. The fix pass owes `changelog.md:5` the same exception. *Scope* item 4, the third bullet of *Scope* item 5 and S7 of `frame/design.md` state the universal as what the work does, and they are folded by the orchestrator as a statement of what the build changed. The `to` at `frame/design.md:99` needs nothing once finding 1's fix lands. Otherwise it owes the same exception.

```markdown
<!-- skills/code-review/SKILL.md, stage 2, after "(*The
record*)." -->
   A subject the diff placed outside the module the frame gave it stays a
   finding whatever behaviour it changes, by `agents/proofer.md` *A round
   reads where the diff put each subject the frame placed*, since its logic
   stands in the code.

<!-- skills/code-review/SKILL.md, the handover rule's last sentence -->
compares the build with each word for word. A difference is a finding
where it changes behaviour, as stage 2 above defines it, or where it
places a subject as stage 2 keeps a finding, and a nit otherwise.

<!-- skills/code-review/SKILL.md, The record, the nit bullet -->
  act; and a difference between the build and the frame that changes no
  behaviour, the placement of a subject excepted (*Two stages, in order*).
```

```python
# tests/text/test_review_axes.py, test_a_departure_from_the_frame_is_a_finding_only_where_it_changes_behaviour,
# beside the stage 2 facts: the placement rule Q1 keeps stays a finding.
    assert (
        "`agents/proofer.md` *A round reads where the diff put each subject "
        "the frame placed*" in second
    ), f"{REVIEW} stage 2 makes a misplaced subject a nit"
```

```iadd
verdict: fixed 1bd89ec92
answer: Built to the fold's *Scope* item 4, the third item of *Scope* item 5 and S7: stage 2 of `skills/code-review/SKILL.md` *Two stages, in order*, the handover rule and the nit's bullet of *The record* each keep logic the diff put outside the module the frame gave its subject a finding, and each cites `agents/proofer.md` *A round reads where the diff put each subject the frame placed*, whose text stands. The snippet was written in the pass's own words: stage 2 also gives the reason, that the logic stands in the code and a nit would correct the frame and leave it there, and the handover rule names the exception with the citation in place of "places a subject as stage 2 keeps a finding". S7's case `test_a_departure_from_the_frame_is_a_finding_only_where_it_changes_behaviour` now pins the placement rule's lead in the proofer and its citation in each of the three texts, seen red before the text was written, failing at "skills/code-review/SKILL.md stage 2 makes a misplaced subject a nit". `bin/agentic mutate` with `--tests "bin/test tests/text/test_review_axes.py -q -x -p no:xdist"`: 4 mutants on the skill (the exception turned into a nit, and the citation taken out of each of the three texts) and 1 on the proofer (the placement rule's lead cut), 5 red, none survived. `changelog.md:5` gained the same exception, which the finding said the fix pass owed it. The finding's search, run again at `1bd89ec92`, prints in the shipped texts `skills/code-review/SKILL.md:68` (stage 2's rule, which the exception now follows), `:104` (the handover rule's lead, whose body names the exception) and `:112` (that body, with it), and the pins at `tests/text/test_review_axes.py:767`, `:774`, `:947`, `:963` and `:970`; in the records it prints `changelog.md:5`, now with the exception, the framer's folded `frame/design.md:46`, `:50`, `:79` and `:136` and `frame/plan.md:32` and `:36`, which carry it, and `trail/phases/phase-1.md:9`, `:15`, `:17` and `:21` and `trail/rounds/round-1.md`, records of their own commits that stand as they read.
location: `skills/code-review/SKILL.md:68-79`, `skills/code-review/SKILL.md:103-112`, `skills/code-review/SKILL.md:437-440`, `tests/text/test_review_axes.py:945-990`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/changelog.md:5`
```

### 3. In a migration, stage 1's comparison with the original opens `frame/design.md`, which the new order keeps closed until stage 1 is answered

```iadd
severity: should
kind: frame gap
location: `agents/proofer.md:33-35`, `agents/proofer.md:42-44`, `agents/proofer.md:48-50`, `skills/legacy-parity/SKILL.md:133-135`, `skills/legacy-parity/SKILL.md:148-150`, `skills/legacy-parity/SKILL.md:111-115`
evidence: executed `git grep -n -i -E "compliance first|then quality|stage 1|stage 2" -- . ':!agentory/threads' ':!docs/experiments' ':!evals' ':!tests/text/test_review_axes.py'`; read `skills/legacy-parity/SKILL.md:97-120`, `skills/legacy-parity/SKILL.md:131-166`, `agents/proofer.md:33-56`, `skills/code-review/SKILL.md:48-50`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:39`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:94`
```

Why it matters: `agents/proofer.md` step 3 has the round read the issue and `routing.md` "and no other record of the work item yet". Step 4 has it "reach each answer of stage 1 before you open the records of step 6", and `frame/design.md` is one of them. Step 5 sits between them and opens `skills/legacy-parity/SKILL.md` in a repository that declares `agentory/parity.json`. Stage 1 holds the comparison with the original (`skills/code-review/SKILL.md:48-50`, H4). That file's *Parity review* says: "stage 1 compares against the original, from its entry point and through the coordinates the design cites" (`:133-135`). It also says: "The proofer's stage 1 walks the original's output surface item by item ... and opens the design's list at each item" (`:148-150`). That list is `frame/design.md` *Grounding* (`skills/legacy-parity/SKILL.md:99-104`). So in a migration, the proofer under the branch is told both to keep `frame/design.md` closed through stage 1 and to open its *Grounding* at stage 1. One of the two instructions breaks. A proofer that keeps the order walks the original without the framer's coordinates. It cannot write the finding *The original's coordinates* names, "an item the original sends and the list lacks ... is a finding on the frame". A proofer that follows the parity review reads the framer's account before it reaches its view of the code, which is what Asked 1 and *Scope* item 1 take out.

The nit has a second edge here. Where the port sends an item the list lacks, the difference stands in `frame/design.md` alone, which the new *The record* bullet makes a nit. `skills/legacy-parity/SKILL.md:111-115` makes it "a finding on the frame, located in `frame/design.md`".

The frame does not decide this, and it does not leave it to the build. *Scope* item 1 excepts `routing.md` alone from the records read after stage 1. H4 keeps the label `stage 1` for the comparison with the original and says this work does not edit `skills/legacy-parity/SKILL.md`. G11 judged that file "holds as it stands, by H4", reading the label and not what the stage opens. A proofer in a migration repository is the reader that breaks. The build chose the order of `agents/proofer.md` steps 3 to 6 and left the parity review as it stands.

```text
The choice the frame leaves open, for the framer:
- In a migration, may stage 1 open `frame/design.md` *Grounding*'s list of
  the original's coordinates? That list holds coordinates, not the framer's
  verdict. If it may, the list is a second exception beside `routing.md` in
  *Scope* item 1 and in `agents/proofer.md` step 3. If it may not, the walk
  of *Parity review* starts at the original's entry point without the list.
  The list is then opened at stage 2 for the finding on an item it lacks,
  and H4 and `skills/legacy-parity/SKILL.md` *Parity review* and *The
  original's coordinates* change with it.
- Whether an item the original and the port both send, which the list
  lacks, stays a finding on the frame by `skills/legacy-parity/SKILL.md`
  *The original's coordinates*, or becomes a nit as a difference that stands
  in the records alone.
```

```iadd
verdict: fixed 1bd89ec92
answer: Built to the fold's *Scope* items 1 and 5, H4 and S12, which took the first choice the finding left to the framer. `agents/proofer.md` *Order of work* step 3 now excepts, beside `routing.md`, the list of the original's output surface in `frame/design.md` *Grounding* that step 5 opens where `agentory/parity.json` is declared; step 5 opens that list at each item as `skills/legacy-parity/SKILL.md` *Parity review* states, and no other part of the file before step 6; the opening of `skills/code-review/SKILL.md` *Two stages, in order* names the same exception with its grounds, that the list holds the original's coordinates and no verdict of the framer's; and the nit's bullet of *The record* says a difference from the original in a migration is no nit, an item the original sends that the list lacks staying a finding located in `frame/design.md` with the verdict *Parity review* gives it. `skills/legacy-parity/SKILL.md` is unchanged, as H4 states, and steps 4, 5 and 7 keep the numbers and the openings other files cite. The new case `test_a_migration_opens_the_original_list_in_stage_one` holds S12, seen red before the text was written, failing at "agents/proofer.md the step that reads the issue does not name the list"; S1's case `test_a_round_reads_the_issue_and_the_code_before_the_records` now finds the step of stage 2 by `frame/plan.md`, and lets an earlier step name `frame/design.md` only inside that list. The first wording of step 3 shared a run of 15 words with the skill's opening, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused, so step 3 names the exception and the skill alone gives its grounds. `bin/agentic mutate` with the module's cases: 5 mutants on the skill's sentences and 3 on the proofer's steps, 8 red, none survived. `changelog.md:3`, `:5` and its first `### Process changes` row state the exception. `trail/phases/phase-1.md:7` says that step 3 reads the issue and `routing.md`; at HEAD that step also names the list, and the sentence stands as the record of `2a9e7b273`. The narrow set, `bin/test` over the 39 test files that name `agents/proofer.md` or `skills/code-review/SKILL.md` and `tests/behaviour/test_this_repository_passes_its_own_checks.py`, gave `1598 passed, 22 skipped`, each file under the suite the phase's *Verified by* cell names; `bin/agentic rules --check` printed `all 208 check lines in 74 rule files hold`; `uvx ruff check` and `uvx ruff format --check` passed on the test module.
location: `agents/proofer.md:33-36`, `agents/proofer.md:50-55`, `skills/code-review/SKILL.md:33-40`, `skills/code-review/SKILL.md:440-443`, `tests/text/test_review_axes.py:815-860`, `tests/text/test_review_axes.py:1028-1064`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/changelog.md:3`
```

## Confirmations

What matched: Asked 1's three questions are in stage 1, and the step that reads the issue stands before the step that reviews the target and before the step that opens the frame (`agents/proofer.md:33-56`, `skills/code-review/SKILL.md:39-60`; read, and executed through `bin/test tests/text/test_review_axes.py`).

What matched: S2. Where the prompt names no issue the round can read, the first question is a row of `## Not judged` naming the orchestrator, and no frame sentence stands in for the issue's ask (`agents/proofer.md:36-40`, `skills/code-review/SKILL.md:57-59`; read).

What matched: H1 word for word. `skills/code-review/orchestration.md:194-202` names the issue's number where `gh issue view <N>` reads it, and otherwise `<scratchpad>/<work-item-id>/issue.md`. That is the form of `agents/inspector.md` *Job* and of `skills/code-review/gate-to-pull-request.md:131-139` (read).

What matched: H2. `templates/records/sdd-round.md` places `## Nits` between `## Confirmations` and `## Not judged`, with the header `| What differs | Location |` and no row. `skills/code-review/SKILL.md:421-437` gives the `Location` cell's form, no block, no severity and no close block (read; executed through the case of the template).

What matched: H3. Each `check:` line of `## Rule changes` names `tests/text/test_review_axes.py`, and `bin/agentic rules --check` printed `all 208 check lines in 74 rule files hold` (executed).

What matched: H4. `skills/code-review/SKILL.md` keeps `stage 1` for the stage holding the original (read). What that stage then opens is finding 3.

What matched: the `chosen` rows. Two stages in the turned order. The breakage stands in *Probes and regression tests*. The nit is a `## Nits` row. Its class is drawn by consequence. No script is added. The findings keep the kinds `lib/fields.py` holds. The orchestrator corrects a nit in its own commit and sends one on a handover or a `chosen` row to the framer. The round is handed the issue in the inspector's form. One phase. Each is built as stated (read).

What matched: the frame's `## Removes` against the diff. Each row's sentence or pin is gone or narrowed as the row says, the handover lead as the fold of `210888ae6` names it (read, `git diff 7937740c6..78f1a1f4c`).

What matched: *Scope* item 9. The proofer's row in `README.md:288` and `README.ko.md:290`, both frontmatter descriptions, the `Pact` paragraph (`skills/code-review/SKILL.md:161-162`) and the reference-root sentence (`agents/proofer.md:117-120`) name the new stages. `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:147` pins `stage 2` (read; executed).

What matched: the promises' runs. S1 to S11 are held by cases that pass at the target (executed). S4's run on the real path and the second *Done when* item are the owner's at the re-measurement in `gaps.md` row 1, as the phase's *Verified by* cell gives them (read). The suite over the whole tree, the lint and the typecheck stay `unverified` in `gaps.md` row 3 with the orchestrator named, and that label is honest: the round ran only the narrow modules under *Probes*.

What matched: *Operational impact* and `## Removes` against `CONTRIBUTING.md` *What a change to a gate must carry* and `.github/PULL_REQUEST_TEMPLATE.md`. Together they state the failure direction, the prompt budget, the platforms and what the work removes, with its catch record (read).

Once findings 1 to 3 are closed, what comes due is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them. The release branch has moved since `7937740c6`, so the orchestrator merges it before the broad run.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a round run by the changed proofer finds owlery#1044's untested wiring, and the share of `acted-on record` findings beside the 49% | `gaps.md` row 1 | the repository owner, at the re-measurement of #1922's benchmark |
| The suite over the whole tree, the repository-wide lint and the typecheck | `gaps.md` row 3 | the orchestrator, in the broad gate |
| The phase's cases on Linux and Windows | `gaps.md` row 2 | the pull request's CI |
| Whether the behaviour suite's proofer prompts, which still say "spec compliance first, then quality", change what the measured proofer does under the new definition | `evals/behaviour/proofer/*/prompt.md`, `frame/design.md` G11 | the owner, at the next run of the behaviour suite |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_review_axes.py tests/text/test_broad_gate_rule.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_docs_line_wrap.py tests/text/test_the_rules_have_one_owner.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/skills/test_rules.py -q`, in the clone at the target | 263 passed |
| `bin/test tests/behaviour/test_this_repository_passes_its_own_checks.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/text/test_a_language_section_of_writing_style_opens_alone.py -q` | 105 passed, 22 skipped |
| `bin/test tests/behaviour/test_chain_hooks_hardening.py -q` | 25 passed |
| `bin/agentic rules --check` | `all 208 check lines in 74 rule files hold`; one line named as not read, `skills/agent-contract/SKILL.md:329`, which this diff does not touch |
| `bin/agentic mutate skills/code-review/SKILL.md --tests "bin/test tests/text/test_review_axes.py -q -x -p no:xdist"` with six `--replace` pairs: the stage 1 finding that stands whatever the frame says, the handover rule's "a nit otherwise", the `gaps.md` row made a finding again, the round breaking a new unit's logic, a field a check reads put back in the round's read, and "only after stage 1" | 6 mutants, 6 red |
| `bin/agentic mutate agents/proofer.md` with the same tests and four pairs: the reader's wrong acts, the `## Not judged` row for an unreadable issue, the verifying round's nit, and the issue's bound on the frame's word | 4 mutants, 4 red |
| `bin/agentic mutate skills/code-review/orchestration.md` with the same tests and three pairs: the correction before the broad run, the handover nit sent to the framer, and the issue's number in the prompt | 3 mutants, 3 red |
| `python3 skills/code-review/scripts/chain_check.py --baseline 7937740c6 --root <the branch worktree> --worktree`, before the record | exit 0; the two copy notices finding 1 quotes, at `frame/design.md:99` and `:119` |
| `test_tmp_settle_copies.py`: inserts both `add` operations' `to` values, as read from `frame/design.md`, into the clone's `docs/running/the-agent-set.md` and `docs/forms/the-round-record.md`, asserting each anchor once, then runs `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist`; the clone restored with `git checkout -- docs` | `1 failed, 4 passed`: `test_no_pair_of_rule_documents_shares_a_run`, naming both pairs with `skills/code-review/SKILL.md` |
| `test_tmp_fixed_tos.py`: replaces the two `to` lines in the clone's `frame/design.md` with finding 1's fix, runs the chain check over the clone and then `test_tmp_settle_copies.py`; the clone restored | chain check exit 0 with no copy notice; the paste check `5 passed` |
