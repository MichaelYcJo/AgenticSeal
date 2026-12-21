# Phase 2: 1797839226-a-later-round-resumes-its-agent

## What this phase found

The frame holds as its sections state; `frame/plan.md` *Judgments of the run* holds no row that corrects it. The build is commit `6d3c78a98`. In this record `<scratch>` is the build's scratch directory of the work item and `<root>` is the repository's root.

**The operation was written as `frame/design.md` `## Rule changes` gives it.** `docs/running/the-run.md` *The run* now carries the `to` of the operation after "It is spawned after the last fixes are committed,", and the sentence of `skills/code-review/orchestration.md` that defined the word now reads "What a text of the plugin means where it calls a later round, fix pass or inspection spawned is `docs/running/the-run.md` *The run*'s." The `to` copies no run of twenty words of the skill, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passed. The two operations on `docs/forms/the-inspection.md` stood in the tree already, so the phase wrote none of them again. The row `Segments: count, minutes and tokens per kind` of `skills/verify/orchestration.md` now takes its count from the rows of `agentic cost --work-item`, as round 3's finding 3 gives it.

**Decision: `README.md` line of `agentic cost --segments` and its Korean edition.** The line said the command gives one row per agent a run spawned, which counts a resumed agent once where `skills/verify/scripts/session_cost.py`'s usage text gives one row per segment, and one per stretch of work in a resumed agent's transcript. It was rewritten in place in `README.md` and `README.ko.md`, judged against the module's usage text and the *Segments* row it now agrees with, since the owner asked that the same issue not end saying two different things.

**The search for other sentences that define what "spawned" means for a later round, or count segments from the transcripts.** It was `git grep -n -i` over `docs`, `skills`, `agents` and `templates`, the `.ko.md` files and `docs/experiments` left out, in three forms, and each printed line was read:

- `completion notices|count of the (subagent )?transcripts|subagent transcripts|segments?:? count|count(s|ed)? (the )?segments` printed `skills/verify/orchestration.md` at the Segments row, now corrected, and a comment of `skills/verify/scripts/session_cost.py` that counts the segments naming another work item, which agrees with the row.
- `segment` over the same paths, the `.py` files left out, printed `README.md`, `docs/README.md`, `docs/releasing/release-checklist.md`, `docs/running/measuring-a-run.md`, `docs/running/the-agent-set.md`, `skills/code-review/orchestration.md` and `skills/verify/orchestration.md`. Only the `README.md` line of `agentic cost --segments` counted a resumed agent once, which the decision above fixed. `docs/running/measuring-a-run.md` line 3, "each one an agent spawned for a piece of work", is a sentence the operation of `docs/running/the-run.md` reads as the rule gives it for a later round.
- `spawn(s|ed)? ... (again|after)|is spawned|spawned after the last|each spawn of the inspector|before each spawn|round's spawn|spawn it again|spawn the (inspector|proofer) again` printed `docs/forms/the-round-record.md` line 125, `docs/running/the-run.md` line 8 (the definition), `docs/running/what-a-script-gates.md` lines 107 and 122, `skills/code-review/gate-to-pull-request.md` line 219, `skills/code-review/orchestration.md` line 186, `skills/implement/before-the-preflight.md` line 110, `skills/implement/orchestration.md` line 153, `skills/verify/orchestration.md` line 40, and `skills/verify/scripts/broad_gate.py` and `gate_records.py`. Each names the start of a later round or inspection and states no ground, count or agent of its own, so the operation's sentence, which says "here and in every other text of the plugin", is the one place that gives the meaning, and none was rewritten.
- `(fresh|new) (inspector|proofer)|(proofer|inspector)[^.]{0,40}(fresh|resum)|one (spawn|inspector|proofer) per|spawned (once|fresh)` printed `agents/inspector.md`, `agents/proofer.md`, `docs/forms/the-inspection.md` line 9 ("spawned once the changelog fragment is written", where once means when), `skills/code-review/orchestration.md` and `skills/implement/orchestration.md` line 144. None gives a count of the inspector's runs or a meaning of "spawned" other than the rule's.

The searches are a sample of a class over an unbounded domain of wordings, as contract rule 12 calls it, and the proofer of the next round reads what they did not reach.

**Seen red.** Each pinned sentence was put back to its old text with `agentic mutate`, and the case failed. The last line each call printed:

```
agentic mutate docs/running/the-run.md --replace "is started by resume or by a fresh spawn" "is started" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist" --out <scratch>/m1
1 failed, 7 passed in 0.03s
```

```
agentic mutate skills/code-review/orchestration.md --replace "is `docs/running/the-run.md` *The run*'s" "is" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist" --out <scratch>/m2
1 failed, 7 passed in 0.02s
```

```
agentic mutate skills/verify/orchestration.md --replace "the rows of `agentic cost --work-item`, one per segment" "the agent completion notices, or the subagent transcripts" --replace "; never a count of the subagent transcripts, which counts a resumed agent once" "" --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py -x -q -p no:xdist" --out <scratch>/m3
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

The case of the `README.md` line was not written: the line is a description of a command, which `skills/verify/scripts/session_cost.py` states and tests of the meter hold.

**Seams.** The change touches no code seam, only citations between texts, which `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` read; both held in the run below.

**The phase's suites**, over the tree of `6d3c78a98`:

```
bin/test tests/text tests/behaviour -q
2410 passed, 26 skipped, 1 warning in 9.90s
```

The `Fast checks` key's command, `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, exited 0 over the tree. The suite beyond those two directories, the repository-wide lint and the typecheck are the broad gate's, the second row of `gaps.md` `## Not verified`.

**The census.** No unit is only renamed or moved.
