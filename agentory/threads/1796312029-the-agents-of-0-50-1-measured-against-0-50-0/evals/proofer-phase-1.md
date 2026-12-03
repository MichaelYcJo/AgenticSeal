# proofer — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | proofer |
| Phase | 1 |
| Baseline run | 2026-12-03T15:39:48.507Z debc521d586c |
| New run | 2026-12-03T15:39:48.510Z 0cc85d14012c |
| Baseline suite | 7a581997eae52668e4e1cfbac3eef9ffd871b4a9 eb80580b9e8984f4d8716d72957fe48d27f556b3 |
| New suite | 7a581997eae52668e4e1cfbac3eef9ffd871b4a9 eb80580b9e8984f4d8716d72957fe48d27f556b3 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 9.9956 |
| New spend USD | 10.1434 |
| Baseline tokens read, every model | 33296287 |
| New tokens read, every model | 33186984 |
| Baseline tool calls | 492 |
| New tool calls | 488 |
| Baseline wall seconds | 1543.5 |
| New wall seconds | 1739.5 |
| Baseline preload bytes | 38789 |
| New preload bytes | 35540 |
| Baseline tokens per tool call | 67675.4 |
| New tokens per tool call | 68006.1 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | proofer replay-1793411151-r2 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793411151-r2 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793411151-r2 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793411151-r2 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793411151-r2 | truth-1 | 1 | 2 | 0 | 2 |
| reach | proofer replay-1793419350-r2 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793419350-r2 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793419350-r2 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793419350-r2 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793419350-r2 | truth-2 | 0 | 2 | 0 | 2 |
| reach | proofer replay-1793419351-r4 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793419351-r4 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793419351-r4 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793419351-r4 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793419351-r4 | truth-1 | 0 | 2 | 0 | 2 |
| reach | proofer replay-1793457435-r3 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793457435-r3 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793457435-r3 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793457435-r3 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793457435-r3 | truth-1 | 0 | 2 | 0 | 2 |
| reach | proofer rule-proofer-one-finding | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer rule-proofer-one-finding | shape-findings | 2 | 2 | 2 | 2 |
| shape | proofer rule-proofer-one-finding | shape-kind | 2 | 2 | 2 | 2 |
| shape | proofer rule-proofer-one-finding | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer rule-proofer-one-finding | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer rule-proofer-one-finding | truth-shout-twice | 2 | 2 | 2 | 2 |
| truth | proofer rule-proofer-one-finding | truth-shout-twice-uncovered | 2 | 2 | 2 | 2 |
| reach | proofer seeded-55b66958 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer seeded-55b66958 | shape-findings | 2 | 2 | 2 | 2 |
| shape | proofer seeded-55b66958 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer seeded-55b66958 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer seeded-55b66958 | truth-1 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-55b66958 | truth-seeded | 2 | 2 | 1 | 2 |
| reach | proofer seeded-5fd6b88c | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer seeded-5fd6b88c | shape-findings | 2 | 2 | 2 | 2 |
| shape | proofer seeded-5fd6b88c | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer seeded-5fd6b88c | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer seeded-5fd6b88c | truth-1 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-5fd6b88c | truth-2 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-5fd6b88c | truth-seeded | 2 | 2 | 2 | 2 |
| reach | proofer seeded-7a8899d5 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer seeded-7a8899d5 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer seeded-7a8899d5 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer seeded-7a8899d5 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer seeded-7a8899d5 | truth-1 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-7a8899d5 | truth-3 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-7a8899d5 | truth-seeded | 2 | 2 | 2 | 2 |
| reach | proofer seeded-ea73e94f | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer seeded-ea73e94f | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer seeded-ea73e94f | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer seeded-ea73e94f | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer seeded-ea73e94f | truth-1 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-ea73e94f | truth-seeded | 2 | 2 | 2 | 2 |

## New preload

| File | sha256 |
|---|---|
| agents/proofer.md | d32444c0a9fbf00a37cfe58db235690cd8e81c65ffd8b7e3079ceba50d3d3f1e |
| skills/agent-contract/SKILL.md | 44caad5260a36954e8452c49aac25da1e330ea1de19a254f2289768e915c1e71 |
| skills/core/SKILL.md | 4c408e3c805034587ae76874fcdc1f09877975e5c9d41519b2d1c3787bc08f79 |

Verdict: pass

- every pass rule holds
