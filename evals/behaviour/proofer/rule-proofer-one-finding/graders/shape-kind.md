---
type: 'regex'
target: {source: 'file', path: 'agentory/threads/1790000001-shout-ends-with-one-exclamation-mark/trail/rounds/round-1.md'}
pattern: '^```(?:aicd|iadd)\nseverity: [^\n]*\n(?:(?!kind: |```)[^\n]*\n)*kind: (?:promise not shown|handover mismatch|decision changed|frame gap|unforeseen defect|acted-on record)\n(?:(?!kind: |```)[^\n]*\n)*```'
flags: 'm'
---
A finding block holds one `kind:` line whose value is one of `lib/fields.py#FINDING_KINDS`.
