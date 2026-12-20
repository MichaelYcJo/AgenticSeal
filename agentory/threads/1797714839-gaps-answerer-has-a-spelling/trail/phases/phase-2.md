# Phase 2: 1797714839-gaps-answerer-has-a-spelling

## What this phase found

**The frame holds, as its two correction rows correct it.** Each place
*Scope* items 6 to 9 name stood at `cbbac2442` with the sentence the item
rewrites, and each row of `## Removes` named a sentence or a pin that stood
there. Judged against `frame/design.md` *Scope* and `## Removes`.

**Places changed beyond *Scope* items 6 to 9** (the `left to the build` row
on further places, for the proofer). The search was
`grep -rn -i 'who must answer\|broad run.s row\|checks row\|open row'` and
`grep -rn 'gaps\.md\|Not verified'` over `skills`, `agents`, `templates`,
`docs` (its `experiments/` left out), `CONTRIBUTING.md`, `hooks`, `bin` and
`lib`. Two places beyond the items tell a party what to write in the cell or
how to read an open row, and both changed:

- `skills/code-review/orchestration.md` *Orchestrator: the pull request
  opens once the work item is cleared*: the row a dispatched run leaves open
  for a platform the orchestrator's machine lacks too now says its cell opens
  `a person, Q<n>`.
- `skills/code-review/SKILL.md` *The record*, the bullet on a nit: a
  `gaps.md` row whose opening, act or party differs from the plan's cell,
  in step with the rewritten *A promise is read four ways*.

Every other line the search printed cites the memo, its heading or how a row
closes, or reads every open row alike, as the settle's texts and
`lib/gaps.py` do, and holds as it stands. `skills/implement/framing.md`
says the builder writes a later act's row from the phase's cell, and leaves
the cell's words to the builder's texts. The search is a sample, as
`frame/design.md` G9 says of its own: a sentence that states how the cell is
written in words none of these patterns hold is not reached.

**A gap of the frame, filled.** *Scope* item 8 has the round read a
promise's row by its opening, and says nothing of a row whose opening
differs from the plan's cell. The rewritten paragraph makes such a row a
nit, as the paragraph already made a row whose act or party differs: the
difference stands in the work item's records alone, which is what *The
record* calls a nit, and the inspector withholds on a row spelt as a kind
it is not. Read by the proofer at the next round. Judged against
`skills/code-review/SKILL.md` *The record*.

**Existing cases changed** (the `left to the build` row on existing cases,
for the proofer).

- `tests/behaviour/test_the_inspector_inspects.py#test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading`:
  the pin "the orchestrator named alone among them" went, as `## Removes`
  names. Its pin "except the broad run's row" in
  `skills/code-review/gate-to-pull-request.md` went with the sentence
  *Scope* item 7 rewrites. That pin held that the broad run's row is not a
  row the orchestrator closes before the preflight. The same case now pins
  "and no row of another opening is, the broad run's row" and "the broad
  run's row stays open through the inspection", and the case of S13 in
  `tests/text/test_the_memo_form_gives_the_answerer_openings.py` pins that
  the sentence names `before the preflight`, `the broad run` and the checks
  opening.
- `tests/behaviour/test_the_inspector_inspects.py#test_an_open_row_giving_a_run_to_the_pull_requests_checks_has_one_reading`:
  the pin "A row that names a person for whom no such row of" went, as
  `## Removes` names. The cases of S3 in `tests/skills/test_gate_records.py`
  hold the behaviour: the mutation run below breaks each of their refusals.

The pins of `tests/text/test_a_moved_rule_leaves_its_definition.py` on
step 7 and on the fix pass, and of `tests/text/test_review_axes.py` on *A
promise is read four ways*, hold unchanged against the rewritten texts.

**The cases of S13.** `tests/behaviour/test_the_inspector_inspects.py`
gains `test_step_4_reads_an_open_row_under_the_kind_its_cell_spells`, which
reads each opening as `lib/answerer.py#OPENINGS` spells it, the form's home,
the facts the arm reads and the absence of the three removed passages.
`tests/text/test_the_memo_form_gives_the_answerer_openings.py` gains
`test_each_partys_text_names_the_openings_it_writes_or_reads`, one case per
passage of *Scope* items 6 to 8. That file holds the form's text against
the module's values already, and `CONTRIBUTING.md` *The test layout* places
a case reading several tracked texts in a file with no `TARGET`.

**Cases seen red.** The case of S13 for the parties' texts was seen red
against the texts as `cbbac2442` holds them. `<root>` is the repository.

```
bin/agentic red --from cbbac2442 --tests "bin/test tests/text/test_the_memo_form_gives_the_answerer_openings.py -q -p no:xdist -k test_each_partys_text_names_the_openings_it_writes_or_reads" agents/crafter.md skills/implement/fix-pass.md skills/implement/before-the-preflight.md skills/code-review/gate-to-pull-request.md skills/code-review/SKILL.md
agentic red: red (exit 1 with the paths as cbbac2442 holds them, exit 0 at HEAD ae838fea4; 0 of 5 paths did not stand at cbbac2442, and 0 files of HEAD's were taken out; 3.0s)
```

The six passages each failed there. The case of S13 for step 4 and the
changed broad run case were seen red against step 4 and the sentence of
`skills/code-review/gate-to-pull-request.md` as `cbbac2442` holds them.

```
bin/agentic red --from cbbac2442 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k 'test_step_4_reads_an_open_row_under_the_kind_its_cell_spells or test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading'" agents/inspector.md skills/code-review/gate-to-pull-request.md
agentic red: red (exit 1 with the paths as cbbac2442 holds them, exit 0 at HEAD ae838fea4; 0 of 2 paths did not stand at cbbac2442, and 0 files of HEAD's were taken out; 1.3s)
```

The absence asserts of the step 4 case were seen red with only the guard
each names broken: the run put back each removed passage, and broke three
of the sentences the case pins, one mutant each. Each mutant's failing line
names its own guard: "step 4 still says" for the three passages, "step 4
no longer says" for the three sentences. `<scratch>` is the crafter's
scratch directory.

```
bin/agentic mutate agents/inspector.md --replace "and its opening gives it to the orchestrator's broad run, as" "and its opening gives it to the orchestrator's broad run, in any words, the orchestrator named alone among them, as" --replace "reading \`a person\`: a run on a" "reading \`a person\`. A row that names a person for whom no such row of frame/questions.md stands is a reason: a run on a" --replace "Its opening gives that run to the checks of the work item's own pull" "Its opening, in any words, \`agentic pr-wait\` among them, gives that run to the checks of the work item's own pull" --replace "is a \`withheld\` reason naming the row and the kind. The first is spelt" "is read. The first is spelt" --replace "opening of the form, whether it stands open spelt \`before the" "opening of the form, whether it stands open \`before the" --replace "that pull request's event, which you read in the file at \`<path>\`, and" "that pull request's event, which you read in the workflow files, and" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist -k test_step_4_reads_an_open_row_under_the_kind_its_cell_spells" --out "<scratch>/mutants-inspector"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (2.6s)
```

**Mutation claims on the seams.** The change removes two pins, so the
behaviour each held is a seam. The run over
`skills/verify/scripts/gate_records.py` broke the refusals of a person's
row in `Coordinates`: no `frame/questions.md`, no row `Q<n>`, and a row
whose `Who can answer` cell is not `a person`. The cases of
`tests/skills/test_gate_records.py` that fail are the case opening
"test_refuses_each_person_row_whose_question_does_not_resolve", the case
opening "test_refuses_the_row_of_a0eced7d", and the case opening
"test_refuses_the_row_of_ad3300bd".

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace "            return NO_QUESTIONS.format(questions=rel)" "            return None" --replace "        if not rows:
            return NO_QUESTION" "        if False:
            return NO_QUESTION" --replace "if who != self.r.quotes.PERSON:" "if False:" --tests "bin/test tests/skills/test_gate_records.py -x -q -p no:xdist" --out "<scratch>/mutants-gate-records"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (4.5s)
```

The run over `lib/answerer.py#BROAD_RUN` respelt the broad run's opening.
It failed the S6 cases of `tests/lib/test_answerer.py` and
`tests/skills/test_gate_records.py`, the case of S13 for step 4, and the
cases of S12 and S13 in
`tests/text/test_the_memo_form_gives_the_answerer_openings.py`. A run of
one mutant prints its verdict first and the cases' output after it.

```
bin/agentic mutate lib/answerer.py --replace 'BROAD_RUN = "the broad run"' 'BROAD_RUN = "the broad gate"' --tests "bin/test tests/lib/test_answerer.py tests/skills/test_gate_records.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_memo_form_gives_the_answerer_openings.py -q -p no:xdist" --out "<scratch>/mutants-answerer"
12 failed, 165 passed in 2.23s
```

**The suites.** The commands of the *Verified by* cell of phase 2, at
`ae838fea4`:

```
bin/test tests/text tests/behaviour tests/evals -q
1 failed, 2434 passed, 24 skipped, 1 warning in 20.90s
```

The one failure is
`tests/text/test_a_cited_commit_outlives_the_squash.py::test_every_cited_commit_outlives_the_squash`.
It prints `frame/plan.md:136 cites 389016641`: the line cites that commit
with a path, and the case found no `main` or release ref of this checkout
that holds it. That line is the first
correction row of *Judgments of the run*, which
`git blame -L 136,136 --porcelain` gives to `cbbac2442`. No part of this
phase's diff touches it. The crafter does not write that row, so this phase
leaves it as it stands.

```
bin/test tests/skills/test_gate_records.py -q
77 passed in 1.82s
```

The `Fast checks` key's command exited 0 at `ae838fea4`.

```
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 231 check lines in 83 rule files hold.
```

**The records arm on the branch** (*Scope* item 11), with this record,
`gaps.md` and the Status cell in the working tree. `<root>` is the
repository.

```
python3 skills/verify/scripts/gate_records.py --base origin/release/next --root <root>
agentory/threads/1797714839-gaps-answerer-has-a-spelling: read, and nothing refused
```
