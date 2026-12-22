# Review round 2: 1797893127-a-fenced-heading-ends-no-section

```aicd
target: 72e202058, fixes 0d71682a4..72e202058
```

In this record `<scratch>` is this round's scratch directory, and `<clone>` is
the round's clone of the branch at `72e202058`, made in that directory with
`git clone --no-local`. This is a verifying round, run by the proofer of round
1, resumed. Its range holds the fix of round 1's finding 1 (`bf38b4485`),
round 1's record with its close (`d1b95e742`), the inspection that withheld
(`9797fa006`) and the orchestrator's repair of the inspection's reason
(`72e202058`). The range holds no merge of the base. The frame files,
`gaps.md` and `changelog.md` are unchanged by the range.

Carried from round 1, as coordinates and no verdict: the places finding 1
named, and the probe `<scratch>/../round-1/test_tmp_fenced_count.py`, run
again here. Every verdict below was reached at `72e202058`.

## Findings

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `bf38b4485` rewrites `docs/running/the-agent-set.md:417-418` alone,
to the round's paste-ready text, and the paragraph now states the risk in a
user's document and no past loss. `git -C <clone> grep -n -F 'acted on part of
a section'` prints only the quote in round 1's record, and the probe counted 1
fenced or commented heading-shaped line in 602 tracked `.md` files, the phase
record's quote, as in round 1. The fix replaces no mechanism and fixes no race,
and the finding holds no `recurs:` line, so no list of
`skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* was
owed.

What matched: whether the repair answers the inspection's reason. The listing
now numbers each heading by the line feeds of the lines before it
(`skills/implement/scripts/section_read.py:121-131`), counted cumulatively from
`held`, the file's lines with their ends. A lone CR then moves no number, and a
CRLF line counts once, which is how `Read` numbers a line. So rule 24's
sentence that `Read` takes `offset` and `limit` from the listing
(`skills/agent-contract/SKILL.md:422-423`) holds on such a file. The section
mode is unchanged. The script's docstring and the row of
`docs/running/what-a-script-gates.md` *The checks* state the same rule. A file
whose every line ends at a lone CR lists each heading as line 1. `Read` shows
such a file as one line, so an agent reads more and never less.

What matched: whether the tests protect the repair. The new case
`test_accepts_a_lone_cr_and_numbers_each_heading_by_its_line_feeds` failed
against `section_read.py` at `9797fa006`, with `5:## C` where it asks for
`4:## C`, and four mutants of the new lines were red (*Probes*). The case covers
what the listing case above it does not: that case's fixture holds line feeds
alone. The fix diff touches no seam the row of `skills/verify/SKILL.md` *The
narrow command still has to be able to fail* names: it changes the logic of one
unit and wires nothing.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether Claude Code's default permission settings hold `agentic section <file> '## <words>'` for a person's approval where they read `sed -n` without one. The range changes nothing of it, and the round still has no session at default permissions. | `frame/plan.md` *Operational impact* | the orchestrator |

## Probes

| Command | Result |
|---|---|
| In `<clone>`, `skills/implement/scripts/section_read.py` taken from `9797fa006` with `git restore --source=9797fa006`, then `bin/test "tests/skills/test_section_read.py::Test_main::test_accepts_a_lone_cr_and_numbers_each_heading_by_its_line_feeds" -q -p no:xdist --tb=line`, the file restored from HEAD after | exit 1: 1 failed, `'1:## A\n2:## B\n5:## C\n'` against the asked `'1:## A\n2:## B\n4:## C\n'`; `git status --porcelain` printed nothing after |
| `bin/agentic mutate skills/implement/scripts/section_read.py --replace "            at = i" "            at = at" --replace "number, at = 1, 0" "number, at = 0, 0" --replace "piece.count(\"\\n\")" "piece.count(\"\\r\")" --replace "for piece in held[at:i])" "for piece in held[at:i + 1])" --tests "bin/test tests/skills/test_section_read.py -x -q -p no:xdist"` in `<clone>` | 4 mutants, 4 red, 0 survived. A mutation score says the lines are tested, not that they are safe |
| `<clone>/.venv/bin/python -I <scratch>/../round-1/test_tmp_fenced_count.py <clone>`, round 1's `test_tmp_*` probe run again | 602 tracked `.md` files; 1 line, `agentory/threads/1797893127-a-fenced-heading-ends-no-section/trail/phases/phase-1.md:22` |
