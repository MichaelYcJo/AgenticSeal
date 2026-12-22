# Phase 1: 1797893127-a-fenced-heading-ends-no-section

## What this phase found

Departures from the frame.

- `frame/design.md` H1 names `lib/lines.py#readable` with `lib/lines.py#headings`, and *Scope* item 1 asks for a heading outside a fenced block and an HTML comment. `readable` blanks fenced blocks only and reads a comment as text, so `skills/implement/scripts/section_read.py#headings` takes `lib/lines.py#headings` and keeps the lines `lib/lines.py#live_lines` reads as live. That holds *Scope* item 1 and the words "outside a fence and a comment" of H1.
- `frame/design.md` *Scope* item 3 names `README.md` and `README.ko.md` "where they list the commands a session runs", beside `agentic range`'s row. Their *Commands* table lists the commands a person runs and holds no `agentic range` row, so neither file gained a row.

Choice taken from a `left to the build` row of `frame/plan.md` *Alternatives considered*, read by the proofer against `agentic.py#TOOLS`: the script is `skills/implement/scripts/section_read.py`, beside `range_read.py`.

Gaps of the frame filled, each read by the proofer.

- `skills/agent-contract/SKILL.md` rule 23 says a shell command reads no file outside the worktree, the clone and the scratch directory, names running a plugin's script as no such read, and has a file outside the three opened with `Read`. The frame does not say which of these `agentic section` on an outside file is. Rule 23 stands as it was, and no sentence was added to rule 24.
- `frame/design.md` H1 does not say what a byte order mark is. It is read as no part of the first line, so a heading on line 1 is found (`frame/design.md` *Scope* item 1, a heading read where `lib/lines.py` reads one).
- The `check:` lines of `docs/running/the-agent-set.md` and `docs/running/what-a-script-gates.md` gain `tests/skills/test_section_read.py`, since `skills/implement/SKILL.md` *2. Implement test-first* has a stated rule end with one and `frame/design.md` `## Rule changes` names none.

Seen red for `frame/design.md` *User scenarios & acceptance*, the fenced scenario. `agentic red` has nothing to take, since no code of the command stood before the change. The sample file holds `## What is wrong`, a fenced block with `## Example`, a line after the fence and `## Done when`; `<scratch>` is this phase's scratch directory. The old form stopped at the fenced line, seen red as:

```
sed -n '/^## What is wrong/,/^## /p' <scratch>/doc.md
## Example
```

`agentic section` on the same file, on the real path, printed through the line after the fence and exited 0:

```
bin/agentic section <scratch>/doc.md '## What is wrong'
after the fence
```

Mutation claim over the command, seen red. Mutant 1 reads every heading line, the fenced ones among them, as the `sed -n` form did. The others break the words match, the level that ends a section, each condition on the argument, the byte order mark, the decode error, the listing's line number, the exit of a heading not found and the file's own line ends. `<newline>` stands for a line break inside an argument.

```
bin/agentic mutate skills/implement/scripts/section_read.py --replace "if live[i]]" "if True]" --replace "startswith(heading):" "startswith(\"\"):" --replace "<= level),<newline>            len(lines)," "< level),<newline>            len(lines)," --replace "and heading == heading.lstrip()" "and True" --replace "and heading[level : level + 1] == \" \"" "and True" --replace "and bool(heading[level:].strip())" "and True" --replace "and reader.gfm_lines(heading) == [heading]" "and True" --replace "encoding=\"utf-8-sig\"" "encoding=\"utf-8\"" --replace "except (OSError, UnicodeDecodeError) as exc:" "except OSError as exc:" --replace "f\"{i + 1}:{line}\"" "f\"{i}:{line}\"" --replace "        return 1<newline>    # Bytes" "        return 0<newline>    # Bytes" --replace "\"\".join(held[first:past])" "\"\".join(line + \"\\n\" for line in lines[first:past])" --tests "bin/test tests/skills/test_section_read.py -x -q -p no:xdist"
agentic mutate: 12 mutants, 12 red, 0 SURVIVED, 0 with no verdict (2.5s)
```

The seam broken is the call that wires the command in, the `section` entry of `skills/implement/scripts/agentic.py#TOOLS`, seen red in `tests/skills/test_section_read.py`, the case opening `test_accepts_the_command_through_agentic`:

```
bin/agentic mutate skills/implement/scripts/agentic.py --replace "\"section\": (" "\"section-x\": (" --tests "bin/test tests/skills/test_section_read.py -x -q -p no:xdist"
red: the cases failed against the mutation (exit 1) (0.5s)
```

The suites of the plan's cell ran with `bin/test tests/text tests/behaviour tests/skills -q`. Before `gaps.md` stood, its one failure after the layout cases were named was `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for that file.
