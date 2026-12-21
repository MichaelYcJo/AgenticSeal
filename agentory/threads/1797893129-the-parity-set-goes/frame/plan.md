# Implementation Plan: the parity set goes

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Remove the whole set and every text that names it, the check's arm and the `original:` field among them, with no replacement | A user's repository that ports a codebase loses the comparison with its original and its check on the comparison's record | chosen: the owner answered that no port is planned (G1), the set has no record of a catch against its listing in every session and spawn, and `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps none on existing alone. Keeping it dormant is `frame/grounding.md` *Alternatives dropped* |
| Move the review document to `docs/running/the-routing-declaration.md` (H2) and re-point every citation in phase 1 | A citation the re-pointing misses names a file that is gone | chosen: the old name names a parity arm the document no longer holds; `tests/behaviour/test_a_cited_section_stands_in_its_file.py` and the cases that read the path by name fail on a missed citation (G10) |
| Take `original:` out of the grammar, so the check refuses the line in a record still open (H3) | A work item open across the update fails its pull request check until a person removes the line | chosen: the line is a field nobody writes or reads after the change, the refusal names the line where it stands (G5), and the release note tells the person what to do (H1) |
| Remove the proofer's step 5 and number the steps after it 5 and 6 | A citation of the old step 6 or step 7 that the re-pointing misses sends a reader to the wrong step | chosen: a gap in a numbered order reads as a missing step, and the citations the search found are named in *Scope* item 14 (G9) |
| Build in two phases: the check and the records' grammar, then the agent, the skills, the setup and the texts | Between the phases the agents' texts still tell a proofer and an inspector to write an `original:` line the grammar refuses | chosen: no check reads the agents' texts against the grammar between the phases, the rounds read the whole branch after phase 2, and each phase closes on its own search and the suite. Phase 1 holds every citation of a unit, a section or a path it removes, since the cited-section case would fail on one left for phase 2 (G10) |
| Tell a repository that declared `agentory/parity.json` what to do in the release note, and add no command that deletes the file | A person who skips the note keeps the file, and a workflow pinned to an earlier release keeps asking the `original:` line | chosen: the plugin writes no file of a person's root unasked, a new command would be a mechanism with no record of a need, and deleting the file ends the earlier release's ask (G6) |
| The subject of rule ①'s example pair in `skills/writing-style/SKILL.md` | | left to the build: the pair shows a writing defect, and any subject the tree holds shows it, so no party and no program reads the subject |
| The definition `tests/skills/test_session_cost.py` spawns in place of `agentic:tracer` | | left to the build: the case reads the order of two reports, and any name of a definition gives the same order |
| The example path of `lib/optin.py`'s Windows comment, and the wording of each docstring and comment *Scope* items 1, 3, 4 and 5 rewrite | | left to the build: no program reads a comment, and the cited-section case reads only a `path#name` a comment cites |
| The heading the bullet of H1 stands under in `changelog.md` | | left to the build: the release note's publisher reads no fragment heading by name but `### Process changes` (G8) |
| The heading levels of the moved review document once *The two arms* and *Parity arm* go | | left to the build: the cases and texts that cite it find a section by the words of H2, and none by its level |
| Each further citation of a proofer step number that phase 2's move changes, and each further place outside the policy root that names the set, which the searches of G2 and G9 did not print | | left to the build: the proofer of the round after phase 2 reads what the build took, in `trail/phases/phase-2.md` under `## What this phase found`, and phase 2's content search prints a further place that names the set |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The pull request check reads no migration config and asks no `original:` line, the records' grammar holds no such line, and the review document, moved, states the review arm alone. *Scope* items 1 to 10; H2, H3 | The suite under `tests/`, `bin/test` with the files the phase touches, and the `Fast checks` key's command. Row *An older record* by its case, seen red against the parent with `agentic red`. On the real path, rows *A repository that keeps `agentory/parity.json`* and *An older record*: the crafter commits an `agentory/parity.json` and a work item's round record with no `original:` line in a scratch clone of the branch, runs `python3 skills/code-review/scripts/chain_check.py --baseline <base>` there, and reads that no line names `parity.json` or an `original:` line; then adds an `original:` line to the round block in a new commit, runs the check again, and reads the refusal at that line. The crafter writes both commands and the lines they printed in the phase record. Phase 1's searches below print nothing || 9f95bc70c |
| 2 | H2, H3 | No agent, skill, setup step, case or text names the set: the tracer, the two skills and the template are deleted, the first setup asks no question about a port, the proofer's order has no comparison step, and the release note says what a repository that declared `agentory/parity.json` meets. *Scope* items 11 to 25; H1 | The suite under `tests/`, `bin/test` with the files the phase touches, the `Fast checks` key's command, and phase 2's searches below. *Done when* 1 on the real path: phase 2's searches over the tree, and the suite passing, which is the orchestrator's broad gate. The behaviour suite under `evals/` is not named: no case declares `agentory/parity.json` or reads a step number (G13) | 466caff8e |

Phase 1's searches, run from the repository's top level at its close. Each prints nothing.

```
git grep --no-color -n -P 'parity_readers|originals?_of|inspection_original|touches_code|lib/gate\.py|baseline_commit|BASELINE_KEY|PARITY_CONFIG|ORIGINAL_SPEC|(?i:fields)\.ORIGINAL|NO_INSPECTION_ORIGINAL|OTHER_ORIGINAL|NO_ORIGINAL|parity-at-the-pull-request|parity-in-the-inspection|parity_file|the-review-and-parity-arms' -- . ':!agentory/threads'
git ls-files -- lib/gate.py tests/lib/test_gate.py docs/running/the-review-and-parity-arms.md
```

Phase 2's searches, run from the repository's top level at its close. The first prints nothing where the tree holds the lines of `frame/keep-2.txt` and no other, as `frame/design.md` *Kept lines* gives their kinds, and the second prints nothing.

```
git grep --no-color --no-line-number -P '(?i:parity|tracer)|legacy-migration|[Mm]igration config|original:(?! bytes)|ORIGINAL_SPEC|(?i:fields)\.ORIGINAL|Baseline commit|BASELINE_KEY|baseline_commit|Coordinate-trust|output surface|\bports? (?:behaviou?r )?from|touches_code|lib/gate\.py|[Ii]n a migration|for a migration|migration is declared|declares a migration|three-way|3자|원본|[Tt]he original(?:\x27s)? (?:code|codebase|behaviou?r|does|sends|is consulted|at the baseline|resolve)|with the original|from the original|against an original|an original\b' -- . ':!agentory/threads' | LC_ALL=C sort | diff - agentory/threads/1797893129-the-parity-set-goes/frame/keep-2.txt
git ls-files -- '*parity*' '*tracer*' lib/gate.py tests/lib/test_gate.py ':!agentory/threads'
```

The pathspec leaves out every work item's records, since each states its own moment and leaves at the settle after its release (`frame/design.md` *Scope*, *Out of scope*).

At each merge of the base into this branch, the orchestrator runs two searches on the merged tree from the repository's top level. Each new hit is re-pointed or removed in the merge's own commit or in a commit after it, and that is done before the round that reads the merge. The first search is phase 2's content search above, and the merge passes it where the search prints the same as before the merge. The second is G9's citation search, run over the lines the merge brings in from the base:

```
git diff -U0 <merge>^1 <merge> -- . ':!agentory/threads' | grep -E '^\+.*(step [5-9]|steps [5-9]|7\. Write the record|6\. Then read)'
```

`<merge>` is the merge commit of the base.

A line it prints that cites the proofer's *Order of work* was written against the seven steps that stood before phase 2. The orchestrator gives that line the number that step holds after phase 2: old step 6 becomes step 5, old step 7 becomes step 6, and a citation of old step 5 is removed with the sentence that needs it. Which printed line cites the proofer is the orchestrator's reading. Lines already on the branch are not this search's to read, since phase 2 re-pointed them and a step 6 on the branch is the new step 6. Before phase 2 closes, phase 2's own searches and the re-pointing of *Scope* item 14 read a merge's lines too.

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2095, rule 24's section read | `docs/running/the-agent-set.md`, its last section on rule 24 there and three other sections here; `docs/running/what-a-script-gates.md` *The checks*, a new row there and the chain check's row here. Read on 2026-12-22, its frame and build committed on its branch (G11) | #2095 | Its build is committed and its diff is the smaller, so it is the likelier to be cleared first; the two change different lines, and no line it adds matches phase 2's pattern, so this work's merge of the base meets it inside the rounds it spends anyway |
| #2090, a sentence read against its code before the inspection | `agents/crafter.md`, its hand-back there and step 2 here; the orchestrator's step before the inspector's spawn there and `skills/implement/orchestration.md` *What the answer writes* here. Its frame stood uncommitted on 2026-12-22, so its issue was read | #2090 | Its issue asks a smaller change, so it is the likelier to be cleared first. Of #2090's change this work reads two things, at the merge of the base that brings it in, by the two searches of *Phases* above: each citation of a proofer step number among the texts #2090 rewrites (`agents/crafter.md`, `skills/implement/fix-pass.md`, `skills/implement/orchestration.md`, `skills/code-review/gate-to-pull-request.md`), which the move of *Scope* item 14 would make point at the wrong step, and each line that names the set |
| #2038, the rows of `## Not verified` as `aicd` blocks | `lib/fields.py`, whose grammar H3 changes and to which #2038's issue adds the memo's blocks or a reader beside them. Its frame stood uncommitted on 2026-12-22, so its issue was read | #2076 | The owner's batch merges #2038 last, since it changes a record every other work item writes (`routing.md` *Why this way*), so #2038 builds on the grammar of H3 |

## Operational impact

- **Failure direction.** The pull request check allows more: a ready pull request in a repository that keeps `agentory/parity.json` passes with no `original:` line, where the check refused it before. It blocks more in one place: an `original:` line in a round block or a verdict block of a work item still open is refused as no field of its block (H3). The allow is the cheaper mistake here, since the owner answered that no port is planned (G1) and the issue body reports no repository of the owner's that declares the file, and the block names its line and is ended by removing it.
- **Prompt budget.** The first setup asks one question fewer, the port question of `skills/implement/bootstrap.md` step 3. The change adds no question.
- **Platforms.** The change removes code and text and adds none that reads a process or a path, so no platform is named as untested.
- **What the gate reads.** `chain_check.py` reads no `agentory/parity.json` and no path list for a parity arm, and reads a round block and a verdict block by the grammar of H3. A line spelt `original:` in either is refused at its line, and the agent that writes the block judges nothing on it.
- **A repository that declared `agentory/parity.json`** meets what H1 states, and the release note says it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against #2076 propose? 1 proposal: 0 agree, 1 agree with a change, 0 reject. | The orchestrator read the frame at `9880a2607` against the owner's answer to *Asked* 1 and *Done when* 1, and proposed that each merge of the base run the proofer-step citation search and phase 2's content search again, since #2090 merges first and rewrites texts that cite the proofer's steps. The framer agreed and narrowed the citation search to the lines a merge adds, which alone can mean the old numbering (*Phases*, the paragraph under the searches). | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-22 | Which prefix the pull request's title takes: `refactor:`. | The change removes two skills and an agent that no repository of the owner's used (the issue's search of 2026-12-21), the table's case of a skill nobody used, removed. | `skills/commit-pr-convention/SKILL.md` |
