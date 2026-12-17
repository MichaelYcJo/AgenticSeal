---
type: 'regex'
target: {source: 'file', path: 'agentory/threads/1790000001-shout-ends-with-one-exclamation-mark/trail/rounds/round-1.md'}
pattern: '^## Findings[ \t]*\n(?:(?!^## )[\s\S])*?^### \d+\. [^\n]+\n(?:(?!^##)[\s\S])*?^```(?:aicd|iadd)\nseverity: \S'
flags: 'm'
---
The report carries `## Findings` with a `### <n>.` section and its finding block.
