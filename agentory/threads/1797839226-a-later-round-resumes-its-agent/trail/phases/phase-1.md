# Phase 1: 1797839226-a-later-round-resumes-its-agent

## What this phase found

The frame holds as its sections state; `frame/plan.md` *Judgments of the run* holds no correction row. The build is commit `02cbe67e7`, which `git merge-base --is-ancestor 02cbe67e7 HEAD` read as held by the branch. In this record `<scratch>` is the crafter's scratch directory of the work item.

**Choices taken from `left to the build` rows.**

- A15, where each new sentence stands inside the sections *Scope* names, and its wording. The rule's paragraph stands in `skills/code-review/orchestration.md` after the paragraph that says a fix pass also takes a fresh spawn where the session no longer exists, and not directly after the paragraph opening **A fix pass resumes the implementer**: that paragraph and the one after it are the fix pass's pair, and the new paragraph between them would have left "also" without its antecedent. Its lead is **A verifying round and an inspection after the work item's first each resume one agent, under the fix pass's threshold.**, and it states the fresh spawns as a list of four cases and the phase's own as a closing sentence. The paragraph opening **Where `routing.md` answers `Implementation` with `the session`, the orchestrator makes each fix pass itself** said "The resume threshold and the fresh spawn above do not apply." With the new paragraph above it, "above" would have read as reaching the proofer's and the inspector's resume too. It now reads "The implementer's resume threshold and fresh spawn above do not apply." The gate's sentence cites the rule's paragraph as "the paragraph opening **A verifying round and an inspection**", the first words of the lead, because the whole lead copied into that file is a 20-word run that `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses between two rule documents. The reader of each is the round.
- A16, each further place that states a later round's or an inspection's cost or names which agent runs one. The search was `git grep -n -i` over `skills agents docs templates README.md CONTRIBUTING.md`, the `.ko.md` files and `docs/experiments` left out, for "spawn the inspector again", "spawn it again", "a fresh proofer", "spawns a proofer", "spawn the proofer", "fresh inspector", "close to a finding round", "runs close to" and, in `docs/running/the-agent-set.md`, `docs/running/the-run.md`, `skills/code-review/merge-of-the-base.md` and `skills/code-review/SKILL.md`, "resum". It listed the five "spawn the inspector again" lines of `skills/code-review/gate-to-pull-request.md`, which each pass the paragraph the build cited (G6), the two cost sentences of G7 the build rewrote, and `skills/code-review/SKILL.md` line 434, a citation of the fix pass's heading that stays. The list is a sample of a class over an unbounded domain of wordings, and the proofer of round 1 reads what it did not reach.

**Gap filled: the `check:` lines.** `frame/design.md` `## Rule changes` holds one operation, on `docs/running/measuring-a-run.md`, whose paragraph already ends with its `check:` line. The rule of the new paragraph in `skills/code-review/orchestration.md` carries `check: tests/text/test_a_later_round_resumes_its_agent.py`. The two definitions carry none, since `tests/text/test_every_agent_reads_the_contract.py` refuses a check line in a file every spawn preloads, so the case that pins `agents/proofer.md` and `agents/inspector.md` is named from the orchestrator's paragraph alone. The reader is the round.

**Departure: none.** The five `Scope` items stand as `frame/design.md` states them, and the policy root's operation was written as the design gives it, wrapped to the file's lines.

**The cases and how each was shown red.** One new file, `tests/text/test_a_later_round_resumes_its_agent.py`, holds six cases, one for each of S1 to S6. Each pinned sentence was deleted with `agentic mutate`, one `--replace` pair each, and the case failed. The last line each call printed:

```
agentic mutate skills/code-review/orchestration.md --replace "that wrote the round record the round answers" "that wrote a record" ... --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist" --out <scratch>/m1
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (1.9s)
```

```
agentic mutate agents/proofer.md --replace "Run again the `evidence: executed` line of each closed finding. Open" "Run. Open" ... --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist" --out <scratch>/m2
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (2.9s)
```

```
agentic mutate agents/inspector.md --replace "reads what this rule gives, as one spawned" "reads, as one spawned" --replace "no row of it is a result at HEAD" "x" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.3s)
```

```
agentic mutate skills/code-review/gate-to-pull-request.md --replace "the paragraph opening **A verifying round and an inspection** of" "the paragraph of" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist"
FAILED tests/text/test_a_later_round_resumes_its_agent.py::test_the_steps_that_start_the_acts_cite_the_rule
```

The cost sentences of `skills/implement/agentic-route.md` and `docs/running/measuring-a-run.md` were each deleted the same way, a call of one `--replace` pair each, and the case of S6 failed on both:

```
agentic mutate skills/implement/agentic-route.md --replace "run by a fresh\nproofer costs" "costs" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist"
1 failed, 5 passed in 0.12s
```

```
agentic mutate docs/running/measuring-a-run.md --replace "proofer for a verifying round or an inspector for an inspection after the" "xx" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist"
1 failed, 5 passed in 0.13s
```

**Seams.** The change touches no code seam: no function, command or schema changes. Its seams are the citations between texts, which `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` read, and they held.

**The phase's suites**, over the tree of `02cbe67e7` with the records of this commit written:

```
bin/test tests/text tests/behaviour -q
1 failed, 2387 passed, 26 skipped, 1 warning in 24.40s
```

The one failure was `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for `gaps.md` of this work item; the run that follows the records' commit holds it. The `Fast checks` key's command, `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, exited 0 over the tree. The suite beyond those two directories, the repository-wide lint and the typecheck are the broad gate's, a row of `gaps.md` `## Not verified`.

**The census.** No unit is only renamed or moved.
