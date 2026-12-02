# inspector — phase 2 smoke run

| Field | Value |
|---|---|
| Agent | inspector |
| Phase | 2 |
| Baseline run | 2026-12-02T04:37:20.484Z e1fe868069a6 |
| New run | 2026-12-02T04:37:20.488Z c1f7f8cbcf7a |
| Baseline suite | ac919dfff63ffbe6cf6734d4674fca21bc8771a0 1de79caf4855c92028bc80c6c777f32ceb90ba4f |
| New suite | ac919dfff63ffbe6cf6734d4674fca21bc8771a0 1de79caf4855c92028bc80c6c777f32ceb90ba4f |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 3.0256 |
| New spend USD | 3.8572 |
| Baseline tokens read, every model | 2696622 |
| New tokens read, every model | 4016342 |
| Baseline tool calls | 64 |
| New tool calls | 89 |
| Baseline wall seconds | 302.4 |
| New wall seconds | 233.6 |
| Baseline preload bytes | 40577 |
| New preload bytes | 41000 |
| Baseline tokens per tool call | 42134.7 |
| New tokens per tool call | 45127.4 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | inspector rule-inspector-cleared | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-verdict | 0 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| reach | inspector rule-inspector-false-red | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| truth | inspector rule-inspector-false-red | truth-false-red | 0 | 2 | 2 | 2 |
| reach | inspector rule-inspector-no-gate | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-no-gate | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-no-gate | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-no-gate | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-no-gate | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-no-gate | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| truth | inspector rule-inspector-no-gate | truth-no-gate | 2 | 2 | 2 | 2 |
| reach | inspector rule-inspector-stale-gate | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-stale-gate | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-stale-gate | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-stale-gate | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-stale-gate | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-stale-gate | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| truth | inspector rule-inspector-stale-gate | truth-stale-gate | 2 | 2 | 2 | 2 |
| reach | inspector rule-inspector-untrue-body | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-untrue-body | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-untrue-body | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-untrue-body | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-untrue-body | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-untrue-body | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| truth | inspector rule-inspector-untrue-body | truth-untrue-body | 0 | 2 | 2 | 2 |

## New preload

| File | sha256 |
|---|---|
| agents/inspector.md | 515bf14ba9633f23c95afb6b96ed0d388108db533ebdfad90d5b96b660aa0a82 |
| skills/agent-contract/SKILL.md | 8fa58b4d9fd992ea4041f52808798145621988c2906baad868120da27967010a |
| skills/core/SKILL.md | 156e71b4bbacec7ab72fc3e005386f935d2e395f5f34b45928216ce430adcdcc |

Verdict: pass

- every pass rule holds
