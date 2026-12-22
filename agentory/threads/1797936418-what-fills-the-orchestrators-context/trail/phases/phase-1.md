# Phase 1: 1797936418-what-fills-the-orchestrators-context

## What this phase found

The frame held against the tree at 367ad6350. No figure the probe in the tree prints differs from an E statement of `frame/design.md` *Scope*: its output over the transcript, up to `2026-12-22T09:54:59`, matched the framer's probe output line for line. E5's "step 7 of `agents/inspector.md`" still asks for the file's text at HEAD.

Departures from the frame:

- M1's first two statements (a call counted once per `message.id`, its context the sum of three fields) stand in `docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md` as a link to the *Method* of the 2026-12-22 handover document and not as a second copy, because `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused the copy and `docs/layout/the-record-layout.md` asks for a link to the home.
- The document and `changelog.md` say "largest single cut" of the 2.0 %, since E5 gives 3.0 % for the four definitions together.
- `tests/conftest.py` gained `run_script`, and `tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py` now calls it, because `agentic layout --check` refused a second byte-identical `_run`, and `CONTRIBUTING.md` defines a helper two files use in `tests/conftest.py` or in one of the two. The frame names neither file.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- "The form of the lines the probe prints ...": the printed lines are the framer's script's. Its `%` formats became f-strings, the records root's name became one constant under a `root_name` exemption, and the entry point reconfigures the three streams as the handover probe does.
- "A case of the probe's input that rows S2 to S5 ... do not name": nothing was added for one.

Cases S2 to S4 seen red. The breaks cover the count-once key, the passed-over line, the compaction cut, the split carried forward, the hand-back's party, the two refusals and the timestamp bound:

```
agentic mutate docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py --replace '                    m["id"],' '                    str(i),' --replace 'except ValueError:' 'except KeyError:' --replace 'size < context(before) / 2' 'size < 0' --replace 'self.party.get(m[1], "unknown agent")' '"unknown agent"' --replace 'if len(argv) != 3:' 'if len(argv) > 3:' --replace 'if not run.calls:' 'if False:' --replace 'c["ts"] <= end' 'bool(end)' --replace 'held = held + output(run, before) + spread(grown, run.entered(before, call))' 'held = output(run, before) + spread(grown, run.entered(before, call))' --tests "bin/test tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py -x -q -p no:xdist"
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (5.6s)
```

The S5 source case seen red on a machine path planted in a comment:

```
agentic mutate docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py --replace '    run = Run(argv[1], argv[2])' '    run = Run(argv[1], argv[2])  # .claude/projects/-a-project' --tests "bin/test tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py -q -p no:xdist -k names_no_path" --out <scratch>/m1
1 failed, 7 deselected in 0.02s
```

The S5 output case seen red on a hand-back the probe prints:

```
agentic mutate docs/experiments/2026-12-22-what-fills-the-orchestrators-context/probe.py --replace '    stretches = ledger(run)' '    stretches = ledger(run); [print(t) for t in run.said]' --tests "bin/test tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py -q -p no:xdist -k no_line_of_the_transcript" --out <scratch>/m2
1 failed, 7 deselected in 0.10s
```

The S1 document case seen red on a section heading removed:

```
agentic mutate docs/experiments/2026-12-22-what-fills-the-orchestrators-context.md --replace '## Method' 'Method' --tests "bin/test tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py -q -p no:xdist -k sections" --out <scratch>/m3
1 failed, 7 deselected in 0.02s
```

The seam of the moved helper, `tests/conftest.py#run_script`, seen red with the arguments dropped, held by the cases of the two probe test files (`<scratch>` above and here is the build's scratch directory):

```
agentic mutate tests/conftest.py --replace '        [sys.executable, "-I", script, *map(str, args)],' '        [sys.executable, "-I", script],' --tests "bin/test tests/docs/test_2026_12_22_what_fills_the_orchestrators_context_probe.py tests/docs/test_2026_12_22_which_reads_wait_on_nothing_probe.py -x -q -p no:xdist" --out <scratch>/m4
1 failed, 1 passed in 0.15s
```

The suite commands of the *Verified by* cell, `bin/test tests/docs -q` and `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`, both exited 0 at c53076aae, as did the `Fast checks` key's command. The changed `tests/conftest.py` belongs to the same `bin/test` suite.

The account of the search: the change removed or changed no fact a sentence states, beyond the private helper `_run` of one test file, which became `run_script` in `tests/conftest.py`.

```
git grep -l 'which_reads_wait_on_nothing_probe'
```

The files it printed stand under `agentory/threads/` in the records of work items `1797915869-independent-reads-take-one-call` and `1797918242-a-long-crafter-hands-over-at-a-commit`, which state their own moments and stay.
