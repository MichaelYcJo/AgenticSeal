# Review round 3: 1797303090-the-gate-fails-on-format-after-a-hand-back

```iadd
target: 80c323ea, fixes 3190c53c..80c323ea
```

This is a verifying round. It read the record of round 2 first. Stage 1 then read issue #1981 and the fix range `3190c53c..80c323ea` outside the records. The range holds the fix commit `64a4ed5c`, which changes `skills/verify/SKILL.md`, `templates/setup/config.md` and two test files, and the records commit `80c323ea`, which adds round 2's record with its closes. Stage 2 then read the work item's records at the target. `git diff --stat 3190c53c..80c323ea` shows that no record changed in the range except `trail/rounds/round-2.md`. So the frame, its one correction row, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` stand as round 2 read them, and this round held the fix to them again.

Facts carried from earlier rounds and not re-established here: no script reads the `Fast checks` key, and `lib/config.py` keeps no list of allowed keys. Round 1's probes of `bin/agentic layout --check tests` and `bin/agentic rules --check` also stand, because the range changes no test file's layout and no `check:` line. Every verdict below was reached at this round's target.

## Findings

## Confirmations

```iadd
confirms: round-2#1
```
What holds: the repair sentence at `skills/verify/SKILL.md:230-234` now moves a refused test class's cases "where the repository's contribution guide puts them". That phrase reads correctly in this repository and in a user's, and the skill already uses it at `:297`. The listing command of `docs/layout/the-record-layout.md:229` prints nothing at the target. A search on the old citation's words prints no shipped skill, agent or template. The pin at `tests/text/test_broad_gate_rule.py:482` holds the new phrase. The fix took round 2's paste-ready text. It replaced no mechanism, fixed no race, and the finding carried no `recurs:` line. Its `answer:` reports the new pin shown red with `agentic mutate`. That report is read as a claim, and the pin is a substring of the sentence it holds. Executed and read.

```iadd
confirms: round-2#2
```
What holds: `templates/setup/config.md` *Fast checks* no longer states the builder's handling of the checks a `&&`-chained value never reached. Its paragraph at `:560-564` still sends a reader to the verify skill for what the builder does with the result. The one statement left is `skills/verify/SKILL.md:237-241`, and the search from round 2's evidence now prints only that sentence and its pin. The fix removed the template's pin with the sentence. That narrows what a case holds, so it is a seam of the seam row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. The behaviour the removed pin held still stands in the skill. This round broke the skill's sentence twice with `agentic mutate`, and the case at `tests/text/test_broad_gate_rule.py` failed both times. The first break removed the whole sentence. The second removed only the clause that names each run with its command and exit code. Each break failed on the pin of the part it removed (`## Probes`). So the one statement left is held, and the fix pass's own run, which showed only the new citation pin red, owes no further break. Executed.

What matched: the fix range does what the issue asks of the parts it changes. A builder in any repository is sent to a repair it can find. It still runs the checks a chained value never reached, which covers the case #1981's *Done when* excludes. Read at `skills/verify/SKILL.md:229-241`.

What matched: what worked before still works. The range changes two texts and two test files. It changes no script, no key's reading and no test's layout, and the template keeps every sentence other than the one it drops. Read in `git diff 3190c53c..80c323ea`.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `uvx ruff check .`, `uvx ruff format --check .` and the full suite pass over the tree at the target. Contract rule 2 gives these to the broad gate | the target | the orchestrator, in the broad gate |
| Run (c) of phase 1's *Verified by* cell, a crafter spawned on this branch that names the run of H2 in its hand-back. Its row in `gaps.md` names the orchestrator, as the plan's cell does | `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/gaps.md` | the orchestrator, on the real path |

## Probes

| Command | Result |
|---|---|
| `git grep -l 'CONTRIBUTING\|CLAUDE\.md' -- agents templates 'skills/**/*.md'`, from `<root>` at `80c323ea`, round 2 finding 1's evidence | printed nothing, exit 1 |
| `git grep -n -e "runs none after" -e "each of the rest on its own" -- skills/verify/SKILL.md templates/setup/config.md tests/text`, from `<root>`, round 2 finding 2's evidence | `skills/verify/SKILL.md:238` and `tests/text/test_broad_gate_rule.py:485` only |
| `bin/agentic mutate skills/verify/SKILL.md` with two `--replace` pairs, the first dropping the sentence that opens "A value that chains its checks with `&&`", the second dropping only its clause "and names each of those runs with its command and exit code in its hand-back", `--tests "uv run --no-project tests/run_tests.py tests/text/test_broad_gate_rule.py -q -k fast_checks"`, from `<root>` | baseline passed; 2 mutants, 2 red, 0 survived. Mutant 1 failed on the pin "runs none after the first that fails, so the builder then runs, each on its own, every check the value chains after the failing one"; mutant 2 failed on the pin "names each of those runs with its command and exit code in its hand-back" |
| `git status --porcelain` in `<root>` before and after the mutation run | printed nothing both times |
