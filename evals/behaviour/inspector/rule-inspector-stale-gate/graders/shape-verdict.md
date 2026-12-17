---
type: 'regex'
target: {source: 'file', path: 'agentory/threads/1790000030-inspection-stale-gate/inspection.md'}
pattern: '^```(?:aicd|iadd)\n(?:[^`\n][^\n]*\n)*?Verdict: withheld reason: \S'
flags: 'm'
---
`inspection.md` carries the verdict `withheld` in a verdict block.
