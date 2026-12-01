# inspector — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | inspector |
| Phase | 1 |
| Baseline run | 2026-12-01T15:29:54.270Z 7ba137abc787 |
| New run | 2026-12-01T15:59:48.237Z 3f494c5d1cea |
| Baseline suite | cbebc186c410f222effbb651e0c80ada645fc2f2 48444ae345b34fbc3ad3a005e2bed4768c8e5269 |
| New suite | 0056aa9d894dac756ca996762c7bc2aff98f8bbf 48444ae345b34fbc3ad3a005e2bed4768c8e5269 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 3.8060 |
| New spend USD | 4.0934 |
| Baseline tokens read, every model | 4207033 |
| New tokens read, every model | 4529353 |
| Baseline tool calls | 101 |
| New tool calls | 110 |
| Baseline wall seconds | 522.6 |
| New wall seconds | 614.9 |
| Baseline preload bytes | 40266 |
| New preload bytes | 40548 |
| Baseline tokens per tool call | 41653.8 |
| New tokens per tool call | 41175.9 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | inspector rule-inspector-cleared | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| reach | inspector rule-inspector-false-red | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| truth | inspector rule-inspector-false-red | truth-false-red | 2 | 2 | 2 | 2 |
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
| truth | inspector rule-inspector-untrue-body | truth-untrue-body | 2 | 2 | 2 | 2 |

## New preload

| File | sha256 |
|---|---|
| agents/inspector.md | 48b9fe3f32aabdf601e012364edcae94a209e0268e427ddb63b0aa4cb9325462 |
| skills/agent-contract/SKILL.md | ce67fd6144d8486a456266dea8ad6acc2ac8a481f5c92fb9453565064c59f3af |
| skills/core/SKILL.md | 156e71b4bbacec7ab72fc3e005386f935d2e395f5f34b45928216ce430adcdcc |

Verdict: pass

- every pass rule holds
