# Phase 2: 1796088913-a-round-reads-the-plans-promises

## What this phase found

**The frame holds against HEAD at `fd9d15e8` for this phase.** H1 and H6 stand in `lib/fields.py` as phase 1 built them, and the case of S6 imports `FINDING_KINDS` from there. The search under `frame/plan.md` *Phases* printed 11 lines at `fd9d15e8`, each a line *Scope* items 5, 6, 10, 11 and 15 or a `## Removes` row change or remove, as G6 says. The clause G9 names stands in `skills/implement/orchestration.md` *Under agentic*. The headings and stage names H5 keeps stand in `skills/code-review/SKILL.md`. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**Gap of the frame, filled: where an `acted-on record` finding in a `questions.md` row or a keep file goes.** *Scope* item 10 sends such a finding "to the party H2 names for that record", and H2 names who keeps each record, not where the orchestrator sends the finding. The build took this route, in `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*. A `questions.md` row goes to the party that opened it, or to the party the row names where the defect is in its answer. A keep file goes to the fix pass, with `gaps.md` and `changelog.md`, since the builder keeps it in step. The orchestrator and the framer read the result there. Judged against H2's keepers and `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The framer writes a decision's fold**, which sends a statement in a file the crafter writes to a fix pass.

**Choices taken from the three `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- The records H2 names stand as a bullet list inside the rule's paragraph in `agents/proofer.md`, each with its keeper, since each citing place cites the lead.
- What `skills/code-review/SKILL.md` adds stands as bold-led paragraphs under `## Two stages, in order`: **A promise is read four ways.**, **A handover and a fixed decision are held word for word.**, **A choice the frame leaves is judged as code.**, **A work item with no frame, or a frame with no such rows, is held to what it states.** and **What a round does not review.** How a finding takes its kind is a `kind:` bullet of *The record*. No heading was added.
- Where a finding of each kind goes is the paragraph opening **A round's findings go where their `kind:` line sends them, before the fix pass.**, placed in *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* before the paragraph on the fix pass's close blocks, since that section is where the orchestrator obtains the fix pass.

**Decision: the sentence of *Earlier rounds* that sets a regression's fix beside the frame stays.** It is the ground the orchestrator routes a regression on (`skills/code-review/orchestration.md` *A regression is routed by comparing the fix with the frame*), not a ground of a finding, so *Scope* item 7 does not reach it. Judged against *Scope* item 7.

**Decision: the refusal sentence of *The record* names the lines the reader requires.** The bullet on the finding block said the check refuses a block that "lacks a line it holds one of". With `kind:` among the lines the bullet lists, that sentence said a block with no `kind:` line is refused, which the `kind:` bullet and `lib/fields.py#FINDING_BLOCK` contradict. It now names `severity:` and `location:`, the two lines the reader counts as `ONE`. The read of the range found it, and `0fd513a8` holds the fix. Judged against `lib/fields.py#FINDING_BLOCK` and D2.

**The issue's sixth *Done when* item, read.** After `0fd513a8`, `agents/proofer.md` and `skills/code-review/SKILL.md` and `skills/code-review/orchestration.md` were read whole against *Scope* items 2 to 9, and `skills/code-review/gate-to-pull-request.md` and the docstrings of `skills/code-review/scripts/` were searched for the old read with `grep -n -i -E "round reads|state the present|record against|comparison axes|stage 1|finding block|severity:"` (read; the search is a sample under contract rule 12). No sentence of them contradicts another that this reader found. The sentences rewritten or removed for the item:

- `agents/proofer.md` step 3: it now says what each record is read for, a record a later step acts on by H2's rule, and a phase record, `gaps.md` `## Not done`, an earlier round's prose and a close block's `answer:` as claims and coordinates.
- `agents/proofer.md` step 7: the block's lines name `kind:`, its value taken as *The record* states.
- `agents/proofer.md` *The implementer's account is a claim*: it names the phase records, and a contradicted claim is a finding located where the code, a test or an acted-on record holds the defect, never in the claim's own sentence.
- `agents/proofer.md` *Rules*: the rule opening **Every round reads the work item's records that state the present, whole, against its target.** is removed, with its paragraph on the finding about the read's method, and H2's rule stands in its place.
- `agents/proofer.md` the verifying-round rule and the merge rule: each names the records a later step acts on where it named the work item's records, and the merge rule makes a stale sentence a finding where its reader would then do something wrong.
- `skills/code-review/SKILL.md` the description and `## Two stages, in order`: stage 1 holds the build to the policies, the frame's promises, handovers and fixed decisions, and the original; stage 2 is the defects the plan did not foresee.
- `skills/code-review/SKILL.md`: the paragraph saying the phase records and `gaps.md` arrive in the diff and stage 1 governs them is removed, and "So stage 1 reads the diff of each `gaps.md`" reads "So a round reads".
- `skills/code-review/SKILL.md` *Comparison axes*: the rows *Record against the code*, *Record against record*, *Record against another work item's frame* and *Figure against its text*, and the paragraph under the table on which records they walk, are removed. A paragraph says what reference a row reads and sends a record's read to H2's rule. The response-shape paragraph reads "the reference" where it read the design.
- `skills/code-review/SKILL.md` *The record*: the `should` bullet covers a sentence of a record a later step acts on; the block bullet lists `kind:` and names the lines the check requires; a `kind:` bullet states the six values and their precedence; the fenced-block bullet says a `frame gap` block holds no frame text.
- `skills/code-review/SKILL.md` **A paste-ready fix reaches every statement of the fact it repairs, or names where it stops.**: the statements a fix reaches are named, and a record no later step acts on is excluded. Both leads of H4 stand as they read.
- `skills/code-review/orchestration.md`: the routing paragraph by kind is added; the *Target* row of the verifying round cites H2's lead; the row *What the next round can catch* names a sentence of a record a later step acts on.

**Seen red.** Before `rule_cases.py` gained the grader, the two new cases of `tests/evals/test_rule_cases.py` failed with `KeyError: 'shape-kind'`, which is not the guard they name, so their red comes from the mutation runs below (executed). Each text case's red is its sentence removed or changed in a mutation run below (contract rule 15).

**Mutation, at `e10110f7` and then `1d81baeb`, one `agentic mutate` command each** (executed). Each failing case was read for the guard it names.

| Break | Verdict | Cases that failed |
|---|---|---|
| `evals/scripts/rule_cases.py`: the six-value alternation of `KIND_SHAPE` replaced by `[^\n]*` | red | the refusal case, at `kind: frame-gap` |
| the same file: the `kind:` exclusion removed from `OTHER_LINES` | red | the refusal case, at two `kind:` lines |
| the same file: the fence exclusion removed from `OTHER_LINES` | survived | none. The outside-the-block variant then had no fence below the prose line, so no pattern could read past the block. It now puts a fenced block below the line, in `1d81baeb` |
| the same break, against `1d81baeb` | red | the refusal case, at the outside-the-block variant |
| the same file: the `kind:` line's portion of `KIND_SHAPE` replaced by the closing fence | red | the accepting case and the refusal case, at the block with no `kind:` line |
| `agents/proofer.md`: *Operational impact* removed from the rule's list | red | `test_the_proofer_names_each_record_a_later_step_acts_on_and_its_keeper` |
| `agents/proofer.md`: the lead's "them" changed to "it" | red | `test_the_proofer_keeps_its_rule_on_the_records_a_round_reads`; run over `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, the two cited-section cases too |
| `skills/code-review/SKILL.md`: `decision changed` misspelt in the `kind:` bullet | red | `test_the_review_skill_names_the_six_kinds_as_the_reader_spells_them` |
| `skills/code-review/SKILL.md`: "that the test can fail" removed | survived | none. A later sentence, "Whether the test can fail", held the case's phrase. The case pins "that the test can fail" since `1d81baeb` |
| the same break, against `1d81baeb` | red | `test_the_review_skill_reads_a_promise_four_ways` |
| `skills/code-review/SKILL.md`: "a field a check reads" changed in **What a round does not review.** | red | `test_the_review_skill_says_once_what_a_round_does_not_review` |
| `skills/code-review/orchestration.md`: "and never to a fix pass" removed | red | `test_a_frame_gap_goes_to_the_framer_and_never_to_a_fix_pass` |
| `skills/verify/orchestration.md`: "named `no kind`" removed | red | `test_the_kind_row_counts_each_value_and_the_blocks_with_none` |

**The phase-boundary set, at `0fd513a8`** (executed). The changed test files' neighbours and the test files that read a changed path or a module that imports the reader: `tests/github/test_release_mark.py`, `tests/github/test_release_report.py`, `tests/hooks/test_ask_under_automation.py`, `tests/lib/test_closing.py`, `tests/lib/test_config.py`, `tests/lib/test_core.py`, `tests/lib/test_gitcmd.py`, `tests/skills/test_agentic.py`, `tests/skills/test_broad_gate.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_pact_check.py`, `tests/skills/test_passages.py`, `tests/skills/test_pr_body.py`, `tests/skills/test_pr_merge.py`, `tests/skills/test_pr_wait.py`, `tests/skills/test_rule_changes.py`, `tests/skills/test_rules.py`, `tests/skills/test_session_cost.py`, `tests/skills/test_settle.py` and `tests/test_censuses.py`. One `bin/test ... -q` run of them passed 2373 cases and skipped 1. The list came from `git grep -l` on the changed paths' names under `tests/`, which over-includes files that name a path only in a fixture. Every file belongs to the one suite `bin/test` runs, which the *Verified by* cell names.

**The tree-wide files**, `bin/test tests/text tests/behaviour tests/evals -q` at `0fd513a8` (executed): 1137 passed, 11 skipped. Its one warning names `skills/code-review/SKILL.md:345`, "contract rules 12 and 19", which stood at line 262 at `fd9d15e8`. `uvx ruff check` and `uvx ruff format --check` on `evals/scripts/rule_cases.py` and the four changed test files passed (executed).

**The search under the Phases table**, run from the top level at `0fd513a8`, printed no line and exited 1 (executed). At `fd9d15e8` it printed 11, so it can fail.

**Notices `chain_check.py --worktree` prints at `frame/design.md`, for the framer.** The run at `0fd513a8` prints three, each on a `to` of `## Rule changes` (executed). Line 105, the first item's `to`, repeats the H2 lead's passage that `agents/proofer.md` keeps, and the citation passage `docs/forms/the-round-record.md` keeps. Line 128, the third item's `to`, repeats a passage `docs/running/the-agent-set.md` keeps. Each `to` is the framer's, and *Scope* puts no frame file in the build's writes. A `to` cites the lead it now restates once the rule stands in `agents/proofer.md`.

**The eval run of *Phases* row 2 is not taken here.** It spawns agents, and the cell gives it to the orchestrator. Its row of `gaps.md` `## Not verified` names the orchestrator.
