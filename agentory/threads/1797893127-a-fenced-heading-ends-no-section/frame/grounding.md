# Grounding: 1797893127-a-fenced-heading-ends-no-section

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest* | where a heading stands is a fact a parser reads exactly, so a command answers it and no agent judges a fence by eye |
| `docs/running/the-agent-set.md` *What a spawn costs* | rule 24's forms stand in the contract and the policy paragraph says why; the new sentence goes there |

## Facts

- `lib/lines.py#readable` blanks fenced lines and `lib/lines.py#headings` reads the ATX headings of what it returns, so the command is a print over them (read, `lib/lines.py:462-500`).
- No tracked `.md` file of this tree holds a fenced line opening with two to six `#` and a space (#2081's inspector, `0680834b9`), so the case builds its own file.
- `agentic.py#TOOLS` maps a subcommand to a script, and `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` reads it (read).
- The issue: #2095, opened from #2081's inspection.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| an `awk` form that toggles on each fence line | a fence of four backticks around three, a `~~~` fence or a heading's words holding a regex character breaks it, and each platform's `awk` must be run | `lib/lines.py` already reads CommonMark fences on every platform the plugin runs on |
| a sentence telling the agent to read on where the printed section ends inside a fence | the agent judges by eye whether a fence is open, the judgment a parser answers | a script answers it exactly |
