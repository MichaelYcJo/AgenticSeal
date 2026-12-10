# Review round 2: 1796889181-proofer-reads-the-issue-and-code-first

```iadd
target: 4d0c82861, fixes 78f1a1f4c..4d0c82861
```

This is a verifying round over `78f1a1f4c..4d0c82861`. The range holds four commits: `a2ab17e41` records round 1, the framer's fold `bc2d661e1` changes `frame/design.md` and `frame/plan.md`, the crafter's fix `1bd89ec92` changes `agents/proofer.md`, `skills/code-review/SKILL.md`, `tests/text/test_review_axes.py` and `changelog.md`, and `4d0c82861` appends the close blocks. `git rev-list --merges 78f1a1f4c..4d0c82861` lists no commit, so the range holds no merge of the base. The round ran under the installed release's proofer definition (`frame/design.md` G12), as round 1 did, and read the branch's texts for what a proofer under them would do. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md`, each whole at the target. Then it read the fix diff and the code it calls. The repository declares no `agentory/parity.json` and no `File length` key. The changed cases read files and run nothing, so they drive no window and no process they do not own.

Carried from round 1 and not re-established: its read of issue #1924 (Asked 1 to 3 and the owner's comment), G6 and G12, and its confirmations of H1, H2, H3, *Scope* item 9 and the `## Removes` rows, none of which the range touches. Re-derived: each close, by re-running round 1's `evidence: executed` lines and its probe, and the verdict on every unit the fix diff adds or changes.

**What the fix diff does, against the frame as folded.** *Scope* item 4 and S7: stage 2 (`skills/code-review/SKILL.md:73-79`), the handover rule (`:108-112`) and the nit bullet of *The record* (`:436-439`) each keep logic placed outside its subject's module a finding, and each cites `agents/proofer.md` *A round reads where the diff put each subject the frame placed*. That rule's text is unchanged (`git diff 7937740c6..4d0c82861 -- agents/proofer.md`, executed). *Scope* items 1 and 5, H4 and S12: step 3 of `agents/proofer.md` (`:33-36`) excepts the list of the original's output surface where `agentory/parity.json` is declared. Step 5 (`:50-55`) opens that list at each item and no other part of `frame/design.md` before step 6. The opening of *Two stages, in order* (`skills/code-review/SKILL.md:33-40`) names the same exception with its grounds. The nit bullet (`:440-443`) keeps an item that the list lacks a finding located in `frame/design.md`. `skills/legacy-parity/SKILL.md` is unchanged (`git diff --stat 7937740c6..4d0c82861 -- skills/legacy-parity`, executed, printed nothing), as H4 and *Scope*, *Out*, state.

**The implementer's account, checked against the code.**

- Claimed in round-1#1's `answer:`: each folded `to` passes the paste check when applied alone. Found: this round applied all six operations of `## Rule changes` together, as the settle would, and the paste check passed (*Probes*, `test_tmp_settle_all.py`). The chain check printed no copy notice at `frame/design.md:100` or `:120`.
- Claimed in round-1#2's `answer:`: five mutants, all red. Found: this round's mutant that turns stage 2's exception into a nit is red. Two other mutants survive. One turns the handover rule's "or where it puts" into "and not where it puts". The other turns the nit bullet's "which stays a finding by" into "which is a nit by". In both texts the case pins the citation of the placement rule and not the verdict beside it. No finding is opened on this. An edit that takes the exception out takes the citation with it, and that edit is red. A sentence that keeps the citation while flipping the verdict cites a rule that says the opposite of the sentence itself. That is a tested result, never a safe one.
- Claimed in round-1#3's `answer:`: eight mutants, all red, and the order now holds in a migration. Found: the mutant that takes `where agentory/parity.json is declared` out of step 3 is red. The mutant that turns step 5's "and no other part of that file" into "and the rest of that file" survives. Step 3 still bounds that read, so no finding is opened on the surviving mutant. The order holds. The second part of the finding, whether a records-only difference from the original is a nit, does not hold in the proofer's own rule. That is finding 1.
- The orchestrator's prompt says `trail/phases/phase-1.md:7` is made incomplete by HEAD. Found: the sentence says step 3 reads the issue and `routing.md`, which step 3 still does. It omits the migration list. A phase record's account of the build is not among the records a later step acts on, and no reader acts on the omission, so no finding is opened.

**The records a later step acts on, at the target.** *Scope* items 1, 4 and 5, S1, S7, S12, H4, the three new `chosen` and `rejected` rows of `frame/plan.md` *Alternatives considered*, the *Phases* row's `Delivers` cell, `gaps.md` row 1 and `changelog.md` were read against the target. `gaps.md` row 1 names the range of cases from `test_a_round_reads_the_issue_and_the_code_before_the_records` to `test_a_verifying_round_reads_the_record_before_first`, and the new S12 case stands inside that range at `tests/text/test_review_axes.py:1028`. No sentence of them is contradicted by the target, except where finding 1 shows that the definition does not carry the S12 decision.

## Findings

### 1. `agents/proofer.md` still makes every records-only difference other than an acted-on sentence a nit, so in a migration an item missing from the design's list is a nit by the definition and a finding by the skill

```iadd
severity: should
kind: decision changed
location: `agents/proofer.md:172-174`, `tests/text/test_review_axes.py:1028-1064`
evidence: read `agents/proofer.md:165-178`, `agents/proofer.md:194-196`, `skills/code-review/SKILL.md:430-443`, `skills/legacy-parity/SKILL.md:111-115`, `skills/legacy-parity/SKILL.md:148-158`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/plan.md:34`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:52`, `agentory/threads/1796889181-proofer-reads-the-issue-and-code-first/frame/design.md:84`; executed `git grep -n -i -E "records alone|records' alone" 4d0c82861 -- agents skills templates docs README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'`; executed the probe of the fix below in the clone (*Probes*)
reopens: round-1#3
```

Why the close does not hold: round-1#3 named two problems. The second was that a difference from the original that stands in `frame/design.md` alone would be a nit under the new texts, while `skills/legacy-parity/SKILL.md` makes it a finding. The fold answered that it stays a finding. The `chosen` row at `frame/plan.md:34` says "a difference from the original keeps the verdict and the location `skills/legacy-parity/SKILL.md` gives it". S12 (`frame/design.md:84`) says it is "a finding located in `frame/design.md` ... and no nit". The fix `1bd89ec92` wrote that into the nit bullet of `skills/code-review/SKILL.md:440-443`. It left the proofer's own statement of the class standing. `agents/proofer.md:172-174` says: "Any other difference that stands in the records alone is a nit and no finding". That sentence was written by the build in `3016043af`, and the fix did not touch it.

Why it matters: in a migration, the framer lists each item the original sends in `frame/design.md` *Grounding*. Suppose the port sends an item and the list lacks it. That difference stands in `frame/design.md` alone. *Grounding* is not among the records the proofer's rule lists. A missing list item is also not a sentence that the target contradicts. So by `agents/proofer.md:172-174` the item is a nit. By the skill's bullet and by `skills/legacy-parity/SKILL.md:111-115` ("it is a finding on the frame, located in `frame/design.md`"), it is a finding. A proofer in a migration repository therefore reads two answers to one case. If it follows its definition, it writes a row of `## Nits`. The orchestrator then corrects the list in a commit that no round reads. The item gets no verdict in the round record. No fix pass pins the original's behaviour with a test, which `skills/legacy-parity/SKILL.md` *The original's coordinates* asks the builder to do for each behaviour a comparison settled. That is the outcome the `chosen` row was written to prevent.

The search above is a sample under contract rules 12 and 19, since a statement in other words escapes it. In the shipped texts it printed two places that state the nit class. The first is `agents/proofer.md:173`, the sentence above. The second is `skills/code-review/SKILL.md:430`, which already carries the exception. `skills/code-review/orchestration.md:114` defines a nit by citing *The record* and needs nothing. `agents/proofer.md:196`, the verifying round's "write a difference the fixes left in the records alone as a nit", reads in the vocabulary of `:173`. It is S10's own wording, and the case `test_a_verifying_round_reads_the_record_before_first` pins "as a nit" in it. The fix at `:173` reaches it, so it stays as it is. The other places the search printed (`README.md:330`, `agents/inspector.md:159`, `docs/checks/the-pull-request-check.md:71`, `docs/running/the-agent-set.md:283`, `skills/core/SKILL.md:110`, `skills/code-review/gate-to-pull-request.md:230`) speak of a fix or a quote that touches the records alone, which is not the nit class. `changelog.md:5` and the frame already state the exception. A probe in the clone applied the two edits below. The new assertion failed before the sentence was added (`1 failed`). With the sentence added, `tests/text/test_review_axes.py`, `tests/behaviour/test_docs_line_wrap.py`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` gave `184 passed`.

```markdown
<!-- agents/proofer.md:173-174, *A round reads the records a later step acts on, for what their reader will do with them* -->
difference that stands in the records alone is a nit and no finding: a
row of `## Nits`, as `skills/code-review/SKILL.md` *The record* gives it,
which keeps a difference from the original in a migration a finding.
```

```python
# tests/text/test_review_axes.py, test_a_migration_opens_the_original_list_in_stage_one,
# after the loop over the nit bullet's facts.
    assert "a difference from the original in a migration a finding" in led(
        PROOFER, RECORDS_LEAD
    ), f"{PROOFER} *{RECORDS_LEAD}* makes a difference from the original a nit"
```

The case's docstring gains one clause after "with the verdict `skills/legacy-parity/SKILL.md` *Parity review* gives it": "and the proofer's rule on the records a later step acts on says the same".

```iadd
verdict: fixed 83a620611
answer: Applied the finding's fix as written, after reading it against `frame/design.md` *Scope* item 5, S12 and the `chosen` row at `frame/plan.md:34`: the proofer's rule opening **A round reads the records a later step acts on** now ends its nit sentence "which keeps a difference from the original in a migration a finding" (`agents/proofer.md:173-175`), and `test_a_migration_opens_the_original_list_in_stage_one` gained the finding's assertion and the docstring clause. The assertion was seen red before the sentence, failing at "agents/proofer.md *A round reads the records a later step acts on, for what their reader will do with them.* makes a difference from the original a nit" (`1 failed, 34 passed`). `bin/agentic mutate agents/proofer.md` with `--tests "bin/test tests/text/test_review_axes.py -q -x -p no:xdist"` and two pairs, the new clause cut and "keeps ... a finding" turned into "makes ... a nit": 2 mutants, 2 red, none survived. The finding's search, run again at `83a620611` over the same paths, prints the nit class at `agents/proofer.md:173`, now carrying the exception, and `skills/code-review/SKILL.md:430`, which carries it; `agents/proofer.md:197`, the verifying round's sentence in the vocabulary of `:173`, stands as the finding says; `skills/code-review/orchestration.md:114` cites *The record*; `README.md:330`, `agents/inspector.md:159`, `docs/checks/the-pull-request-check.md:71`, `docs/running/the-agent-set.md:283`, `skills/core/SKILL.md:110`, `skills/code-review/gate-to-pull-request.md:230` and `:119` of the orchestration file speak of a fix or a commit that touches the records alone, and `skills/implement/scripts/agentic.py:167` and `skills/verify/scripts/gate_compare.py:69` speak of a command and a comparison over the records, none of them the nit class. `changelog.md:5` already states the exception, so the fragment is unchanged. The narrow set, `bin/test` over the 39 test files that name `agents/proofer.md` or `skills/code-review/SKILL.md` and `tests/behaviour/test_this_repository_passes_its_own_checks.py`, gave `1598 passed, 22 skipped`; `bin/agentic rules --check` printed `all 208 check lines in 74 rule files hold`; `uvx ruff check` and `uvx ruff format --check` passed on the test module.
location: `agents/proofer.md:173-175`, `tests/text/test_review_axes.py:1028-1068`
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: both `add` operations of `frame/design.md` `## Rule changes` (`:100`, `:120`) keep their lead and their measurement, and cite `skills/code-review/SKILL.md` for the method and the form. Run before this record, `python3 skills/code-review/scripts/chain_check.py --baseline 7937740c6 --root <the branch worktree> --worktree` printed no copy notice (executed). `test_tmp_settle_all.py` applied all six operations of the section together to the clone's policy root, and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` gave `5 passed` (executed). The close applied the two `to` values one at a time; this round's run applied them together, as round 1's probe did.

```iadd
confirms: round-1#2
```
What holds: stage 2, the handover rule and the nit bullet of `skills/code-review/SKILL.md` (`:73-79`, `:108-112`, `:436-439`) each keep logic placed outside its subject's module a finding, and each cites the placement rule of `agents/proofer.md`, whose text stands. `changelog.md:5` carries the same exception. Round 1's search, re-run at the target, printed in the shipped texts only `skills/code-review/SKILL.md:68`, `:104` and `:112` and the case's pins. Each of those places is now followed or accompanied by the exception (executed). `test_a_departure_from_the_frame_is_a_finding_only_where_it_changes_behaviour` is red on the mutant that turns stage 2's exception into a nit (executed). The two surviving mutants are named under the implementer's account above.

What matched: H4 and *Scope*, *Out*. The fix diff edits neither `skills/legacy-parity/SKILL.md` nor the text of the proofer's placement rule (executed, `git diff --stat 7937740c6..4d0c82861 -- skills/legacy-parity skills/implement agents/framer.md agents/inspector.md evals` printed nothing).

What matched: S1's case as changed. It now finds stage 2's step by `frame/plan.md` and allows an earlier step to name `frame/design.md` only inside the migration list. A mutant that adds `frame/design.md` to step 4 is red, and so is a mutant that removes it from step 6 (executed, *Probes*).

What matched: S12's case. It pins the list in steps 3 and 5, `agentory/parity.json` in step 3, the exception in the skill's opening, and the migration sentence of the nit bullet. The mutants that remove `where agentory/parity.json is declared` from step 3 and that turn the bullet's "is no nit" into "is a nit" are each red (executed).

What matched: the narrow modules that read the texts the fix changed pass at the target: `394 passed, 22 skipped` (executed). `bin/agentic rules --check` printed `all 208 check lines in 74 rule files hold` (executed).

After finding 1 is closed, a verifying round reads its fix. After that round, the orchestrator's runs on the real path come due, and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives. The inspector is spawned after them. The release branch has moved since `7937740c6`, so the orchestrator merges it before the broad run.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a round run by the changed proofer finds owlery#1044's untested wiring, and the share of `acted-on record` findings beside the 49% | `gaps.md` row 1 | the repository owner, at the re-measurement of #1922's benchmark |
| The suite over the whole tree, the repository-wide lint and the typecheck: this round ran only the narrow modules under *Probes*, so the `unverified` label in `gaps.md` row 3 is honest | `gaps.md` row 3 | the orchestrator, in the broad gate |
| The phase's cases on Linux and Windows | `gaps.md` row 2 | the pull request's CI |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_review_axes.py tests/text/test_broad_gate_rule.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_docs_line_wrap.py tests/text/test_the_rules_have_one_owner.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/skills/test_rules.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/text/test_a_language_section_of_writing_style_opens_alone.py tests/behaviour/test_this_repository_passes_its_own_checks.py tests/behaviour/test_chain_hooks_hardening.py -q`, in the clone at the target | 394 passed, 22 skipped |
| `python3 skills/code-review/scripts/chain_check.py --baseline 7937740c6 --root <the branch worktree> --worktree`, before the record | exit 0; no copy notice and no pin notice; it names the verifying round owed for round-1#2 and round-1#3, and the absent `trail/gate.md` and `inspection.md` |
| `bin/agentic rules --check` | `all 208 check lines in 74 rule files hold`; one line named as not read, `skills/agent-contract/SKILL.md:329`, which the range does not touch |
| `test_tmp_settle_all.py`: applies every operation of `frame/design.md` `## Rule changes`, the two `add` operations under their section headings and the four `change` operations by their `from` with whitespace folded, each anchor asserted once, to the clone's `docs/`, then runs `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist`, then restores `docs/` with `git checkout` | six operations applied; `5 passed`; the clone's status clean |
| `bin/agentic mutate skills/code-review/SKILL.md --tests "bin/test tests/text/test_review_axes.py -q -x -p no:xdist"` with five pairs: stage 2's "stays a finding whatever behaviour it changes" to "is a nit", the nit bullet's "which stays a finding by" to "which is a nit by", the handover rule's "or where it puts" to "and not where it puts", "in a migration is no nit" to "is a nit", and "lacks stays a finding located in" to "lacks is a nit located in" | 2 red (the first and the fourth), 3 survived |
| `bin/agentic mutate agents/proofer.md` with the same tests and two pairs: step 5's "and no other part of that file" to "and the rest of that file", and step 3's "that step 5 opens where `agentory/parity.json` is declared." to "that step 5 opens." | 1 red (the second), 1 survived |
| `bin/agentic mutate agents/proofer.md` with the same tests and two pairs: step 4 given `frame/design.md`, and `frame/design.md` taken out of step 6 | 2 red |
| Finding 1's fix in the clone: the assertion added to `test_a_migration_opens_the_original_list_in_stage_one`, run with `-k migration` before the sentence, then the sentence added at `agents/proofer.md:174` and `bin/test tests/text/test_review_axes.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist`; restored with `git checkout -- agents tests` | `1 failed` before the sentence; `184 passed` with it; the clone's status clean |
