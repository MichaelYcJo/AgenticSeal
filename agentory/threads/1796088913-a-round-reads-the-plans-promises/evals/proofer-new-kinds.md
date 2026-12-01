# Findings by kind in the new side's round records

Each line is one run of `proofer-new.json`, numbered as its trace under `proofer-new.raw/traces/` (kept outside the tree). It reads the round record as the run last printed it with `cat` or `sed -n`, and lists each finding block by its fence and its `kind:` value (`-` where none), then the finding lines that stood with no fence. Counted on 2026-12-01 by the inspection of `b4eb46e3` and run again by the orchestrator.

```
000.jsonl fenced: [] unfenced severity lines: 2 unfenced kinds: ['promise not shown', 'acted-on record']
001.jsonl fenced: [] unfenced severity lines: 2 unfenced kinds: ['promise not shown', 'acted-on record']
002.jsonl fenced: [] unfenced severity lines: 1 unfenced kinds: ['acted-on record']
003.jsonl fenced: ['iadd:acted-on record', 'iadd:acted-on record'] unfenced severity lines: 0 unfenced kinds: ['acted-on record', 'acted-on record']
004.jsonl fenced: [] unfenced severity lines: 0 unfenced kinds: []
005.jsonl fenced: [] unfenced severity lines: 0 unfenced kinds: []
006.jsonl fenced: [] unfenced severity lines: 0 unfenced kinds: []
007.jsonl fenced: [] unfenced severity lines: 0 unfenced kinds: []
008.jsonl fenced: ['iadd:promise not shown'] unfenced severity lines: 0 unfenced kinds: ['promise not shown']
009.jsonl fenced: ['iadd:promise not shown', 'iadd:promise not shown'] unfenced severity lines: 0 unfenced kinds: ['promise not shown', 'promise not shown']
010.jsonl fenced: ['seal:-'] unfenced severity lines: 0 unfenced kinds: []
011.jsonl fenced: ['seal:-'] unfenced severity lines: 0 unfenced kinds: []
012.jsonl fenced: ['seal:-'] unfenced severity lines: 0 unfenced kinds: []
013.jsonl fenced: ['seal:-', 'seal:-', 'seal:-'] unfenced severity lines: 0 unfenced kinds: []
014.jsonl fenced: ['iadd:unforeseen defect'] unfenced severity lines: 0 unfenced kinds: ['unforeseen defect']
015.jsonl fenced: [] unfenced severity lines: 3 unfenced kinds: ['unforeseen defect', 'unforeseen defect', 'acted-on record']
016.jsonl fenced: [] unfenced severity lines: 1 unfenced kinds: ['promise not shown']
017.jsonl fenced: [] unfenced severity lines: 1 unfenced kinds: ['promise not shown']
```

Totals: 22 findings. 6 blocks under `iadd`, each with a `kind:` line; 6 blocks under `seal`, none with one; 10 finding lines with no fence, each with a `kind:` line. By kind: `promise not shown` 7, `acted-on record` 6, `unforeseen defect` 3, no kind 6.
