# Phase 1: 1796171339-a-release-milestone-names-its-number

## What this phase found

**The frame held.** Each path, test name and coordinate of `frame/design.md`
*Scope* items 1 to 4 and of `## Removes` stood at HEAD as stated, and no
`chosen` row or handover needed a change. Each coordinate was opened in the
tree, not read from the frame's prose.

**Choices taken from `left to the build` rows of `frame/plan.md`
*Alternatives considered*:**

- The words of each H1 line after its opening: each title is printed through
  `json.dumps`, and the `agrees` line also names the other open release
  titles, so the orchestrator sees them (S7). A `mismatch` line names the
  number read and every release title, and says the orchestrator names it in
  the release pull request's body. Grounds: S8 and `skills/core/SKILL.md`
  *The rule a mechanism is kept against* give a title no way to open a line,
  and `json.dumps` escapes every line break and every non-ASCII character.
- How the module reads the tracker: one `gh api --paginate --jq
  '.[].title | @json'` call over `repos/<repo>/milestones?state=open&per_page=100`,
  each output line one JSON string. A title that holds a line break stays
  one title. #1740 had not merged, so the module uses `json.dumps` itself.
- How the check loads the module: `sibling.load` at module level, as the
  check loads the signal. The units are `read_titles`, `judge`, `report`.
- Which case reads which text: S1 to S8 stand in
  `tests/github/test_release_milestone.py`, and S1, S2 and S5 stand again in
  `tests/github/test_release_completeness_check.py#Test_main`, through the
  script's wiring and the fake tracker.

**A gap filled, read by the proofer.** `frame/design.md` S3 names the
`milestone absent:` line for a run with no open release title, and S4 names a
near title as `milestone not read:`. The frame does not say what a run holds
whose only `release:` milestone is a near title. The build prints both lines
there, because no open milestone has a release title in the exact form. A
major alone prints no `absent:` line, because it is a release title the
check does not read against the subjects.

**A departure from the phase boundary the frame names.** The module's
docstring cannot cite `docs/releasing/issues-and-milestones.md` *A release
milestone names the release while it is built*, which phase 2 writes:
`tests/behaviour/test_a_cited_section_stands_in_its_file.py` failed on the
dangling citation. The docstring cites the file without a section, and phase
2 adds the section to the citation when it writes the section.

**Seen red (contract rule 15).**

- `tests/github/test_release_milestone.py` failed whole against a tree with
  no module (18 failures, import error), before the module was written.
- The four wiring cases in `test_release_completeness_check.py` failed
  against the check before it called the module, the one that reads no
  milestone among them.
- `agentic mutate` over `.github/scripts/release_milestone.py`, each run
  failing named cases: the escape (`json.dumps` to the bare text) failed the
  S8 case and the refused-read case; `fullmatch` to `match` failed the
  spelling case, after the case was strengthened to expect `not read:` and
  not `mismatch:` for a title with a trailing space or `-rc1`, and the first
  version of that case had survived; `"--paginate",` removed failed the
  paginated-read case; the major's guard replaced by `False` failed the
  major case; `except SystemExit` replaced by `except KeyError` failed the
  refused-read cases through both files; `elif not major:` replaced by
  `elif False:` failed the absent case; `casefold()` removed failed the
  `Release: 1.2.3` case; `if others:` replaced by `if False:` survived until
  the agrees case asserted that the other title is named, and then failed.
- `agentic mutate` over `release_completeness_check.py`, the call to
  `release_milestone.report(` replaced by `list(`: 14 cases failed.

**Run on the real path (executed).** From the top level, after
`git fetch origin`, `BASE=origin/main HEAD_SHA=origin/release/next
REPO=<owner>/<repo> python3 .github/scripts/release_completeness_check.py`
with `gh` and the real tracker exited 0 and printed `milestone mismatch:
the subjects read 0.46.2 and no open release title names it: "release:
0.47.0"`. The number and label lines were as before. The mismatch is the
state `frame/design.md` G13 expected, since the release's `feat:` item had
not merged. The same call, `gh api --paginate --jq '.[].title | @json'`, was
typed alone and printed the nine open titles one JSON string per line.

**The set run.** `bin/test` over `tests/text`, `tests/behaviour`, and the four
test files of the paths this phase changes: three failures, the missing
`gaps.md` (written with this record), the dangling citation (above), and the
class rule that each class of a test file holds a `test_accepts_` and a
`test_refuses_` case (the classes were renamed, and one case added). The
rerun is quoted in the hand-back. No file under `agents/` or `evals/`
changed, so the eval harness was not reached.

**The read of the range.** `agentic range
agentory/threads/1796171339-a-release-milestone-names-its-number --from
893bd8c85`, run at `362051074`, printed 1222 lines, read to the last. It
caught the module's overlong docstring line and a comment that read as
garbled, both fixed in `aa6074012`. Statements HEAD contradicts: none in the
frame files. `git grep -n -P 'no milestone names|No milestone and no|so no
person approves|It reads no milestone and' -- . ':!agentory/threads/1796171339-a-release-milestone-names-its-number'`
at `aa6074012` prints one line, `docs/releasing/branch-and-release.md:469`,
a sentence phase 2 rewrites (*Scope* item 6). That search is a sample of the
old rule's spellings and reads one line at a time.
