# Design: 1797893127-a-fenced-heading-ends-no-section

The tree as read at `d5a1c291f`.

## Scope

1. A plugin command, `agentic section`, prints a named section of a Markdown file and lists a file's headings, reading a heading only where `lib/lines.py` reads one: outside a fenced block and an HTML comment. Its behaviour is H1.
2. Contract rule 24 names the command in place of its two `sed -n` forms and its `git grep -n -E '^#{2,6} '` listing, for the shell route and as the listing the `Read` route takes its `offset` and `limit` from. The rest of the rule stands: the section runs from its heading to the next heading of the same or a higher level, a step that names no section or whose heading is not found reads the file whole, and the third bullet's whole outputs.
3. `docs/running/what-a-script-gates.md` *The checks*, which lists the plugin's commands with what they read, gains the command's row beside `agentic range`'s. The READMEs' *Commands* tables list the commands a person types and hold no `agentic range` row, so they gain none. `docs/running/the-agent-set.md` *What a spawn costs* says in one sentence why the section read is a command and no shell form.
4. Out: a search's paths-first forms (`git grep -l`, `git grep -c`), which read no section; any other reader of headings, whose fence handling `lib/lines.py` already gives.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A fenced heading line inside the section | Given a file whose `## A` section holds a fenced block with the line `## Example` before its end, when an agent runs `agentic section <file> '## A'`, then every line of `## A` up to the next heading outside a fence prints, the fenced lines among them | a case of the command on such a file; seen red against the `sed -n` form's output, which stops at `## Example` |
| Levels | Given `### B` under `## A` with `## C` after, when `### B` is asked, then the lines up to `## C` or a later `### ` print, and asking `## A` prints `### B` within it | a case of the command |
| A heading not found | Given no heading opening with the words, when asked, then the command prints nothing on stdout, names the words on stderr and exits 1, and the step reads the file whole as rule 24 says | a case of the command |
| The listing | Given a file with fenced `## ` lines, when `agentic section <file>` runs with no heading, then each heading outside a fence prints as `<line number>:<heading line>`, with the file's line numbers counted from 1, and no fenced line prints | a case of the command |
| The contract names it | Given the contract at HEAD, rule 24's body holds the command's two forms each on one line and no `sed -n` section form | `tests/text/test_the_agent_contract_holds_the_universal_rules.py` |

## User flow

The work changes no flow a user follows.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `agentic section <file> [<heading>]`, a subcommand of `agentic.py#TOOLS`. With `<heading>`, a heading line's opening text such as `## What is wrong`, of one to six `#` and a space and its words: it prints each section whose heading line, outside a fenced block and an HTML comment as `lib/lines.py#live_lines` and `lib/lines.py#headings` read them, opens with that text, from the heading's line to the line before the next such heading of the same or fewer `#`, or to the file's end, each line as the file holds it; it exits 0 where one printed, and 1 with one stderr line naming the text where none did. With no `<heading>` it prints each such heading as `<line number>:<line>` and exits 0. A `<heading>` that does not open with one to six `#` and a space, or a file that cannot be read as UTF-8, exits 2 with one stderr line | every agent under contract rule 24 |

## Rule changes

| Rule | Document |
|---|---|
| A section of a file is read with a plugin command that knows a fenced block, since no shell form reads a fence | `docs/running/the-agent-set.md` *What a spawn costs* |
| `agentic section` prints a named section of a Markdown file and lists its headings, reading no line inside a fenced block as a heading | `docs/running/what-a-script-gates.md` *The checks* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the shell forms `sed -n '/^## <heading words>/,/^## /p' <file>` and `sed -n '/^### <heading words>/,/^#\{2,3\} /p' <file>`, and the listing `git grep -n -E '^#{2,6} ' <file>` | `skills/agent-contract/SKILL.md` rule 24 | H1, which reads the fence they cannot |
| the pins of those three forms | `tests/text/test_the_agent_contract_holds_the_universal_rules.py` | pins of the command's forms in the same case |

Framed 2026-12-22 by the orchestrator, before the build.
