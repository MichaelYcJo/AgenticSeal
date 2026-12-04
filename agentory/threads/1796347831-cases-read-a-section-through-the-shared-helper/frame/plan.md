# Implementation Plan: cases read a section through the shared helper (#1598)

## Technical context

The tree as read at `4c36f7c4c`.

The work builds on `tests/conftest.py`, whose `section` the cases call and beside which `opening` stands (`frame/design.md` G4 and H1), on `lib/lines.py`, whose heading functions both helpers read, and the cases that read which heading follows another, and on `tests/test_conftest.py`, which holds the cases of `section`. The test modules it changes are the ones `frame/design.md` *Scope* items 2 to 4 name. The structural assumptions are that every heading a rewritten case names stands once outside a fence, and that each cut's body is the helper's but for *Scope* item 6 (`frame/design.md` G5), and that the issue's sample search finds each line it is to stop finding (G2).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. Keep the inline cuts as they are | A heading line quoted inside a fence above the live one, or a longer heading that begins with the same words, moves where the cut starts or stops, and the case reads another section's text with every assertion green; each cut stops where its own split stops, which is how the ten helpers #1580 removed came to differ | rejected: it is the defect the issue names |
| A2. Each member reads through `section`, or through `opening` where it read a section's text above its first subheading or a document's opening, or through `lib/lines.py`'s headings where it read which heading follows another | A heading the case spells whole is renamed, and the case fails at `section`'s count of the heading where the prefix cut went on reading; the failure names the heading, which is the reader's cue. A heading inserted above the heading a replaced cut named makes `opening` stop earlier, and a case asserting a phrase absent from the narrower text stays green (round 1, finding 2) | chosen: one placement rule for every case, and a renamed heading fails loudly instead of silently reading other text; a case of the second kind also asserts that the next heading is the one the old cut named (`frame/design.md` *Scope*, the paragraph opening **In.**) |
| A3. A cut that ran to a named subsection, or read a document's opening, reads the wider `section` | `section` of a document's title is the whole file, and `section` of *Orchestrator: the order inside a ticket* holds its subsection, so a phrase the case pins in the opening, or above the subsection, is found anywhere below it and the case no longer holds the place it scopes | rejected: the case loses the fact it scopes |
| A4. Such a case asks `lib/lines.py` for the next heading itself | Each module carries its own copy of the stop rule, the drift #1580 removed from ten helpers | rejected |
| A5. `opening` stands in `tests/conftest.py`, beside `section` | `tests/conftest.py` holds helpers for many subjects; a reader looking for where a section starts and stops finds both functions in one place, sharing one heading lookup | chosen: `section` and `opening` are one judgment, where a section starts and where it stops, at two stops |
| A6. `opening` stands in a module of its own, such as `tests/sections.py` | One judgment is split across two files, or `section` moves too and every module that imports it from `tests/conftest.py` is re-pointed, a change the issue does not ask | rejected |
| A7. `section` takes a parameter that switches its stop to the next heading of any level | Each call site's reading then depends on a flag a reader has to look up, and `section`'s signature, which #1580's cases and every caller read, changes | rejected |
| A8. A census that refuses a heading cut by its spelling | The census carries a list of spellings, which `skills/core/SKILL.md` *The rule a mechanism is kept against* bars, and a spelling it lacks passes as G3's walk shows a spelling can | rejected |
| A9. A split at a heading that reads no section's text stays as it is (`frame/design.md` *Scope* **Out**) | An order assertion, a heading's line number, a heading list, a body built stale, or text that is not Markdown has no section to read; rewriting it through `section` changes what the case asserts | chosen |
| A10. Cuts of Markdown a program composes are members of the class, as cuts of a document are | The composed pull request body ends a section at its fold's lines too, so its reader keeps that stop inside the section's text, and a release note's reader keeps its stop at `<details>` | chosen: the issue's first *Done when* line names every case under `tests/`, and these find the section's start by a heading's string as a document's cut does |
| A11. Leave the composed body's and the release note's readers out, as #1580 left the first | The class keeps two hand cuts at a heading string under `tests/`, against the issue's first *Done when* line | rejected |
| L1. Whether a rewritten case whose cut kept the heading line pinned a phrase only that line held, and whether the composed body's reader, the release note's reader or the release table's reader gives other text than before | The frame compared bodies by a probe for the documents' cuts (`frame/design.md` G5) and cannot run the programs' cuts before the build | left to the build: the orchestrator, which writes `pr.md` and names each case whose text changed (`frame/design.md` U4), and the inspector, which reads it, stand on what the build finds, and read it in `trail/phases/phase-N.md` under `## What this phase found`, each such case named with the fact it still holds |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `frame/design.md` *Scope* items 1 and 2, and the part of item 6 under `tests/text/`; H1 | `bin/test tests/test_conftest.py tests/text -q`, the run on the real path for *Done when* item 2, since each rewritten case reads the tree's documents and no copy; the cases of `opening` seen red, each with only the guard it names removed (U3); `git grep -n -E '\.split\("## \|\.split\(heading\|text\.split\(f?"#' -- 'tests/text/*.py'` prints nothing, for *Done when* item 1 over the phase's files | d2d74b61a |
| 2 | H1 | `frame/design.md` *Scope* item 3, and the part of item 6 under `tests/behaviour/` | `bin/test tests/behaviour -q`, the run on the real path for *Done when* item 2; `git grep -n -E '\.split\("## \|\.split\(heading\|text\.split\(f?"#' -- 'tests/behaviour/*.py'` prints nothing, for *Done when* item 1 over the phase's files | f4ce73bd2 |
| 3 | H1 | `frame/design.md` *Scope* items 4 and 5, and the part of item 6 under `tests/skills/` and `tests/github/` | `bin/test tests/skills/test_chain_check.py tests/skills/test_payload_meter.py tests/skills/test_pr_body.py tests/github/test_publish_release_note.py tests/github/test_release_report.py -q`, the run on the real path for *Done when* item 2 over the programs' output and the documents; `git grep -n -E '\.split\("## \|\.split\(heading\|text\.split\(f?"#' -- 'tests/*.py'` prints nothing, for *Done when* item 1 over `tests/` | 525464ce8 |

The search in each cell is the issue's sample search, its alternation written with escaped bars only because it stands in a table cell: the command typed is the issue's, `'\.split\("## |\.split\(heading|text\.split\(f?"#'`, over the cell's pathspec. It printed 17 lines over `tests/` at `4c36f7c4c` (`frame/design.md` G2), so it finds the known case, and every line it printed is a member a phase rewrites. It prints no line the design keeps, so no phase has a keep file.

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1804, branch `fix/1804-a-release-note-passes-the-argv-limit` | `tests/github/test_publish_release_note.py`: #1804 adds and changes cases of the release step's argv, in hunks apart from this work's two sites in the file, the release note's line reader and the case that reads `docs/releasing/release-checklist.md` *The release pull request* (executed: `git diff` of the branch against its merge base with the release branch, read 2026-12-04 at `b9833aeb9`, where its inspection reads cleared) | #1804 | #1804's inspection read cleared before this work's build began, and the merge of the base into this branch then lands inside phase 3 or the rounds this work spends anyway |

The other items of the release, #1822, #1816, #1685 and #1730, were merged into the release branch before this branch was cut from it (`routing.md` *Why this way*).

## Operational impact

None. The work changes test modules and a test helper, adds no dependency, and changes no command, hook or file a user's repository reads.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | What the reading of the frame at the spawn proposed: 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The orchestrator read `frame/design.md` and `frame/plan.md` at `9ce7cc4bf` against the issue's *Done when*: the class is every cut of a Markdown section by a heading string under `tests/`, the sample search's 17 lines among it, each read through `section`, `opening` or a parser's result, and *Scope* item 6 names the cases whose text differs; taking in the composed body's reader and the order's reader, which #1580 left out, follows the issue's words, since each finds its start by a heading's string. *Overlap with the release* reads #1804 at its own branch; #1804 merged into the release branch as PR #1824 before this branch was cut, so the row's order holds and its file is already the base's. No departure, no weaker promise and no gap to send to the framer. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-04 | Which prefix the pull request's title takes: `test:`. | Cases under `tests/` cut a Markdown section by splitting on a heading string, which matches a heading inside a fence and stops wherever its own split stops; the change reads each through the shared helper and changes no code the plugin ships. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-04 | Round 2's question, whether the close of round-1#1 owes a finding for naming no list of the inputs the replaced cuts handled: no finding. | Round 2 wrote the list itself and found each input a defect the issue names (a `#` line inside a fence), a stop the shared helper keeps and `Test_section` pins (a heading of level 1 or 2), or a widening the fold's *Scope* In paragraph and item 3 chose (a subheading); no line of the fix would change, so a finding would buy a fix pass and a round that change nothing. | `skills/code-review/SKILL.md` *A close is confirmed only where the fix covered its class*; `skills/core/SKILL.md` *The first value* |
