# Phase 1: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

## What this phase found

**Gap of the frame: the preflight that reads a repair's count.** H1 (f) says no preflight for an inspection while a reason waits. The repair path of `skills/code-review/after-the-inspection.md` runs `agentic gate --preflight` to read whether a repair outside the records is small by count, and so who reads it. Taken: the new paragraph says that run is not one for an inspection, so it still happens under the hold, judged against the paragraph opening **Commit `inspection.md`** of that file. The orchestrator reads the result at Run A: `frame/plan.md` *Phases* says Run A shows no preflight after the repair, and a repair outside the records shows this one.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- The wording of H1 to H3: one prose paragraph in `skills/code-review/after-the-inspection.md`, with H1 (b)'s examples in a sentence. The orchestrator reads it.
- Where H4 stands whole: step 4 of `agents/inspector.md`. The *Rules* paragraph says the question is ground (a)'s and cites step 4, since its list says nothing else is a reason. The inspector reads both.
- A further statement the frame's searches did not print: the docstring of `test_a_repair_of_the_records_alone_runs_the_preflight_before_its_spawn` named one paragraph as holding the `Answered` line. It now names both.

The cases for S1, S4, S6, S7 and S8 are a new class in `tests/behaviour/test_the_inspector_inspects.py`, which the `check:` lines of `docs/running/the-run.md` and `docs/forms/the-inspection.md` name. They were seen red against the frame's commit:

```
agentic red --from HEAD~1 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -k 'AnOwnersReason or grounds_of_a_withhold or step_4_gives_a_reason'" skills/code-review/after-the-inspection.md skills/code-review/preflight.md skills/code-review/later-inspection.md agents/inspector.md skills/implement/agentic-route.md docs/running/the-run.md
agentic red: red (exit 1 with the paths as e64039aca holds them, exit 0 at HEAD 031f2270d; 0 of 6 paths did not stand at e64039aca, and 0 files of HEAD's were taken out; 2.2s)
```

The seam is the sentence on an owner's answer that moved into the new paragraph. Its two breaks, the preflight taken out of the answer's acts and the hold turned into a start, each turned a case red (`test_a_repair_of_the_records_alone_runs_the_preflight_before_its_spawn` and `test_the_orchestrator_sorts_each_reason_and_holds_the_next_inspection` were selected):

```
agentic mutate skills/code-review/after-the-inspection.md --replace "commit, run the preflight at that commit, and start the inspector again on<newline>its exit 0." "commit, and start the inspector again on<newline>its exit 0." --replace "While one reason waits, it starts no<newline>preflight" "While one reason waits, it starts a<newline>preflight" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist -k 'records_alone or sorts_each_reason'"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.6s)
```

`<newline>` stands for the line break inside the quoted argument.

Account of the search for each rewritten fact.

```
git grep -n -E 'start(s|ed)? (the|an) inspector|inspector (runs|is started) again|Every spawn of the inspector follows' -- agents skills docs/forms docs/running docs/releasing hooks lib tests
git grep -n -E 'Answered <date> by <who>:|answer below the|n undecided question|question for (the owner|you)|`undecided` is a question|its question below|Answered. line' -- agents skills docs/forms docs/running README.md tests
git grep -n -E 'stops (its|the) one work|default leaves the issue|the one work item it belongs' -- agents skills docs/running tests
git grep -n -E 'rather than during it|`undecided` is a question' -- . ':!agentory'
git grep -n 'undecided' -- agents skills docs/forms docs/running docs/checks README.md README.ko.md lib hooks templates
```

The places left standing that the frame's tables do not name:

- `README.ko.md`: names the three verdicts, as `README.md` does.
- `docs/checks/the-stamp.md`: says which verdicts queue no stamp.
- `lib/fields.py`: the verdict's grammar, which stays.
- `skills/code-review/dispatch-and-opening.md`: says a verdict that is not `cleared` opens no pull request.
- `skills/code-review/scripts/run_path.py`: how `agentic path` draws and marks a verdict, which `frame/design.md` *Scope* leaves out.
- `skills/implement/reports-and-lessons.md`: lists words of the forms.
- `docs/running/what-a-script-gates.md`: its `agentic path` row, which states what the command reads.

Cases that drive another program: none in `tests/behaviour/test_the_inspector_inspects.py`, whose changed cases read the tree's texts.
