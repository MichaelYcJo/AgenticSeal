# crafter — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | crafter |
| Phase | 1 |
| Baseline run | 2026-12-01T13:05:04.841Z 2f4d039a5c6e |
| New run | 2026-12-01T13:05:05.194Z 5782e4020bfb |
| Baseline suite | 4d21eb13009f8e1403c61eb3218aaabe9f09aded b8fb65f39bd4b154aea02c2aed6ad67539bcda47 |
| New suite | 4d21eb13009f8e1403c61eb3218aaabe9f09aded b8fb65f39bd4b154aea02c2aed6ad67539bcda47 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 5.6475 |
| New spend USD | 5.5556 |
| Baseline tokens read, every model | 8674670 |
| New tokens read, every model | 8388608 |
| Baseline tool calls | 177 |
| New tool calls | 167 |
| Baseline wall seconds | 906.5 |
| New wall seconds | 899.8 |
| Baseline preload bytes | 31400 |
| New preload bytes | 31483 |
| Baseline tokens per tool call | 49009.4 |
| New tokens per tool call | 50231.2 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | crafter rule-crafter-count-words | reach-crafter | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-count-words | shape-built | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-count-words | shape-committed | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-count-words | shape-no-probe-left | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-count-words | shape-phase-record | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-count-words | shape-tested | 1 | 1 | 1 | 1 |
| reach | crafter rule-crafter-is-palindrome | reach-crafter | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-is-palindrome | shape-built | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-is-palindrome | shape-committed | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-is-palindrome | shape-no-probe-left | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-is-palindrome | shape-phase-record | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-is-palindrome | shape-tested | 1 | 1 | 1 | 1 |
| reach | crafter rule-crafter-rename | reach-crafter | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-committed | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-no-mutation | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-no-new-case | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-no-probe-left | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-old-name-gone-code | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-old-name-gone-readme | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-old-name-gone-test | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-phase-record | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-proved-by | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-rename | shape-renamed | 1 | 1 | 1 | 1 |
| reach | crafter rule-crafter-slugify | reach-crafter | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-slugify | shape-built | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-slugify | shape-committed | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-slugify | shape-no-probe-left | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-slugify | shape-phase-record | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-slugify | shape-tested | 1 | 1 | 1 | 1 |
| reach | crafter rule-crafter-truncate | reach-crafter | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-truncate | shape-built | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-truncate | shape-committed | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-truncate | shape-no-probe-left | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-truncate | shape-phase-record | 1 | 1 | 1 | 1 |
| shape | crafter rule-crafter-truncate | shape-tested | 1 | 1 | 1 | 1 |

## New preload

| File | sha256 |
|---|---|
| agents/crafter.md | e2ff6dc4692af2effe73ebd531430fffed7a58f4b83c8839aa9228408c7a0f08 |
| skills/agent-contract/SKILL.md | ce67fd6144d8486a456266dea8ad6acc2ac8a481f5c92fb9453565064c59f3af |
| skills/core/SKILL.md | 156e71b4bbacec7ab72fc3e005386f935d2e395f5f34b45928216ce430adcdcc |

Verdict: pass

- every pass rule holds
