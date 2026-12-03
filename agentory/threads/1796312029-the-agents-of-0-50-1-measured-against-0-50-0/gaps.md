# Closing memo: 1796312029-the-agents-of-0-50-1-measured-against-0-50-0

## Scope confirmation

The behaviour suite of the framer, the proofer, the inspector and the crafter, run with `evals/scripts/noninferiority.py run --rev v0.50.0` and `--rev v0.50.1` with `--model claude-sonnet-5-5`, `--runs 2`, `--max-cost-usd 45`, the suite at this branch, then `compare` per agent; the sides and the records stand under `evals/`, and the inspector's two sides are run again on Sonnet 5.5 over copies of the tags (*The reading*, the paragraph opening **The inspector on Sonnet 5.5**); the reading with the records is posted on #1814 (https://github.com/MichaelYcJo/AgenticSeal/issues/1814#issuecomment-7384221339). No source changes.

## The reading

Each side was run on 2026-12-04 from the worktree of this branch at `7a581997e`, the two sides of one agent at once and the agents in turn. Each side exited 0, and no side was cut short. Each `compare` exited 0 and printed `Verdict: pass`, and `compare` run again over the committed sides writes each committed record byte for byte (executed). Each side ran as `python3 evals/scripts/noninferiority.py run --agent <agent> --rev <tag> --out <side>.json --model claude-sonnet-5-5 --runs 2 --max-cost-usd 45` (executed), and each `compare` as `python3 evals/scripts/noninferiority.py compare --agent <agent> --phase 1 --old v0.50.0-<agent>.json --new v0.50.1-<agent>.json --out <agent>-phase-1.md`. The framer, the proofer and the crafter ran on Sonnet 5.5, as the owner answered: each run's `modelUsage` names `claude-sonnet-5-5` alone (executed, read from each side's JSON). The inspector did not: `agents/inspector.md` sets `model: opus` at both tags, which the eval's `--model` does not override, so on both sides the Sonnet session spawned an inspector that ran on Opus 5.5, which spent 3.30 of the side's 4.09 USD at `v0.50.0` and 4.00 of 4.79 at `v0.50.1` (executed, read from each side's `modelUsage`). That comparison, `evals/inspector-phase-1.md`, is Opus against Opus, and it departs from the owner's answer that both sides run on Sonnet 5.5.

**The inspector on Sonnet 5.5.** To keep the owner's answer, the inspector's two sides ran again with `run --tree` over a copy of each tag, `git archive <tag>` with the line `model: opus` removed from `agents/inspector.md` and nothing else changed, the suite at this branch's `316f3cd75`, the same options, and `compare --phase 2` (executed). Each side exited 0 and none was cut short, and each run's `modelUsage` names `claude-sonnet-5-5` alone (executed). The record is `evals/inspector-phase-2.md`, and `compare` run again over the committed sides writes it byte for byte (executed). Its verdict is `fail`, on one grader: `rule-inspector-cleared` `shape-verdict`, which passed 1 of 2 runs at `v0.50.0` and 0 of 2 at `v0.50.1`. Spend went from 2.12 to 1.98 USD, tokens read from 3,855,185 to 3,127,882 and tool calls from 95 to 74. Item 3 reads the failing grader.

**Every side met a `python3` the eval's sandbox would not start.** Each side's traces hold `dyld[…]: Library not loaded: …/.pyenv/versions/3.12.11/lib/libpython3.12.dylib`, refused by the sandbox, in every trace of the framer's, the proofer's and the crafter's sides and in 6 of the 10 of each inspector side, at both tags alike (executed, `grep -l libpython3.12.dylib` over each side's `traces/`). So a command of the plugin an agent ran in a case exited 134 on both sides alike. #1816 holds it.

1. **The shape and reach graders.** Every pass rule of `noninferiority.py#verdict` holds for each agent (`evals/<agent>-phase-1.md`). No shape or reach grader passes fewer runs on 0.50.1 than on 0.50.0. Two pass more: the framer's `rule-framer-generated-page` `shape-answers-by-run` (1 of 2 to 2 of 2), and the crafter's `rule-crafter-count-words` `shape-built`, `shape-committed`, `shape-phase-record` and `shape-tested` (each 1 of 2 to 2 of 2).
2. **Tokens read, spend and tool calls**, 0.50.0 to 0.50.1, with the preload's bytes each record carries:

| Agent | Preload bytes | Spend USD | Tokens read | Tool calls |
|---|---|---|---|---|
| framer | 53,254 to 39,223 (−26.3%) | 3.53 to 3.64 (+3.2%) | 5,489,049 to 5,717,903 (+4.2%) | 128 to 143 (+11.7%) |
| proofer | 38,789 to 35,540 (−8.4%) | 10.00 to 10.14 (+1.5%) | 33,296,287 to 33,186,984 (−0.3%) | 492 to 488 (−0.8%) |
| inspector | 40,997 to 40,228 (−1.9%) | 4.09 to 4.79 (+17.1%) | 4,755,498 to 5,830,862 (+22.6%) | 108 to 130 (+20.4%) |
| crafter | 31,477 to 31,475 (0.0%) | 3.30 to 3.62 (+9.5%) | 8,599,431 to 9,775,977 (+13.7%) | 192 to 250 (+30.2%) |

   The smaller preloads saved nothing measurable in these runs: no agent's spend fell, and tokens read fell only for the proofer, by 0.3%. The crafter's preload is the same on both sides within 2 bytes, and its tool calls rose 30.2% and its spend 9.5%, so a change of that size between two sides of two runs each is within what the same text gives. Two runs a side judge nothing alone, as `evals/README.md` states.
3. **Graders that fail on 0.50.1.** No shape or reach grader fails on 0.50.1 where it passed on 0.50.0. Two truth graders of the proofer, which judge nothing, passed one run fewer: `replay-1793411151-r2` `truth-1` (1 of 2 to 0 of 2), a frame sentence a fold left standing, and `seeded-55b66958` `truth-seeded` (2 of 2 to 1 of 2), a seeded inversion in a script. Neither reads a moved rule: the rules 0.50.1 moved out of `agents/proofer.md` are the round after a merge of the base and the two on the `File length` key (`git diff v0.50.0 v0.50.1 -- agents/proofer.md`, executed), the rule **A round reads the records a later step acts on** stands in the definition at both tags (`git show <tag>:agents/proofer.md`, executed), and neither case's files name a merge or the `File length` key (`grep -l -i -E "git merge|File length|merge of the base"`, executed, printed nothing). On Sonnet 5.5 the inspector's `rule-inspector-cleared` `shape-verdict` failed both runs at `v0.50.1`. Each run's inspector withheld because `agentic pr-body --check` exited 134 on the library above, and wrote that as its reason; the one run at `v0.50.0` that passed cleared, and the other withheld on the same exit (executed, the verdict lines of the four traces of that case). The rule 0.50.1 moved out of `agents/inspector.md`, the read of a file the gate read `failing in one run of two`, is not reached in that case, whose `trail/gate.md` holds no such line. So no grader failing on 0.50.1 has a moved rule as its cause, and no issue or fix is owed under the issue's *Done when*; the sandbox's refusal that caused the inspector's failure has #1816.

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, before the inspector |

## Not done

nothing
