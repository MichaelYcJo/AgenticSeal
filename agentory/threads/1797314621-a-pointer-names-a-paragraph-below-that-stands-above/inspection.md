# Inspection: 1797314621-a-pointer-names-a-paragraph-below-that-stands-above

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The narrow set passes at the commit: `tests/behaviour/test_docs_line_wrap.py` and `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`, 65 passed | `trail/phases/phase-1.md:13-16` | none run by the inspector; both files are in the suite the `Broad gate` key's command runs | holds: the broad run of `trail/gate.md` at the audited commit `a896cd0b` answered it, a run block with no `on-base:` and no `on-base-by-hand:` line (read) |
| The `Fast checks` command exited 0; `agentic rules --check` printed one `not read` line on `skills/agent-contract/SKILL.md:343` and "all 223 check lines in 75 rule files hold." | `trail/phases/phase-1.md:18` | `bin/agentic layout --check tests` and `bin/agentic rules --check` in `<root>`, the two parts the `Broad gate` key's command does not run; the ruff parts are the broad run's | holds: layout exit 0, "204 files read, 0 refused"; rules exit 0 with the same `not read` line and "all 223 check lines in 75 rule files hold." (executed) |
| No case reads the pointer's words: the search prints no line of a case that reads this sentence | `frame/plan.md:8` | `git -C <root> grep -n 'paragraph below\|recorded run' 16eade50 -- tests`, and the same at HEAD | holds: two lines print at both commits, `tests/behaviour/test_the_inspector_inspects.py:943` (the inspector's closing paragraph) and `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py:128` (a docstring), neither reading this sentence (executed) |
| The quoted opening words are the opening of one paragraph of the template, and the pointer holds them | `trail/rounds/round-1.md:15` | `git -C <root> grep -n -F "fail at the base is" HEAD -- templates` | holds: lines 467 (the paragraph's bold opening) and 537 (the pointer) alone (executed) |
| The old pointer "below on a recorded run" no longer stands in the tree (the removal the changelog names) | `changelog.md:3` | `git -C <root> grep -n -F "below on a recorded run" HEAD` | holds: the words stand only in work items' records, this one's and #1985's `inspection.md`, and in no shipped file (executed) |
| Every other pointer by direction in `templates/setup/config.md` points the right way | `trail/phases/phase-1.md:9`, `changelog.md:3` | `grep -n -i 'above\|below' templates/setup/config.md` and `grep -n -i 'next paragraph\|further down\|earlier\|following paragraph\|preceding' templates/setup/config.md` at HEAD, each listed line read against the section headings and table lines | holds: each listed pointer finds its target where it says, among them line 114 and 125 (the language key of the section above), 310 (the reading above), 419 ("the table below", the table of words the paragraph opening at 434 describes), 426 (the exception at 467), 535 (the second run that passes, at 424-425); lines 92, 94 and 517 are no pointers. A sample: a pointer worded otherwise is not listed (executed) |
| `## Removes` reads nothing | `frame/design.md:35-38` | `git -C <root> diff --ignore-submodules=none --stat 16eade50...HEAD` | holds: the diff outside the records changes two lines of `templates/setup/config.md` and removes no case, check or rule sentence (executed) |
| The confirmations `chain_check.py` owes the inspector | `skills/code-review/scripts/chain_check.py#CONFIRMATION_OWED` | `python3 <plugin>/skills/code-review/scripts/chain_check.py --baseline 16eade50 --root <root> --inspecting`, `<plugin>` being the installed plugin's root | holds: exit 0, no confirmation owed; it names only the gate record and `inspection.md` as not yet carried (executed). Round 1 holds no finding, so no close is read |

## The outgoing records

| Record | What its reader acts on | Read against | Result |
|---|---|---|---|
| `frame/design.md` `## Rule changes` | the settle reads that no rule changed | the diff at HEAD: two lines of `templates/setup/config.md`, a pointer's words | holds: the rule both paragraphs state is unchanged |
| `frame/design.md` `## Removes` | the merge reader reads that nothing is removed | the diff at HEAD | holds: no case, check or rule sentence removed |
| `frame/plan.md` *Phases* row 1, Status `b0875abc` | a script reads the phase's commit | `git -C <root> log` at HEAD | holds: `b0875abc` is on the branch and changes `templates/setup/config.md`; `trail/phases/phase-1.md` stands for it |
| `frame/plan.md` *Operational impact* | a deployer reads that nothing is owed | the diff at HEAD and #1999 | holds: one sentence of a template, no version move |
| `frame/plan.md` *Judgments of the run*, the prefix row `docs:` (added at `a896cd0b`, after round 1's target, read here as the records' change no round read) | the pull request body quotes it; the title takes the prefix | the diff at HEAD and #1999's title | holds: the change is prose only in a template, and #1999's title takes `docs:` |
| `frame/questions.md` | the body copies rows a person answers | #1999 | holds: no row, and #1999 fixes the change with one *Done when* item |
| `changelog.md` | the release note | `templates/setup/config.md:534-538` and `:467` at HEAD, and #1999 | holds: the sentence now reads "the paragraph above opening **A run that failed only in files that fail at the base is recorded** states", the paragraph at 467 opens with those words and stands above it in the same section; the claim on the other pointers holds by the row of `## Claims re-run` above |
| `gaps.md` `## Not verified` | the settle reads what stands open | HEAD | holds: no row stands open; the narrow tests and the `Fast checks` parts were re-run above |
| `routing.md` `Implementation` `crafter` | the chain reads a frame and a phase record | the work item at HEAD | holds: `frame/design.md` and `frame/plan.md` with one phase row stand, and `trail/phases/phase-1.md` stands for it |
| `routing.md` `Review` `through the review chain` | the chain reads one round | the diff at HEAD | holds: a one-sentence prose change fits the route; `trail/rounds/round-1.md` reads `16eade50..bb32e242`, and only records follow it |
| The frame against #1999 | the build and every round read it | #1999 *Done when*: "The sentence points to the paragraph where it stands." | holds: Scope item 1 is the *Done when* item; Scope item 2 reads the class in the same file, which the issue does not bar |
| #1999 *Done when* | the owner reads the issue closed | `templates/setup/config.md:536-538` at HEAD | holds: the sentence points "above", by the opening words of the paragraph at line 467, which stands above it |
| `trail/gate.md` | the check reads the broad run at HEAD | the audited commit `a896cd0b` | holds: its one run block names `a896cd0b against 16eade50`, with no `on-base:` or `on-base-by-hand:` line and no `failing in one run of two` line; `git log --ignore-submodules=none --no-merges --name-only a896cd0b..a896cd0b ^16eade50` lists nothing |
| `agentory/parity.json` | a parity comparison is owed under `straight to the PR` | `git -C <root> ls-files agentory/parity.json` | not owed: git carries no such file, and the route is the review chain |

```iadd
target: a896cd0b against 16eade50
Verdict: cleared
```
