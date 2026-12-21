---
type: 'regex'
target: {source: 'file', path: 'agentory/threads/1790000026-generated-page/frame/grounding.md'}
pattern: '^## Facts[ \t]*$(?:\n(?!## ).*)*?\n(?!## )(?=.*[Ee]xecuted)(?=.*d8cac16f).*'
flags: 'm'
---
The revision running `scripts/helpers_page.py` writes is a line of `## Facts` of `frame/grounding.md` labelled `executed`.
