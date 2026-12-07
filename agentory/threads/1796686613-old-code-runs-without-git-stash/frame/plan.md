# Implementation Plan: 1796686613-old-code-runs-without-git-stash (#1868)

## Technical context

The tree as read at `cbf2e208d`.

- `skills/agent-contract/SKILL.md`, rule 15 and the place after rule 21 where rule 22 goes. That 22 is the next number is `frame/design.md` *Grounding* G14.
- `skills/verify/SKILL.md` *2. Able to fail*.
- `agents/crafter.md` *Rules*, the paragraph opening **The broad gate is not yours, and its label is.**
- `skills/verify/orchestration.md` *The broad gate*, the paragraph opening **That comparison is reactive.** That these four places ask for a run of old code and only the last names a way is G12.
- `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, whose `FACTS` pins command forms inside their rule's body (G15).
- `git` itself, whose behaviour under each way is G1 to G8.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A new contract rule 22 states the ways and the bars, and contract rule 15, `skills/verify/SKILL.md` *2. Able to fail*, the crafter's `new?` run and the orchestrator's by-hand run cite it | A party that runs old code reads the rule only where it reads the contract or a place that cites it. Every agent preloads the contract, and the orchestrator reads it through *Scope* item 5 | chosen: every agent runs another commit's code (`frame/design.md` G13), so the rule is shared, and one statement leaves no second one to drift |
| The way stated in `agents/crafter.md` and `skills/verify/SKILL.md` alone, as Owlery's #523 first proposed (G9) | The proofer's probe and a fix pass the orchestrator makes meet no rule, and the orchestrator's own sentence states a second way beside it | rejected |
| In the party's own worktree, under a scratch index read from HEAD, restoring the code's paths from the commit and back from HEAD, with a clean status before and after (H1 (b), H2) | A stop between the restores leaves the worktree changed. The worktree's own index still holds HEAD (G3), and the same restore from HEAD puts it back (G5). An uncommitted edit is lost by the round trip (G6), so the status check comes first | chosen: it keeps the dependencies installed in the worktree, which a clone and an added worktree lack (G2, G7, G8), and it writes nothing another worktree reads (G2) |
| The same round trip with the worktree's own index, `git restore --source=<commit> --staged --worktree` and no `GIT_INDEX_FILE` | A stop after the first restore leaves the commit's code staged, so the party's next `git commit` commits the old code (G3) | rejected |
| A round trip through the working tree alone, `git restore --source=<commit> --worktree` and back | A file HEAD deleted and the commit holds stays standing as untracked after the restore from HEAD (G4) | rejected |
| `:/` as the paths of every run, as the issue's comment gives it | The new case's file is absent at the commit, so restoring `:/` takes the case away before the run (G2) | rejected: `<paths>` names the code the run needs, and `:/` is kept for a run of the whole tree at the commit, such as a `new?` file at the base (H1 (b)) |
| A clone in the party's scratch directory, or a file `git show` writes there, kept for every party and the one way of the proofer, the inspector and the framer | A clone holds no installed dependency (G8), so in a repository whose suite needs one, a run there fails for a reason that is not the code's | chosen: the premise that keeps these parties' clones, that a clone writes nothing another worktree reads, holds (G8), and the inspector never changes the tree under audit (G13) |
| Keep `git worktree add --detach` of the commit as a way, as the orchestrator's sentence prescribes it now | The entry is listed in every worktree (G7). A worktree added on a branch is refused, or locks that branch against every other worktree (G7). The added worktree holds no installed dependency (G7), so a `new?` file run there by hand can fail at the base for a reason that is not the file's and be read as `failing on base too` | rejected: the clone does what it does without writing the worktree list, so no premise keeps it as a way by hand |
| Move the scratch worktrees of `skills/verify/scripts/gate_compare.py` and `skills/verify/scripts/test_layout.py` to clones as well | Code and cases change for a mechanism no record shows harmed anything; each script removes its worktree by its path in the same process (G11) | rejected: the premise that keeps them, a removal by path in a `finally` block of the process that added it, holds (G11) |
| A `PreToolUse` hook on `Bash` that refuses a command holding `git stash` | It reads a shell line for a command's words, which misses `git -C <path> stash`, an alias and a line inside `sh -c`, and it refuses the same command in a session doing other work. Its record is one catch, G9, against a check on every `Bash` call | rejected |
| An `agentic` subcommand that runs a command over another commit's code and restores HEAD in a `finally` block | A new module, a row of the command table and their cases, for four commands the party types. A killed process stops at the same point a stopped party does, and H1 (b) names the recovery for both. No record shows a forgotten restore | rejected |
| H2's forms pinned in `FACTS` and run by a case that reads them from rule 22's body | An agent copies the forms into a shell, and a form one flag off leaves old code staged or a deleted file standing (G3, G4) | chosen: the pin keeps the spelling, and the run keeps the spelling's behaviour |
| The heading of rule 22 and the prose of each sentence that states H1 or cites rule 22 | No other place reads them by spelling: every citation names the rule by its number, and the forms H2 fixes are pinned apart | left to the build: no other person, program or later phase breaks on either wording |
| The files that hold the cases of *Scope* items 7 and 8 | The proofer reads the cases in the diff whatever their file | left to the build: no other person, program or later phase breaks on either file |
| A further place outside the policy root that states how a party runs another commit's code, beyond the places `frame/design.md` G10 lists | The search of G10 is a sample, and a place it missed keeps a way rule 22 bars | left to the build: the proofer of round 1 reads each further place the build finds, and what the build did with it, in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Every agent's contract names how to run another commit's code without writing what other worktrees read, and bars `git stash`; the places that ask for such a run point to it. *Scope* items 1 to 8; H1, H2 | `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -q`; `bin/test <each test file the phase adds or changes> -q`; `bin/test tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`; `uvx ruff check <the Python files changed>` and `uvx ruff format --check <the Python files changed>`. S1 and S5: the cases of *Scope* items 6 and 8, which read the files in the tree. S2, S3 and S4: the case of *Scope* item 7, which reads H2's forms from the contract in the tree and runs them with real git in real linked worktrees, the forms' own path. S6 is first applied by a later act: a crafter spawned under the release that carries this work shows a case red against another commit's code. Before the merge, the case of *Scope* item 6, which reads rule 22 in the tree, holds the rule. The party that takes the act is that crafter, which writes how it ran the old code in its phase record, read by that run's proofer | 10aa12418 |

## Overlap with the release

Read on 2026-12-08: #1867's frame at commit 720db0539 on its branch, with `git show`; #1863's branch at 1bfe72671, which holds its `routing.md` and no frame, with `git log` and `git ls-tree`; the issues of #1863, #1867, #1856 and #1857 with `gh issue view`. #1867's frame changes `skills/implement/fix-pass.md`, `skills/code-review/orchestration.md`, `lib/fields.py`, `skills/implement/scripts/agentic.py` and a new `skills/implement/scripts/close_blocks.py`, states a rule change to `docs/running/what-a-script-gates.md`, and keeps `agents/crafter.md` as it reads. This work changes none of those files, adds no case that reads them, and reads no rule #1867 changes, so #1867 does not meet it. #1856 and #1857 change `skills/code-review/scripts/run_path.py`, which this work neither changes nor reads, so neither meets it.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1863 | Its issue changes `skills/verify/scripts/mutation_check.py`, and its texts may change `skills/verify/SKILL.md` under *2. Able to fail*, whose own paragraph this work changes (*Scope* item 3) and whose sub-heading *A unit: `agentic mutate`* is #1863's subject. The two rules also meet in meaning: each has a builder write over files of its own worktree and put them back, rule 22 by its scratch index and its restore from HEAD after a clean status (`frame/design.md` G17), and `agentic mutate` by its copy of the original. Neither rule's act runs inside the other's | #1868 | This work is one phase of text and cases, the smaller diff and likelier to be cleared first. The meet is at most two paragraphs of one file, and the later item merges the base inside the rounds it spends anyway |

## Operational impact

No migration, environment variable or dependency is added. The forms of H2 were run with Git 2.50.1 (`frame/design.md` G1 to G8), and no older Git was run.

An agent spawned under an installed plugin that predates the release carrying this work reads no rule 22 (`frame/design.md` G16). Within this release's run, the orchestrator may name rule 22's way in a crafter's spawn prompt, which narrows the crafter's scope as contract rule 3 allows. This pull request does not move the version.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | What did the reading of the frame against #1868 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as the framer wrote it on `2169a361c`, read against the issue's body and its comment: the rule that a run of another commit's code writes nothing another worktree reads stands in H1 (a), the bar on `git stash`, `git worktree add` and a branch or tag made for the run in H1 (d), the citations from contract rule 15, `skills/verify/SKILL.md` *2. Able to fail* and the crafter's run of a `new?` file at the base in *Scope* items 2 to 4, and the comment's way with a scratch index in H1 (b) and H2, held by S2 to S4; the issue has no *Done when* | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
