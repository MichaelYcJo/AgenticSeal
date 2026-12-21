# Phase 2: 1797823018-the-inspector-judges-the-change

## What this phase found

**The frame held for this phase, with the statements below that the build shows
incomplete or wrong.** Each of items 1 to 5 is named for the orchestrator to
rewrite in place. None changes what the phase built.

1. `frame/design.md` *Scope* item 2 says step 2 reads "the rows of
   `routing.md` step 5 reads". Step 5 reads the `Review` row alone, and the
   route's note (*Scope* item 4, A19) reads the `Review` and `Implementation`
   rows against the diff. Step 2 reads the rows of `routing.md`, so the note
   names a record the inspector opened. Judged against A5 and A19.
2. `frame/design.md` *Scope* item 12 and `frame/plan.md` *Phases* row 2 name the
   test files this phase changes. The files the build changed beyond them are
   `tests/evals/test_rule_cases.py`, which `frame/plan.md` row 2 names in
   *Verified by* and *Scope* item 12 does not, and
   `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`,
   which *Scope* item 12 names. The first holds the case on the eval
   `record-sentence`, whose grader said `inspection.md` names the sentence
   nowhere, which a row of `## Notes` may now do (H1, H2). The generated
   grader `evals/behaviour/inspector/rule-inspector-record-sentence/graders/truth-record-sentence.md`
   follows from `evals/scripts/rule_cases.py` and now reads the verdict line
   alone. *Scope* item 10 names the comment of `evals/scripts/rule_cases.py`
   and not the grader or the case; G10's searches look for the grounds'
   words, which the grader did not carry. The docstring of
   `tests/skills/test_chain_check.py` that *Scope* item 12 names cites step 4
   for the read of a path outside the records, which step 4 still does, so it
   is unchanged.
3. G10's searches left texts that state what the inspector reads or
   judges: `agents/crafter.md` *Job*, on a drawing repaired after the
   inspector's `withheld` verdict, and *Order of work* step 7, on the reader
   of a `before the preflight` row, the second named in *Scope* item 10 and
   the first not; `skills/code-review/orchestration.md`, on the repair of the
   drawing; `docs/layout/the-record-layout.md`, on which records the
   inspector reads; `docs/running/what-a-script-gates.md`, on the last cell of
   the row of `agentic close-row`; `skills/implement/SKILL.md`, on the reader
   of a row's kind and of a phase with no record; and
   `skills/implement/fix-pass.md`, `skills/implement/before-the-preflight.md`
   and `skills/code-review/gate-to-pull-request.md`, on the clause that the
   inspector reads step 4's rows. Each is rewritten here, each by contract
   rule 19 and `frame/plan.md` *Alternatives considered* L2, and each is read
   by the rounds against H1.
4. A30 is a `chosen` row with no *Scope* item that places it. The build wrote it as
   the paragraph opening **A note of `inspection.md` opens no repair before the
   pull request** in `skills/code-review/gate-to-pull-request.md`, after the
   paragraph that takes a verdict other than `cleared`, and pins it with
   `TestANote` in `tests/behaviour/test_the_inspector_inspects.py`. The
   paragraph says nothing of which note the orchestrator repairs beyond A30's
   own test, that a reader outside the run would act on the record wrongly.
5. `frame/design.md` *Scope* item 4 says a records-only fix that does not do
   what its finding asked is a note except in `changelog.md`. The build keeps
   the diff command over the whole work item's directory and narrows the
   listing of other statements of a changed fact, `git grep`, to
   `changelog.md`, since a note is no search for a record the inspector did
   not open. The re-run rule's second command is unchanged and its sentences
   are read in `changelog.md` alone, as *Scope* item 5 says.

**Choices taken from `left to the build` row L1: the wording of each text
*Scope* names.** The rule of H1 is written in *Rules* as four grounds
numbered (a) to (d), and each reason a step gives cites its ground by that
letter, so the rule has one home and a citation finds it. Step 3 gets one
closing sentence that makes each of its reasons ground (b), since *Scope*
item 3 says step 3 keeps its reads and H1 (b) cites them. The template's
`## Notes` takes the line `No note.` as an instruction line and not a
placeholder, because a line opening with `<` opens an HTML block that
`lib/fields.py` reads as a refusal of every fence below it.

**Gaps of the frame filled.**

- H1 says a note names a record the inspector opened, and step 4's reading of
  a records-only fix reads a diff of records beyond `changelog.md`. The build
  lets that diff's other records yield notes, since the inspector opened them
  for the fix it reads, and no note is searched for.
- H1 (b) names "a removal of `## Removes` or of `changelog.md` of which a unit
  or a sentence still stands" and step 3 reads `## Removes` of
  `frame/design.md`. Step 2 therefore names `## Removes` of `frame/design.md`
  as a record the inspector opens for step 3's removals, beside the phase and
  round records, which *Scope* item 2 states as "another record only for the
  claims step 3 samples and the fixes step 4 reads".
- The eval grader of the case `record-sentence` is rewritten to read the
  verdict line (item 2), which no frame sentence states.
- The inspector's `docs/layout/the-record-layout.md` row of readers keeps the
  inspector among the readers of the frame's files, since step 3 opens
  `## Removes`; it drops the inspector from `gaps.md` and adds it to
  `changelog.md`.

**What the next reader needs.** The work's own `agentic gate --preflight` at
HEAD reads the 16 operations of `frame/design.md` `## Rule changes` as
standing in their documents: `python3 skills/verify/scripts/gate_records.py
--base 671b0812e --root <root>` printed `read, and nothing refused` at exit 0.
The two rows of phase 1 that stayed in `gaps.md` `## Not done` are written
over: step 4's read of a crafter route with no frame and the `lib/routing.py`
clause are gone.

seen red, the cases that pin the new sentences, against the texts as the commit
before this phase's code held them. `agentic red` wrote the 28 paths of the
change outside `tests/` from that commit, listed in `<scratch>/paths.txt` by
`git diff --name-only <the commit before> HEAD` with the `tests/` paths
removed:

```
bin/agentic red --from 764a46067 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_review_axes.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/evals/test_rule_cases.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py -p no:xdist --tb=line -q" $(cat <scratch>/paths.txt)
agentic red: red (exit 1 with the paths as 764a46067 holds them, exit 0 at HEAD 93f0cda80; 0 of 28 paths did not stand at 764a46067, and 0 files of HEAD's were taken out; 16.0s)
```

Nineteen cases failed there, and each failing line was read. They are the
cases written new in this phase (the six of `TestDefinition` on the grounds,
the note, the departure, the release note, the invariants and the arm, and
`TestANote`), the cases of `tests/behaviour/test_the_inspector_inspects.py`
rewritten to the new sentences (the template case and the five on the
records-only fix, the path it left, the confirmed closes, the drawing's
repair and the open rows before the preflight), the nit case of
`tests/text/test_review_axes.py`, the range case and the window-case reader of
`tests/text/test_a_moved_rule_leaves_its_definition.py`, and the eval case of
`tests/evals/test_rule_cases.py`. The two citation cases of
`tests/text/test_a_moved_rule_leaves_its_definition.py` failed only after the last commit of this phase gave them the assertion that
the row's sentence no longer names the inspector as its reader, since the
earlier text held the reader clause the cases first read for as a substring.
The case of
`tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`
passes against the earlier text too: the file asserts that each script with no
subcommand has a non-empty reason in its dictionary, and reads no word of the
reason, so the reason's new prose is pinned by no case that could fail (read,
`NO_SUBCOMMAND` and its uses in that file).

Mutation claims, each seam broken in one call per file. The first call broke
`agents/inspector.md` at the eight sentences the new cases pin: the lead of
the rule *A withhold names the change* (the case of
`tests/behaviour/test_the_inspector_inspects.py` opening "the grounds of a
withhold stand once"), the release note's ground (c) in the same rule (the
same case), the sentence that no record is opened for a note (the case
opening "a record of the run is a note"), the sentence that a drawing's
absence is no reason (the same case), the sentence that the orchestrator
reads whether the frame states a departure (the case opening "step 4 gives a
reason for the change"), the reading of `changelog.md` against HEAD (the case
opening "the release note is a ground"), the sentence that a small pass is the
inspector's (the case opening "the four invariants") and the sentence that the
form of a record is the preflight's (the case opening "a record of the run is
a note"). Each mutant's output file named the case it failed on, and each of
those cases is the one named here.

```
bin/agentic mutate agents/inspector.md --replace '**A withhold names the change, and a record of the run is a note.** A' '**A withhold names the change.** A' --replace 'Ground (c), **the release note**' 'Ground (c), **the notes**' --replace 'open no record to look for a note, except `user-flow.md` where it stands,' 'open any record to look for a note, `user-flow.md` among them,' --replace 'absence is no reason and no note.' 'absence is a reason.' --replace 'orchestrator'"'"'s reading, by `skills/implement/frame-reading.md` *The frame' 'inspector'"'"'s reading, by `skills/implement/frame-reading.md` *The frame' --replace '`withheld` reason of ground (c), naming the sentence and the fact.' 'note, naming the sentence and the fact.' --replace 'A pass whose commits after the last record are small by count is' 'A pass whose commits after the last record are small by count is not' --replace 'the preflight'"'"'s, run before your spawn, so no reason of yours names it.' 'the preflight'"'"'s, and the records arm'"'"'s, so no reason of yours names it.' --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist" --out <scratch>/mutants-inspector
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (2.9s)
```

The ninth seam, that the definition names no records arm and no
`gate_records.py`, is held by the case opening "the inspector runs no arm"
alone, because the eighth mutant above fails the earlier case on the same
sentence. A second call broke the definition at two sentences that add the
words the case reads for:

```
bin/agentic mutate agents/inspector.md --replace "step 5 read them. Where HEAD and" "step 5 read them. Run the records arm. Where HEAD and" --replace 'after the last round and no round reads.' 'after the last round and no round reads. Run `gate_records.py` once.' --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -k 'runs_no_arm'" --out <scratch>/mutants-inspector-s3
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.6s)
```

The call `evals/scripts/rule_cases.py#inspector_case` builds the grader from
the verdict-line pattern, and its seam with the generated grader is held by
the case of `tests/evals/test_rule_cases.py` opening "the record sentence
case clears":

```
bin/agentic mutate evals/scripts/rule_cases.py --replace 'r"^Verdict:.*" + RECORD_WORD,' 'RECORD_WORD,' --tests "bin/test tests/evals/test_rule_cases.py -x -p no:xdist -k record_sentence" --out <scratch>/mutants-rule-cases2
red: the cases failed against the mutation (exit 1) (0.5s)
```

The paragraph of A30 and the template were each broken at the two sentences the
case of `TestANote` and the template case read for:

```
bin/agentic mutate skills/code-review/gate-to-pull-request.md --replace 'A note it leaves stays in' 'A note it leaves goes to' --replace 'The<newline>orchestrator reads the rows of `## Notes` once the verdict is `cleared`.' 'The<newline>orchestrator reads the rows of `## Notes` before the verdict.' --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -k TestANote" --out <scratch>/mutants-gate-pr
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.8s)
bin/agentic mutate templates/records/sdd-inspection.md --replace 'write the line `No note.` in place of the table.' 'write nothing.' --replace '## Notes' '## Remarks' --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -p no:xdist -k 'TestTemplate or a_record_of_the_run_is_a_note'" --out <scratch>/mutants-template
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.8s)
```

Where a `--replace` pair above holds `<newline>`, the command as typed holds a
line break inside the quotes. No case was added for a unit that changes no
behaviour: the texts and the policy documents are read by the cases named
above, and the rest of the change removes cases that `## Removes` names.

The removals of `frame/design.md` `## Removes` stand as the frame states: each
case of `TestDefinition` that table names is gone from
`tests/behaviour/test_the_inspector_inspects.py`, the cases the frame narrows
are narrowed to the texts that keep them, and `## The outgoing records` is
gone from the template and its case.

The absence searches of `frame/plan.md` *Phases* row 2, run over `93f0cda80`:

```
git grep -n -i 'outgoing record' 93f0cda80 -- skills agents docs templates lib README.md README.ko.md ':!docs/experiments'
exit 1, no line printed
git grep -n -F -e "inspector's own run" -e 'inspector runs it too' -e "stay the inspector's" -e "stays the inspector's" 93f0cda80 -- skills agents docs templates lib ':!docs/experiments'
exit 1, no line printed
```

The real path of Done when 1, a case reading `agents/inspector.md` in the
tree that finds H1's rule in *Rules*, step 4 under H5's lead and no step that
makes a reason of a record of the run:

```
uv run --no-project tests/run_tests.py -q tests/behaviour/test_the_inspector_inspects.py -k grounds_of_a_withhold_stand_once -p no:xdist
1 passed, 47 deselected in 0.05s
```

The suite commands, each run to its exit code. The first is the set the plan
row names with the files the phase changed and the two further files of the
records arm and the preflight, and the second is the repository's tree-wide
test files with the eval and hook files, which the phase's change reads:

```
uv run --no-project tests/run_tests.py -q tests/behaviour/test_the_inspector_inspects.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/evals/test_rule_cases.py tests/text/test_review_axes.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/behaviour/test_waiver_decided_at_start.py tests/skills/test_chain_check.py tests/skills/test_gate_records.py tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py
775 passed, 25 skipped in 26.20s
uv run --no-project tests/run_tests.py -q tests/text tests/behaviour tests/evals tests/docs tests/lib/test_core.py tests/hooks
2735 passed, 26 skipped, 1 warning in 33.51s
```

The full suite, the repository-wide lint and the typecheck are the broad run's.
The `Fast checks` key's command, run in its four parts over the tree after the
last code commit: `uvx ruff check .` exit 0, `uvx ruff format --check .` exit 0
after `uvx ruff format` was run over the test files this phase changed and the
result committed with them, `bin/agentic layout --check tests` exit 0,
and `bin/agentic rules --check` exit 0 with its one note on
`skills/agent-contract/SKILL.md` line 343, a line this phase did not change.
