# Phase 1: 1798276100-a-frames-as-today-passes-a-regression

## What this phase found

**Departures from the frame.**

- Item 2 of `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* does not repeat the text added to `templates/records/sdd-gaps.md`. The two carry the same meaning in different words, since `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused the frame's sentence in both files. The case of row A12 reads each file's own words.
- The second rule of `## Rule changes` says the finding round "raises the ones that are not deferred within the limits". `docs/running/the-agent-set.md` says it raises, among those, the ones in which the issue is not met, its harm comes or something that worked is broken, since a case that gives none of the three is not raised. The fourth rule's "since the issue's item excepts it" is written in `docs/running/the-run.md` with the condition that the deferral departs from an item, since only then is an item rewritten. Judged against `skills/code-review/SKILL.md` *A case the frame leaves out is run, and the frame's word does not settle it* and the sixth text of `frame/design.md` *The wording*.
- The changelog's headings are `### Fixed` for the `fix` of #2177 and `### Changed` for the `perf` of #2176. No fragment in the tree has a performance heading.

**Gap of the frame filled.**

- A case the orchestrator decides as built, in a reading that proposed nothing, has no commit order of its own: `skills/implement/orchestration.md` puts the reading's row in the frame's commit where the reading proposed nothing, and the framer still has that case to fold. No text was added; the build takes the sentence of `skills/implement/frame-reading.md` that the row is written once the framer has answered. The orchestrator and the round read this.

**For the round.**

- `agents/proofer.md` *Rules* now says a case the frame leaves out passes on the SDD set's word "only through a deferral". `skills/code-review/SKILL.md` also passes it on an owner's answer quoted in `frame/questions.md`, which is a file of the SDD set. The sentence is the frame's seventh text, written as it stands.
- The frame's searches and the ones below are a sample (contract rule 12). No statement was found in other words that still states an old fact.
- `left to the build`: the cases are functions of `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, one for each of rows A1 to A8 and A12, and one for A9 and A10 together. The rules in `docs/running/the-agent-set.md` and `docs/running/the-run.md` are worded by the build.

**Shown red.** No unit adds behaviour and no seam is touched, so no `agentic mutate` run is owed. The new and changed cases of #2177 were seen red:

```
agentic red --from f411818aa --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist" skills/code-review/SKILL.md skills/code-review/the-rounds.md skills/implement/frame-reading.md skills/implement/framing.md templates/records/sdd-design.md templates/records/sdd-round.md docs/running/the-agent-set.md
agentic red: red (exit 1 with the paths as f411818aa holds them, exit 0 at HEAD 5dc89f9ef; 0 of 7 paths did not stand at f411818aa, and 0 files of HEAD's were taken out; 0.8s)
```

The new and changed cases of #2176 were seen red:

```
agentic red --from 5dc89f9ef --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist" agents/proofer.md docs/running/the-agent-set.md docs/running/the-run.md skills/code-review/SKILL.md skills/implement/SKILL.md skills/implement/frame-reading.md skills/implement/framing.md skills/implement/orchestration.md templates/records/sdd-design.md templates/records/sdd-gaps.md
agentic red: red (exit 1 with the paths as 5dc89f9ef holds them, exit 0 at HEAD 26640b765; 0 of 10 paths did not stand at 5dc89f9ef, and 0 files of HEAD's were taken out; 1.1s)
```

**Suites run.** The set of the plan's *Verified by* cell, and then the `Fast checks` key's command:

```
bin/test tests/text tests/behaviour tests/evals tests/lib/test_fields.py tests/lib/test_gaps.py tests/skills/test_chain_check.py tests/skills/test_open_row.py tests/skills/test_gate_records.py -q
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
```

**Account of the search.** The searches of `frame/design.md` R1 to R5, run again after the edits, and the searches on the other names the change carries:

```
git grep -n -i -E "as today|keeps is read" -- agents skills templates docs/running docs/forms docs/layout tests CONTRIBUTING.md
git grep -n -E "grounds pass it|never for a case|whatever the frame says|the harm the issue describes comes|Why it is left out" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "orchestrator edits no( frame.*)?$|as a proposal with its|a proposal with grounds" -- agents skills templates docs CONTRIBUTING.md
git grep -n -F "| the framer |" -- skills docs
git grep -n -E "leaves the issue's decisions" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -E "within reach and|what was not done|Not done section" -- agents skills templates docs tests CONTRIBUTING.md
git grep -n -i -E "later act keeps|later act brings|state where that act|left out is run|case the frame leaves out|cases left out" -- . ':!agentory'
git grep -n -i -E "frame file|edits? (no|the) frame|writes into the frame|is a proposal|only proposes|left[- ]out case|leaves? (a )?case|case[s]? left out" -- agents skills docs/running docs/layout templates CONTRIBUTING.md README.md
git grep -n -i -E "verify the proofer|report before acting|left nothing open|no finding open|finds nothing|found nothing" -- agents skills docs/running docs/layout templates
git grep -n -i -E "frame-reading.md` \*|framer drew|drew the frame" -- agents skills docs/running docs/layout templates
```

Places printed that state one of the facts in part and stand:

- `skills/implement/orchestration.md`, the list of where the orchestrator's acts are stated: it names the reading of the frame at the spawn in `skills/implement/frame-reading.md`, which the file still holds.
- `skills/implement/agentic-route.md` *Under agentic*: it says where the route is read, which the change does not move.
- `skills/verify/orchestration.md`, the row of the reading's counts: a case decided as built is no proposal, so the counts keep their meaning.
