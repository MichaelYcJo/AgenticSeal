# Phase 1: 1796138982-the-definitions-trimmed-against-the-measured-run

## What this phase found

**The frame holds, except for row R3.** Each row's last cell was opened at
the coordinate it names before the cut. R1, R2 and R4 to R19 hold: the
rule each row's words stated stands where the row says, in the agent's
definition, in `skills/core/SKILL.md` or `skills/agent-contract/SKILL.md`,
or in `skills/code-review/SKILL.md`, which the proofer opens at step 1.
That was judged against the first `chosen` row of `frame/plan.md`
*Alternatives considered*.

**Departure: R3 was not cut.** The sentence of `agents/proofer.md` step 7
on the lines the check prints for the `File length` key stands as it stood.
`tests/text/test_review_axes.py#test_step_seven_sends_each_line_on_the_key_to_the_rules_that_weigh_it`
pins its two citations, and its docstring records why the step holds them:
step 7 tells the proofer to correct each refusal of its record and to
leave one standing, and the sentence keeps a refusal of the key from being
read as a second refusal of the record. G6 of `frame/design.md` does not
name this pin. The `chosen` row on the pins in `frame/plan.md`
*Alternatives considered* keeps such words and has the phase record name
the row and the case. Three frame sentences now state a cut HEAD does not
hold:

- `frame/design.md` `## Removes` row R3;
- `frame/design.md` *Scope* item 1, "loses the sentences and clauses of
  rows R1 to R10";
- *Scope* item 6, the answer to the row *Order of work*, the steps, which
  says the sentence of step 7 on the `File length` lines went (R3).

The framer folds them. The orchestrator's `pr.md` quotes *Scope* item 6.

**Departure: one cut the frame did not name.** *Scope* item 5's read of the
three definitions removed one more sentence. In `agents/inspector.md`
*Rules*, **Name the command before you run it, and show the check can
fail.** lost "Each claim's row names the command you re-ran". The
`Command` column of `## Claims re-run` in
`templates/records/sdd-inspection.md` states it, and the inspector opens
that template at step 5 and fills every row of its tables. The paragraph
keeps its sentence on a `seen red` shown failing where it says it failed.
The read met no other sentence that passes the first `chosen` row's test
and that no case holds on a recorded ground. It weighed three more:

- The framer's **Your mark goes at the foot of `frame/design.md`.** spells
  the line the design template ends with. It stays, because
  `tests/behaviour/test_waiver_decided_at_start.py#test_the_framer_leaves_a_mark_in_the_tree`
  holds it on S12's recorded ground: either end alone ships a mark nobody
  writes or a line nobody was told to fill in.
- The inspector's *Job* clause that the pull request opens with the body
  after the verdict states the orchestrator's act. It stays, as `gaps.md`
  `## Not done` says.
- The proofer's **A probe runs in the clone, and its files are edits.**
  points at rules 7 and 9. It stays, because it applies rule 9 to a probe
  file, which the contract does not say.

**Each case that pinned removed words was repointed in the commit that
removed them,** as the `chosen` row on the pins states:

- `tests/text/test_review_axes.py#test_the_proofer_reads_where_the_diff_put_each_subject_the_frame_placed`
  read R10's citation of `skills/code-review/SKILL.md` *The record* in the
  proofer's placement rule. It now holds the review skill's `kind:` bullet
  there: the bullet's opening words and its value `decision changed` for a
  ground that is a `chosen` row.
- `tests/text/test_the_rules_have_one_owner.py#test_the_framer_reads_each_assumption_and_reports_what_it_leaves`
  read R19's "outside a handover and a decision" in framer step 6. The
  fact left the case, because
  `test_the_guide_names_what_a_frame_decides_leaves_hands_over_and_stands_on`
  of the same file already holds it in the guide's table in *Job*. A
  second assertion there would cover nothing its group does not cover
  (`skills/implement/SKILL.md` *2. Implement test-first, and let each rule
  name its test*, **A new test starts from its group.**).
- `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py#test_the_inspector_carries_the_labels_its_claims_are_written_under`
  read `unverified` in the inspector's definition, which R16 removed. G6
  does not name this pin. Its docstring's ground is that the labels must
  reach the inspector some way other than the `verify` skill. That ground
  is met: `agent-contract` is preloaded, and
  `test_the_inspector_preloads_the_core_and_the_contract_and_nothing_else`
  holds that. So the words did not stay. The case now holds `executed`
  and `unverified` in `skills/agent-contract/SKILL.md` rule 4, and the
  citation "rule 4" in the definition. The decision was judged against
  the `chosen` row on the pins and against `skills/core/SKILL.md` *The rule
  a mechanism is kept against*.
- `tests/text/test_the_record_is_written_in_words.py` named
  `agents/proofer.md` *Never* among the texts that bar an emoji. R9 took
  that part of the bullet out. The comment now names
  `skills/code-review/SKILL.md` *The record* in its place.

**Seen red.** Each new assertion of a repointed case was shown failing
with `agentic mutate` against the text it pins, and each failing line was
read for that text:

- `bin/agentic mutate skills/code-review/SKILL.md` ran two mutants against
  the placement case. One broke the `kind:` bullet's opening words and one
  broke `` `decision changed`, where it is a `chosen` ``. The run printed
  `2 mutants, 2 red, 0 SURVIVED`.
- `bin/agentic mutate skills/agent-contract/SKILL.md` ran against the
  labels case three times. One mutant replaced both `` `unverified` `` of
  rule 4, and one replaced `` `executed` `` there. A third,
  `bin/agentic mutate agents/inspector.md --replace "rule 4 asks" "rule 5 asks"`,
  broke the citation. Each printed `red`. The failing lines read
  "contract rule 4 does not carry ``unverified``", "contract rule 4 does
  not carry ``executed``" and "the inspector's definition does not send
  its claims to contract rule 4".

No unit of the phase adds behaviour, since every change is prose in three
definitions and in four test files. No other `agentic mutate` run is owed.

**Wording the `left to the build` row of `frame/plan.md` *Alternatives
considered* left to the build.** Where a row took a clause out of a
sentence, the sentence that remains keeps its actor and its condition:

- R11: step 6 reads "It writes the values file under the clone's common
  git directory, and the plugin's `Stop` hook draws it." The last bullet
  of *Never* reads "Choose a `Broad gate` command, which is a person's to
  set, or draw a stamp."
- R12: step 2 names `<item>` and `<file>` and leaves `<base>` to *Job*.
- R7: the rule reads "Say in the record which facts you carried rather
  than re-established."
- R9: the bullet keeps only the real path or host.
- R15: the rule ends "and reads the parties again."
- R18: the paragraph reads "A write not named here is a write you do not
  make."
- R19: step 6 reads "How a dependency behaves is the build's, except
  where" and goes on as it stood.

**H1 and H2 hold** (executed). For each of the three definitions, its
`#` headings, the bold leads that open a line, and the numbered steps
under *Order of work* were compared at `cbebc186c` and in the built tree.
The command was `diff` over `grep -E '^(#+ |\*\*|[0-9]+\. )'` of each file,
with each line cut after its lead or its number. The `diff` exited 0 for
each file. The same `diff` of the proofer at `v0.44.0` against the built
tree exited 1, so the comparison can fail.
`git diff --name-only cbebc186c -- evals/behaviour` printed nothing.

**S1** (executed, at `e9922ad8c`, the phase's last build commit). The run
used `python3 .github/scripts/release_report.py --against v0.45.0 --at <v0.45.0's agents and skills> --root <the worktree>`.
The `agents/` and `skills/` trees of `v0.45.0` were extracted by
`git archive v0.45.0 agents skills`. The same command with `--root` set to
a `git archive cbebc186c` tree gave the middle column.

| Preload | `v0.45.0` | `cbebc186c` | `e9922ad8c` |
|---|---|---|---|
| `proofer` | 40,811 | 40,811 | 39,020 |
| `framer` | 48,200 | 48,200 | 47,628 |
| `inspector` | 40,266 | 41,380 | 40,548 |

The proofer's and the framer's preloads are smaller than at `v0.45.0`. The
inspector's is smaller than at `cbebc186c` and 282 bytes above `v0.45.0`.
Q2 of `frame/questions.md` holds that case, and its default (a) stands.

**The phase boundary set** (executed). The set is `tests/text` and
`tests/behaviour`, which hold the tree-wide files `CONTRIBUTING.md` *The
test layout* names. It adds each test file outside them that reads the
three definitions or the `agents/` directory:
`tests/evals/test_noninferiority.py`, `tests/github/test_release_report.py`,
`tests/skills/test_chain_check.py`, `tests/skills/test_rules.py`,
`tests/test_conftest.py`, `tests/skills/test_passages.py`,
`tests/skills/test_payload_meter.py`, `tests/skills/test_session_cost.py`
and `tests/skills/test_mutation_check.py`. They were run as one
`bin/test <files> -q`, the unit runner the *Verified by* cell names. The
run at the tree of `e9922ad8c` printed `2050 passed, 12 skipped`.
`uvx ruff check` and `uvx ruff format --check` over the four changed test
files exited 0. The eval harness, the cell's other suite, spawns an agent,
so the orchestrator takes its runs (`gaps.md` `## Not verified`).

The phase changed no keep file, and the frame has none.
