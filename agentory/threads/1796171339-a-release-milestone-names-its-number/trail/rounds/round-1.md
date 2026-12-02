# Review round 1: 1796171339-a-release-milestone-names-its-number

```iadd
target: d7da3eb58 against 25c8efa25
```

The round reviewed the range `25c8efa25..d7da3eb58` in a `git clone --no-local` of the branch worktree at `d7da3eb58`, under the round's scratch directory. That covers the frame at `69bb17d88`, phase 1 (`893bd8c85..9f878e02d`), the framer's fold at `0ad1db76a`, phase 2 (`0ad1db76a..b64393ae7`) and the orchestrator's `d7da3eb58`. It read the new module `.github/scripts/release_milestone.py` and its cases, the wiring and docstring changes of `.github/scripts/release_completeness_check.py`, `.github/scripts/publish_release_note.py`, `.github/workflows/hygiene.yml`, the three documents of `docs/releasing/`, the new paragraph of `skills/implement/orchestration.md`, and `tests/text/test_a_release_milestone_names_the_release.py`. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md` and both phase records. No `pr.<lang>.md` stands, since both language keys of `agentory/config.json` are English. This is the first round, so no fact is carried from an earlier record, and every coordinate below was opened at the target. No `agentory/parity.json` stands, and `agentory/config.json` has no `File length` key. The crafter's account in `trail/phases/phase-1.md` and `trail/phases/phase-2.md`, the docstrings and the commit messages were read as claims and checked against the code.

## Findings

### 1. The S17 case searches the whole tree, so a later work item's records or any new text holding one of its eight phrases fails the suite

```iadd
severity: should
kind: unforeseen defect
location: `tests/text/test_a_release_milestone_names_the_release.py:175-213`
evidence: executed `git grep -n -F ':!agentory/threads/1796171339' -- tests`, `git grep -n -F "outside this work item's directory"`; read `tests/text/test_a_release_milestone_names_the_release.py:175-213`, `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/design.md:239`, `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/design.md:37-52`
```

Why it matters: S17 (`frame/design.md:239`) holds the texts *Scope* items 2 to 8 name: "In the texts *Scope* items 2 to 8 name, no sentence says...". The case built for it, `test_refuses_a_text_that_states_the_old_rule`, runs `git grep` over `.`, the whole tree, and leaves out only this work item's directory and its own file. So it reaches every other work item's records under `agentory/threads/`, every skill and every document. A later framer's *Grounding* row that quotes #1671's rule the way this frame's G12 does (`frame/design.md:37-52`) fails the suite in an unrelated build. So does any later text that writes an ordinary phrase such as "no milestone moves" or "no issue moves between". That crafter then has to edit this case, which belongs to no work item of theirs. `skills/core/SKILL.md` *The rule a mechanism is kept against* says a reading guessed from words is reported, never used to block, and the suite blocks.

The case also names this work item's directory as a pathspec (`:205`). It is the only test in the tree that names a real work item's directory (the first `git grep` above printed it alone). The settle removes that directory, and the exclusion then names a path nothing holds.

The fix scopes the search to the texts S17 names, which also removes both exclusions. The second `git grep` printed nothing else in the tree that states the case's scope, so the docstring is the one other statement the fix reaches. The word-built pattern can stay: the claim in `trail/phases/phase-2.md` that it keeps the phase's one-time search clean holds. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it.

```python
# The texts #1769's *Scope* items 2 to 8 name, which S17 holds and no other.
OLD_RULE_TEXTS = (
    ".github/scripts/release_completeness_check.py",
    ".github/scripts/publish_release_note.py",
    ".github/workflows/hygiene.yml",
    "tests/github/test_release_completeness_check.py",
    "tests/github/test_publish_release_note.py",
    "docs/releasing/issues-and-milestones.md",
    "docs/releasing/branch-and-release.md",
    "docs/releasing/release-checklist.md",
    "skills/implement/orchestration.md",
)


def test_refuses_a_text_that_states_the_old_rule():
    """S17: the search of #1769's plan, over the texts its *Scope* items 2 to
    8 name, prints nothing."""
    # (the pattern is built as it is now)
    done = subprocess.run(
        [
            "git",
            "-C",
            ROOT,
            "grep",
            "--no-color",
            "--no-line-number",
            "-P",
            pattern,
            "--",
            *OLD_RULE_TEXTS,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert done.returncode == 1, done.stdout
    assert done.stdout == "", done.stdout
```

```iadd
verdict: fixed 4bca551ee
answer: The case `test_refuses_a_text_that_states_the_old_rule` now runs `git grep` over the nine paths of `OLD_RULE_TEXTS`, the texts *Scope* items 2 to 8 name (items 2 to 4: the release check, the workflow, the release note script and the two test files that stated the old fact; items 5 to 8: the three releasing documents and the batch section). Both exclusions are gone, since neither this work item's directory nor the file itself is among the nine, and the docstring states the new scope. The word-built pattern stays. Seen red as contract rule 15 asks: a tracked probe file `docs/test_tmp_probe.md` holding one old sentence, added with `git add -N` and removed afterwards, passed the case as fixed (1 passed) and failed it as it stood before the fix (1 failed). The search is a sample, and a statement in other words escapes it.
```

### 2. No case holds S3's `milestone absent:` beside a near title that stands alone, and a mutant that drops it passes every case

```iadd
severity: should
kind: promise not shown
location: `tests/github/test_release_milestone.py:101-110`, `.github/scripts/release_milestone.py:120`
evidence: executed `bin/test tests/github/test_release_milestone.py tests/github/test_release_completeness_check.py tests/github/test_tmp_near_alone.py -q -p no:randomly` with `.github/scripts/release_milestone.py:120` mutated to `elif not major and not near:` (1 failed, the probe; 64 passed); read `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/design.md:225-226`, `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/plan.md:59`, `agentory/threads/1796171339-a-release-milestone-names-its-number/trail/phases/phase-1.md:61-62`
```

Why it matters: S3 promises that "a run whose only open milestone opening with `release:` is such a one prints `milestone absent:` beside S4's line" (`frame/design.md:225`), and the `chosen` row A13 (`frame/plan.md:59`) fixes the same answer. The code keeps it at `.github/scripts/release_milestone.py:120`. No case holds it, though. The S4 case (`tests/github/test_release_milestone.py:101-110`) and the spelling case (`:112-128`) pass a near title alone and assert only that `milestone not read:` stands and that neither `agrees` nor `mismatch` does.

The probe changed the guard to `elif not major and not near:`, which prints no `milestone absent:` for a near title alone. All 64 cases of the two files passed, and only the probe failed. The claim in `trail/phases/phase-1.md:61-62` that `elif not major:` replaced by `elif False:` "failed the absent case" is true. That mutant removes the absent line everywhere, so it is caught by the S3 case with goal titles, and it says nothing about the near-title branch. This is S3's second sentence, a promise of the frame, and the orchestrator acts on the line at the cut (`docs/releasing/release-checklist.md` *The release pull request*).

```python
    @pytest.mark.parametrize("title", ["release: 1.2", "Release: 1.2.3"])
    def test_names_a_near_title_as_not_read_and_compares_nothing_with_it(self, title):
        """S4, and S3 for a near title that stands alone: no open milestone
        carries a release title, so `milestone absent:` is printed beside the
        near title's line."""
        out = lines_for([title])
        kinds = [opening(x) for x in out]
        assert "milestone not read:" in kinds, out
        assert "milestone absent:" in kinds, out
        assert "milestone agrees:" not in kinds, out
        assert "milestone mismatch:" not in kinds, out
        assert title in "\n".join(out), out
```

Seen red: the probe's assertion, the same as the added line, failed against the mutant above.

```iadd
verdict: fixed 0965c234d
answer: The near-title case asserts `milestone absent:` beside `milestone not read:`, as the proposal writes it, and its docstring says it holds S3's second sentence. Seen red with only the guard it names removed: `agentic mutate .github/scripts/release_milestone.py --replace "elif not major:" "elif not major and not near:" --tests "bin/test tests/github/test_release_milestone.py -q -k near_title"` failed both parametrized cases at the new assertion, `tests/github/test_release_milestone.py:110`, where the 64 cases passed against the same mutant before it.
```

### 3. The shipped batch paragraph has the orchestrator propose a number at every request, where S12 has a later request propose none

```iadd
severity: should
kind: promise not shown
location: `skills/implement/orchestration.md:386-389`, `agentory/threads/1796171339-a-release-milestone-names-its-number/changelog.md:14`, `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/design.md:179-187`
evidence: executed `git grep -n -F "carries the release's number in its batch"`; read `skills/implement/orchestration.md:386-396`, `docs/releasing/issues-and-milestones.md:83-84`, `docs/releasing/issues-and-milestones.md:124-130`, `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/design.md:234`
```

Why it matters: the new paragraph reads "a request whose work lands on the release branch carries the release's number in its batch. The orchestrator proposes it with its grounds" (`skills/implement/orchestration.md:386-389`), with no condition on whether a release milestone is open. S12 (`frame/design.md:234`) says that a request whose batch finds a release milestone already open proposes no number and opens no second milestone. The repository's section keeps S12 (`docs/releasing/issues-and-milestones.md:124-130`) and conditions the proposal on "no release milestone is open" (`:83-84`). The skill is what every orchestrator opens at a request's start. An orchestrator of a later request that acts on the paragraph puts the number's question to the owner again, and that is the most expensive step the core names. It may also open a second milestone.

The `git grep` printed the same unconditional sentence in the `### Process changes` row of `changelog.md:14`, which goes into the release note, and in `frame/design.md:183`, *Scope* item 8. The paragraph wraps across lines, so the search did not print it. It is a sample under contract rules 12 and 19. The fix reaches the skill and the changelog row, and the `frame/design.md` *Scope* item 8 wording is the framer's to fold. The case `test_refuses_a_batch_paragraph_that_restates_the_rule` should also assert the condition. Finding 4 rewrites a later sentence of the same paragraph.

```markdown
**In a repository whose policy keeps a release milestone, a request whose
work lands on the release branch while no release milestone is open
carries the release's number in its batch.** The orchestrator proposes it
with its grounds, each issue's prefix among them, and the owner answers
once. A request that finds the release milestone open proposes no number
and joins it. Where the batch reaches no person,
```

For `changelog.md:14`, the change cell then reads: "In a repository whose policy keeps a release milestone, a request whose work lands on the release branch while no release milestone is open carries the release's number in its batch: the orchestrator proposes it with each issue's prefix as grounds, opens the milestone on the owner's answer, and opens none where the batch reaches no person; a later request joins the open milestone".

```iadd
verdict: fixed 4bca551ee
location: `tests/text/test_a_release_milestone_names_the_release.py`
answer: The paragraph now opens "a request whose work lands on the release branch while no release milestone is open carries the release's number in its batch" and says "A request that finds the release milestone open proposes no number and joins it", as folded *Scope* item 8 states with S12. The change cell of the `### Process changes` row of `changelog.md` carries the condition and "a later request joins the open milestone", as the proposal words it. `test_refuses_a_batch_paragraph_that_restates_the_rule` asserts both sentences, so the fix went to a path the finding's `location:` does not name, the test file. Seen red: the case run against the paragraph as it stood before the fix failed at the condition assertion. Run again after the last fix commit, `git grep -n -F "carries the release's number in its batch"` prints the changelog row, which carries the condition, and `skills/implement/orchestration.md:388`, the wrapped paragraph, whose condition stands on the line before; both read the condition.
```

### 4. The shipped batch paragraph calls the plugin's own document "this repository's", which an orchestrator in a user's repository reads as its own policy

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:391-395`
evidence: executed `git grep -n -F "this repository's is"`, `git grep -n "this repository" -- skills agents templates`; read `skills/implement/orchestration.md:386-396`, `agentory/threads/1796171339-a-release-milestone-names-its-number/frame/plan.md:35`
```

Why it matters: the paragraph ends "so the rule is that repository's document, and this repository's is `docs/releasing/issues-and-milestones.md` *A release milestone names the release while it is built*". In the shipped skills, "this repository" means the repository the session works in. `skills/config/SKILL.md` and the `agentic` commands use it that way (the second `git grep` above), and a skill names the plugin's source as "the plugin's own repository" (`skills/settle/SKILL.md:468`). An orchestrator in a user's repository reads the sentence as naming its own repository's policy. Contract rule 11 resolves the `docs/` path to the plugin's file, so the citation opens. That orchestrator can then take a release milestone to be its repository's policy, and open one on that repository's tracker without any document of that repository ordering it. `docs/running/the-run.md` *The run* leaves such a write to the person. The `chosen` row A2 (`frame/plan.md:35`) puts the rule in this repository's document because a milestone's shape is a convention each repository owns, and the sentence undoes that for a reader outside the plugin's own repository. The frame's own phrase in *Scope* item 8, "as this repository's", is correct where it stands, in a record of the plugin's repository. Copied into a shipped text, it reads two ways.

The first `git grep` printed only `skills/implement/orchestration.md:393`. The case `test_refuses_a_batch_paragraph_that_restates_the_rule` asserts the citation by its path and heading, and the fix keeps both.

```markdown
as a row of `frame/questions.md`. A milestone's shape is a tracker
convention each repository owns, as the version is, so the rule is that
repository's document. The plugin's own repository keeps its rule in
`docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built*. A repository whose policy keeps no such
milestone asks nothing here.
```

```iadd
verdict: fixed 4bca551ee
location: `tests/text/test_a_release_milestone_names_the_release.py`
answer: The paragraph now says the rule is "the document of the repository the session works in" and that "The plugin's own repository keeps its rule in `docs/releasing/issues-and-milestones.md` *A release milestone names the release while it is built*", the folded *Scope* item 8's wording. The case asserts that sentence and that "this repository" stands nowhere in the section's body, and its docstring says the plugin's own repository's section, so the fix went to the test file the finding's `location:` does not name. Seen red with only that guard: the paragraph with ", this repository's included" added to the rule sentence failed on `assert "this repository" not in body`. Run again after the last fix commit, `git grep -n -F "this repository's is"` prints no line of `skills/` or `docs/`. The set run: `bin/test tests/text tests/behaviour tests/github/test_release_milestone.py tests/github/test_release_completeness_check.py -q` printed 1068 passed, 11 skipped, 1 warning, the warning being `skills/code-review/SKILL.md:385`, a file this pass does not change; `ruff check` and `ruff format` ran over the two test files the pass changed, and no repository-wide lint. The account of the read of the range: `agentic range agentory/threads/1796171339-a-release-milestone-names-its-number --from d7da3eb58 --out <scratch>/fix-1/range.txt`, run at `4bca551ee`, printed `wrote: <scratch>/fix-1/range.txt, 789 lines` and `bound: 40 lines, printed hunks cut at it: 2`, read to its last line, with the fold's `frame/design.md` and `frame/plan.md` hunks among them. Statements HEAD contradicts in a file the pass writes: none. In a frame file: none the fold left, since *Scope* items 5 and 6 and G4 quote the old texts as the tree at `c17c1fdff` held them. The sample did not reach statements of the unconditional proposal in other words; `git grep -n -F "while no release milestone is open"` lists the changelog row, `frame/design.md` *Scope* item 8 and S9, the paragraph and the case, each with the condition.
```

## Confirmations

What matched: H1 holds in the code. `.github/scripts/release_milestone.py:84-149` opens every line with one of the four openings and prints each title and each tracker error through `json.dumps`. A refused read is caught as `SystemExit`, which `lib/gitcmd.py#Failed` is, so it becomes one line. `.github/scripts/release_completeness_check.py:324-328` prints the lines and the exit code rests on none of them (read). The narrow files ran green: `bin/test` over `tests/github/test_release_milestone.py`, `tests/github/test_release_completeness_check.py`, `tests/github/test_publish_release_note.py` and `tests/text/test_a_release_milestone_names_the_release.py` passed 160 (executed).

What matched: H3 is read in its one spelling. `TITLE.fullmatch` with ASCII digits (`.github/scripts/release_milestone.py:53`, `:90`) rejects a trailing space, a second space, a trailing line break and a suffix, and the spelling case holds each one (read). The module and the release check share one `close_issues_on_release.py` instance through `lib/sibling.py#load`'s cache, so the wiring cases' fake tracker reaches the milestone read (read, `lib/sibling.py:93-113`).

What matched: the run on the real path that phase 1 owed, rerun by this round. `BASE=gh/main HEAD_SHA=gh/release/next REPO=<owner>/<repo> python3 .github/scripts/release_completeness_check.py`, with `gh/main` at `d71fc817` and `gh/release/next` at `25c8efa2` fetched from the real remote, exited 0. It printed `number read: 0.46.2` and `milestone mismatch: the subjects read 0.46.2 and no open release title names it: "release: 0.47.0"`, as `trail/phases/phase-1.md` claims. The same run with `HEAD_SHA=HEAD` at the target exited 0 and printed `number read: 0.47.0` and `milestone agrees: "release: 0.47.0" names the number read, 0.47.0` (executed).

What matched: H4. The module docstring cites `docs/releasing/issues-and-milestones.md` *A release milestone names the release while it is built* (`.github/scripts/release_milestone.py:9-10`), and that heading stands at `docs/releasing/issues-and-milestones.md:67` (read).

What matched: H2 in the tree. The new section lists the five parts in order with H2's contents, says the description holds no cut point and why, and puts a rename's reason in the `Number:` part (`docs/releasing/issues-and-milestones.md:105-123`, read).

What matched: each `## Removes` row is gone from its coordinate. These are the `takes three shapes` paragraph, the retitle sentence, the two sentences of `docs/releasing/branch-and-release.md`, the checklist's *Before starting* sentence, the two docstrings, the workflow comment and the renamed case `Test_main.test_accepts_a_run_that_names_no_head_branch`. The renamed case now pins the one `gh api` call instead of none (read, `git diff 25c8efa25..d7da3eb58`).

What matched: S17 outside the line-by-line search. A search of every tracked file under `docs`, `skills`, `agents`, `.github`, `tests`, `templates` and the READMEs, with whitespace runs flattened so a wrapped sentence reads as one, printed no sentence saying that no milestone names a release's number, that a planned milestone never holds a number, or that no person approves the number (executed, a sample of nine patterns). It printed "a release takes its number (only) when it is cut" at `.github/scripts/label_merged_on_release_branch.py`, its test and `.github/workflows/hygiene.yml:124`. The first two stand on the label, which *Scope* Out keeps. The third is still true of the version the release ships at. None of the three is one of S17's statements.

What matched: phase 2's two departures, read as claims. The bold lead at `docs/releasing/issues-and-milestones.md:19` now reads "A goal milestone is named by what it builds and carries no number", which is *Scope* item 5's "a goal milestone is still named by its goal" and keeps the paragraph's place. The S17 case joins the words with `[ ]`, and each `[ ]` matches the one space the plan's pattern has, so the case reads the same alternatives (read, `tests/text/test_a_release_milestone_names_the_release.py:180-192`).

What matched: the tracker's release milestone, against the closed `gaps.md` row. `gh api repos/<owner>/<repo>/milestones/139` printed the title `release: 0.47.0`, which is H3's form. The description holds `Goal:`, `Number:`, `Order:`, `Taken in during the run:` and `Left to a later release:` in that order, each a paragraph opening with its label, and no `Cut point:`. `Number:` names 0.47.0 as the next minor of 0.46.1, each issue's prefix and the owner's approval dated 2026-12-02. `Order:` says the four run side by side and where their merge order is stated, and the last two parts read `none yet`. `gh issue list --milestone 'release: 0.47.0'` printed #1769, #1740, #1739 and #1710 (executed). Whether `Goal:` names one purpose is a row of `## Not judged`.

What matched: the overlap with #1740. `git merge-tree --write-tree` of the target with `fix/1740-workflow-commands-print-values-raw` at `56b8dd212` wrote a tree with no conflict, and #1740 does not touch the comment or the call this work changes (executed).

What matched: `pr.md`. Each quote stands word for word at the coordinate it names, in `frame/plan.md` *Judgments of the run*, `frame/design.md` *Removes* and `frame/questions.md` Q1 to Q3. `CONTRIBUTING.md` *What a change to a gate must carry* asks for the failure direction, the prompt budget, what the change removes and what the check reads, and the quoted rows answer each. The whole `## Removes` paragraph reaches the body with the records' copy that `agentic pr-body` writes beneath `pr.md` (`skills/implement/SKILL.md:411`) (read).

What matched: `changelog.md` and `gaps.md`, apart from finding 3. Each sentence of the fragment matches the target. `gaps.md` is new in this range, so no row left it, and each open row names the party that answers it (read).

The release check's docstring (`.github/scripts/release_completeness_check.py:59-61`) and the checklist (`docs/releasing/release-checklist.md:175-176`) say the run prints "one line" about the milestone. A near title or a major adds a second line (S4, S6). The checklist goes on to say what the orchestrator does with each opening, so no reader acts on the count. That is why this is no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the milestone's `Goal:` part names "the one purpose the release's issues share", as H2 asks. It names three: the release's number, lines nothing can forge (#1739, #1740), and the timing of a work item with no round (#1710). `docs/releasing/issues-and-milestones.md` *No number caps a milestone* reads a description that can no longer name one purpose as a release grown past it, and that is the owner's sizing judgment | the tracker, milestone 139 `Goal:` | the owner |
| Whether the `release` job's token with `issues: read` lists milestones on GitHub's runner (`frame/questions.md` Q3) | `.github/workflows/hygiene.yml` | the orchestrator, from the release pull request's job log, as the open `gaps.md` row states |
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check. This round ran four test files and labels the suite `unverified` | the whole tree | the orchestrator. Once the findings above are closed and a verifying round leaves nothing open, its runs on the real path come due, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_release_milestone.py tests/github/test_release_completeness_check.py tests/github/test_publish_release_note.py tests/text/test_a_release_milestone_names_the_release.py -q` | 160 passed |
| `bin/test tests/github/test_release_milestone.py tests/github/test_release_completeness_check.py tests/github/test_tmp_near_alone.py -q -p no:randomly`, with `.github/scripts/release_milestone.py:120` changed to `elif not major and not near:` in the clone and restored after; the probe calls `judge(["release: 1.2"], "0.8.1", "0.9.0")` and asserts a `milestone absent:` line | 1 failed (the probe), 64 passed: the mutant survives every existing case |
| `BASE=gh/main HEAD_SHA=gh/release/next REPO=<owner>/<repo> python3 .github/scripts/release_completeness_check.py`, `gh/main` at `d71fc817`, `gh/release/next` at `25c8efa2` | exit 0; `number read: 0.46.2`; `milestone mismatch: ... "release: 0.47.0"` |
| `BASE=gh/main HEAD_SHA=HEAD REPO=<owner>/<repo> python3 .github/scripts/release_completeness_check.py` at `d7da3eb58` | exit 0; `number read: 0.47.0`; `milestone agrees: "release: 0.47.0" names the number read, 0.47.0` |
| `git merge-tree --write-tree --name-only HEAD fix/1740-workflow-commands-print-values-raw` | a tree id and no conflicted path |
| a Python search of the tracked texts with whitespace flattened, nine patterns of the old rule | the label and `hygiene.yml` lines named under `## Confirmations`, and no S17 statement |
