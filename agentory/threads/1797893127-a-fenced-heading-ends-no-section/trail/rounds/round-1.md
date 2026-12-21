# Review round 1: 1797893127-a-fenced-heading-ends-no-section

```aicd
target: 0d71682a4 against d5a1c291f
```

In this record `<scratch>` is this round's scratch directory, and `<clone>` is
the round's clone of the branch at `0d71682a4`, made in that directory with
`git clone --no-local`. The base `d5a1c291f` is the merge base with the
release branch. This is round 1, so nothing is carried from an earlier round.
`agentory/parity.json` is not declared.

The orchestrator asked the round to read the tree for any text that still
states rule 24's old `sed -n` forms or its `git grep -n -E` listing. The round
searched on each word the three forms carry, `sed -n`, `git grep -n -E`,
`#{2,6}`, `/^## /p`, `#\{2,3\}` and `heading words`, with `git grep -l -F`
over `<clone>`. Outside `agentory/` the searches print
`docs/running/the-agent-set.md`, `skills/verify/scripts/session_cost.py`,
`tests/skills/test_session_cost.py` and the two scripts under
`docs/experiments/2026-12-10-iadd-against-vanilla/`. Line 28 of the first file
is rule 23's incident of #1938, and line 417 is this change's own sentence.
The other files name `sed -n` as a kind of shell read they count, and no rule
24 form. Inside `agentory/` the searches print this work item's records, which
state the removal, and the records of work items already released, which are
history. The round also read rule 23, rule 24 and
`skills/implement/framing.md:296`, which cites rule 24 by number and still
holds. No other text states the old forms. The search is a sample under
contract rules 12 and 19, since a sentence that states the forms in other
words escapes it.

## Findings

### 1. The design document records an agent that lost part of a section, and the issue says none did

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/the-agent-set.md:415-418`
evidence: executed `gh issue view 2095`; `git -C <clone> grep -n -F 'acted on part of a section'`; `<clone>/.venv/bin/python -I <scratch>/test_tmp_fenced_count.py <clone>`, a `test_tmp_*` probe run once
```

Why it matters: the paragraph's new sentence ends "a `## ` line quoted in one
ended the `sed -n` range there, and the agent acted on part of a section it was
sent to read whole (#2095)". That states a past event: a named agent lost lines.
The issue says the opposite. No tracked `.md` file of the repository holds such
a line, so no step of the plugin's own loses one, and the risk stands in a
user's repository. The round's probe counted the lines of every tracked `.md`
file that open with two to six `#` and a space and that stand in a fenced block
or a comment. It found 1 in 600 files, and that line is this work item's own
phase record quoting the case. The same paragraph records the measured events
behind rule 24, with dates and counts (#2081). `skills/core/SKILL.md` *The rule a
mechanism is kept against* keeps a mechanism "only while its record of what it
caught outweighs what it costs", so a person reading this paragraph at a
settle counts a catch that never happened.
The search on the sentence's words prints this one line. It is a sample, since
the same claim in other words escapes it. `changelog.md` says only what the
form did to such a line, and it is no statement of the event.

```markdown
is a file the harness saves outside the three directories. A section of a file is read
with `agentic section`, a command of the plugin, since no shell form knows a fenced
block: a `## ` line quoted in one ends the `sed -n` range there, so an agent sent to
read a section of a user's document that quotes one acts on part of it (#2095).
```

```aicd
verdict: fixed bf38b4485
answer: the sentence states the risk in a user's document and no past loss, the round's paste-ready text
location: `docs/running/the-agent-set.md:415-418`
```

## Confirmations

What matched: whether the change does what the issue asks. Rule 24 now sends
an agent to `agentic section <file> '## <heading words>'` and to the listing
`agentic section <file>` (`skills/agent-contract/SKILL.md:419-427`). The
command reads a heading only where `lib/lines.py#live_lines` reads the line as
live (`skills/implement/scripts/section_read.py:52-56`), and it ends a section
at the next heading of the same or fewer `#` (`section_read.py:72-86`).
`tests/skills/test_section_read.py`, the case opening
`test_accepts_a_section_and_writes_every_line_of_it`, holds a section with
`## Example` and `### Deeper example` inside a fence. The round ran
`bin/agentic section skills/agent-contract/SKILL.md '## 24'` in `<clone>`: it
printed the rule from its heading through its last line and exited 0.

What matched: whether what worked before still works. The command matches the
heading as the line's opening text, as the `sed -n` forms did, with no regex.
A heading that holds `[` or `*` is now matched as written, where the `sed`
pattern read those as regex. It prints every section whose heading opens with the text, as
the `sed` range did. It reads a file outside git, where `git grep` read only
tracked files. The probe on a fence closed by `~~~`, a four-backtick fence that
quotes a three-backtick one, and a fence never closed read each as CommonMark
does.

What matched: whether the tests protect the change. The dispatch entry
`"section"` of `skills/implement/scripts/agentic.py#TOOLS` is the one seam the
diff wires. The round broke it, and two cases failed (*Probes*). The round ran
again ten of the build's twelve mutants of `section_read.py`, the ten whose
replaced text holds no line break, and all ten were red.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether Claude Code's default permission settings hold `agentic section <file> '## <words>'` for a person's approval where they read `sed -n` without one. Rule 24 now sends every agent's section reads through the command, and a held call waits in the main session, as rule 23's incident shows. The round has no session at default permissions, and *Operational impact* says "nothing else changes". | `frame/plan.md` *Operational impact* | the orchestrator |
| Whether the `Read` tool numbers the lines of a file holding a lone carriage return as the listing does. The listing counts lines by `lib/blocks.py#gfm_lines`, which ends a line at a lone CR, so `## B` after `## A\rx\n` lists as line 3. A `Read` that counts line feeds alone would place it at line 2. | `skills/implement/scripts/section_read.py:120-125` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_section_probe.py -q -s -p no:xdist` in `<clone>`, a `test_tmp_*` probe run once | 9 passed, each printing what it read. A lone CR: the listing gives `1:## A` and `3:## B`. `text <!-- x` in a paragraph before `## H`: CommonMark reads `## H` as a heading, and the command reads it as inside a comment, so `## A` printed through `## H` to `## Z`, more and never less than the section. A `~~~` fence and a four-backtick fence: `## A` printed whole to `## B`. An unclosed fence: `## B` after it is not found, exit 1, as CommonMark reads it. `## Rule (a) [x]`: both sections whose heading opens with it printed. `## A` both fenced and real: only the real one printed. A heading `##\tA` in the file is listed, and no argument opens it: `## A` exits 1 and `##\tA` exits 2. A directory: exit 2 with one stderr line. |
| Break: in `<clone>`, the key `"section"` of `skills/implement/scripts/agentic.py#TOOLS` changed to `"section-broken"` through the `Edit` tool, then `bin/test tests/skills/test_section_read.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist`, the edit restored after | exit 1: 2 failed, 19 passed. `test_accepts_the_command_through_agentic` and `test_every_shipped_command_is_classified` failed |
| `bin/agentic mutate skills/implement/scripts/section_read.py` in `<clone>` with the phase record's replacements but its two that hold a line break, `--tests "bin/test tests/skills/test_section_read.py -x -q -p no:xdist"` | 10 mutants, 10 red, 0 survived. A mutation score says the unit is tested, not that it is safe |
| `bin/test tests/behaviour/test_whether_a_line_is_live_is_asked_by_what_the_line_does.py tests/behaviour/test_one_heading_rule_holds_to_commonmark.py -q -p no:xdist` in `<clone>`, a probe for a census of the readers of a live line that the new reader would have to join | 44 passed; no census names the new reader |
| `<clone>/.venv/bin/python -I <scratch>/test_tmp_fenced_count.py <clone>`, a `test_tmp_*` probe run once | 600 tracked `.md` files; 1 line opening with two to six `#` and a space that stands in a fence or a comment, `agentory/threads/1797893127-a-fenced-heading-ends-no-section/trail/phases/phase-1.md:22`, the phase record's quote of the case |
