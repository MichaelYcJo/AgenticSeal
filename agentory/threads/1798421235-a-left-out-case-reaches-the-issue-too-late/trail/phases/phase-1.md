# Phase 1: 1798421235-a-left-out-case-reaches-the-issue-too-late

## What this phase found

The frame held: each path, section and statement it names stood at the commit it read, and no departure from it was made. No unit of code is added, so no `agentic mutate` run was taken. No seam is moved or removed: each assertion the change reworded was replaced by one of the new sentence.

Gaps of the frame filled, read by the orchestrator:

- H4 sends each row to be filled once and does not say what follows where the row still lacks the content. The section says it is then decided as built, or keeps `open`, as H3 and scenario A5 treat a row that cannot be deferred.
- `frame/design.md` `## Rule changes` adds a rule to the paragraph on the frame's reading in `docs/running/the-agent-set.md`, which said "no check reads it" and had no `check:` line. A case now pins the paragraph, so the sentence reads "no script reads it" and the paragraph ends with that case's `check:` line.

Choices from the `left to the build` rows of `frame/plan.md`, read by the finding round:

- Wording: the build's sentences are as the diff holds them. One paragraph each on a row that stopped between the two writes (A9) and on a missed exception (A10) stands after the two bullets of *Each case left out is decided before the build*.
- Cases: six new cases at the end of `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, and the reworded assertions in the cases already there.
- Further statements of R1 to R4 outside `docs/`: none found beyond the rows the frame's tables hold.

Each new and each changed case was seen red with the texts as the frame's commit holds them:

```
agentic red --from be51ba0ff --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:randomly" templates/records/sdd-design.md skills/implement/frame-reading.md skills/implement/framing.md skills/implement/decisions-after-the-frame.md docs/running/the-agent-set.md
agentic red: red (exit 1 with the paths as be51ba0ff holds them, exit 0 at HEAD e54760916; 0 of 5 paths did not stand at be51ba0ff, and 0 files of HEAD's were taken out; 3.4s)
```

The account of the search for each fact the change rewrote (R1 to R4, and the bound of one exchange):

```
git grep -n -i -E "What the tree gives in it once|(third|fourth|fifth|sixth) (says what a person|gives a reason that|names what handling|reads .open. until)|(what )?handling (it|the case) would (take|add)|a row of that table that does not" -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E "rewrites that item|item excepts|orchestrator deferred|time with its|time it gives is before|decision made before the build|written before the build|decides each before the build" -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E "holds such cases and nothing|message after (it may|the exchange)|(case|except a case) (it )?decide[sd] as( built|$)|as built and nothing|decides as built before|both go to the framer|as built is no proposal|rows? to fill|to be filled" -- . ':!agentory/threads' ':!docs/experiments' ':!tests'
git grep -n -E "Handle a case in which|harm comes" -- . ':!agentory/threads' ':!docs/experiments' ':!tests'
git grep -n -i -E "one exchange|one message each way|message to the framer|Decision.? cell" -- skills agents templates docs README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'
```

Lines left standing that are neither rewritten nor a `stands` row of the frame's tables:

- `docs/running/the-agent-set.md`, "settled with the framer in one exchange" and "One exchange bounds the proposals": a row to fill is no proposal, so the bound holds.
- `skills/implement/frame-reading.md`, "framer in one exchange" and "One exchange is the bound of the proposals": the same.
- `skills/implement/framing.md`, "answered in one exchange" and "The exchange of proposals is one message each way": the same.
- `skills/implement/fold-and-reframe.md`, "has you answer a proposal": it speaks of proposals alone.
- `skills/code-review/SKILL.md`, "`should` where only the harm comes": the severity of a round's finding, which the work does not change.

Cases that drive another program: none in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose added and changed cases read files of the tree, two of them through `agentic section` run to its exit.
