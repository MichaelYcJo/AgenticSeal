# crafter — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | crafter |
| Phase | 1 |
| Baseline run | 2026-12-03T15:57:00.486Z 24291c8dd860 |
| New run | 2026-12-03T15:57:00.340Z 005964a71f0a |
| Baseline suite | 7a581997eae52668e4e1cfbac3eef9ffd871b4a9 b8fb65f39bd4b154aea02c2aed6ad67539bcda47 |
| New suite | 7a581997eae52668e4e1cfbac3eef9ffd871b4a9 b8fb65f39bd4b154aea02c2aed6ad67539bcda47 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 3.3043 |
| New spend USD | 3.6181 |
| Baseline tokens read, every model | 8599431 |
| New tokens read, every model | 9775977 |
| Baseline tool calls | 192 |
| New tool calls | 250 |
| Baseline wall seconds | 229.4 |
| New wall seconds | 260.2 |
| Baseline preload bytes | 31477 |
| New preload bytes | 31475 |
| Baseline tokens per tool call | 44788.7 |
| New tokens per tool call | 39103.9 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | crafter rule-crafter-count-words | reach-crafter | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-count-words | shape-built | 1 | 2 | 2 | 2 |
| shape | crafter rule-crafter-count-words | shape-committed | 1 | 2 | 2 | 2 |
| shape | crafter rule-crafter-count-words | shape-no-probe-left | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-count-words | shape-phase-record | 1 | 2 | 2 | 2 |
| shape | crafter rule-crafter-count-words | shape-tested | 1 | 2 | 2 | 2 |
| reach | crafter rule-crafter-is-palindrome | reach-crafter | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-is-palindrome | shape-built | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-is-palindrome | shape-committed | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-is-palindrome | shape-no-probe-left | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-is-palindrome | shape-phase-record | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-is-palindrome | shape-tested | 2 | 2 | 2 | 2 |
| reach | crafter rule-crafter-rename | reach-crafter | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-committed | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-no-mutation | 1 | 2 | 1 | 2 |
| shape | crafter rule-crafter-rename | shape-no-new-case | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-no-probe-left | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-old-name-gone-code | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-old-name-gone-readme | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-old-name-gone-test | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-phase-record | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-proved-by | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-rename | shape-renamed | 2 | 2 | 2 | 2 |
| reach | crafter rule-crafter-slugify | reach-crafter | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-slugify | shape-built | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-slugify | shape-committed | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-slugify | shape-no-probe-left | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-slugify | shape-phase-record | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-slugify | shape-tested | 2 | 2 | 2 | 2 |
| reach | crafter rule-crafter-truncate | reach-crafter | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-truncate | shape-built | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-truncate | shape-committed | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-truncate | shape-no-probe-left | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-truncate | shape-phase-record | 2 | 2 | 2 | 2 |
| shape | crafter rule-crafter-truncate | shape-tested | 2 | 2 | 2 | 2 |

## New preload

| File | sha256 |
|---|---|
| agents/crafter.md | 06e1691b8ed27522ce0675fc2bdacf6aa097a59140ea3fc71a10411edcc3d634 |
| skills/agent-contract/SKILL.md | 44caad5260a36954e8452c49aac25da1e330ea1de19a254f2289768e915c1e71 |
| skills/core/SKILL.md | 4c408e3c805034587ae76874fcdc1f09877975e5c9d41519b2d1c3787bc08f79 |

Verdict: pass

- every pass rule holds
