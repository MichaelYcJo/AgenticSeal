# Review round 1: 1796171342-a-work-item-with-no-round-is-timed

```iadd
target: 8ea7cc7d1 against origin/release/next
```

The round reviewed the branch against `origin/release/next` at `25c8efa25`, the range `25c8efa25..8ea7cc7d1`. It worked in a `git clone --no-local` of the branch at `8ea7cc7d1`, under the round's scratch directory. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-1.txt`, `gaps.md`, `changelog.md`, `pr.md` and `trail/phases/phase-1.md`. No `pr.<lang>.md` stands, and none is owed, because `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared, and `agentory/config.json` has no `File length` key.

The build's account was read as a claim. The crafter's hand-back named no departure from the frame. The phase record claims each new case was seen red against the old texts, and claims five mutations were killed. The round read the red claims against the old texts (`git show 25c8efa25:<path>`), and did not run the mutations again.

## Findings

### 1. Six assertions of the new cases pin the absence of the removed wording, which no rule of those texts forbids

```iadd
severity: should
kind: unforeseen defect
location: `tests/text/test_broad_gate_rule.py:216`, `tests/text/test_broad_gate_rule.py:219`, `tests/text/test_broad_gate_rule.py:239`, `tests/text/test_broad_gate_rule.py:258`, `tests/skills/test_agentic.py:3796`, `tests/skills/test_broad_gate.py:2913`, `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/frame/keep-1.txt:24`, `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/frame/keep-1.txt:27`, `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/frame/keep-1.txt:31-33`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 25c8efa25 --root <the branch worktree> --worktree` and `git grep -n 'not in' -- tests/text/test_broad_gate_rule.py tests/skills/test_agentic.py tests/skills/test_broad_gate.py` at `8ea7cc7d1`; read `docs/running/what-a-script-gates.md:106`, `git show 25c8efa25:skills/code-review/SKILL.md`, `git show 25c8efa25:skills/implement/orchestration.md`
```

Why it matters: the chain check printed this notice at `frame/design.md:89`:

> a test pins text this operation takes out of `docs/running/the-broad-gate.md`: `tests/skills/test_agentic.py:3796` holds "after the review rounds settle", and the `to` does not

The pin it names is an assertion that the old wording is gone. `docs/running/what-a-script-gates.md` *The checks*, the row for the cases that read prose (line 106), says that a case pins a fact a reader acts on. It also says that a case "that pins the absence of text or a design that a shipped release removed and that no rule of that text forbids" goes. No rule of `agentic --help`, of `agentic gate --help`, of `skills/verify/orchestration.md`, of `skills/code-review/SKILL.md` or of the drain section forbids the old wording. Scenario S4 of `frame/design.md` holds the class absence, and the phase's search with `frame/keep-1.txt` holds it, not a case (`frame/plan.md` A11). Once this release ships, each of these six assertions pins text the release removed:

- `tests/text/test_broad_gate_rule.py:216` and `:219`, in the broad gate section's case;
- `tests/text/test_broad_gate_rule.py:239`, in the review skill's case;
- `tests/text/test_broad_gate_rule.py:258`, in the drain's case;
- `tests/skills/test_agentic.py:3796` and `tests/skills/test_broad_gate.py:2913`, in the two help cases.

The search above lists every `not in` assertion of the three files, and the six are those the diff added. The row names `tests/text/` and `tests/behaviour/`. The two `tests/skills/` assertions read a help line as text in the same way, so they are the same kind.

None of the six is needed to see a case red. Each case already holds a positive assertion that the old text fails, and the round read the old texts at `25c8efa25`. The old opening of `skills/code-review/SKILL.md` holds no citation of the owner after the path of `skills/code-review/gate-to-pull-request.md`. The old drain holds no "step 2 of *Orchestrator: the order inside a ticket* above gives". The old help texts hold neither new phrase. The phase record says the review skill's case and the drain's case were seen red on their absence assertion. With those assertions gone, the positive assertion carries the red, and the fix pass shows it red again (contract rule 15).

The lines of `frame/keep-1.txt` that the phase search keeps for these assertions go in the same commit. Otherwise the search prints them with `>` and exits 1. Those are lines 24, 27, 31, 32 and 33. Line 216 of the test file holds no wording the search matches, so the keep file holds no line for it. The docstrings of the two help cases, which keep-1.txt holds at lines 25 and 26, describe the case's history and stay.

```python
# tests/text/test_broad_gate_rule.py, in test_the_broad_gate_section_times_the_run_for_a_work_item_with_no_round:
# delete these lines
    # The old definition: one record, which a work item with no round lacks.
    assert "has no finding open.** The phrase" not in body, (
        "the section still defines the moment as the last round record alone"
    )
    assert "After the rounds settle" not in body, "the old label stands"

# in test_the_review_skill_cites_the_owner_for_when_the_orchestrator_opens_the_gate_file:
# delete these lines
    assert "once the last round record has no finding open" not in opening, (
        "the opening still times the file by the last round alone"
    )

# in test_the_drain_cites_the_owner_for_when_a_row_moves_out:
# delete these lines
    assert "once the last round record has no finding" not in body, (
        "the drain still times the rows by the last round record alone"
    )

# tests/skills/test_agentic.py, in test_the_gate_line_names_no_round_as_the_moment_alone:
# delete this line
        assert "after the review rounds settle" not in shown

# tests/skills/test_broad_gate.py, in test_the_description_names_no_round_as_the_moment_alone:
# delete this line
        assert "after the rounds settle" not in shown
```

```text
# agentory/threads/1796171342-a-work-item-with-no-round-is-timed/frame/keep-1.txt: delete these five lines
tests/skills/test_agentic.py:        assert "after the review rounds settle" not in shown
tests/skills/test_broad_gate.py:        assert "after the rounds settle" not in shown
tests/text/test_broad_gate_rule.py:    assert "After the rounds settle" not in body, "the old label stands"
tests/text/test_broad_gate_rule.py:    assert "once the last round record has no finding open" not in opening, (
tests/text/test_broad_gate_rule.py:    assert "once the last round record has no finding" not in body, (
```

```iadd
verdict: fixed 114056261
answer: The six absence assertions are deleted as proposed, and lines 24, 27 and 31 to 33 of `frame/keep-1.txt` with them, in one commit, so the phase's search prints nothing and exits 0 again (re-run after the commit). I read the proposal against the code first: each case still has a positive assertion the old text fails, which I showed by running the five cases against the tree at `869b67870` with the new tests copied over it, and all five failed on a positive assertion. `git grep -n 'not in'` over the three files now prints none of the six; the lines it prints stand on facts the range does not change. No mutation of this fix is owed, since it only removes assertions.
```

### 2. The cases of *Scope* item 7 do not hold the subject *Scope* item 3 gives the review skill, nor two of the no-round clauses *Scope* item 2 gives the drain

```iadd
severity: should
kind: promise not shown
location: `tests/text/test_broad_gate_rule.py:231-243`, `tests/text/test_broad_gate_rule.py:246-265`, `skills/code-review/SKILL.md:19`, `skills/implement/orchestration.md:791-792`, `skills/implement/orchestration.md:817`
evidence: executed, in the clone, the two cases against the texts with the subject of `skills/code-review/SKILL.md:19` set back to "A session orchestrating a review run opens", the sentence at `skills/implement/orchestration.md:791-792` deleted and "where rounds run" deleted from `skills/implement/orchestration.md:817`: `bin/test "tests/text/test_broad_gate_rule.py::test_the_review_skill_cites_the_owner_for_when_the_orchestrator_opens_the_gate_file" "tests/text/test_broad_gate_rule.py::test_the_drain_cites_the_owner_for_when_a_row_moves_out" -p no:xdist -q`, 2 passed; read `tests/conftest.py:861-868`
```

Why it matters: *Scope* item 7 promises that each of the three texts the issue names is read by a case that holds the no-round case and the citation of the owner. Two of the cases hold the citation and leave the no-round case open.

- *Scope* item 3 gives the sentence a new subject: "the orchestrator of any work item, not of a review run alone". The subject is what makes the sentence reach an orchestrator with no round, and `skills/code-review/SKILL.md:19` holds it. The review skill's case asserts only that the owner is cited. With the subject set back to "A session orchestrating a review run", the case passed (probe below). An orchestrator with no round would then read the sentence as not addressed to it, which is the defect #1710 names.
- *Scope* item 2 gives the drain three no-round clauses. The first paragraph says when a row whose destination stands outside the directory moves out where no round runs (`skills/implement/orchestration.md:791-792`). The paragraph opening **A row that first arises once no round is to follow** names the build's fix (line 809). The `Doable within this pull request` row reads "where rounds run" (line 817). The drain's case asserts "Where no round runs" once in the whole body, so line 809 alone keeps it green. With the clauses at lines 791-792 and 817 removed, the case passed (probe below).
- The drain's case also reads past its section. `flat` joins the file into one line (`tests/conftest.py:861-868`), so `.split("\n## ")[0]` at `tests/text/test_broad_gate_rule.py:256` never splits. The case's body runs from the drain's heading to the end of the file, and it holds the next section, *Orchestrator: where a decision or a lesson is written*. A "Where no round runs" or a citation of step 2 in that section would keep the case green with the drain's clauses gone.

The fix below reads the drain through `section`, which the file already imports, and pins each clause where it stands. Contract rule 15 has each new assertion shown red with only its clause removed.

```python
def test_the_review_skill_cites_the_owner_for_when_the_orchestrator_opens_the_gate_file():
    """#1710, design *Scope* item 3. The paragraph under the title gave the
    moment the orchestrator opens `skills/code-review/gate-to-pull-request.md`
    as the last round record with no finding open, and named a session
    orchestrating a review run, so the orchestrator of a work item with no
    round read no moment there. Its subject is the orchestrator of any work
    item, and the moment is the owner's, cited."""
    text = flat("skills", "code-review", "SKILL.md")
    opening = text.split("## Two stages, in order")[0]
    assert (
        "The orchestrator of any work item opens "
        "`skills/code-review/gate-to-pull-request.md`" in opening
    ), "the opening addresses no orchestrator of a work item with no round"
    sentence = opening.split("`skills/code-review/gate-to-pull-request.md`", 1)[1]
    assert OWNER in sentence, "the opening no longer cites the owner of the moment"


def test_the_drain_cites_the_owner_for_when_a_row_moves_out():
    """#1710, design *Scope* item 2. The drain moved every other row out once
    the last round record had no finding open, so a work item with no round
    had no moment for its rows. The section cites step 2 of the owner's
    section, and each paragraph and row that named a round names the case
    where no round runs."""
    body = section(
        read("skills", "implement", "orchestration.md"),
        "## Orchestrator: drain the rows before the broad run, and keep the records",
    )
    paragraphs = [" ".join(part.split()) for part in body.split("\n\n")]

    def paragraph(opening):
        return next(part for part in paragraphs if part.startswith(opening))

    assert (
        "step 2 of *Orchestrator: the order inside a ticket* above gives"
        in paragraph("**Every other row moves out")
    ), "the drain no longer cites the owner of the moment"
    assert "Where no round runs" in paragraph(
        "**A row whose destination stands outside"
    ), "a row outside the directory has no moment where no round runs"
    assert "Where no round runs" in paragraph(
        "**A row that first arises once no round is to follow"
    ), "a row that arises late names no case with no round"
    doable = next(
        line
        for line in body.splitlines()
        if line.startswith("| Doable within this pull request |")
    )
    assert "where rounds run" in doable, (
        "the doable row owes a verifying round where no round runs"
    )
```

The snippet assumes finding 1's fix, so it holds no absence assertion. It assumes `section` returns the section's lines joined by newlines with blank lines between paragraphs, as `tests/conftest.py` `section` states.

```iadd
verdict: fixed 114056261
answer: Fixed with the proposed code, after reading it against the texts: the review skill's case asserts the subject "The orchestrator of any work item opens `skills/code-review/gate-to-pull-request.md`" and then the citation, and the drain's case reads its section through `section` and holds each clause in its own paragraph (the owner's citation, "Where no round runs" in the paragraph on a row outside the directory and in the paragraph on a row that arises late, and "where rounds run" in the doable row). The two cases are red against the old texts on those assertions, run at `869b67870` with the new tests copied over it. `agentic mutate`, each run committed first, each killed: the review skill's subject set back to "A session orchestrating a review run opens"; the drain's first-paragraph sentence deleted; "where rounds run" deleted from the doable row; "Where no round runs" of the third paragraph changed to "Where a round runs". No mutant survived. The `flat`-then-`split` defect is gone with the old body.
```

### 3. The phase record does not show the build's runs of `bin/agentic --help` and `bin/agentic gate --help`, which the *Verified by* cell gives it

```iadd
severity: should
kind: promise not shown
location: `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/trail/phases/phase-1.md`
evidence: read `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/frame/plan.md:42`, `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/trail/phases/phase-1.md:18-24`; executed `bin/agentic --help` and `bin/agentic gate --help` from the clone's top level at `8ea7cc7d1`
```

Why it matters: the *Verified by* cell of phase 1 (`frame/plan.md:42`) gives the build the run on the real path for the issue's second *Done when* line. That run is the search, plus `bin/agentic --help` and `bin/agentic gate --help` run from the top level. Scenario S5 of `frame/design.md` names the same two commands. The phase record labels the search (line 22), the red runs (line 18) and the mutations (line 20). It labels no run of either help command. It also labels no result for the cell's two suite commands: line 24 only says that the line-wrap case caught two lines. *A promise is read four ways* in `skills/code-review/SKILL.md` makes a run the build owed that does not show a finding. The orchestrator reads the phase record to learn which runs are taken and which come to it.

The round ran both commands at the target. `bin/agentic --help` prints the gate's line as "the one broad run, taken once the build and any review rounds have ended". `bin/agentic gate --help` opens its description with "The one broad run, once the build and any review rounds have ended". So the code holds, and the fix is the record's label alone. The builder writes it from runs it takes itself, with the commit and what each command printed:

```markdown
Runs of the phase's *Verified by* cell, executed from the top level at the
commit named in each: `bin/agentic --help` prints the gate's line as "the one
broad run, taken once the build and any review rounds have ended", and
`bin/agentic gate --help` opens its description with "The one broad run, once
the build and any review rounds have ended"; neither names a round as the
moment alone. `bin/test tests/text tests/behaviour -q` and `bin/test
tests/skills/test_agentic.py tests/skills/test_broad_gate.py
tests/test_run_tests.py -q` each passed, with the count each printed.
```

```iadd
verdict: fixed 962a76a42
answer: The phase record now holds the runs of the *Verified by* cell as I took them at `114056261`: `bin/agentic --help` and `bin/agentic gate --help` with what each printed, and the two suite commands with their counts (995 passed, 11 skipped, 1 warning; 689 passed, 1 skipped). The record's account of the red cases and of the keep file is corrected to the state this pass leaves, since HEAD contradicted both. No code changed for this finding. The fix pass read the range from `8ea7cc7d1`: no frame file states anything HEAD contradicts, because `frame/design.md` G5 and G8 are claims about the commit the framer read.
```

## Confirmations

What matched: *Scope* item 1 and the build's choice under A16. The sentence of step 2 of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* (lines 50-61) is unchanged, so the diff leaves it out. The two cases of G1 passed in `bin/test tests/text/test_the_rules_have_one_owner.py`, executed.

What matched: the no-round case of the owner reads only where `routing.md` answers `Review` with `straight to the PR` and no round runs. `skills/implement/routing-question.md:107` gives `Review` two values, so a raised route takes the round case (S3), read.

What matched: *Scope* items 2 to 5. Each text the item lists is rewritten at `8ea7cc7d1`: the drain (`skills/implement/orchestration.md:779-825`), the review skill's opening (`skills/code-review/SKILL.md:16-22`), the broad gate section and the scope label (`skills/verify/orchestration.md:16-30`, `skills/verify/SKILL.md:209`), contract rule 2, the inspector's description, the four places in `skills/code-review/orchestration.md` and `skills/code-review/gate-to-pull-request.md`, the `Broad gate` row and template, the bootstrap's two sentences, the two help texts, `CONTRIBUTING.md`, `bin/test`, `tests/run_tests.py` and the three test comments, read. No rewritten text restates the owner's two conditions, read.

What matched: the class (S4). The search of phase 1 at `8ea7cc7d1` printed 38 lines, and `diff` against `frame/keep-1.txt` exited 0, executed. A second search flattened every tracked file outside `agentory/`, joining all whitespace into single spaces, and matched a wider set of round-timing wordings. Of the 63 places it printed, none outside `tests/` times a step that a work item with no round takes by the rounds alone. The ones that remain are the policy root's two sentences, which `## Rule changes` carries, `README.md`'s narration of the route through the review chain, and lines of the keep table's kinds (executed). By contract rule 12, the search is a sample: it finds only the wordings its pattern names.

What matched: S5. `bin/agentic --help` and `bin/agentic gate --help` print the new phrase, executed (finding 3 is about the record, not the code).

What matched: the two `from` values of `frame/design.md` `## Rule changes` stand word for word in `docs/running/the-broad-gate.md:3-6` and `:11-14` at the target, read. The build edits no file of the policy root, read from the diff's file list.

What matched: `uvx ruff check` and `uvx ruff format --check` over the nine Python files the range changes both exit 0, executed. `bin/test` over `tests/text/test_broad_gate_rule.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_docs_line_wrap.py`, `tests/text/test_the_chain_section_has_one_shape.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py` and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` gives 220 passed, executed. Its one warning, at `skills/code-review/SKILL.md:387`, stands on a line the range does not change. `bin/test` over `tests/skills/test_agentic.py::Test_main`, the new case of `tests/skills/test_broad_gate.py` and `tests/test_run_tests.py` gives 106 passed, executed.

What matched: the new cases against their group. `bin/agentic layout --pairs` names no pair that holds a new case, executed. Each of the five new cases reads a text no earlier case of its file read for this fact, read.

What matched: the red claims of `trail/phases/phase-1.md:18`. Each new case holds a positive assertion that the text at `25c8efa25` fails, read from `git show 25c8efa25:<path>` for the five texts. Finding 1 depends on this.

What matched: `pr.md` opens with `Closes #1710`. Each of its three quotes stands word for word at its coordinate, the two rows of `frame/plan.md` *Judgments of the run* and the first item of `gaps.md` *Not done*, read. The range adds no gate and no mechanism, so `CONTRIBUTING.md` *What a change to a gate must carry* asks nothing of the body. `.github/PULL_REQUEST_TEMPLATE.md` asks for what changes and how it was verified, which `agentic pr-body` composes from the records, read.

What matched: the opening sentence of each `changelog.md` item, and each sentence of its *Fixed* item, matches the diff, read. The row of `gaps.md` `## Not verified` names the orchestrator for the broad gate, read.

What matched: `routing.md`, the `chosen` and `left to the build` rows of `frame/plan.md` *Alternatives considered*, *Phases*, *Overlap with the release*, *Operational impact* and the rows of `frame/questions.md`, read against the target. No sentence of them is one the target contradicts.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the branch's last commit; the round ran only the narrow modules named above (contract rule 2) | `gaps.md` `## Not verified` | the orchestrator, after the last round, at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives |
| The five mutations the phase record claims killed; the round read the claim and did not run `agentic mutate` again | `agentory/threads/1796171342-a-work-item-with-no-round-is-timed/trail/phases/phase-1.md:20` | the fix pass, which re-runs a mutation of each case finding 2 changes |

## Probes

| Command | Result |
|---|---|
| In the clone, the subject at `skills/code-review/SKILL.md:19` set back to "A session orchestrating a review run opens", the sentence at `skills/implement/orchestration.md:791-792` and the clause "where rounds run" at `:817` deleted, each through `Edit`; then `bin/test` on the review skill's case and the drain's case of `tests/text/test_broad_gate_rule.py` with `-p no:xdist -q`; then `git checkout -q HEAD --` on both texts | 2 passed: neither case holds the clauses removed. Both texts restored, and `git status --short` printed nothing |
| A whitespace-flattened search, in `python3 -c`, over every file `git ls-files` lists outside `agentory/`, for round-timing wordings | 63 places printed; none outside `tests/` times a step a work item with no round takes by the rounds alone, except the policy root's two sentences and `README.md`'s narration |
