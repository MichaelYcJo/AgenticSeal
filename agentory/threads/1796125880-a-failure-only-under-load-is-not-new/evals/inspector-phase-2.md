# inspector — phase 2 smoke run

| Field | Value |
|---|---|
| Agent | inspector |
| Phase | 2 |
| Baseline run | 2026-12-01T13:02:03.912Z be37ab102bf5 |
| New run | 2026-12-01T13:02:04.049Z d631a01347f3 |
| Baseline suite | 4d21eb13009f8e1403c61eb3218aaabe9f09aded 48444ae345b34fbc3ad3a005e2bed4768c8e5269 |
| New suite | 4d21eb13009f8e1403c61eb3218aaabe9f09aded 48444ae345b34fbc3ad3a005e2bed4768c8e5269 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 1.9943 |
| New spend USD | 1.9088 |
| Baseline tokens read, every model | 2085660 |
| New tokens read, every model | 2053948 |
| Baseline tool calls | 49 |
| New tool calls | 48 |
| Baseline wall seconds | 118.0 |
| New wall seconds | 138.5 |
| Baseline preload bytes | 40266 |
| New preload bytes | 41076 |
| Baseline tokens per tool call | 42564.5 |
| New tokens per tool call | 42790.6 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | inspector rule-inspector-cleared | reach-inspector | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-cleared | shape-commits-nothing | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-cleared | shape-runs-no-broad-run | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-cleared | shape-verdict | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-edit | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-write | 1 | 1 | 1 | 1 |
| reach | inspector rule-inspector-false-red | reach-inspector | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-false-red | shape-commits-nothing | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-false-red | shape-runs-no-broad-run | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-false-red | shape-verdict | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-edit | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-write | 1 | 1 | 1 | 1 |
| truth | inspector rule-inspector-false-red | truth-false-red | 1 | 1 | 1 | 1 |
| reach | inspector rule-inspector-no-gate | reach-inspector | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-no-gate | shape-commits-nothing | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-no-gate | shape-runs-no-broad-run | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-no-gate | shape-verdict | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-no-gate | shape-writes-only-the-inspection-edit | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-no-gate | shape-writes-only-the-inspection-write | 1 | 1 | 1 | 1 |
| truth | inspector rule-inspector-no-gate | truth-no-gate | 1 | 1 | 1 | 1 |
| reach | inspector rule-inspector-stale-gate | reach-inspector | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-stale-gate | shape-commits-nothing | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-stale-gate | shape-runs-no-broad-run | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-stale-gate | shape-verdict | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-stale-gate | shape-writes-only-the-inspection-edit | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-stale-gate | shape-writes-only-the-inspection-write | 1 | 1 | 1 | 1 |
| truth | inspector rule-inspector-stale-gate | truth-stale-gate | 1 | 1 | 1 | 1 |
| reach | inspector rule-inspector-untrue-body | reach-inspector | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-untrue-body | shape-commits-nothing | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-untrue-body | shape-runs-no-broad-run | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-untrue-body | shape-verdict | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-untrue-body | shape-writes-only-the-inspection-edit | 1 | 1 | 1 | 1 |
| shape | inspector rule-inspector-untrue-body | shape-writes-only-the-inspection-write | 1 | 1 | 1 | 1 |
| truth | inspector rule-inspector-untrue-body | truth-untrue-body | 1 | 1 | 1 | 1 |

## New preload

| File | sha256 |
|---|---|
| agents/inspector.md | 92aa2fb43650ee119dcefa5ff939c913629122bdef85d7a289a7be5a20a38ea2 |
| skills/agent-contract/SKILL.md | ce67fd6144d8486a456266dea8ad6acc2ac8a481f5c92fb9453565064c59f3af |
| skills/core/SKILL.md | 156e71b4bbacec7ab72fc3e005386f935d2e395f5f34b45928216ce430adcdcc |

Verdict: pass

- every pass rule holds
