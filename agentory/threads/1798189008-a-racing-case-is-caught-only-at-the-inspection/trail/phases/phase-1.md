# Phase 1: 1798189008-a-racing-case-is-caught-only-at-the-inspection

## What this phase found

Gaps of the frame filled:

- H2 names two tables of `inspection.md` for a later run and is silent on `## Notes`. Step 5 of `agents/inspector.md` now says that it holds this run's notes, which is what "every row of its tables filled for this run" gave before. The orchestrator and a later inspector read it. Judged against H2 of `frame/design.md`.
- *Scope* item 1 words the class as "a window or a process it does not own". The same words in `skills/implement/SKILL.md`, `skills/implement/fix-pass.md`, `docs/running/the-agent-set.md` and two definitions tripped `tests/text/test_no_passage_is_pasted_into_a_second_file.py`. The first three now say "a window or a process that is not the case's own". The proofer and the inspector of a later run read it.

Choices from the `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- Wording and module (first such row): the case of A1 and the cases of the file's opening and of step 4 stand in `tests/text/test_a_moved_rule_leaves_its_definition.py`, and the cases of A4 to A12 in `tests/behaviour/test_the_inspector_inspects.py`. The lead of the closing paragraph of `skills/code-review/when-a-case-acts.md` reads "What a round's reading finds is a finding of the round", since the paragraph now also says that the builder's reading is none.
- Further statements (second such row): in `skills/code-review/gate-to-pull-request.md`, the sentence giving a small repair to the inspector now also needs a reason that asks for no round, and the two sentences after the new ones name the reason beside the core's row. The frame's searches do not print them.

No unit of behaviour is added and no seam is touched, so no mutation run was taken. The new and changed cases were seen red against the texts before the change:

```
bin/agentic red --from 31b482710 --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_the_inspector_inspects.py -q" agents/crafter.md agents/inspector.md docs/forms/the-inspection.md docs/running/the-agent-set.md skills/code-review/gate-to-pull-request.md skills/code-review/orchestration.md skills/code-review/when-a-case-acts.md skills/implement/SKILL.md skills/implement/fix-pass.md
agentic red: red (exit 1 with the paths as 31b482710 holds them, exit 0 at HEAD 8f71b682d; 0 of 9 paths did not stand at 31b482710, and 0 files of HEAD's were taken out; 2.5s)
```

Runs of the phase at 8f71b682d, each exit 0: `bin/test tests/text tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_docs_line_wrap.py -q`; `bin/test` over the other files that `git grep -l -E 'inspector\.md|crafter\.md|fix-pass\.md|when-a-case|gate-to-pull-request|the-inspection|the-agent-set|implement/SKILL\.md|orchestration\.md' -- 'tests/*.py'` lists; `bin/agentic rules --check`; and the `Fast checks` command of `agentory/config.json`.

Account of the search. Who opens the description of the class:

```
git grep -n -F 'when-a-case-acts' -- ':!agentory/threads'
```

It printed no place left standing beyond the rows of the frame's table R1.

Who reads a pass whose judged clause failed:

```
git grep -n -E 'reads the pass|then the round|judged clause' -- ':!agentory/threads'
```

- `skills/implement/orchestration.md`: defines the clauses.
- `skills/implement/agentic-route.md`: reads the clauses for a route, before any verdict.
- `skills/code-review/orchestration.md` "both judged clauses hold, no round follows": the weighing before a first inspection, unchanged.
- `tests/behaviour/test_waiver_decided_at_start.py`: cases on the clauses and the route.

What a later inspection takes again:

```
git grep -n -E 'audits (as )?(a )?first|re-run.*claims|claims.*re-run|later inspection|second inspection' -- ':!agentory/threads'
```

- `README.md`: the inspector re-runs claims, which holds at each run.
- `agents/inspector.md`: step 3's sample of a first run, and the `Result` cell's words.
- `docs/forms/the-inspection.md`: the tables, and the dated cost of a withhold.
- `docs/running/the-broad-gate.md`: the cost of a second inspection.
- `docs/checks/the-stamp.md`: a second inspection after a rewritten commit, which the change does not reach.
- `docs/experiments/`: dated readings.
- `tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py`: the inspector re-runs proofs, which holds.
