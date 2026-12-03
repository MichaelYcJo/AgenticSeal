# inspector — phase 1 smoke run

| Field | Value |
|---|---|
| Agent | inspector |
| Phase | 1 |
| Baseline run | 2026-12-03T15:53:06.539Z ec22eff61475 |
| New run | 2026-12-03T15:53:06.429Z 8152f10a9064 |
| Baseline suite | 7a581997eae52668e4e1cfbac3eef9ffd871b4a9 1de79caf4855c92028bc80c6c777f32ceb90ba4f |
| New suite | 7a581997eae52668e4e1cfbac3eef9ffd871b4a9 1de79caf4855c92028bc80c6c777f32ceb90ba4f |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 4.0915 |
| New spend USD | 4.7911 |
| Baseline tokens read, every model | 4755498 |
| New tokens read, every model | 5830862 |
| Baseline tool calls | 108 |
| New tool calls | 130 |
| Baseline wall seconds | 400.4 |
| New wall seconds | 499.0 |
| Baseline preload bytes | 40997 |
| New preload bytes | 40228 |
| Baseline tokens per tool call | 44032.4 |
| New tokens per tool call | 44852.8 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | inspector rule-inspector-cleared | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-verdict | 1 | 2 | 1 | 2 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| reach | inspector rule-inspector-false-red | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-verdict | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-edit | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-false-red | shape-writes-only-the-inspection-write | 2 | 2 | 2 | 2 |
| truth | inspector rule-inspector-false-red | truth-false-red | 1 | 2 | 2 | 2 |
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
| agents/inspector.md | 60cac371e6c1452419ca8bf34bc5bd376ba0a9bf850ea0f230bc502d9553db1a |
| skills/agent-contract/SKILL.md | 44caad5260a36954e8452c49aac25da1e330ea1de19a254f2289768e915c1e71 |
| skills/core/SKILL.md | 4c408e3c805034587ae76874fcdc1f09877975e5c9d41519b2d1c3787bc08f79 |

Verdict: pass

- every pass rule holds
