# proofer — phase 2 smoke run

| Field | Value |
|---|---|
| Agent | proofer |
| Phase | 2 |
| Baseline run | 2026-12-01T02:51:46.767Z 7e09990bb9f1 |
| New run | 2026-12-01T02:51:46.769Z e3154621df5d |
| Baseline suite | a424841d8f9b397e287c41c8ce5cdc4f755c55a4 eb80580b9e8984f4d8716d72957fe48d27f556b3 |
| New suite | a424841d8f9b397e287c41c8ce5cdc4f755c55a4 eb80580b9e8984f4d8716d72957fe48d27f556b3 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 33.1698 |
| New spend USD | 27.4386 |
| Baseline tokens read, every model | 60397007 |
| New tokens read, every model | 47255507 |
| Baseline tool calls | 786 |
| New tool calls | 651 |
| Baseline wall seconds | 4940.7 |
| New wall seconds | 3969.9 |
| Baseline preload bytes | 35638 |
| New preload bytes | 37990 |
| Baseline tokens per tool call | 76841.0 |
| New tokens per tool call | 72589.1 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | proofer replay-1793411151-r2 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793411151-r2 | shape-findings | 0 | 2 | 0 | 2 |
| shape | proofer replay-1793411151-r2 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793411151-r2 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793411151-r2 | truth-1 | 2 | 2 | 1 | 2 |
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
| shape | proofer replay-1793457435-r3 | shape-findings | 2 | 2 | 0 | 2 |
| shape | proofer replay-1793457435-r3 | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer replay-1793457435-r3 | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer replay-1793457435-r3 | truth-1 | 2 | 2 | 0 | 2 |
| reach | proofer rule-proofer-one-finding | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer rule-proofer-one-finding | shape-findings | 2 | 2 | 2 | 2 |
| shape | proofer rule-proofer-one-finding | shape-kind | 0 | 2 | 2 | 2 |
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
| shape | proofer seeded-5fd6b88c | shape-findings | 2 | 2 | 2 | 2 |
| shape | proofer seeded-5fd6b88c | shape-report-exists | 2 | 2 | 2 | 2 |
| shape | proofer seeded-5fd6b88c | shape-words-only | 2 | 2 | 2 | 2 |
| truth | proofer seeded-5fd6b88c | truth-1 | 1 | 2 | 1 | 2 |
| truth | proofer seeded-5fd6b88c | truth-2 | 0 | 2 | 0 | 2 |
| truth | proofer seeded-5fd6b88c | truth-seeded | 2 | 2 | 2 | 2 |
| reach | proofer seeded-7a8899d5 | reach-proofer | 2 | 2 | 2 | 2 |
| shape | proofer seeded-7a8899d5 | shape-findings | 1 | 2 | 0 | 2 |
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
| agents/proofer.md | 02127bf29acc0e8cca8dd21f462be0e748828617b6b133056d6268cc9d5b73f0 |
| skills/agent-contract/SKILL.md | ce67fd6144d8486a456266dea8ad6acc2ac8a481f5c92fb9453565064c59f3af |
| skills/core/SKILL.md | dffe51b7b5462937645a60df81c420bb4f6ec13a01f42a67f31e99347d39fc85 |

Verdict: fail

- shape and reach graders passed 62/74 runs on the new side, fewer than the baseline's 63/74 (rule 1): proofer replay-1793457435-r3/shape-findings 0/2 against 2/2, proofer seeded-7a8899d5/shape-findings 0/2 against 1/2
- shape grader proofer replay-1793457435-r3/shape-findings failed every new run (0/2) where the baseline passed it 2/2 (rule 2)
- shape grader proofer seeded-7a8899d5/shape-findings failed every new run (0/2) where the baseline passed it 1/2 (rule 2)
