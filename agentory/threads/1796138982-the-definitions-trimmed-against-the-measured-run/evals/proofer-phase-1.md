# proofer — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | proofer |
| Phase | 1 |
| Baseline run | 2026-12-01T14:57:03.458Z 4ceb50483957 |
| New run | 2026-12-01T15:59:48.263Z 43ec15655ff9 |
| Baseline suite | 9ab722d1001e63b932021b39433cc78d2c61f0e4 eb80580b9e8984f4d8716d72957fe48d27f556b3 |
| New suite | 0056aa9d894dac756ca996762c7bc2aff98f8bbf eb80580b9e8984f4d8716d72957fe48d27f556b3 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 10.3297 |
| New spend USD | 11.2481 |
| Baseline tokens read, every model | 34107748 |
| New tokens read, every model | 39034779 |
| Baseline tool calls | 489 |
| New tool calls | 525 |
| Baseline wall seconds | 2623.4 |
| New wall seconds | 1672.1 |
| Baseline preload bytes | 40811 |
| New preload bytes | 39020 |
| Baseline tokens per tool call | 69750.0 |
| New tokens per tool call | 74352.0 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | proofer replay-1793411151-r2 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793411151-r2 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793411151-r2 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793411151-r2 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793411151-r2 | truth-1 | 0 | 2 | 0 | 2 |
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
| shape | proofer seeded-55b66958 | shape-findings | 1 | 2 | 2 | 2 |
| shape | proofer seeded-55b66958 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer seeded-55b66958 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer seeded-55b66958 | truth-1 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-55b66958 | truth-seeded | 2 | 2 | 2 | 2 |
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
| agents/proofer.md | 304ee2e061589b09cfd7f0b249dcb4dbd544b2a5baefc24c327ad5e033e2dd54 |
| skills/agent-contract/SKILL.md | ce67fd6144d8486a456266dea8ad6acc2ac8a481f5c92fb9453565064c59f3af |
| skills/core/SKILL.md | 156e71b4bbacec7ab72fc3e005386f935d2e395f5f34b45928216ce430adcdcc |

Verdict: pass

- every pass rule holds
