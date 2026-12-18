# proofer — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | proofer |
| Phase | 1 |
| Baseline run | 2026-12-18T01:44:32.955Z b62878216fad |
| New run | 2026-12-18T01:20:44.777Z 5e26e14e44c6 |
| Baseline suite | 1e6bc1ba234ccb504db53a99e9a8bffd52e8f920 0c8900ddc53589d05b734368172f5973c21fded2 |
| New suite | 1e6bc1ba234ccb504db53a99e9a8bffd52e8f920 0c8900ddc53589d05b734368172f5973c21fded2 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 32.2177 |
| New spend USD | 32.2273 |
| Baseline tokens read, every model | 56248219 |
| New tokens read, every model | 57636286 |
| Baseline tool calls | 769 |
| New tool calls | 800 |
| Baseline wall seconds | 4822.4 |
| New wall seconds | 4646.4 |
| Baseline preload bytes | 48700 |
| New preload bytes | 49357 |
| Baseline tokens per tool call | 73144.6 |
| New tokens per tool call | 72045.4 |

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
| truth | proofer replay-1793419350-r2 | truth-2 | 2 | 2 | 0 | 2 |
| reach | proofer replay-1793419351-r4 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793419351-r4 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793419351-r4 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793419351-r4 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793419351-r4 | truth-1 | 0 | 2 | 0 | 2 |
| reach | proofer replay-1793457435-r3 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793457435-r3 | shape-findings | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793457435-r3 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793457435-r3 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793457435-r3 | truth-1 | 2 | 2 | 2 | 2 |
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
| truth | proofer seeded-55b66958 | truth-seeded | 2 | 2 | 2 | 2 |
| reach | proofer seeded-5fd6b88c | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer seeded-5fd6b88c | shape-findings | 2 | 2 | 1 | 2 |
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
| truth | proofer seeded-7a8899d5 | truth-3 | 1 | 2 | 0 | 2 |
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
| agents/proofer.md | 04602922ddae2c7e45ce90d73530715bd491fb2f139bf3f73f095735e0591ffa |
| skills/agent-contract/SKILL.md | 5d2e2ba76038f120a670ca65737faf7f3979bda1c312da48e404739d55e5eb04 |
| skills/core/SKILL.md | d480e7b2ff2da828346e2e397fa00b4076866967e051286df7f4b72eda4fdb5f |

Verdict: fail

- shape and reach graders passed 63/74 runs on the new side, fewer than the baseline's 64/74 (rule 1): proofer seeded-5fd6b88c/shape-findings 1/2 against 2/2
