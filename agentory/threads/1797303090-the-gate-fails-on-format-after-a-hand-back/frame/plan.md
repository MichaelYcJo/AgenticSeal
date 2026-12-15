# Implementation Plan: the gate fails on format after a hand-back (#1981)

## Technical context

The tree as read at `ead72190`.

The work builds on these files:

- `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the home of the rule (`frame/design.md` *Scope* item 4).
- `templates/setup/config.md` *Repository config* and the key sections that follow it, the home of the key's form (*Scope* item 1).
- `skills/agent-contract/SKILL.md` *2 Narrow and often; the broad gate is the orchestrator's*.
- `agents/crafter.md` *Order of work*, step 7.
- `skills/implement/fix-pass.md` *The narrow set, then the read of the range*.
- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*.
- `skills/verify/orchestration.md` *The broad gate*.
- `skills/config/SKILL.md` *Procedure*.
- `agentory/config.json`.
- `tests/text/test_broad_gate_rule.py` and `tests/text/test_the_settings_have_a_front_door.py`.

Grounding names what the plan stands on. What produced the symptom is in G2 and G3 of `frame/design.md` *Grounding*. What each check costs is G4. That H2's value reads the whole tree in seconds and fails on both kinds of failure is G5, and that it passes before a first phase writes `gaps.md` is G10. That no script reads the key is G6.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A `Fast checks` key of `agentory/config.json` names the checks that read the whole tree in seconds, and the builder runs its command at each hand-back (H1, H3) | A repository that declares no key gets nothing, and its broad run fails as before (A6) | chosen: the producer is the builder's texts, which name no run over the tree before the hand-back (G3). Only the repository knows which of its checks end in seconds, and a key states that exactly. In this repository the key's command covers both kinds of failure that G1 counts, in 2 s (G5). |
| The builder reads the `Broad gate` key and runs each part of it that is no test suite | In this repository the builder runs the two `ruff` commands only. The layout refusal of #1968 runs inside the suite, which no part of the key separates, so it reaches the broad run again. In another repository a typecheck of several minutes counts as fast. | rejected: `docs/running/the-broad-gate.md` *What the gate runs* says that the key is read by the gate and by nobody else until the gate runs. Which part ends in seconds is a measured fact, and the builder would be guessing it from words. |
| The rule that already stands: lint and format the files each commit changes, restated more strongly | The rule stood in #1968 and #1926, and the files it covers were the ones left unformatted (G2). It reads no layout of the tree, and nothing it covers reaches a path a merge brought. | rejected as the fix. The rule stays for the typecheck and for repositories with no key (`frame/design.md` `## Removes`). |
| The tree-wide test files return to the last phase's boundary set | In this repository they cost 16 s (G4). On owlery#1133, #1968's frame at `v0.60.0` counts 252 files run in 26.0 minutes directly before the broad run. | rejected: the *Phase boundary* row gives them to the broad run on purpose, and which reading of that row the builder's texts mean is #1979's subject. |
| This repository's key runs `tests/text` and `tests/behaviour` whole, in place of the two `agentic` commands of H2 | It costs 16 s (G4), and the last phase runs the tree-wide files that the *Phase boundary* row gives to the broad run. It also fails a first phase's run as the next row says. | rejected: the issue asks for the checks that failed, format and layout. The wider set reopens the row #1979 reads. |
| This repository's key runs `tests/behaviour/test_this_repository_passes_its_own_checks.py`, which runs `agentic layout --check` and `agentic rules --check` with `agentic fold`, `agentic unverified` and the routing reader, in place of the two `agentic` commands of H2 | A first phase's builder runs the key at step 7, before step 8 writes `gaps.md`. On a branch cut after a settle, no `gaps.md` stands under `agentory/threads/` then, and the file's `agentic unverified` case fails (G10). | rejected: H2 runs the two checks of that file that read the tree and no record a phase writes at its close. The layout refusal and a broken `check:` line are what the broad run met. |
| H2 names `bin/agentic layout --check tests` and `bin/agentic rules --check` as commands (H2) | A check of that test file other than those two still fails first at the broad run | chosen: the two commands run what the test file's `Test_agentic_layout` and `Test_agentic_rules` cases run, and they exit 0 in the state of G10 |
| A `PreToolUse` hook on `git commit` that runs the key's command | It fires on every commit of every party, the orchestrator's records commits among them. It refuses the commit that step 6 of `agents/crafter.md` *Order of work* makes before `agentic mutate` wherever a format fails. It cannot tell a hand-back from any other commit. | rejected: the act belongs at one step of the builder's, and a hook adds a refusal to every commit for a check that a step reads in seconds |
| The orchestrator runs the key's command before `agentic gate` | A failure still goes back to a fix pass, so the round trip the issue counts stays | rejected: it moves the failure earlier, and the builder that made it still repairs it in a second spawn |
| A script, such as `agentic gate --fast`, reads the key and runs it | The script would add a reader of the key and print the command's exit code, which the builder already reads directly (contract rule 1) | rejected: `skills/core/SKILL.md` *The first value: efficient development through the IADD process* keeps a script for what it answers exactly. Here the command itself answers exactly. |
| An eval case under `evals/behaviour/crafter/` holds the run | `compare` refuses a pair whose suites differ, so every recorded baseline goes stale (G7) | rejected |
| The key's value checks and fixes nothing, and the builder repairs what it names with the repository's tools (H1) | The builder runs a second command, such as the formatter on one path, to repair what the check named | chosen: row 2 of `templates/setup/config.md` *The criterion for choosing a value* holds the `Broad gate` key to the same rule. A check's exit says what is wrong, and the builder repairs only the paths of A2 and A3. |
| The key's value may be a fixer, such as `ruff format .`, and the builder commits what it changed | The fixer rewrites files outside the work's diff and exits 0 whatever it changed, so the builder commits changes nobody read | rejected |
| The builder repairs a failure only in a path its branch changed since it was cut, and names any other in its hand-back (H3) | A failure the base already had stays until the broad run, which fails on it as before | chosen: a repair outside the branch's diff widens the work beyond its issue. The orchestrator already decides on a failure the base also has, as the paragraph of `agents/crafter.md` *Rules* opening **The broad gate is not yours, and its label is.** states. |
| The builder runs the key at every phase's close and every fix pass's hand-back, not at the last alone | Each run costs the seconds of G4 | chosen: the builder cannot know which hand-back is the last, since a later round may follow. A later phase's builder starts on a tree that passes. |
| The rule's home is `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, and the builder's steps name it at the point where it runs (*Scope* items 4 and 6) | A builder that skips the step's sentence misses the run, as G2 shows of the per-commit rule | chosen: the section already says what each builder runs at each step, and the crafter opens it at step 7. The per-commit rule of `skills/implement/SKILL.md`, read once at step 1, did not act (G2), so the run is named at the step that takes it. |
| The rule's home is the per-commit paragraph of `skills/implement/SKILL.md` alone | The crafter reads that file at step 1 and acts on no later step that names the run, which is what G2 shows | rejected |
| A record of the run, in the phase record or in `gaps.md` | Nobody reads it: the broad run reads the same tree and records its own result | rejected: H3 keeps the run in the hand-back alone |
| Keep the structure: the broad gate still runs its lint and format checks after the builder's run (A12) | The broad run spends again the seconds the hand-back spent | chosen. The premise that keeps it: a commit after the last hand-back can change what the lint reads, such as the orchestrator's merge of the base. This was checked: the last row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* gives a merge the broad gate's checks. |
| Replace the structure: the broad gate drops the checks the key holds | A merge of the base after the last hand-back brings an unformatted file, and nothing before the pull request's CI reads it | rejected |
| Where the section `## Fast checks` stands among the sections of `templates/setup/config.md`, and where its row stands in the table of `skills/config/SKILL.md` | none | left to the build: every reader cites the section by its heading and the row by its key, so no person, program or later phase breaks on either place |
| Each further place, outside the policy root, that states that the run over the tree is the broad gate's alone, beyond the places `frame/design.md` G9 accounts for | A sentence the search of G9 did not print still says that no agent runs the lint | left to the build: the search of G9 is a sample. The proofer of the round reads each further place the build found, in `trail/phases/phase-1.md` under `## What this phase found`. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A repository can name its checks that read the whole tree in seconds in a `Fast checks` key. The crafter, and the orchestrator when it builds, runs that command before each hand-back and repairs what its own change broke, and this repository's key covers format, lint, the test layout and the rules' `check:` lines. *Scope* items 1 to 10; H1, H2, H3; the operations of `frame/design.md` `## Rule changes`. | `uv run --no-project tests/run_tests.py tests/text/test_broad_gate_rule.py tests/text/test_the_settings_have_a_front_door.py -q`, and the run each test file the phase changes needs under the same runner. On the real path, for the *Done when* items: (a) H2's value, read from `agentory/config.json` at the phase's HEAD and run as written from the worktree's top level, exits 0. (b) In a `git clone --no-local` under the builder's scratch directory, the same value exits 1 with one unformatted line planted in a test file, and exits 1 with one planted test class that names no unit, each planted alone. (c) A crafter spawned by a session whose plugin directory is a clone of this branch, on a phase or a fix pass of a work item of this repository, names in its hand-back the run of H2 `executed`, and the broad run after that hand-back passes its two `ruff` commands and `tests/behaviour/test_this_repository_passes_its_own_checks.py`. Run (c) spawns an agent, so the orchestrator takes it, as `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* gives it. | 386836d7 |

## Overlap with the release

The release's other work items were read on 2026-12-15 by their issues and by the spawn prompt's lines on each. No frame of theirs was committed then.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1979 | `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, where #1979 gives the *Phase boundary* row one reading and this item adds a paragraph and changes the *Handoff to review* row. `agents/crafter.md` *Order of work* step 7, which both may change. | #1979 | #1979 rewrites the row this item leaves as it stands, and this item adds beside it. The later merge then keeps #1979's reading and lays an addition over it, inside the round this item spends after merging the release branch. |
| #1987 | `docs/running/what-a-script-gates.md` *The checks*. #1987 changes the rows of `agentic unverified` and `agentic settle`, and this item changes the rows of `ruff`, `agentic rules --check` and `agentic layout --check`. The layout row stands directly above the `agentic unverified` row. | #1987 | The rows are next to each other, so git's merge meets both edits at once. This item's operations are whole rows that it writes again over the merged table. |
| #1985 | `docs/running/the-broad-gate.md` and `skills/verify/orchestration.md` *The broad gate*, where #1985 states what the broad run's record holds for a failure the base also has. This item adds a paragraph to *One act, one owner, and the owner is the orchestrator* and re-points one sentence of *The broad gate*. | #1985 | This item's change there is an addition and one sentence. It merges over #1985's rewrite of the record's rules at less cost than the other way round. |
| #1983 | The same two sections as #1985, where #1983 changes when the inspector starts beside the broad gate | #1983 | The same grounds as #1985. As read on 2026-12-15, the spawn prompt orders #1983 after #1985, and this item merges after both. |
| #1982 | `skills/agent-contract/SKILL.md` and the agents' texts, where #1982 may add how an agent reads its own saved output. This item rewrites rule 2 and step 7 of `agents/crafter.md`. | #1982 | Its rule stands apart from rule 2 and step 7. This item, merging after the items above, takes the release branch with #1982 in it in the same merge. |

#1978, #1980 and #1986 change files this item does not change, and change no rule or check this item reads, so none meets this work.

## Operational impact

The work adds the optional key `Fast checks` to `agentory/config.json` (`frame/design.md` H1), and this repository declares it (H2). No migration, environment variable or dependency is added: H2 runs `uvx`, `uv` and the runner that the `Broad gate` key already runs. A plugin release before this one reads a `config.json` that holds the key as one that does not, so a builder of that release runs nothing over the tree and the broad run catches what it caught before. This pull request does not carry the release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against #1981 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back on 2026-12-15, committed with this row. Asked 1 is H1 and H2, the `Fast checks` key and this repository's value, with design G4 and G10 on which checks run in seconds; the *Done when*, a hand-back that runs the fast checks over the tree and a gate that no longer fails on format or layout after it, is H3 and phase 1's runs on the real path, (c) the orchestrator's because it spawns a crafter. `## Removes` re-points a sentence and changes a table row and removes, moves or narrows no test, so the route's one review stands. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
