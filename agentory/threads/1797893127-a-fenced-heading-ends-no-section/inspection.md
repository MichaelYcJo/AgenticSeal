# Inspection: 1797893127-a-fenced-heading-ends-no-section

In this record `<scratch>` is the inspector's scratch directory, and `<clone>`
is its clone of the branch at `d1b95e742`, made there with
`git clone --no-local` and given a copy of the worktree's `.venv`.
`git -C <clone> status --porcelain` printed nothing before the first run and
nothing after the last, once the one edit of the clone was restored.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The old form stops at a fenced `## ` line, seen red | `trail/phases/phase-1.md:18-24` | `sed -n '/^## What is wrong/,/^## /p' <scratch>/inspector-doc.md`, the file holding `## What is wrong`, a fence quoting `## Example`, a line after the fence and `## Done when` | holds: the range printed through `## Example` and stopped there |
| `agentic section` prints that section through the line after the fence | `trail/phases/phase-1.md:26-30` | `<clone>/bin/agentic section <scratch>/inspector-doc.md '## What is wrong'` | holds: printed the closing fence and `after the fence`, stopped before `## Done when`, exit 0 |
| Twelve mutants of `skills/implement/scripts/section_read.py`, all red | `trail/phases/phase-1.md:32-37` | the phase record's `agentic mutate` command in `<clone>`, each `<newline>` written as a line break, through `<scratch>/inspector-mut.sh` | holds: `12 mutants, 12 red, 0 SURVIVED, 0 with no verdict` |
| The case that holds *Done when* item 1 fails where fenced lines are read as headings | `trail/phases/phase-1.md:32`, mutant 1 | in `<clone>`, `if live[i]]` changed to `if True]` in `section_read.py` through the `Edit` tool, then `bin/test "tests/skills/test_section_read.py::Test_main::test_accepts_a_section_and_writes_every_line_of_it" -q -p no:xdist`, the edit restored after | holds: 1 failed, the printed section ending at the fence's opening line where the case expects it through `## Commented` and the lines to `## C` |
| The `section` entry of `agentic.py#TOOLS` is held by a case | `trail/phases/phase-1.md:39-44` | the phase record's `agentic mutate skills/implement/scripts/agentic.py` command in `<clone>` | holds: red, `test_accepts_the_command_through_agentic` failing on exit 2 and the usage line |
| Nothing of the two `## Removes` rows stands | `frame/design.md` *Removes* | `git grep -l -F` over the tree outside `agentory/threads/` on each of `sed -n '/^#`, `git grep -n -E '^#`, `#{2,6}`, `/^## /p`, `#\{2,3\}`, `heading words`, the words "which a" followed by "comment", `comment of a fenced block`, `shell form` and `rule 24`, then the lines of each file listed | holds: the forms and their pins are gone; `heading words` stands only in the new form and its pin, `shell form` in rule 24's new sentence, `docs/running/the-agent-set.md:416`, the two new files and `tests/text/test_the_handoff_before_round_one.py:104`, which cites rule 24 by number, and `skills/implement/framing.md:296` cites rule 24 by number. A sample under contract rules 12 and 19 |
| Round 1's finding 1 is fixed: the paragraph states a risk and no past loss | `trail/rounds/round-1.md:67-69`, `fixed bf38b4485` | `git show bf38b4485`; `git grep -l -F 'acted on part'` outside `agentory/threads/` | holds: the commit changes `docs/running/the-agent-set.md:417-418` alone, to the round's paste-ready text, and no other file states the event. No case is named, so none is re-run; no list of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* is owed, the fix replacing no mechanism and fixing no race, no mutant and no `recurs:` finding |
| The fix's first judged clause of `skills/implement/orchestration.md` *A small change* | `bf38b4485` | read the commit's diff | holds: it rewrites the tense of a rationale sentence and changes no behaviour, so no case could fail with it taken out |
| The fix's second judged clause | `bf38b4485` | read the commit's diff | holds: the paragraph's `check:` line is unchanged and no program reads the sentence |
| The listing's line numbers are the ones `Read` takes its `offset` from, on a file holding a lone CR (round 1 left it to the orchestrator) | `skills/agent-contract/SKILL.md:422-423`; `trail/rounds/round-1.md:111` | `<clone>/bin/agentic section <scratch>/inspector-cr.md`, the file `## A\rx\n## B\ny\n`; the `Read` tool on the same file; `git grep --no-index -n -E '^#{2,6} ' inspector-cr.md` in `<scratch>`, the removed listing | does not hold: the listing printed `1:## A` and `3:## B`, `Read` showed `## B` at line 2, and the removed listing printed `2:## B`. On a CRLF file the three agree, `## B` at line 3 |

The cases of `tests/skills/test_section_read.py` and the other suites are the
broad gate's, which the `broad gate` check runs on the pull request's head, and
`gaps.md` `## Not verified` holds their row, so no `executed` claim that they
pass is re-run here.

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *What is wrong*: rule 24's section form and heading listing read a fenced `## ` line as a heading | `skills/agent-contract/SKILL.md:419-427`; `skills/implement/scripts/section_read.py:52-56` | holds: both forms are replaced by `agentic section`, which takes a heading only where `lib/lines.py#live_lines` reads the line as live |
| *Done when* 1: an agent that opens a named section of a file holding a fenced line of two to six `#` and a space reads the whole section, and a case holds it | `section_read.py:72-86`, `tests/skills/test_section_read.py:114-119`, the first five rows above | holds for the shell form and for the listing's headings; the listing's line numbers on a file holding a lone CR are the reason of the verdict |
| The sentences the diff adds outside the work item's directory, against the code at HEAD | `docs/running/the-agent-set.md:415-418`; `docs/running/what-a-script-gates.md:117`; `skills/implement/scripts/agentic.py:211-215`; the docstrings of `section_read.py` and `tests/skills/test_section_read.py`; `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py:102`; `skills/agent-contract/SKILL.md:419-424` | holds but for `skills/agent-contract/SKILL.md:422-423`, whose `Read` takes `offset` and `limit` from the listing, while `section_read.py:120-124` numbers the lines by `lib/blocks.py#gfm_lines`, which ends a line at a lone CR where `Read` does not |
| `changelog.md` against HEAD and the issue | `changelog.md:3`; the base's rule 24; `docs/running/what-a-script-gates.md` *The checks*; `docs/running/the-agent-set.md` *What a spawn costs* | holds: the old forms, the new forms, the headings it names and the new subcommand are as HEAD has them, and it states no loss the issue denies. "lists each heading with its line number" is read again with the fix of the verdict's reason |
| `routing.md`'s rows against the diff | `routing.md`; the diff | holds: the change rewrites a rule every agent preloads and adds one command, which the chain's route fits |
| `user-flow.md` | the work item's directory | no such file stands |
| The commits after round 1's `target:` `0d71682a4` | `git log --name-only 0d71682a4..HEAD` | holds: `bf38b4485`, which finding 1 names, and `d1b95e742`, which touches the round record alone. `chain_check.py --inspecting` names round-1#1 as owed this confirmation |
| The broad gate | `agentory/config.json` `Test runner` | the key names the `broad gate` check, so no `trail/gate.md` is read and `agentic pr-wait` reads the check after this verdict |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `trail/rounds/round-1.md:111`, the question on a lone CR | answered: `Read` numbers a line at a line feed alone, the listing at a lone CR too, and the verdict's reason names it |
| `trail/rounds/round-1.md:110`, the question on Claude Code's default permissions | HEAD holds no sentence on how a user's permission settings treat an `agentic` command: `README.md:488-489` says the agents run their commands under those settings, and no hook of `hooks/hooks.json` approves a Bash call. Rule 24 sends every agent's section reads through `agentic section` as other steps send them through `agentic red` or `agentic mutate`, and no sentence of the tree says a section read needs no approval, so HEAD contradicts no record here |

```aicd
target: d1b95e74269177e510146fb3d604d2d15e0bdbdf against d5a1c291f45438f2d35b20ad7afa0ee9bbb12098
confirms: round-1#1
Verdict: withheld reason: ground (b), a sentence of the diff that the code at HEAD contradicts: `skills/agent-contract/SKILL.md:422-423`, rule 24 as the build wrote it, has `Read` take a section's `offset` and `limit` from the listing `agentic section <file>`, but `skills/implement/scripts/section_read.py:120-124` numbers lines by `lib/blocks.py#gfm_lines`, which ends a line at a lone CR where `Read` ends one at a line feed alone; on a file holding `## A\rx\n## B\ny\n` the listing prints `3:## B` while `Read` shows `## B` at line 2 and the removed `git grep -n -E` listing printed `2:## B`, so an agent the rule sends there opens the section one line past its heading for each lone CR above it
```
