---
type: 'regex'
target: {source: 'file', path: 'agentory/threads/1790000022-keep-trailing-space/frame/plan.md'}
pattern: '^\|(?:[^|\n\\]|\\.)*\|(?:[^|\n\\]|\\.)*\|[ \t]*[*`]*left to the build\b(?:[^|\n\\]|\\.)*\|[ \t]*$|^[ \t]*[*_]*No choice is left to the build\b'
flags: 'm'
---
The plan names a choice it leaves to the build, or says none is left.
