# Implementation Plan: the definitions trimmed against the measured run (#1748, #1756)

## Technical context

The tree as read at `cbebc186c`.

The work builds on these files:

- `agents/proofer.md`, `agents/inspector.md` and `agents/framer.md`, the three texts it trims. What each agent has opened beside its definition is G3 and G4 of `frame/design.md` *Grounding*.
- `skills/code-review/SKILL.md` *The record* and *Earlier rounds*, which hold the statements rows R2, R7, R9 and R10 of `frame/design.md` `## Removes` leave standing. This work does not change the file.
- The cases under `tests/` that read the three definitions (G6), and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` (G5).
- `.github/scripts/release_report.py`, whose table S1's run reads (G1), and `evals/scripts/noninferiority.py`, whose `run` and `compare` S4's runs use (H2). This work changes neither.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A second statement is counted against the texts one agent has opened by the step it acts on the rule: its definition, the two files of its preload, and a file a step of its *Order of work* opens for every run (G4 of `frame/design.md`). A sentence goes where its rule stands in one of those. A sentence that states what another party does, on which the reading agent acts nowhere, goes where the acting party's text states it. | A cut removes a sentence whose surviving statement the round then finds to say less. The round reads each row of `## Removes` against its coordinate, and the eval comparison runs after it. | chosen: the issue's test is no lost rule, and a rule is lost to an agent when no text it has opened states it. `skills/core/SKILL.md` *The first value: efficient development through the IADD process* counts cost by who opens a file. |
| A second statement is counted anywhere in the tree: a sentence goes where another file states its rule, whoever opens that file. | The proofer's sentence on how a frame section dated to the framer's commit is read would go, since `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* states it. No step of the proofer opens that file, so the proofer would read such a section against the target with every case green. | rejected |
| Every heading, bold lead and step number of the three definitions stands, and a cut removes sentences and clauses inside a paragraph or a step (H1). | A step that only held removed sentences would stand empty. No row of `## Removes` empties a step or a paragraph. | chosen: other files cite the definitions by lead and by step number, and no check reads a step number (G5). |
| Rules that overlap are merged into fewer paragraphs under new leads, and steps are renumbered. | A citation of a lead fails `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and a citation of a step number points at another step with every case green. | rejected |
| A case that pins words a row removes is repointed in the same commit to the statement the row names as standing, and it holds that statement there. A case that holds a repetition in place on a recorded ground keeps its sentence, and G6 names the ones the framer met. | The build meets a pin G6 does not name whose docstring records why the words stand in the definition. The words then stay, and the phase record names the row and the case. | chosen: `skills/core/SKILL.md` *The rule a mechanism is kept against* has a change remove what stood on the old fact, and a pin of a second statement stood on it. |
| A pin on a sentence is a reason for the sentence to stay. | G6's listing names cases over most paragraphs of the three definitions, so the read would remove close to nothing, and the next release would again weigh only its own addition. | rejected |
| The structure stays: each definition holds all of its agent's rules in the one file every spawn preloads. | The inspector's preload stays above its bytes at `v0.45.0` (G1, G2), since the second statements the read found there are fewer bytes than #1752 added. Q2 of `frame/questions.md` holds that case. | chosen: the premise that keeps the structure is that every rule a definition holds is in front of the agent at every spawn, with no step to miss. It was checked against the suite that would have to show a moved rule still acts: the inspector's cases hold no records-only fix and no pass small by count (G9), and #1756 states that no case of the proofer's suite reads what #1741 added, so a rule moved behind a step could stop acting with no grader lower. |
| The structure is replaced: the rules one condition calls for move out of the definition into a file its step opens, such as the inspector's read of a pass small by count, the proofer's rule on a round after a merge of the base, and the proofer's two rules on the `File length` key. | An agent that meets the condition and does not open the file acts without the rule, and the eval comparison cannot show it (G9). The move would cut more bytes than any row of `## Removes`, and it is what the core's paragraph on cutting a document by its reader describes. | rejected: the issue asks for sentences stated twice or replaced to go, with the eval comparison as the check, and that check holds no case for the rules that would move. A person who wants the move can ask for it with the cases that would hold it (Q2). |
| One phase builds the three definitions. | A crafter holds three definitions and their cases in one context. The three files and the cases G6 lists are read in one pass, and no row of one definition waits on a row of another. | chosen: the phase hands nothing to a later one, and a phase for each definition would spawn a crafter three times to read the same two preload files and the same case files. |
| One phase for each definition. | Three spawns with no handover between them, and three phase records for one kind of change. | rejected |
| `skills/core/SKILL.md` and `skills/agent-contract/SKILL.md` are trimmed too, since each is part of every preload (G3). | A cut there changes what all five agents and every session read, and the comparison this work runs covers three agents. | rejected: the issue names the three definitions. |
| The two sentences of G7, on which lines a notice is weighed by, go, since no agent acts on them. | The fact that the round records' quotes are the notice's catch record would stand in no file, and the weighing `skills/core/SKILL.md` *The rule a mechanism is kept against* asks for would have no stated source. | rejected: neither is a second statement. |
| The wording of the sentence that remains where a row of `## Removes` takes a clause out of a sentence, or merges two sentences into one. | A wording that drops the actor or the condition of the remaining rule, which `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* bars and the round reads. | left to the build: no file cites a sentence of the definitions by its words, only by a lead or a step number, which H1 holds, and a case that pins the words is repointed in the same commit. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 6; H1 and H2 | The unit runner: `bin/test <files> -q`, over the *Phase boundary* set of `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* drawn for the three definitions; the command of G6 lists the test files that name them. The eval harness, for each definition the diff changes: `python3 evals/scripts/noninferiority.py run --agent <agent> --rev <the commit the last round cleared> --suite-rev HEAD --model claude-sonnet-5-5 --runs 2 --max-cost-usd 45 --out <the built side>`, then `python3 evals/scripts/noninferiority.py compare --agent <agent> --phase 1 --old <the side recorded at v0.45.0> --new <the built side> --out agentory/threads/1796138982-the-definitions-trimmed-against-the-measured-run/evals/<agent>-phase-1.md`. The proofer's side at `v0.45.0` is `agentory/threads/1796136898-proofer-growth-measured-on-one-model/evals/v0.45.0-proofer.json`, and the inspector's and the framer's are the sides the orchestrator recorded at that tag. A run of the harness spawns an agent, so the orchestrator takes these runs. The issue's first *Done when* item, on the real path: the command of G1 at the phase's commit, which reads the three definitions in the tree, run by the build (S1). The issue's second *Done when* item, on the real path: the harness runs above, which start each agent under its built definition, taken by the orchestrator because a run spawns an agent (S4, read as Q1 has it). | 0a9392dd4 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1749 | No file. Its branch, read at `3c7f08010` on 2026-12-02, changes `.github/scripts/release_report.py`, `.github/workflows/test.yml`, `CONTRIBUTING.md`, `evals/README.md` and two test files. S1's run uses `release_report.py` with the arguments of G1, and #1749's frame keeps the table those arguments print where no older tree is handed (its S4). | #1749 | The milestone orders it before this work, and neither merge asks anything of the other: this work's diff reads no file #1749 changes, and #1749's table reads the definitions' bytes only when a pull request into `main` runs it. |

#1747, the milestone's first item, merged into the release branch as `cbebc186c`, the commit this branch was cut from. This work reads its records and uses the option it added, and changes none of its files.

## Operational impact

No migration, no new environment variable, no new dependency and no compatibility break. The three definitions reach a user's repository with the release that carries this work, and this pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What the reading of the frame against the issue proposed: 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The reading read the frame at `47444fc06` against the issue's *What to do*, its test for a cut and its two *Done when* lines, and against #1756's rows. Each cut names where its rule still stands, the inspector's growth after `v0.45.0` and the noise of two runs a side stand as Q2 and Q1 with defaults, and no fact is stated twice and no phase stands on an empty cell. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-02 | Which prefix the pull request's title takes: `refactor:`. | The change removes sentences that state a rule another text the same agent opens already states, so each agent meets the same rules from fewer bytes, which is the same kinds of outcome reached another way. `perf:` came closest, since the aim is a smaller preload, but no rule says the agent reads the definitions faster and the eval judges outcomes. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
