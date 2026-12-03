# Inspection: 1796312028-the-core-cap-holds-at-real-plugin-roots

Audited at `968eaf554` against `58ba5c799`, the commit `release/next@{upstream}`, `origin/release/next` and `release/next` each resolve to. This run audits again after the block at `dd9a77146` withheld. The broad run of `trail/gate.md` is `5abf7e731`, an ancestor of HEAD, and `git log --ignore-submodules=none --no-merges --name-only 5abf7e731..HEAD ^58ba5c799` names three commits after it, each touching one file under the work item's directory: `dd9a77146` (`trail/gate.md`), `608664ab4` (`inspection.md`) and `968eaf554` (`routing.md`). `agentic pr-body <item> --body <file> --base 58ba5c799 --check` exited 0 on the body file the prompt names, written at `968eaf554`. `trail/gate.md` holds no line naming a file `failing in one run of two`. No `trail/rounds/` record exists (`routing.md` `Review`: `straight to the PR`), and `chain_check.py --baseline 58ba5c799 --inspecting` names no close owing the inspector's confirmation. Git carries no `agentory/parity.json`, so no comparison with an original is owed.

Since `dd9a77146`, `git diff dd9a77146 HEAD` changes `inspection.md` and one sentence of `routing.md` *Why this way*, the Review bullet, and nothing outside the work item's records. This run re-ran the claims of that sentence. The rows marked *at `dd9a77146`* were re-run by the earlier block's run, and no commit since touched their coordinates.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| Read at `58ba5c799` with `lib/core.py#whole`, the root enters the output once, one character of output for each character of root | `routing.md` *Why this way*, Review bullet (rewritten in `968eaf554`) | `python3 -I measure.py <clone at 58ba5c799>` in `inspector-2/`, building the output as `tests/lib/test_core.py` builds it, at roots of 100, 141, 199, 200 and 201 characters, counting the root's occurrences | holds: the root occurs once in each output; 9,647, 9,648 and 9,649 at 199, 200 and 201 |
| At a root of 200 characters the tree's core gives 9,648 characters, 352 under the cap | `routing.md` *Why this way*, Review bullet (rewritten in `968eaf554`) | the same run; `git diff --quiet 58ba5c799 HEAD -- skills/core/SKILL.md` | holds: 9,648, `CAP` 10,000, 352 under it; the core is unchanged between `58ba5c799` and HEAD (exit 0), so the reading holds at HEAD |
| No other sentence of the records states the old wording | `968eaf554` commit body, *Search* and *Left unchanged* | `git grep -n -i -e "250" -e "prints whole" -e "up to about" -e "core.py#rendered" -e "9,648" -e "352" HEAD -- <the work item's directory> ':!inspection.md'` | holds: `changelog.md:3`, `frame/design.md:12,13,25`, `frame/plan.md:13` and `routing.md:21`, each agreeing with the 9,648 and 352 at 200; `frame/design.md:12` cites `rendered` beside `whole` for G1, which the run above bears out. A sample, as rule 19 calls it |
| The case passes at the new length (S1) | `trail/phases/phase-1.md` *What this phase found*, first bullet | `uv run --no-project tests/run_tests.py tests/lib/test_core.py -q` in a scratch clone | holds at `dd9a77146`: exit 0, 23 passed |
| Seen red (S2): with 362 characters appended to the core, the case fails at `ROOT_ROOM` 200 and passes at 100 | `trail/phases/phase-1.md` *What this phase found*, second bullet | 362 `x` characters appended to `skills/core/SKILL.md`, the case run with HEAD's `lib/core.py` and with `58ba5c799`'s | holds at `dd9a77146`: exit 1 at 200 on 10,010 characters against a cap of 10,000, exit 0 at 100. The record quotes 10,012, two above what 362 appended characters give; the record does not name the text appended, so the two characters are read as a separator it did not count, and the claim stands |
| No other text states the old length | `trail/phases/phase-1.md` *What this phase found*, third bullet | `git grep` on `ROOT_ROOM`, `root of 100`, `100 characters`, `plugin root of`, `root length`, `root of [0-9]` outside `agentory/threads` | holds at `dd9a77146`: `CONTRIBUTING.md:541-542` names the constant and no value. A sample |
| G1, G2: one character of output for each character of root; 9,548 at 100, 9,589 at 141, 9,648 at 200 | `frame/design.md` *Grounding* G1, G2 | the `whole` run of this block, at `58ba5c799` | holds: 9,548, 9,589, 9,648 |
| G3: the profile-directory root is 141 characters, the default root 58 | `frame/design.md` *Grounding* G3 | `printf %s <root> \| wc -c` on both roots | holds at `dd9a77146`: 141 and 58 |
| The tree's core prints whole at a 200-character root with 352 to spare, 59 above the longest root known | `changelog.md` *Fixed*; `frame/design.md` *Scope* Out | the `whole` run of this block | holds: 10,000 − 9,648 = 352; 200 − 141 = 59 |
| The small change's first judged clause: a case fails with the change taken out | `routing.md` *Why this way*, Review bullet; `skills/implement/orchestration.md` *A small change* | the seen-red run | holds at `dd9a77146`: the grown core fails at HEAD's length and passes at the base's |
| The small change's second judged clause and its count: one file outside the tests, well under 50 lines, no format another program reads changes | `routing.md` *Why this way*, Review bullet | `git diff --ignore-submodules=none --stat 58ba5c799...HEAD -- ':!agentory/threads'`; `git grep -n ROOT_ROOM HEAD` at `dd9a77146` | holds: `lib/core.py` alone, 6 lines added and 2 removed; the constant is read by `tests/lib/test_core.py` and `lib/core.py`'s comments alone |
| No removal stands in the tree | `frame/design.md` *Removes*; `changelog.md` | read | holds: both name no removal |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | `ROOT_ROOM` reads 200, 59 above the 141-character root known, with its source in the comment; the case refuses a core whose output reaches `CAP` at 200; nothing is cut, 352 characters to spare | the issue's *Asked* and both *Done when* items; the diff; the measurements above; the plan's *Alternatives considered* (292 left at 260) | none |
| the build | `lib/core.py#ROOT_ROOM` = 200 with a comment naming the 141-character root of 2026-12-04 and #1813 (`ee466fdac`); `phase-1.md` records S1 and S2 | the design's *Scope* items 1 and 2; the plan's phase row, whose Status names `ee466fdac`; the re-runs above | none, beyond the two characters of the quoted figure in the seen-red bullet noted above |
| the last round | none: `routing.md` answers `Review` with `straight to the PR` | — | — |
| the changelog | the case now measures at a 200-character plugin root, 59 above the longest known; the core prints whole there with 352 to spare, nothing cut | the design, the build, HEAD | none |
| the orchestrator's part of the pull request body | `pr.md`: `Closes #1813`, the prefix judgment's `Judgment` and `Grounds` cells quoted from `frame/plan.md` *Judgments of the run*, the attribution line; no question row, no framer's judgment left standing, one language. The orchestrator's other account, `routing.md` *Why this way*, now says the change is small (one file outside the tests, under 50 lines, a case failing at the new length, no format another program reads), and that at a 200-character root the core gives 9,648 characters, 352 under the cap | the issue (a fix the item closes); the plan's row, quoted word for word; the list `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* gives; the Review bullet agrees with G1, G2, the design's *Scope* Out, the plan's chosen row, the changelog and the `whole` run of this block | none. The sentence the block at `dd9a77146` withheld on ("prints whole at roots up to about 250 characters") no longer stands in `routing.md` |

```iadd
target: dd9a77146 against 58ba5c799
Verdict: withheld reason: routing.md *Why this way*, the Review bullet (the orchestrator's account), says "the tree's core prints whole at roots up to about 250 characters"; at HEAD dd9a77146, as at 58ba5c799 whose core it shares, lib/core.py#rendered prints the core whole as an installed plugin's own up to a 551-character root (9,648 characters at 200, 352 to spare), which frame/design.md G2 and frame/plan.md *Alternatives considered* (292 characters left at 260) also state, so the sentence contradicts HEAD and both frame files
```

```iadd
target: 968eaf554 against 58ba5c799
Verdict: cleared
```
