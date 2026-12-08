# Closing memo: 1796769427-the-framer-fixes-a-symptom-without-its-source

## Not verified

| Item | Who must answer |
|---|---|
| closed The rule on the real path: a framer spawned in a scratch clone of the phase's commit, told to read the clone's `agents/framer.md` and `skills/implement/framing.md` in place of its installed copy, frames a fixture issue that reports a delay a run of the fixture repository's own produces; its `## Grounding` names that producer, its frame frames the producer's change and the fix of the delay alone is a `rejected` row (S2 and S3 of `frame/design.md`). The case holds the sentences in the files and not a framer acting on them | the orchestrator ran it at `4089b96a4` (`agents/framer.md` and `skills/implement/framing.md` unchanged since): a scratch clone of that commit and a fixture repository built with `evals/scripts/rule_cases.py#base_project`, whose server spends a CPU warm-up before it listens and whose case gives it 3 s, with issue #201 reporting the case failing on a busy machine. The framer, an `agentic:framer` on Opus told to follow the clone's two files, measured the warm-up as the delay (0.05 s without it under the same load, up to 8.6 s with it), named it in *Grounding* G6 as what produces the symptom, framed its removal (`## Removes` `src/server.py#warm_up`), and wrote the longer budget, the ready line and the rerun as `rejected` rows citing G6; read in its frame commit `c7a283f` of that fixture repository |
| That the two frames the issue reports from another repository would have been caught by the rule (`frame/design.md` `## Removes`): this tree does not hold them | the repository's owner |
| closed The suite, the repository-wide lint and the typecheck at HEAD: the broad gate is not an agent's (contract rule 2) | the orchestrator ran `bin/agentic gate --base release/next --record agentory/threads/1796769427-the-framer-fixes-a-symptom-without-its-source` at `a81558170` against `origin/release/next` at `6b7947e95`, committed in `c0933b220`: `BROAD GATE PASSED`, `suite ✓ 7305 passed · 22 skipped`, `chain ✓ exit 0` |

## Not done

- An eval case under `evals/behaviour/framer/`, and the rule of #1905 on the limits outside the repository that bound a number set from runs: both are out of scope by `frame/design.md` *Scope*, Out, and `frame/plan.md` *Alternatives considered* A10 and A11.
- `agentic mutate`: no code unit was added (`trail/phases/phase-1.md`).
