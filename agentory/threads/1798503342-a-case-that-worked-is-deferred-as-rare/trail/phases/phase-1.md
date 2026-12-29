# Phase 1: 1798503342-a-case-that-worked-is-deferred-as-rare

## What this phase found

The frame holds against the tree at `7b53bb676`: each path and statement its tables name stands as they say, and no departure from it was made.

**Choices the frame left to the build.**

- The wording outside H1's fixed words. The first bar now reads "something that worked at the base stops in it" in place of "no longer does in it", so that the bar and the cell of a deferral use one word, as the first row of `frame/design.md` `## Rule changes` does.
- The order inside the section is the order in which the orchestrator acts: the bars, the cell for the base and the row to fill, then the weighing, the two bullets, the rule on a cell without H1's words, and H2 and H3. `frame/design.md` *Scope* item 1 asks the weighing to come after the list, and it stands after the two paragraphs on the base's cell too.
- "How rare the state is counts in that weighing, and in no bar" states S3 and S1 where the weighing is read.
- What a message may hold and how many go stand once, in the paragraph on a barred row. The row-to-fill paragraph and the *Built* bullet point to it, and the paragraph of `skills/implement/framing.md` states what the framer receives.
- The cases: the changed cases keep their names, and each of S1 and S2, S3, S4, S5 in the section, S5 in `framing.md`, and *Scope* item 5 has a new case.
- Further statements of R1 and R2 that the frame's searches do not print: the search below found none.

**Seen red.** Typed:

```
agentic red --from 7b53bb676 --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist" skills/implement/frame-reading.md skills/implement/framing.md docs/running/the-agent-set.md
```

Its last line, at HEAD `5142d0b91`, with 11 cases failing, the changed and the new ones: `agentic red: red (exit 1 with the paths as 7b53bb676 holds them, exit 0 at HEAD 5142d0b91; 0 of 3 paths did not stand at 7b53bb676, and 0 files of HEAD's were taken out; 1.0s)`

**Seam.** The change moves the bars and removes the second statement of the bar on the base, which a case held. Three breaks of `skills/implement/frame-reading.md`, each red against `tests/text/test_a_case_the_frame_leaves_out_is_run.py`: the first bar replaced, "however rare the state is" taken out, and H1's words taken out of the cell's form.

```
agentic mutate skills/implement/frame-reading.md --replace "- something that worked at the base stops in it." "- nothing stops in it." --replace "A bar holds whatever handling the case would take, however rare the state is," "A bar holds," --replace "worked at the base and stops: nothing; <grounds>\`" "<grounds>\`" --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -x -q -p no:xdist" --out "<scratch>/mutants-frame-reading"
```

Last line: `agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.3s)`

**The two reads.** The facts changed: when the orchestrator weighs and when a bar holds, the wording of the first bar, the form of a deferral's cell, what a message before the build holds, and what bounds the messages.

```
git grep -n -E "against who meets|no longer does(,|$| in it|\")|longer did|that bar does not|a bar below|below holds of it|<home>: <grounds>|<grounds>.\",|one of these (holds|bars)|is barred and not|under (a|no) bar|row above (holds|\")" -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E "to fill and nothing|and rows to fill|to fill, and( |$)|to fill and cases|bounds the proposals|neither a loop|(is|and is) again decided|goes in a message|decided as built, which is a|Handle each case decided|the messages that" -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E "no longer does|no longer did|<home>|against who meets|to fill|bounds the|one exchange|cases decided as built|decided as built" -- . ':!agentory/threads' ':!docs/experiments' ':!tests/text/test_a_case_the_frame_leaves_out_is_run.py'
git grep -n -E "deferred|\bbar\b|\bbars\b|barred" -- . ':!agentory/threads' ':!docs/experiments' ':!tests' ':!skills/implement/frame-reading.md'
grep -n -E "above|below" skills/implement/frame-reading.md
```

Places printed that stand, beyond those the frame's tables name as `stands`:

- `skills/implement/frame-reading.md`, the paragraphs on the reading and on an `open` row: each "one exchange", "above" and "below" points at text that still stands on that side.
- `skills/code-review/SKILL.md`, "and no longer does": the round's criterion for a finding, which this work leaves as it is.
- `skills/implement/SKILL.md`, `templates/records/sdd-gaps.md`, `agents/inspector.md` on a `deferred` case: they read the cell's first word, which stays.
- `skills/implement/fold-and-reframe.md`, on the one exchange: it is about a proposal, which stays one exchange.
- `skills/verify/scripts/session_cost.py`, `lib/`, `.github/scripts/`, `docs/forms/`, `docs/running/the-run.md`, `skills/code-review/the-rounds.md` and the other places the fourth search prints for `deferred`: a finding's verdict or a phase's Status, not a left-out case.

**What the next party needs.** Runs A and B are open rows of `gaps.md`. Round 1 is not spawned before them (`frame/plan.md` *Phases*).

Cases that drive another program: none
