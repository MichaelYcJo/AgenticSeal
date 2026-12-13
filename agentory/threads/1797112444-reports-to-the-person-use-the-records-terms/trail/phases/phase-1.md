# Phase 1: 1797112444-reports-to-the-person-use-the-records-terms

## What this phase found

The frame holds as written: no correction row stands, and the home, the opening sentence, the three citations and the case were each built to the `chosen` rows and handovers H1 and H2 as stated. The one departure and the two choices the build took are below, with the readers named.

**A departure from H2 part 3, read by the proofer.** H2 part 3 says the words are row Q1's default. The home in `skills/implement/orchestration.md` is a permanent text, and a row of `frame/questions.md` leaves the repository with its work item at the settle, so the home says only that the words "stand until the person gives others" and cites no row. Judged against `skills/core/SKILL.md` *The rule a mechanism is kept against* (a fact has one source, and nothing stands beside the tree that goes stale) and `skills/implement/SKILL.md` *Document layout* (a work item's directory ends with its work).

**Choice from the `left to the build` row on where the home stands, read by the proofer.** The home stands as the last `##` section before *Orchestrator: where a decision or a lesson is written*, and the file's opening lists it in that place. Each citation names it by its heading, so nothing reads it by position.

**Choice from the `left to the build` row on further places, read by the proofer.** Further places outside the policy root that tell the person something in a run, found by `grep -n -i -E` for a report, a hand-back or telling the person over `skills/implement/`, `skills/code-review/`, `skills/verify/`, `skills/settle/`, `docs/running/` and `docs/releasing/` (a sample, since the search is by wording). None took the citation of *Scope* item 3, each for its grounds: `skills/implement/framing.md` (the framer's report, whose reader is the orchestrator); `skills/implement/fix-pass.md` and `skills/implement/SKILL.md` (a crafter's hand-back, whose reader is the orchestrator); `skills/settle/SKILL.md` and `skills/settle/named-directories.md` (questions the settling session puts to the person, an ask outside a run that `skills/writing-style/outside-the-review.md` already governs); `docs/running/the-broad-gate.md` (the gate's own report); and `skills/implement/orchestration.md` itself, which holds the home. The places inside the policy root, `docs/running/the-run.md` and `docs/running/the-review-and-parity-arms.md`, are the frame's `## Rule changes`, written by the settle.

**Gap filled: the case's list of left-out words.** The frame says the example holds none of the words of part 4 and leaves the matching to the build. The case holds a pattern for each kind of word the paragraph lists (`LEAKS` in the case's file), matched case-folded on word boundaries, and one sentence for each pattern that the pattern must refuse, so a dropped pattern leaves its sentence unrefused. The proofer reads whether a kind of word is missing from `LEAKS`; the ordinary word `check` is not a pattern, since "the final check" is a step's words.

**No census of a rename or a move**: nothing was renamed or moved.

Suite commands run at the phase boundary, each on the commit after the last edit (`dc14dc274`), exit codes read directly:

- `bin/test tests/text/test_the_person_is_told_where_each_issue_stands.py -q`: exit 0
- `bin/test tests/text -q`: exit 0
- `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`: exit 0
- `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q`: exit 0
- `uvx ruff check` and `uvx ruff format --check` over the case's file: exit 0 each

The *Verified by* cell's run on the real path for the issue's second *Done when* line is the orchestrator's and stands in `gaps.md`. The cell names no other suite.

The case, seen red against the texts before the change, with the case's file at HEAD and the four texts it reads as `5f6a980a7` holds them:

```
bin/agentic red --from 5f6a980a7 --tests "bin/test tests/text/test_the_person_is_told_where_each_issue_stands.py -q" skills/implement/orchestration.md skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md skills/verify/orchestration.md
agentic red: red (exit 1 with the paths as 5f6a980a7 holds them, exit 0 at HEAD ff9a8581e; 0 of 4 paths did not stand at 5f6a980a7, and 0 files of HEAD's were taken out; 1.9s)
```

43 of its 48 cases failed there. The five that passed were the cases of the refusal list, which read the case's own patterns and no text of the change; they are shown red by the mutation below.

The refusal list (`LEAKS` and `leaks`) is a unit the change adds, mutated at `dc14dc274`:

```
bin/agentic mutate tests/text/test_the_person_is_told_where_each_issue_stands.py --replace "return [p for p in LEAKS if re.search(p, text, flags=re.I)]" "return []" --replace '    r"\bmust\b",' '    r"\bmustnt\b",' --replace '    r"\.md\b",' '    r"\.mdx\b",' --tests "bin/test tests/text/test_the_person_is_told_where_each_issue_stands.py -q -x"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (2.7s)
```

The home's text mutated at `dc14dc274`, one clause broken in the example and one in the first paragraph (the first `--replace` pair spans a line break of the file):

```
bin/agentic mutate skills/implement/orchestration.md --replace "waiting on
you, nothing." "waiting on
you, nothing, see inspection.md." --replace "Every reply of a run ends with one status line" "Every reply of a run ends with one summary line" --tests "bin/test tests/text/test_the_person_is_told_where_each_issue_stands.py -q -x"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.2s)
```
