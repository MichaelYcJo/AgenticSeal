# Phase 1: 1797823018-the-inspector-judges-the-change

## What this phase found

**The frame held for this phase, with two statements the build shows
incomplete, items 1 and 3 below.** Each is named for the orchestrator to
rewrite in place, and none changes what the phase built. Item 2 is a
reading of the frame and no departure.

1. `frame/design.md` *Scope* item 12 and `frame/plan.md` *Phases* row 1 name
   the test files this phase changes, and leave out
   `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py`.
   Its case `test_the_records_check_runs_on_the_working_tree_before_the_one_commit`
   pinned the sentence "commit what it changed in the records in one commit,
   and spawn the inspector again", which H3 rewrites to run the preflight at
   that commit first, so the case pins the new sentence. G10's searches
   look for the inspector's grounds and not for the repair path's order,
   which is why they did not print it. Judged against H3 and contract
   rule 19.
2. The same *Scope* item 12 lists
   `tests/behaviour/test_waiver_decided_at_start.py` among the files that
   cite step 4. Its one case on the row *`crafter` building with no frame*
   asserted that the row cites `agents/inspector.md` step 4, which *Scope*
   item 9 replaces with the records arm. The case is rewritten and renamed
   `test_the_row_of_a_crafter_without_a_frame_cites_the_records_arm`. The
   frame names the file in *Scope* item 12 and in the plan row, so this is
   no departure.
3. *Scope* item 9 names two paragraph-level edits and says "every paragraph
   of that file and of `skills/code-review/merge-of-the-base.md` that spawns
   the inspector cites it". The tree holds more such paragraphs in
   `skills/code-review/gate-to-pull-request.md` than the two the frame
   expects: the paragraph that starts the gate and the inspector, the
   paragraph of the stated limit, the paragraph of the failed run and the
   paragraph that takes a verdict other than `cleared`. The case
   `test_each_paragraph_that_spawns_the_inspector_cites_it` lists them by
   what spawns the inspector, so a later paragraph that spawns it must cite
   the rule or the case fails.

**A choice taken from `left to the build` row L1: the refusal's wording.**
The line is `<repo path of routing.md>: the `Implementation` row reads
`crafter` and the work item holds no frame: <each missing part joined by
"; ">`. The parts are `the work item holds no `frame/design.md``, `the work
item holds no `frame/plan.md``, `` `frame/plan.md` holds no `## Phases`
section `` and `the `## Phases` table of `frame/plan.md` holds no phase row`.
One line per work item, as H4 states, and `Test_frames` pins each part. The
rounds read it against H4.

**Gaps of the frame filled.**

- H4 says an unreadable `routing.md` or plan is refused "as the arm refuses
  one now", and does not say whether the new read adds a second line for
  one. It does not: `frames` returns no line for a `routing.md` or a plan
  that is no UTF-8 text and for a table `run_path.py#_plan` refuses, since
  `phases` names the plan's and the routing's refusals. One consequence the
  frame does not state: a `routing.md` that is no UTF-8 text beside a plan
  `phases` cannot read gives no routing refusal, as before the phase. Read
  by the rounds against H4.
- H4 says the arm refuses where `frame/plan.md` "does not stand, the plan
  holds no `## Phases` section, or its table holds no phase row". A plan
  with a `## Phases` section holding a header and no row, and a plan with
  no such section, are told apart by the reader's section lookup
  (`run_path.py#READER.sections`, as `Coordinates.phase` already uses it),
  because `run_path.py#_plan` returns the same empty result for both. Read
  by the rounds.
- The records arm's tests of `Test_main` ran the judged item as a `crafter`
  route with no frame, which the new read refuses. The fixture
  `_judged_template` now commits a frame of one phase row for the item, and
  the one case that refuses a missing frame deletes it. No other test file
  of the tree held a `crafter` route without a frame under the arm
  (`tests/skills/test_gate_records.py`, `tests/skills/test_broad_gate.py`,
  `tests/skills/test_open_row.py`, `tests/skills/test_close_row.py`,
  `tests/lib/test_closed_row.py`, `tests/lib/test_answerer.py`).

**A fact the next phase and the orchestrator need.** This work item's
`frame/design.md` `## Rule changes` holds operations 2 to 6 and 8 to 16 that
this phase does not write, so `agentic gate --preflight` over this work
item exits 1 on each of them (the records arm's `rule changes` read) until
phase 2 writes them. It is the arm working as written and not a defect of
this phase. The real-path run below judged a scratch work item alone, with
the base at the clone's commit before the scratch item, so it does not meet
those operations.

**The paragraph of H3 states the rule and says nothing of the inspector's
own run.** The inspector's step 4 still runs the arm in this phase, and the
paragraph names only the orchestrator's act, so no sentence is false before
phase 2 removes the inspector's run.

seen red, the cases of the texts, against the tree before the phase's first
commit, which `agentic red` writes the five changed text paths from:

```
bin/agentic red --from 383194774~1 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_waiver_decided_at_start.py tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py -p no:xdist -k 'TestPreflight or cites_the_records_arm or before_the_one_commit' --tb=line" skills/code-review/gate-to-pull-request.md skills/code-review/merge-of-the-base.md docs/running/the-broad-gate.md docs/running/what-a-script-gates.md skills/implement/agentic-route.md
agentic red: red (exit 1 with the paths as 1f021eba4 holds them, exit 0 at HEAD 383194774; 0 of 5 paths did not stand at 1f021eba4, and 0 files of HEAD's were taken out; 0.7s)
```

Six cases failed there: the three of `TestPreflightBeforeEachSpawn`, the one
of `TestPreflightReadsACrafterRoute`, the rewritten case of
`test_waiver_decided_at_start.py` and the rewritten case of the records
commit file. Each failing line was read: the rule's lead was not found, a
paragraph that spawns the inspector held no citation, the repair path held no
preflight, the two lists held no frame refusal, and the row cited step 4.

Mutation claim over `skills/verify/scripts/gate_records.py#frames` and the
call that wires it into `main`, ten breaks in one call: the `crafter` test
inverted, the design test inverted, the empty-table test inverted, the
refused-table early return disabled, the call in `main` replaced by nothing,
the section test inverted, the joiner of the missing parts emptied, the
no-missing return disabled, the line's path moved from `routing.md` to the
plan, and the unreadable-plan early return disabled. `<scratch>` is the
crafter's scratch directory:

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace 'declared["implementation"] != r.routing.BY_CRAFTER' 'declared["implementation"] == r.routing.BY_CRAFTER' --replace 'if not os.path.isfile(os.path.join(item, *design.split("/"))):' 'if os.path.isfile(os.path.join(item, *design.split("/"))):' --replace '    elif not found:' '    elif found:' --replace '        if found is None:\n            return []\n        path = r.path' '        if False:\n            return []\n        path = r.path' --replace '                found += frames(r, item, rel)' '                found += []' --replace '        if not path.READER.sections(path.READER.readable(plan_text), path.PLAN_PHASES):' '        if path.READER.sections(path.READER.readable(plan_text), path.PLAN_PHASES):' --replace 'missing="; ".join(missing)' 'missing="".join(missing)' --replace '    if not missing:\n        return []\n    said' '    if False:\n        return []\n    said' --replace 'return [(f"{rel}/{r.routing.FILENAME}", 0, said)]\n' 'return [(f"{rel}/{r.optin.PLAN}", 0, said)]\n' --replace '    if why:\n        return []\n    if plan_text is None:' '    if False:\n        return []\n    if plan_text is None:' --tests "bin/test tests/skills/test_gate_records.py -x -p no:xdist -k 'Test_frames or Test_main'" --out <scratch>/mutants-gate_records
agentic mutate: 10 mutants, 10 red, 0 SURVIVED, 0 with no verdict (5.8s)
```

Mutant 5 breaks the seam, the call that wires `frames` into the arm's run,
and the case of `Test_main` on a work item with no frame fails on it, so the
seam is held by a case of the module on the arm's side of it. Newlines in a
`--replace` pair of the command above are written `\n`; the command as typed
holds them as line breaks inside the quotes.

The suite commands, each run to its exit code:

```
uv run --no-project tests/run_tests.py -q tests/skills/test_gate_records.py tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py
227 passed in 2.01s
uv run --no-project tests/run_tests.py -q tests/text tests/behaviour tests/skills/test_gate_records.py
2439 passed, 26 skipped, 1 warning in 12.45s
```

The second is the wide set of a phase a later phase builds on: the
repository's tree-wide test files, `tests/text` and `tests/behaviour`
(`CONTRIBUTING.md` *What a contribution is asked for*), with the arm's own
file. Its first run failed two cases: the wrap limit of a line this phase
wrote in `skills/code-review/gate-to-pull-request.md`, repaired in a commit,
and the closing overview that the first phase's `gaps.md` supplies. The
full suite, the repository-wide lint and the typecheck are the broad run's.

The real path of S4, `frame/plan.md` *Phases* row 1: in a clone of the
branch made with `git clone --no-local` under the scratch directory, at the
commit before the records commit, on a scratch branch holding a work item
whose `routing.md` names that branch with `Implementation` `crafter`. The
base is the commit before the scratch item's commit.

```
bin/agentic gate --preflight --base HEAD~1
exit=1  PREFLIGHT FAILED ... records  exit 1 ... agentory/threads/1799999999-scratch-real-path/routing.md: the `Implementation` row reads `crafter` and the work item holds no frame: the work item holds no `frame/design.md`; the work item holds no `frame/plan.md`
bin/agentic gate --preflight --base HEAD~2
exit=0  PREFLIGHT PASSED ... the record arms: the `Broad gate` command was not run and nothing is written
```

The second run is after a second commit that adds `frame/design.md` and a
`frame/plan.md` with one phase row, and its output holds no line naming a
missing frame (the count of `holds no frame` in it is 0).

The `Fast checks` key's command, run in its four parts over the tree after
the last code commit: `uvx ruff check .` exit 0, `uvx ruff format --check .`
exit 0 after `uvx ruff format` was run over the two test files this phase
changed and the result committed, `bin/agentic layout --check tests` exit 0,
and `bin/agentic rules --check` exit 0 with its one note on
`skills/agent-contract/SKILL.md` line 343, a line this phase did not change.
