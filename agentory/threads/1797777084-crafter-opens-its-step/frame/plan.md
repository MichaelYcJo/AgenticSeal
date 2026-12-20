# Implementation Plan: a crafter opens the part of the implement skill its step needs

## Technical context

The tree as read at `55ed64379`.

- `agents/crafter.md` *Order of work*: the steps that name what a crafter opens. Step 5 already names sections of `skills/verify/SKILL.md` in the form this work uses (`frame/design.md` G8, G10).
- `skills/implement/SKILL.md`: the file the crafter opens whole, and the sizes of its parts (`frame/design.md` G7). Its headings and leads are cited across the tree (`frame/design.md` G12).
- `skills/implement/orchestration.md` *implement, the orchestrator's half*: the second sentence that says a crafter opens that file.
- `tests/behaviour/test_a_cited_section_stands_in_its_file.py`: the case that fails a cited heading or lead its file does not hold (`frame/design.md` G12).
- `docs/experiments/README.md` and `docs/experiments/2026-12-10-iadd-against-vanilla/records.py`, with `tests/docs/test_records.py`: the form of an experiment's document, and of a script beside one with its cases (`frame/design.md` G18).

## Alternatives considered

Each row is cited by the name its `Approach` cell opens with, `A<n>`.

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. `skills/implement/SKILL.md` stays one file, and `agents/crafter.md` names the part each step opens (`frame/design.md` H1) | A crafter opens a part named for a late step at its start, as each crafter of `frame/design.md` G8 did, or acts without a sentence of a part no step names | chosen: the parts step 1 opens hold 44 % of the file, and no other cut takes a byte more out of a crafter's start (`frame/design.md` G7). The premise that keeps the file whole is that the crafter is the one party shown opening it whole, that each other party opens a part of it, and that an orchestrator that builds acts on each section. `frame/design.md` G6 checked it |
| A2. The file is split into files by party and step, each moved heading keeping its spelling and each citation changing its path, as #2032 cut `skills/implement/orchestration.md` (`frame/design.md` G11) | A citation among the lines of `frame/design.md` G12 is missed and names an old home, and the policy documents that cite a moved section each owe an operation. For the crafter the split removes no byte that A1 does not, because the builder acts on *1.* and *2.* as `frame/design.md` G21 reads them, so a crafter opens both either way | rejected. The party a split would save is one that opens the file whole, which is the orchestrator's session, and that session is #2058's. `frame/questions.md` Q1 leaves the split to the owner |
| A3. A crafter reads `frame/design.md` and `frame/plan.md` whole, as at the commit above | *Grounding* is carried through the build's later calls | chosen: the sections a builder acts on cite half or more of the rows of *Grounding* (`frame/design.md` G9), and the two sections of `frame/plan.md` a builder does not act on hold under 3 kB together. The premise that keeps the whole read is that count, checked in G9. #1926 decided the same on the same ground (`frame/design.md` G10) |
| A4. A crafter reads `frame/design.md` from *Scope* on, and opens a row of *Grounding* where a statement it builds to cites one | The crafter opens 5 to 12 rows a frame in a call each (`frame/design.md` G9), or builds without a row | rejected |
| A5. A crafter follows the installed copy of each plugin file, as contract rule 11 states for every repository, and opens the tree's copy only as text its phase changes. No text changes | A crafter in this repository opens the tree's copy as its rules, as three of six did (`frame/design.md` G5). It then reads one copy whole and not two, so the read is not doubled | chosen: no crafter of the session opened both copies whole (`frame/design.md` G5), so the issue's doubling is not shown, and rule 11 already says which copy a definition's path names. The probe prints which copy each read was (`frame/design.md` H2) |
| A6. A sentence has a crafter in this repository follow the tree's copy | A phase that changes the file follows text its own diff is rewriting. The crafter's definition is the installed release's and names headings of that release. A sentence for one repository stands in a definition every repository receives | rejected |
| A7. No mechanism is added for the growth of a preload or a document. The release pull request's table and the orchestrator's weighing of each row that grew stay the reading (`frame/design.md` G14), and the probe adds what a crafter opens by file | A file grows between two releases and no party weighs it until the table shows it | chosen: by `skills/core/SKILL.md` *The rule a mechanism is kept against*, a new gate has no record of a catch on the day it is added, and whether a rule belongs in a file is a judgment of meaning that the framer and the proofer make at the change. The table reports the growth of `frame/design.md` G15 at each release, against the last tag and against an older one |
| A8. A check refuses a preload or a document past a size | It refuses a correct rule at the pull request, and its number is a count kept beside the tree | rejected: #2032 argued it through (`frame/design.md` G11) |
| A9. A part a late step needs is named at that step, and step 1 names the start's parts alone | A crafter opens the late parts at its start all the same (`frame/design.md` G8), and the cut then saves the smaller figure of G13 | chosen: a part opened at step 7 or 8 is carried through the build's last calls alone. S5's run shows where the reads fell |
| A10. A sentence of a part that H1 gives no step, on which an act of the crafter's stands, found while the build reads the file against `agents/crafter.md` | The crafter acts without the sentence | left to the build: the build names the part at the step that needs it. The reader is the proofer of the round that reads the phase, in the phase record `trail/phases/phase-2.md` under `## What this phase found` |
| A11. Each further place outside the policy root that states what a crafter opens of `skills/implement/SKILL.md`, beyond the two `frame/design.md` *Scope* item 2 names | A place still says the crafter opens the file whole | left to the build: the search of `frame/design.md` G17 is a sample. The reader is the proofer of the round that reads the phase, in the phase record `trail/phases/phase-2.md` under `## What this phase found`, with the search that listed each place |
| A12. Step 1 names each part H1 gives, the late ones among them | The crafter carries 14,291 bytes from its start that it acts on at its close (`frame/design.md` G7) | rejected |
| A13. The probe is a module of its own beside the new document (`frame/design.md` *Scope* item 4) | A later change of a transcript's form makes it print less, and it names what it did not read (`frame/design.md` S6) | chosen: what a crafter's tool results held before its first edit, by file, is a new subject |
| A14. `docs/experiments/2026-12-10-iadd-against-vanilla/records.py` gains the reading | The method of an earlier experiment changes under the document that reports it, and its tables class a result by kind of record and not by file | rejected |
| A15. The run of S5 takes the frame of #2049, phase 1 (`frame/design.md` H4) | One run on each side: the turns of the six crafters run from 104 to 192 (`frame/design.md` G1), so a difference in cache-read tokens of the size G13 estimates cannot be told from the spread | chosen: the phase is its plan's only one, its transcript holds no compaction before its hand-back, and its spawn needs no file of an earlier session's scratch (`frame/design.md` G16). What the run shows exactly is which files a crafter opened before its first edit and how much of each |
| A16. The run takes the frame of #2050 phase 1, #2042 phase 1 or #2053 phase 2 | The first reads files this run does not hold, and the other two were compacted (`frame/design.md` G16) | rejected |
| A17. The reading of S5's run stands in the second cell of the `gaps.md` row the orchestrator closes on the run, which `agentic pr-body` copies into the pull request body | The settle removes the work item's directory, and the reading then stands in the pull request and at the release tag | chosen: the run is the orchestrator's before the preflight, and a row closed on a run is the form that holds a command, its commit and what it showed |
| A18. The reading of S5's run is written into the document of `frame/design.md` H3 | The write follows the last round, so it owes a verifying round of its own | rejected |
| A19. The wording of each step of `agents/crafter.md` beyond the parts and the citations H1 gives, and of the two sentences of `frame/design.md` *Scope* item 2 | none | left to the build: each wording that names the parts H1 gives at the steps H1 gives sends the same reader to the same text, and the cases of S1 to S4 read the names and the one sentence on a name not found |
| A20. The probe's units, the fixtures of its cases, and whether the document of H3 shows a reading as a table or as sentences | none | left to the build: the reader of H2 reads what the probe prints, and the person who reads the document reads the same figures either way |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A probe reads what a crafter's tool results held before its first edit, and a document under `docs/experiments/` holds its reading of the 0.64.0 run and of Owlery's crafters, with the answers on the two copies and on a mechanism for growth. *Scope* items 4 and 5 of `frame/design.md`. Delivers H2 and H3 | `bin/test tests/docs -q`; `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For S6, the cases under `tests/docs`. For the issue's *Asked* item 1, the builder's run of the probe of H2 on the session the issue names and on Owlery's transcripts, read against `frame/design.md` G1, G2 and G4 | |
| 2 | H2 | The crafter's definition names the part of `skills/implement/SKILL.md` each step opens, in place of the whole file, and the two sentences that said a crafter opens the file whole say the same. *Scope* items 1 to 3 and 6 of `frame/design.md`, its `## Removes` rows, and rows A10 and A11 above. Delivers H1 and H4 | `bin/test tests/text tests/behaviour -q`; the `Fast checks` key's command. For the issue's first *Done when* item, the cases of S1 to S4, each reading the files in the tree. For its second, the run of S5 as H4 states it, read with the probe of H2: it spawns an agent, so the orchestrator takes it before the preflight and closes its row as row A17 states. For its third, S7 | |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2058, open with no branch and no frame (`gh issue view 2058` and `git ls-remote --heads origin`, read 2026-12-20) | `skills/implement/orchestration.md`, whose opening this work changes in one sentence, and what a spawned agent opens of a frame, which #2058's *Asked* item 2 weighs and row A3 above decides for a crafter | #2057 | The milestone's description orders #2058 last (`gh api repos/:owner/:repo/milestones/179`, read 2026-12-20). #2058 has no frame, so its framer reads this work's text and the grounds of rows A2 and A3 once this work has merged |

#2056 merged into the release branch as pull request #2059 (`gh pr view 2059`, read 2026-12-20) and is no open item. Its diff holds none of the files this work changes.

## Operational impact

No migration, no environment variable and no dependency. A crafter under a release older than the one that carries this work opens `skills/implement/SKILL.md` whole, as its definition says, and each section stands where it stood. The work moves no version.

What `CONTRIBUTING.md` *What a change to a gate must carry* asks: the work adds no gate, no check that refuses and no question to a person. It rewrites a rule of the crafter's definition, and `frame/design.md` `## Removes` names what goes. The probe reads files by path and inspects no process. The run of S5 is taken on macOS, and no run is taken on Linux or Windows.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
