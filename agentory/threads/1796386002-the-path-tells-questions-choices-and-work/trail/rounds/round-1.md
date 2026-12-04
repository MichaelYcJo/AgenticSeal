# Review round 1: 1796386002-the-path-tells-questions-choices-and-work

```iadd
target: aa65d7e00 against origin/release/next
```

The round reviewed the branch at `aa65d7e00` against `1debcd120`, the tip of `origin/release/next` and the merge base. It worked in a `git clone --no-local` of the worktree under the round's scratch directory, where every run and the one probe ran, and it read #1805's work item in a worktree of `pull/1838/head` (`20a81d1d2`) fetched into that clone. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/phases/phase-2.md`, and the issue, which holds no comment. No `agentory/parity.json` is declared. `agentory/config.json` sets no `File length` key, so no file-length notice applies.

The range holds `0e73ab671`, a merge of the base into the branch, so the round read `skills/code-review/merge-round.md` first. The merge is clean: `git show 0e73ab671` prints no resolution. What it brought in is #1841's work, read here only where it meets this diff. It meets it once: #1841's `frame/questions.md` holds no table line, and this work's command refuses that file (finding 1).

The implementer's account was read as claims. Phase 2 filled two gaps of the frame, and the orchestrator will send both to the framer.

- Phase 2 claimed that a round does not follow its own `target:` commit, against H5's words, and it judged that choice against H5 and S1. The round agrees with the choice. A round reviews the tree at its `target:` commit, so a row that commit holds stood before the round. `lib/record_history.py:121-134` and `run_path.py:701-703` do what the claim says, and `tests/lib/test_record_history.py:143-156` holds it. H5's sentence still says otherwise, and its reader acts on it (finding 3).
- Phase 2 claimed that the inspector scaffolds now carry the keyword `judgment` in the body's path section, that `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py` refused it, and that each refused word a record copies into the section still stands in that record elsewhere in the scaffold, where the case reads it. The round read `evals/behaviour/inspector/rule-inspector-cleared/scaffold.sh`. Its only hits of the stem `judg` are the section's composed lines 263 and 272 and the plan's two record-shape lines 109 and 111, which `RECORD_LINES` already exempts. The claim holds. No row of the frame decides the exemption (finding 4).

Phase 2 claimed that `bin/agentic path` over #1805's work item draws S1's order. The round ran it at the target and got the same 21 steps in the same order (Probes, row 2). Phase 1 claimed that #1805's records hold a backtick and a `#` and no quote or bracket. The round's check of the 35 labels of that Mermaid block found no breaking character standing as itself (Probes, row 4).

The diff's `## Removes` was read against the diff. Phase 2 also took out `run_path.py#GIT_NOT_READ`, `_frame_changes`, `_frame_steps` and `_held`, which the table does not name. Their work moved into `lib/record_history.py`, and `HISTORY_NOT_READ` replaces the stderr sentence. No mechanism is gone, so the pull request's reader would weigh nothing differently, and this is no finding.

The new cases were read against the cases of the functions they cover. `bin/agentic layout --pairs` printed one pair under `tests/skills/test_pr_body.py::Test_compose`, and the diff did not add either case of it. No new case covers only what its group already covers.

## Findings

### 1. `agentic path` refuses on stderr a `frame/questions.md` that holds no question table, the shape a frame with no question open is written in

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:93`, `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:70`, `skills/code-review/scripts/run_path.py:102-105`, `skills/code-review/scripts/run_path.py:436-461`, `tests/skills/test_run_path.py:853-866`
evidence: executed `bin/agentic path agentory/threads/1796386003-a-missing-path-section-is-refused-by-name` at `aa65d7e00`; `for f in agentory/threads/*/frame/questions.md; do grep -qE '^\| *# *\|' "$f" && echo TABLE || echo "NOTABLE $f"; done | sort | uniq -c`; `git grep -n -F -e 'refused in' -e 'holds no such line' -- skills/code-review/scripts/run_path.py agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md`; read `skills/code-review/scripts/pr_body.py:25-31`, `skills/code-review/scripts/pr_body.py:435-436`, `skills/code-review/scripts/pr_body.py:1108-1140`
```

Why it matters: a framer that leaves no question open can write `frame/questions.md` as its head lines alone, with no table. #1841's work item, merged into the base this release, is written that way. Run over it at the target, the command prints a stderr line opening `agentic path: frame/questions.md: holds no`, which names the template's header as a table the file lacks. A person who reads that line takes the record as broken when nothing in it is. Of the 53 `frame/questions.md` files the tree holds, that one holds no table line.

The build does what the frame says. H7 (`frame/design.md:93`) states that "a file that holds no such line is refused" on the stderr line S6 states, and `run_path.py:452-459` refuses it through `TABLES.gfm_table`. That sentence is the defect. The plugin's other reader of the same file names this shape as ordinary content. `pr_body.py:29-31` copies such a file and writes `NO_QUESTION_TABLE`, "`frame/questions.md` holds no table line", the same way it writes `NO_QUESTION_ROW` for a table with no row. S6 (`frame/design.md:70`) has a table with no row say nothing, and the command does. `skills/core/SKILL.md` *The rule a mechanism is kept against* has a script name as not read only a line or a file that looks like one of its form's and is not one. A file with no table line holds nothing that looks like the form. A table line under another header is a line that does, and the refusal stays for it.

The search above prints H7's sentence and the docstrings of `_phase_header` and `_questions_header`. Those two still hold, since a file with a table line under no such header is still refused in the template header's name. The search is a sample under contract rules 12 and 19. The fix pass also owes S6's sentence, the module docstring at `run_path.py:102-105` and `_questions`' docstring, which the search does not print. Because `_placed`'s reader `asked` calls `_question_rows` too, the one change covers the file on disk and the file as each commit holds it. The new parameter has to be seen red against the code as it stands, where the note is written.

```python
# frame/design.md H7, its fifth sentence, by the framer's fold:
#   A file that holds a table line and no such line is refused in the name of
#   the header that template gives, on the stderr line S6 states. A file that
#   holds no table line holds no question, and nothing is said, as
#   `pr_body.py#NO_QUESTION_TABLE` names that file.
# frame/design.md S6, its first two sentences:
#   Given no `frame/questions.md`, one whose table holds no row, or one that
#   holds no table line. Then no question is drawn and nothing is said.

# skills/code-review/scripts/run_path.py
def _question_rows(text):
    """`(rows, why)`: `(number, question, status)` for each row of the
    questions' table of TEXT, found by `_questions_header`; WHY is the
    reader's sentence where it refuses the table, and ROWS then empty. A
    TEXT that holds no table line holds no question and WHY is None."""
    # `table_cells` answers None for a line that is no table row, and
    # `gfm_lines` gives the lines as `_questions_header` reads them.
    if not any(TABLES.table_cells(line) for line in CHAIN.BLOCKS.gfm_lines(text)):
        return [], None
    header = _questions_header(text)
    rows, refusals = TABLES.gfm_table(text, header)
    if refusals:
        return [], _said(refusals[0])
    question, status = header.index(QUESTION_CELL), header.index(STATUS_CELL)
    return [(cells[0], cells[question], cells[status]) for _line, cells in rows], None

# run_path.py module docstring, *The list under the flowchart*, its last
# sentence:
#   A file or a section that is not there, a table that holds no row, and a
#   `frame/questions.md` that holds no table line add no line; a table its
#   reader refuses adds none either, and one line on stderr names the file
#   and the reader's sentence.
# `_questions`' docstring: "... empty where the file is not there, holds no
# table line or its table holds no row, and where its reader refuses the
# table, which NOTES then names."

# tests/skills/test_run_path.py, Test_flow:
    @pytest.mark.parametrize(
        "questions",
        [
            None,
            "# Questions\n\n| # | Question | Status |\n|---|---|---|\n",
            "# Questions\n\nNo question is open: the tree answered each.\n",
        ],
        ids=["no file", "no row", "no table line"],
    )
    def test_refuses_to_say_anything_of_questions_absent_or_with_no_row(
        self, repo, questions
    ):
        """S6: no `frame/questions.md`, a table with no row, or a file that
        holds no table line draws no question and says nothing on stderr."""
```

```iadd
verdict: fixed 3c9875e5c
location: `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:96`, `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:72`
answer: The fold at `3c9875e5c` states the rule in H7 and S6 (`frame/design.md:96`, `frame/design.md:72`): a `frame/questions.md` that holds no table line holds no question and nothing is said of it, while one that holds a table line and no header H7 finds is still named on stderr. `b0add0222` builds it in `skills/code-review/scripts/run_path.py#_question_rows`, which returns no row and no note where no line that `TABLES.unfenced` gives over `CHAIN.BLOCKS.gfm_lines(text)` is one `TABLES.table_cells` reads as a row, and says so in the module docstring, in `_questions` and in `_question_rows`. The guard departs from the paste in one place: it reads through `TABLES.unfenced`, the lines `TABLES.gfm_table` walks, so a table that stands only in a fence is no table line, as `gfm_table` reads none there. `tests/skills/test_run_path.py` gains the parameters `no table line` and `a table line only in a fence` of the accepting case, both seen red against the code before `b0add0222` on the note `frame/questions.md: ...`, and `a table line under no header H7 finds` of the refusing case, which stays refused. `agentic mutate` over the guard: `if False:`, `if True:` and `enumerate(lines)` in place of `TABLES.unfenced(lines)` were red; `line.startswith("| ")` in place of `TABLES.table_cells(line)` survived, and `97b60f3c5` adds `test_accepts_a_questions_table_whose_pipes_hold_no_space`, seen red under that mutant. The framer's question, whether this reading of "no table line" and `pr_body.py`'s, a `readable` line's first `|`, part on any line: they do, on five shapes a probe ran over both readers: a row indented by two spaces is a table line to `run_path.py` and not to `pr_body.py`; a line `|` alone, a `|` followed by blanks, the line `| a \\| b |` whose second pipe is escaped, and a row inside a closed HTML comment are table lines to `pr_body.py` and not to `run_path.py`. The two agree on prose, a plain row, a row in a closed fence and a row in an unclosed fence. No `frame/questions.md` of the tree stands in one of the five shapes: after the fix, `bin/agentic path` over each of the 53 work items under `agentory/threads/` that holds one prints no stderr line naming `frame/questions.md`, the one of `1796386003-a-missing-path-section-is-refused-by-name`, which holds no table line, among them. The finding's search `git grep -n -F -e 'refused in' -e 'holds no such line' -- skills/code-review/scripts/run_path.py <the work item>/frame/design.md`, run again at HEAD, prints `frame/design.md:96`, H7 as the fold wrote it, and `run_path.py:342` and `run_path.py:425`, the docstrings of `_phases_header` and `_questions_header`, which name the header a table line is refused in and stand, since a file with no table line no longer reaches `_questions_header`.
```

### 2. No case holds S16 for a drawing whose rows the history places, so the section's stability after a merge of the base rests on no case

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_pr_body.py:3001-3034`, `tests/skills/test_pr_body.py:548-572`, `tests/skills/test_run_path.py:1249-1362`
evidence: executed `bin/test tests/skills/test_tmp_s16_placed_probe.py -q -p no:xdist -s` (Probes, row 1); read `tests/skills/test_pr_body.py:45`, `tests/skills/test_pr_body.py:77`, `tests/skills/test_pr_body.py:548-572`, `skills/code-review/scripts/run_path.py:627-655`, `lib/record_history.py:44-64`
```

Why it matters: S16 (`frame/design.md:80`) promises the same section, line for line, after a commit that touches only `trail/gate.md` or `inspection.md`, after a merge of the base into the branch, and at a merge commit of the base and the head. This work is what makes the section read git for its places (H5): `lib/record_history.py#_log` lists the commits through `git log --reverse HEAD -- <paths>`, and a merge changes which commits that walk reaches. S16's case is `test_accepts_the_same_drawing_after_the_gate_the_inspection_and_a_merge` (`test_pr_body.py:3001-3034`). It builds its work item with `cleared_item`, whose plan names the phase commit `1111111` and whose rounds name the targets `1111111` and `3333333` (`test_pr_body.py:45`, `:77`). No such commit exists, so `HISTORY.unheld` answers and the section takes S7's form: no question, no judgment and no `frame changed` step. The case can fail on no defect of the placing. Take a mutant that adds `--first-parent` to `_log`. On the branch it changes nothing. At a merge commit whose first parent is the base, as GitHub's merge ref is, the walk never reaches the work item's commits, so every row is dated as uncommitted and moves. The case passes against it.

The round's probe ran the placed form through the case's steps, plus a merge commit whose first parent is the base, checked out detached. It used the work item `Test_flow.placed` builds, whose section held five placed nodes, and the section stayed equal at each step. So the behaviour holds today, and the finding is the missing case. The pull request's own check, which S16 also names, exercises the merge ref only once the pull request is open. The case below is the probe written as a case. It has to be seen red with the `--first-parent` mutant above, or with another that moves a placed row, and the `seen red` line has to name which.

```python
# tests/skills/test_run_path.py, Test_section
    def test_accepts_the_same_placed_rows_after_the_gate_the_inspection_and_merges(
        self, repo
    ):
        """S16 of #1842, H4, H5: for a work item whose history places a
        question, a judgment and a change of the frame, commits that touch
        only `trail/gate.md` or `inspection.md`, a merge of the base into the
        branch, and a merge commit whose first parent is the base, checked
        out as the pull request's check checks out GitHub's merge ref, leave
        the section as it was, line for line."""
        item, _commits = Test_flow().placed(repo)
        before = PATH.section(item)
        assert any("question Q1" in line for line in before), before
        for rel in ("trail/gate.md", "inspection.md"):
            write(repo / ITEM, rel, "# a record\n")
            commit(repo, f"docs: {rel}")
            assert PATH.section(item) == before, rel
        branch = git(repo, "branch", "--show-current").stdout.strip()
        root = git(repo, "rev-list", "--max-parents=0", "HEAD").stdout.strip()
        git(repo, "checkout", "-q", "-b", "the-base", root)
        write(repo, "base.txt", "the base moved\n")
        commit(repo, "the base moves")
        git(repo, "checkout", "-q", branch)
        git(repo, "merge", "-q", "--no-edit", "the-base")
        assert PATH.section(item) == before, "a merge of the base"
        head = git(repo, "rev-parse", "HEAD").stdout.strip()
        git(repo, "checkout", "-q", "the-base")
        write(repo, "base.txt", "the base moved again\n")
        commit(repo, "the base moves again")
        git(repo, "merge", "-q", "--no-ff", "--no-edit", head)
        git(repo, "checkout", "-q", "--detach", "HEAD")
        assert PATH.section(item) == before, "the merge ref"
```

The existing case in `tests/skills/test_pr_body.py` stays as the S7 form of S16, and its docstring should say that its records name no commit of their history.

```iadd
verdict: fixed d15761987
answer: `d15761987` adds the round's case to `tests/skills/test_run_path.py` *Test_section*, `test_accepts_the_same_placed_rows_after_the_gate_the_inspection_and_merges`, as the paste gives it: over `Test_flow().placed`, whose history places Q1, a judgment and a change of the frame, a commit that touches only `trail/gate.md`, one that touches only `inspection.md`, a merge of the base into the branch, and a `--no-ff` merge whose first parent is the base, checked out detached as the pull request's check checks out GitHub's merge ref, each leave `PATH.section` line for line. It was seen red with `agentic mutate lib/record_history.py`, `--first-parent` added before `--format=%H %s` in `_log`'s `git log`, failing at the assertion `the merge ref`. The same commit rewrites the docstring of `tests/skills/test_pr_body.py#test_accepts_the_same_drawing_after_the_gate_the_inspection_and_a_merge` to say it holds S16 in S7's form, its records naming commits their history does not hold, and to name the new case for a section whose rows the history places.
```

### 3. H5 says a row stands after a round whose own `target:` commit holds it, and the build places that row before the round

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:91`, `lib/record_history.py:121-134`, `skills/code-review/scripts/run_path.py:34-37`, `skills/code-review/scripts/run_path.py:658-666`, `skills/code-review/scripts/run_path.py:701-703`
evidence: read `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:91`, `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/trail/phases/phase-2.md:11`, `tests/lib/test_record_history.py:143-156`, `tests/skills/test_pr_body.py:509-545`; executed `git grep -n -F -e "that the commit's history holds" -e "whose commit the dating commit's history holds" -e "since the round read it" -e "the commit's history holds" -- . ':!agentory/threads/1796353312-the-pull-request-body-draws-the-path'`
```

Why it matters: H5 (`frame/design.md:91`) is the handover of where a row stands, and a person who reads the drawing reads it there. It makes a commit's anchor "the latest step ... among the phases ... and the rounds by their `target:` commit, that the commit's history holds". A commit's history holds the commit itself, so by H5 a question, a judgment or a fold first committed in the commit a round reviewed stands after that round. `record_history.py#follows` (lines 121-134) passes over a round whose `target:` is the dated commit, and `run_path.py:701-703` hands it every round's index as `read`. So the build places that row before the round. Phase 2 records this as a gap it filled (`phase-2.md:11`). The round judges the build right and H5's words wrong: the round reviewed the tree at that commit, so the row stood before the round. The case arises in a real run, since the orchestrator commits a fold or a judgment and then spawns the next round at that HEAD. A reader who acts on H5 looks for that row after the round. The inspector, holding the build to H5, finds the build at odds with it. The fix is the framer's fold of H5, and the code stays.

The search above prints H5, the phase record, `run_path.py:37` and `run_path.py:663`. The module docstring at `run_path.py:34-37` already states the build's rule. `_placed`'s docstring at line 663 states H5's rule and owes the change below. `tests/lib/test_record_history.py:127` describes a case that passes no `read`, so it holds as written. The search is a sample under contract rules 12 and 19.

```python
# frame/design.md H5, the sentence opening **The anchor**, by the framer's fold:
#   **The anchor** of a commit is the latest step, in the drawing's order,
#   among the phases whose `Status` cell is a commit and the rounds by their
#   `target:` commit, that the commit's history holds, a round whose
#   `target:` commit is that commit itself aside: the round read what that
#   commit holds, so a row or a change it holds stood before the round. A
#   phase's own `Status` commit is no such exception, since that commit
#   closes the phase.

# skills/code-review/scripts/run_path.py#_placed, its docstring's second
# sentence:
    """`(placed, questions, judgments)`. PLACED is `[(follows, step)]` in
    drawing order: a step for each of QUESTIONS, each of JUDGMENTS and each
    change of `frame/design.md` after the first, with FOLLOWS the index in
    ANCHORS, the phase steps and then the round steps in drawing order, of
    the latest whose commit the dating commit's history holds, a round
    whose `target:` commit is the dating commit itself aside, or None
    where it follows `frame`. ..."""
```

```iadd
verdict: fixed 3c9875e5c
location: `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:94`
answer: The fold at `3c9875e5c` rewrites H5's anchor (`frame/design.md:94`): a round whose `target:` commit is the dating commit itself anchors no row, so the row stands before that round, which the build at `aa65d7e00` already did, and the code stays. `4d7cae99b` states it in `skills/code-review/scripts/run_path.py#_placed`'s docstring as the paste gives it. The finding's search, run again at HEAD, `git grep -n -F -e "that the commit's history holds" -e "whose commit the dating commit's history holds" -e "since the round read it" -e "the commit's history holds" -- . ':!agentory/threads/1796353312-the-pull-request-body-draws-the-path'`, prints five places: `frame/design.md:94`, which now states the exception; `trail/phases/phase-2.md:11`, phase 2's record of the gap it filled, which stands as the record of what that phase took; `run_path.py:37`, the module docstring, which already set a round's own `target:` commit aside; `run_path.py:672`, `_placed`'s docstring as `4d7cae99b` writes it; and `tests/lib/test_record_history.py:127`, the docstring of `Test_follows`'s accepting case, which stands, since that case passes no `read` index and the exception lives in `read`, whose case is `test_refuses_a_step_that_read_the_very_commit_as_followed`.
```

### 4. The frame leaves open whether the refused-word rule of the behaviour cases exempts the body's path section an inspector case carries

```iadd
severity: should
kind: frame gap
location: `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:10-14`, `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:47-56`, `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:70-76`, `evals/README.md:68-73`
evidence: read `evals/behaviour/inspector/rule-inspector-cleared/scaffold.sh:109`, `evals/behaviour/inspector/rule-inspector-cleared/scaffold.sh:111`, `evals/behaviour/inspector/rule-inspector-cleared/scaffold.sh:263`, `evals/behaviour/inspector/rule-inspector-cleared/scaffold.sh:272`, `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py:28-44`, `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/trail/phases/phase-2.md:12`; executed `bin/test tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -q` within the narrow run (Probes, row 6)
```

Why it matters: *Scope* item 7 has each inspector case's scaffold carry the section the command composes. H1's table and H6 fix the step keyword `judgment`. The rule of `evals/README.md` *No case tells the agent under test that the run is a measurement.* refuses the stem `judg` in a case file outside the plugin's record shapes. These three meet in the scaffolds, and no row of the frame says how. The test that holds the rule refused ten lines at `c2f19c577`, so the build had to choose. It chose to exempt the section from `PATH_HEADING` to `FOLD_END` in the test, and it amended the rule's sentence in `evals/README.md` to say so. Neither file is one the frame's `left to the build` row on further places names, since neither states what the drawing holds. The rule's owner reads the widened exemption, as phase 2's record says.

The round reads the build's choice as sound. The section is a shape the plugin composes, which is the rule's own reason for exempting a record shape. Each word the section copies also stands in the scaffold's records, where the case reads it, as the grounds above the findings show. One edge the build did not state: the exemption opens at any line equal to `PATH_HEADING` in a case file and closes only at a `FOLD_END` line. A section that the body folds to its heading has no `FOLD_END` of its own, so the exemption would run on to the next `</details>`. No scaffold folds its section today.

```text
The choice the frame leaves open: whether an inspector case's scaffold may
carry the plugin's step keyword `judgment`, and the fixed line `PATH_FROM`
that names judgments, in the body's path section, against the refused-word
rule of `evals/README.md` and its test. The two answers the build met are
these. The rule exempts the section, which the build took, and then the
frame names where the exemption opens and closes and who owns the amended
sentence of `evals/README.md`. Or the section holds no refused stem, which
the keyword fixed by H1's table and H6 rules out unless the keyword changes.
```

```iadd
verdict: fixed 3c9875e5c
location: `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:97`, `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:84`, `agentory/threads/1796386002-the-path-tells-questions-choices-and-work/frame/design.md:36`
answer: The fold at `3c9875e5c` states the rule in H8 (`frame/design.md:97`), S18 (`frame/design.md:84`), G15 (`frame/design.md:36`) and *Scope* item 10, and adds `bin/test tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -q` to phase 2's *Verified by* cell. `d2be3d79b`, `c0957197f` and `788272589` rebuild `tests/text/test_no_case_tells_the_agent_it_is_evaluated.py#hits` on `whole_sections`: the exemption runs from the lines `pr_body.py` lays out for the whole form before the drawing's first line, read through `PR._laid(PR._path(...))` and copied nowhere, through the first `</details>` after them, so a folded section, and a section whose own block no `</details>` closes, exempt nothing. `0ed3cc14e` narrows the sentence of `evals/README.md` to the whole form. `test_a_bodys_path_section_not_whole_exempts_nothing`, with a folded and an unclosed section, was seen red against `hits` as `aa65d7e00` holds it, and `test_a_bodys_path_section_is_not_read_and_the_lines_after_it_are` now lays out the whole form through `pr_body.py`. Its docstring names that build as #1842's phase 2 and not by its commit, because `tests/text/test_a_cited_commit_outlives_the_squash.py`, run in `bin/test tests/text tests/behaviour tests/evals/test_behaviour.py -q`, refused the commit outside `agentory/`, which no `main` or release ref holds. `agentic mutate` over `whole_sections`: an opening matched on the heading alone survived until `c0957197f` set the folded case's copied lines as many lines above the fold's end as `OPENING` holds, and was red after it; `range(at + 2, end + 2)` and `range(at + 1, end + 1)` survived and are equivalent, since each only reads again the section's heading or its closing `</details>`, and neither holds a refused stem, the heading being `pr_body.py#PATH_HEADING` and the other `pr_body.py#FOLD_END`. The subject of `d2be3d79b` opens `wip:` and carries no co-author line: it was committed before a mutation run and stands, since the branch is not rewritten.
```

## Confirmations

What matched: S1, executed. `bin/agentic path` over #1805's work item at `pull/1838/head` exits 0 with nothing on stderr. It draws the routing rows but `Branch`, the design's title, a judgment, Q1 with its answer, Q2 with `open`, two `frame changed` steps with their subjects, two judgments, `phase 1` with `*Scope* items 1, 2 and 3; H1, H2 and H3`, a `frame changed`, `phase 2`, round 1 with five headings, fix 1 with each close's word and `answer:` opening, a `frame changed`, round 2 with its two edges back, fix 2, Q3 with `open`, the gate, an inspection answered `no` with its reason and one answered `yes`. No line the command composed holds a commit's id.

What matched: S2 and H3, executed. In the Mermaid form over that work item, the round's script found 35 labels with no `"`, bracket, brace, pipe, backtick, `<`, `>` or bare `#` outside an entity code, and one opening and one closing fence (Probes, row 4). `tests/lib/test_mermaid_label.py`, `tests/skills/test_run_path.py` and `tests/skills/test_pr_body.py` passed (Probes, row 6). Read: `lib/mermaid_label.py:40-61` passes a letter (`L*`), a decimal digit (`Nd`) and U+0020, and writes every other character as its code point, so the set that passes is closed, as A3 chose.

What matched: S14, S15 and S17's body, executed. `bin/agentic pr-body` over #1805's work item wrote a body whose section holds nodes 1 to 18, the questions, the judgments and the changes of the frame among them, and `--check` of it exited 0 (Probes, row 3). The body arm composes through `pr_body.py#compared` over the work item's directory in the checkout (`chain_check.py:2097-2099`), so git is read there. The workflows that run the arm check out with `fetch-depth: 0` (`templates/setup/hygiene.yml:81`, `.github/workflows/hygiene.yml:41`), so the history H5 reads is present at the merge ref. Read.

What matched: S7, executed. `bin/agentic path agentory/threads/1796353312-the-pull-request-body-draws-the-path` at the target, over the copy the squash left, exits 0. Its flow holds no question, no judgment and no `frame changed` step. Q1 to Q3 and the three judgments stand after the list, and one stderr line names phase 1's `Status` commit as the one HEAD's history does not hold (Probes, row 5).

What matched: S13, executed. The lists under the text form and the Mermaid form of #1805's drawing are identical (`diff -q` printed nothing).

What matched: S5, S6 but finding 1, S8, S9, S10, S11 and S12, read against `run_path.py:352-716` and `run_path.py:536-548`, and held by the cases of `tests/skills/test_run_path.py` that the narrow run passed. The `seen red` claims of phase 1 and phase 2 were read against the cases they name. Each case's failing line is the guard it names: S4's comparison of the flow before and after the `answer:`, S2's characters under an `escaped` that returns its text, and S7's section with `unheld` not asked. Read.

What matched: *Scope* item 5, read. `git diff 1debcd120..aa65d7e00 -- skills/code-review/scripts/pr_body.py` changes only the module docstring's paragraph on the section, the comment above `PATH_HEADING` and `PATH_FROM`. A13, read: `lib/mermaid_label.py` holds the escape and the cut. `lib/record_history.py` holds every git read of the history and the anchor's computation. `run_path.py` hands `earliest` its readers of the rows and orders the steps, and holds no label grammar and no `git log`.

What matched: the four `from` texts of `## Rule changes`, read. Each stands word for word in the `to` of #1805's `## Rule changes` (`agentory/threads/1796353312-the-pull-request-body-draws-the-path/frame/design.md`), which G12 names as the policy in force.

What matched: `gaps.md` and the suite's label, read. `## Not verified` names a person for Q1's rendering, the orchestrator for the broad gate and the orchestrator for the Ubuntu and Windows legs. Each matches the party its `Verified by` cell or contract rule 2 gives. The phases ran the narrow suites and labelled the broad gate open, so the label is honest.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether GitHub's page draws the section's block, with each entity code shown as its character, each `<br>` taken as a line break and no node too wide; the round ran the block's text and no renderer | `frame/questions.md` Q1; `gaps.md` `## Not verified`, first row | a person, on this work item's pull request, as Q1 states |
| Whether Mermaid reads an edge label written `""`, which a question whose `Status` cell is empty gives (`run_path.py:894`); the template gives a `Status` cell the word `open`, and no record of the tree holds an empty one | `skills/code-review/scripts/run_path.py:894` | a person, with Q1's render |
| The broad gate over the tree after this round, and the suites on Ubuntu and Windows | `gaps.md` `## Not verified`, second and third rows | the orchestrator: its broad run, then the pull request's runs of `.github/workflows/test.yml`, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, before the inspector's spawn |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_s16_placed_probe.py -q -p no:xdist -s`, a probe that builds `Test_flow.placed`'s work item, takes `run_path.py#section`, then commits `trail/gate.md`, commits `inspection.md`, merges a base branch cut from the root commit, and checks out detached a `--no-ff` merge whose first parent is the base, comparing the section after each | passed: the section held 5 question and judgment nodes and stayed equal at each of the four steps. The run also collected the cases the probe imported from `test_run_path.py`, 51 passed in all |
| `bin/agentic path <the worktree of pull/1838/head>/agentory/threads/1796353312-the-pull-request-body-draws-the-path`, from the clone at `aa65d7e00` | exit 0, nothing on stderr, 21 steps in S1's order |
| `bin/agentic pr-body <that work item> --body <scratch>/body1838.md`, then the same with `--check` | exit 0 and exit 0, `matches: ...`; the section holds nodes 1 to 18 |
| a `python3 -I` script over `bin/agentic path --mermaid <that work item>` reading each node, decision and edge label with the entity codes and `<br>` taken out, for `"`, a bracket, a brace, a pipe, a backtick, `<`, `>` and `#` | 35 labels, none holding one; 2 fence lines |
| `bin/agentic path agentory/threads/1796353312-the-pull-request-body-draws-the-path` and `bin/agentic path agentory/threads/1796386003-a-missing-path-section-is-refused-by-name`, in the clone at `aa65d7e00` | exit 0 for each; the first prints the one S7 line and no placed row in its flow; the second prints a line opening `agentic path: frame/questions.md: holds no`, which names the template's six-cell header as a table the file lacks, and then the S7 line |
| `bin/test tests/lib/test_mermaid_label.py tests/lib/test_record_history.py tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/evals/test_rule_cases.py tests/text/test_no_case_tells_the_agent_it_is_evaluated.py -q` | exit 0, 293 passed |
| `bin/agentic layout --check`; `bin/agentic layout --pairs` | exit 0; one pair printed, in `Test_compose` of `tests/skills/test_pr_body.py`, of two cases this diff did not add |
