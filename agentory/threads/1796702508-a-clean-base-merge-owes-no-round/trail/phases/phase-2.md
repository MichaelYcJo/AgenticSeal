# Phase 2: 1796702508-a-clean-base-merge-owes-no-round

## What this phase found

**The frame held against the tree.** Each coordinate of `frame/design.md` *Grounding* that phase 2 builds on was opened at the phase's start (`d3f1ef6e7`): `run_path.py#_asked` and its two callers `_round_owed` and `_gate_owed`, `_lapsed`'s call of `lib/merged_base.py#second_parent`, and the cases G3 names. No *no* to report. `frame/keep-1.txt` is phase 1's search and phase 2 added no kind to it.

**Decisions taken from `left to the build` rows** (judged against `frame/plan.md` *Alternatives considered*, read by the proofer of the round after this phase):

- The drawing's three readings share one unit for the base only in part: `_asked` now returns the base it asked with, `lib/merged_base.py#second_parent` where that gives one, otherwise the base the caller passed, and both arms' askers take it from there. `_lapsed` keeps its own call, since it falls back to the verdict's base and not to a round's, and its sentence on why it cannot read stays its own.
- A failure of git while the base is read (`GITCMD.Failed`) is a reason in `_asked`'s `why`, so the records arm's asker draws the round from the closes' words with the line on stderr, and the broad gate arm's asker draws no run, as S9 states.

**Departures from the frame:** none.

**What was shown red.** The S1 case, `test_refuses_a_round_and_a_gate_for_a_clean_merge_of_a_moved_base`, and the one run as the script runs, `test_accepts_a_clean_merge_of_a_moved_base_drawn_by_the_script_itself`, failed against `34f0d451e`'s `run_path.py` and `lib/merged_base.py`, restored by contract rule 22's scratch-index form (2 failed, 1 passed over `-k "drawn_by_the_script or clean_merge_of_a_moved_base"`, the passed one being the older lapse case). The two S9 cases failed against the code before the edit, since the base the stub gave was not read. The S2 case of the drawing and the S10 case passed against the old code: S2 because the base's merge with a resolution by hand read as the branch's commits there, S10 because a merge before the records names a base that holds no commit after them. Both pin what the rewrite must keep, and neither claims red.

**Mutation run** (`agentic mutate skills/code-review/scripts/run_path.py`, three `--replace` pairs, `--tests "bin/test tests/skills/test_run_path.py -x -q -p no:xdist -k '<the five cases>'"`, at `ca22d37e4`): 3 mutants, 3 red, 0 survived. The mutants were the merged base dropped for the record's own, the `GITCMD.Failed` handler replaced by `pass`, and the merged base replaced by `None`.

**S1 on the real path.** `test_accepts_a_clean_merge_of_a_moved_base_drawn_by_the_script_itself` runs `skills/code-review/scripts/run_path.py <item>` as a subprocess, the script `agentic path` runs, in a repository built as G3 builds it, with round 1's one finding closed `fixed`, a run of the gate and a `withheld` verdict, then a clean merge of a base that gained a commit. Its drawing's last steps are `gate 1`, `inspection 1`, `inspection 2 now`, with no round and no run of the gate after the verdict, exit 0 and an empty stderr.

**Suite.** `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/skills/test_pr_body.py tests/hooks/test_ask_under_automation.py -q`: 374 passed, run at `7b39a80a4`. `ruff format` and `ruff check` over the three changed code files ended clean. `lib/merged_base.py` gained only the sentence that the drawing asks the two arms with it, so `tests/lib/test_merged_base.py` stayed green with no edit.

**S11.** The path section of `agentic pr-body` asks neither arm; `tests/skills/test_pr_body.py` and the section's cases of `test_run_path.py` stayed green with no edit.

**Lines the build left to the settle.** The four `## Rule changes` operations of `frame/design.md` are not applied to `docs/` by this phase either, as the plan's phase 1 *Verified by* cell states for the settle after the release.
