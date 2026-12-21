# Inspection: 1797893127-a-fenced-heading-ends-no-section

The tables are this run's, at `ad2b2acab`. A round record was written after
the block at `d1b95e742`, so this run audits as a first run does. In this
record `<scratch>` is the inspector's scratch directory, and `<clone>` is its
clone of the branch, made there with `git clone --no-local`, given a copy of
the worktree's `.venv` and checked out at `ad2b2acab`.
`git -C <clone> status --porcelain` printed nothing before the first run and
nothing after the last, once each edit and restore of the clone was undone.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The old form stops at a fenced `## ` line, seen red | `trail/phases/phase-1.md:18-24` | `sed -n '/^## What is wrong/,/^## /p' <scratch>/inspector-doc.md`, the file holding `## What is wrong`, a fence quoting `## Example`, a line after the fence and `## Done when` | holds: the range printed through `## Example` and stopped there |
| `agentic section` prints that section through the line after the fence | `trail/phases/phase-1.md:26-30` | `<clone>/bin/agentic section <scratch>/inspector-doc.md '## What is wrong'` | holds: printed the closing fence and `after the fence`, stopped before `## Done when`, exit 0 |
| Twelve mutants of `skills/implement/scripts/section_read.py`, all red | `trail/phases/phase-1.md:32-37` | the phase record's `agentic mutate` command in `<clone>`, each `<newline>` written as a line break, through `<scratch>/inspector-mut-2.sh`, with the mutant of `f"{i + 1}:{line}"` left out, since `72e202058` replaced that line | holds: `11 mutants, 11 red, 0 SURVIVED, 0 with no verdict` |
| The case that holds *Done when* item 1 fails where fenced lines are read as headings | `trail/phases/phase-1.md:32`, mutant 1 | in `<clone>`, `if live[i]]` changed to `if True]` in `section_read.py` through the `Edit` tool, then `bin/test "tests/skills/test_section_read.py::Test_main::test_accepts_a_section_and_writes_every_line_of_it" -q -p no:xdist`, the edit restored after | holds: 1 failed, the printed section ending at the fence's opening line where the case expects it through `## Commented` and the lines to `## C` |
| The `section` entry of `agentic.py#TOOLS` is held by a case | `trail/phases/phase-1.md:39-44` | the phase record's `agentic mutate skills/implement/scripts/agentic.py` command in `<clone>` | holds: red, `test_accepts_the_command_through_agentic` failing on exit 2 and the usage line |
| The reason of the block at `d1b95e742`: the listing numbers each heading as `Read` does on a file holding a lone CR | `skills/agent-contract/SKILL.md:422-423`; `skills/implement/scripts/section_read.py:124-130` | `<clone>/bin/agentic section <scratch>/inspector-cr.md` and `<scratch>/inspector-cr2.md`, the files `## A\rx\n## B\ny\n` and `## A\rx\n## B\ny\r\n## C\n`, and the `Read` tool on the second | holds: the listing printed `1:## A`, `2:## B` for the first and `1:## A`, `2:## B`, `4:## C` for the second, the lines `Read` shows them at; `## B` of the first still prints as its section |
| The repair's case fails against the code before it | `tests/skills/test_section_read.py:148-156` | in `<clone>`, `git restore --source=9797fa006 -- skills/implement/scripts/section_read.py`, then `bin/test "tests/skills/test_section_read.py::Test_main::test_accepts_a_lone_cr_and_numbers_each_heading_by_its_line_feeds" -q -p no:xdist --tb=line`, the file restored from HEAD after | holds: 1 failed, `5:## C` where the case asks for `4:## C` |
| Nothing of the two `## Removes` rows stands | `frame/design.md` *Removes* | `git grep -l -F` over the tree outside `agentory/threads/` on each of `sed -n '/^#`, `git grep -n -E '^#`, `#{2,6}`, `/^## /p`, `#\{2,3\}`, `heading words`, the words "which a" followed by "comment", `comment of a fenced block`, `shell form` and `acted on part`, then the lines of each file listed | holds: the forms and their pins are gone; `heading words` stands only in the new form and its pin, `shell form` in rule 24's new sentence, `docs/running/the-agent-set.md:416`, the two new files and `tests/text/test_the_handoff_before_round_one.py:104`, which cites rule 24 by number, and no file states the event round 1's finding 1 named. A sample under contract rules 12 and 19 |

The cases of `tests/skills/test_section_read.py` and the other suites are the
broad gate's, which the `broad gate` check runs on the pull request's head, and
`gaps.md` `## Not verified` holds their row, so no `executed` claim that they
pass is re-run here.

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *What is wrong*: rule 24's section form and heading listing read a fenced `## ` line as a heading | `skills/agent-contract/SKILL.md:419-427`; `skills/implement/scripts/section_read.py:53-57` | holds: both forms are replaced by `agentic section`, which takes a heading only where `lib/lines.py#live_lines` reads the line as live |
| *Done when* 1: an agent that opens a named section of a file holding a fenced line of two to six `#` and a space reads the whole section, and a case holds it | `section_read.py:73-87` and `124-130`, `tests/skills/test_section_read.py:114-119`, the rows above | holds: the shell form prints the whole section, the listing names no fenced line and numbers each heading at the line `Read` opens, and the case fails with the fence's guard removed |
| The sentences the diff adds outside the work item's directory, against the code at HEAD | `docs/running/the-agent-set.md:415-418`; `docs/running/what-a-script-gates.md:117`; `skills/implement/scripts/agentic.py:211-215`; the docstrings and comments of `section_read.py` and `tests/skills/test_section_read.py`; `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:102`; `skills/agent-contract/SKILL.md:419-424` | holds: the row and the docstring say the listing numbers by line feeds as `Read` does, as the code at `section_read.py:124-130` does, and rule 24's `Read` sentence now holds on a lone CR |
| `changelog.md` against HEAD and the issue | `changelog.md:3`; the base's rule 24; `docs/running/what-a-script-gates.md` *The checks*; `docs/running/the-agent-set.md` *What a spawn costs* | holds: the old forms, the new forms, the line number the listing gives, the headings it names and the new subcommand are as HEAD has them, and it states no loss the issue denies. No commit since `d1b95e742` changed it |
| `routing.md`'s rows against the diff | `routing.md`; the diff | holds: the change rewrites a rule every agent preloads and adds one command, which the chain's route fits |
| `user-flow.md` | the work item's directory | no such file stands |
| The commits after round 2's `target:` `72e202058` | `git log --name-only 72e202058..HEAD` | holds: `ad2b2acab` touches `frame/plan.md` and `trail/rounds/round-2.md` alone. Round 2 holds no finding, so `chain_check.py --inspecting` owes no confirmation |
| The broad gate | `agentory/config.json` `Test runner` | the key names the `broad gate` check, so no `trail/gate.md` is read and `agentic pr-wait` reads the check after this verdict |

## Notes

No note.

```aicd
target: d1b95e74269177e510146fb3d604d2d15e0bdbdf against d5a1c291f45438f2d35b20ad7afa0ee9bbb12098
confirms: round-1#1
Verdict: withheld reason: ground (b), a sentence of the diff that the code at HEAD contradicts: `skills/agent-contract/SKILL.md:422-423`, rule 24 as the build wrote it, has `Read` take a section's `offset` and `limit` from the listing `agentic section <file>`, but `skills/implement/scripts/section_read.py:120-124` numbers lines by `lib/blocks.py#gfm_lines`, which ends a line at a lone CR where `Read` ends one at a line feed alone; on a file holding `## A\rx\n## B\ny\n` the listing prints `3:## B` while `Read` shows `## B` at line 2 and the removed `git grep -n -E` listing printed `2:## B`, so an agent the rule sends there opens the section one line past its heading for each lone CR above it
```

```aicd
target: ad2b2acab6ecc163c0864abc549b3f5514384efb against d5a1c291f45438f2d35b20ad7afa0ee9bbb12098
Verdict: cleared
```
