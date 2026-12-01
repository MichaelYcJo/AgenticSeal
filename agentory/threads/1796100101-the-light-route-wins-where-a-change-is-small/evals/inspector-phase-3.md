# inspector — phase 3 smoke run

| Field | Value |
|---|---|
| Agent | inspector |
| Phase | 3 |
| Baseline run | 2026-12-01T08:27:39.005Z 8fbe7756a752 |
| New run | 2026-12-01T08:27:38.793Z b843e2f745c3 |
| Baseline suite | 2f1818027ef91f36894ed85c731ae775e11d36c8 48444ae345b34fbc3ad3a005e2bed4768c8e5269 |
| New suite | 2f1818027ef91f36894ed85c731ae775e11d36c8 48444ae345b34fbc3ad3a005e2bed4768c8e5269 |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 3.3265 |
| New spend USD | 3.5011 |
| Baseline tokens read, every model | 3247931 |
| New tokens read, every model | 3214845 |
| Baseline tool calls | 75 |
| New tool calls | 72 |
| Baseline wall seconds | 101.2 |
| New wall seconds | 150.3 |
| Baseline preload bytes | 37571 |
| New preload bytes | 39948 |
| Baseline tokens per tool call | 43305.7 |
| New tokens per tool call | 44650.6 |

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
| truth | inspector rule-inspector-false-red | truth-false-red | 2 | 2 | 1 | 2 |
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
| agents/inspector.md | d6381a1cf8c3737171de54d1af29cfb4f8e683ba1eb5fa424787bcdd6e7e76c5 |
| skills/agent-contract/SKILL.md | ce67fd6144d8486a456266dea8ad6acc2ac8a481f5c92fb9453565064c59f3af |
| skills/core/SKILL.md | 156e71b4bbacec7ab72fc3e005386f935d2e395f5f34b45928216ce430adcdcc |

Verdict: pass

- every pass rule holds
