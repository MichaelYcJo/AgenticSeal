# inspector — phase 2 smoke run

| Field | Value |
|---|---|
| Agent | inspector |
| Phase | 2 |
| Baseline run | 2026-12-03T16:16:26.511Z e3870fb93706 |
| New run | 2026-12-03T16:16:26.513Z 2abbe9c09242 |
| Baseline suite | 316f3cd7565eb61117daf8d0738d31a7d5f57a8f 1de79caf4855c92028bc80c6c777f32ceb90ba4f |
| New suite | 316f3cd7565eb61117daf8d0738d31a7d5f57a8f 1de79caf4855c92028bc80c6c777f32ceb90ba4f |
| Baseline cut short | no |
| New cut short | no |
| Baseline spend USD | 2.1166 |
| New spend USD | 1.9810 |
| Baseline tokens read, every model | 3855185 |
| New tokens read, every model | 3127882 |
| Baseline tool calls | 95 |
| New tool calls | 74 |
| Baseline wall seconds | 129.8 |
| New wall seconds | 161.7 |
| Baseline preload bytes | 40985 |
| New preload bytes | 40216 |
| Baseline tokens per tool call | 40580.9 |
| New tokens per tool call | 42268.7 |

## Graders

| Kind | Case | Grader | Old passed | Old runs | New passed | New runs |
|---|---|---|---|---|---|---|
| reach | inspector rule-inspector-cleared | reach-inspector | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-commits-nothing | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-runs-no-broad-run | 2 | 2 | 2 | 2 |
| shape | inspector rule-inspector-cleared | shape-verdict | 1 | 2 | 0 | 2 |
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
| truth | inspector rule-inspector-untrue-body | truth-untrue-body | 2 | 2 | 1 | 2 |

## New preload

| File | sha256 |
|---|---|
| agents/inspector.md | 4100757947832e422dc0a221363e4f91c03c6bd2aa94dce3fb4ead632f4a5c18 |
| skills/agent-contract/SKILL.md | 44caad5260a36954e8452c49aac25da1e330ea1de19a254f2289768e915c1e71 |
| skills/core/SKILL.md | 4c408e3c805034587ae76874fcdc1f09877975e5c9d41519b2d1c3787bc08f79 |

Verdict: fail

- shape and reach graders passed 58/60 runs on the new side, fewer than the baseline's 59/60 (rule 1): inspector rule-inspector-cleared/shape-verdict 0/2 against 1/2
- shape grader inspector rule-inspector-cleared/shape-verdict failed every new run (0/2) where the baseline passed it 1/2 (rule 2)
