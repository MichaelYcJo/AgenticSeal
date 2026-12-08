# Design: 1796686613-old-code-runs-without-git-stash (#1868)

## Grounding

The tree as read at `cbf2e208d`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **A rule that would need a per-role exception is not universal.** | The ways to run another commit's code are a rule of every agent, since the crafter, the proofer, the inspector and the framer each run such code (G13). So the rule stands in the contract (*Scope* item 1), and an agent's narrower way, such as the inspector's clone, stays in its own definition |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **The contract's rule numbers are stable.** | The new rule takes number 22, the number after the highest one used (G14), and no retired number changes (H1) |
| `skills/implement/SKILL.md` *Document layout* | This work's subject is the plugin's agent texts, not the policy root. So the policy paragraph that explains the rule reaches `docs/` through `## Rule changes`, as the paragraph on contract rule 21 did |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | One fact has one source: the orchestrator's by-hand run cites the new rule in place of its own way (*Scope* item 5, `## Removes`). A hook and a new command were weighed beside the text rule (`frame/plan.md` *Alternatives considered*) |
| `skills/settle/rule-changes.md` *A rule has one shape*, the paragraph opening **A file every spawn preloads carries no check line.** | The contract and `agents/crafter.md` hold no `check:` line. The case that holds the rule is named in the `to` of the operation under `## Rule changes` |
| `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* | What a spawned agent does under rule 22 is first applied by an agent spawned under the release that carries this work (G16), so S6 is held by a later act and not by a run of this build |

| # | Fact | Label | Command or file |
|---|---|---|---|
| G1 | In a repository whose worktree B holds a stash entry, worktree A, clean, runs `git stash push`, which prints `No local changes to save` and exits 0. A's `git stash pop` then exits 0, writes B's draft into A's `code.py`, and drops B's entry, so B's `git stash list` prints nothing | executed | `test_tmp_old_code.sh`, part P1, run once in the framer's scratch directory with Git 2.50.1 |
| G2 | With a scratch index, `GIT_INDEX_FILE=<scratch>/index git -C A read-tree HEAD`, then `restore --source=<base> --staged --worktree -- :/` under the same variable, gives A the base's files: a file HEAD changed holds its base content, a file HEAD added is absent, a file HEAD deleted is present, and HEAD's new case file is absent. An ignored directory standing for installed dependencies stays. The `restore --source=HEAD` back exits 0 and `git -C A status --porcelain` prints nothing. B's stash list, the refs and the worktree list read the same before and after. The same forms with three named paths in place of `:/` restore those paths alone, and the case file stays | executed | `test_tmp_old_code.sh`, parts P2a and P2b |
| G3 | During that run and after it, A's own `git ls-files --stage` reads the same as before, and `git -C A diff --cached --quiet` exits 0. The same restore made with A's own index, stopped after the restore from the base, leaves the base's code staged: `git diff --cached --name-status` prints `M code.py`, `A gone.py` and `D new.py` | executed | `test_tmp_index_kept.sh`, run once in the framer's scratch directory |
| G4 | Without a scratch index, `git -C A restore --source=<base> --worktree -- :/` and then `--source=HEAD --worktree -- :/` leave the file HEAD deleted standing as untracked (`?? gone.py`) | executed | `test_tmp_old_code.sh`, part P2c |
| G5 | A stop after the restore from the base leaves `git status --porcelain` printing ` M code.py`, ` D new.py`, ` D test_case.py` and `?? gone.py`. The restore from HEAD with the same scratch index brings it back to printing nothing | executed | `test_tmp_old_code.sh`, part P2d |
| G6 | An uncommitted edit to a file is lost by the round trip: after the restores from the base and from HEAD, the file holds HEAD's content | executed | `test_tmp_old_code.sh`, part P2e |
| G7 | `git -C A worktree add --detach <scratch>/wt-base <base>` adds an entry that worktree B's `git worktree list` prints, and the added worktree holds no ignored dependency directory. `git worktree add <path> b`, with branch `b` checked out in B, exits 128 with `'b' is already used by worktree` | executed | `test_tmp_old_code.sh`, part P3 |
| G8 | `git clone --no-local` into the scratch directory, checked out at the base, holds no ignored dependency directory, and the source's refs and stash list are unchanged by it | executed | `test_tmp_old_code.sh`, part P4 |
| G9 | MichaelYcJo/owlery#523, opened 2026-11-30 and open on 2026-12-08, reports that on 2026-12-01 a crafter's `git stash pop` after a push that stashed nothing took another work's entry and wrote its untracked file into the crafter's worktree | read | `gh issue view 523 -R MichaelYcJo/owlery --json title,state,createdAt,body` |
| G10 | The places that state how a party runs code before a change. `agents/inspector.md` *Rules*, **A `seen red` is re-run against the code before the change.**, holds as it stands: its way is a clone in its scratch directory. Contract rule 15's first sentence is *Scope* item 2; its later sentence on old code holds. `skills/implement/fix-pass.md`, both lines, holds, since it cites contract rule 15 for the red. `skills/verify/SKILL.md` *2. Able to fail* is *Scope* item 3. In `skills/verify/orchestration.md` *The broad gate*, the sentence on a file run at the base by hand is *Scope* item 5, and the second line, a file run at the base by hand in the bullet on a session that stopped part-way, holds, since the first sentence governs that run. `docs/running/the-run.md` *The run* names `git stash drop` as an act that destroys what the run did not make, and holds. `assets/seals/README.md` and `skills/implement/routing-question.md` match on other words and hold. A read of `agents/crafter.md` found one place the search does not print: *Rules*, **The broad gate is not yours, and its label is.**, where the crafter runs a `new?` file at the base, which is *Scope* item 4 | executed | `git grep -n -i -E 'git stash\|worktree add\|old code\|code before\|pre-change code\|by hand before\|file at the base\|re-run against' cbf2e208d -- '*.md' ':!agentory/threads'`, then a read of `agents/crafter.md`, whose sentence wraps across a line break the search reads one line at a time |
| G11 | `skills/verify/scripts/gate_compare.py` and `skills/verify/scripts/test_layout.py` each add a detached worktree under a temporary directory and remove it by its path in a `finally` block of the same process, naming a removal git did not answer | read | `skills/verify/scripts/gate_compare.py`, the function whose docstring opens on the run at the base; `skills/verify/scripts/test_layout.py`, the block that adds `tree` |
| G12 | Contract rule 15, `skills/verify/SKILL.md` *2. Able to fail* and `agents/crafter.md`'s `new?` run each ask for a run of the code before the change and name no way to run it. The one text that names a way, `skills/verify/orchestration.md` *The broad gate*, binds the orchestrator and prescribes `git worktree add` | read | the four files |
| G13 | Each agent runs another commit's code in a place of its own. The framer's probe runs from a `git clone --no-local` (`agents/framer.md` *Rules*, **A question a command answers is answered by running it.**). The proofer's clone is `<scratchpad>/<work-item-id>/round-<n>/clone` (`docs/running/the-agent-set.md` *What each party writes, and when*). The inspector clones into `<scratchpad>/<work-item-id>/at-base/` and never changes the tree under audit (G10). The crafter builds in the work item's worktree and has no stated way (G12) | read | the files named |
| G14 | The contract's headings run from 1 to 21. Numbers 8, 16 and 20 are listed as retired, so 22 is the next number | executed | `grep -n '^## ' skills/agent-contract/SKILL.md`; `docs/running/the-agent-set.md`, **The contract's rule numbers are stable.** |
| G15 | `tests/text/test_the_agent_contract_holds_the_universal_rules.py` pins, in `FACTS`, the command forms of rules 1 and 21 that an agent copies into a shell, each read inside its own rule's body, and a parametrized case shows that deleting any pinned spelling is caught. Its docstring's paragraph opening "Two facts are pinned" names them | read | that file |
| G16 | An agent spawned in this repository receives the installed plugin's copy of each skill and definition, the last release's | read | `CLAUDE.md` *The core* |
| G17 | `agents/crafter.md` *Never* bars restoring a mutated file from HEAD, and `skills/implement/SKILL.md` *Commit before a mutation run, and restore from `agentic mutate`'s copy* gives the reason: a restore from HEAD takes every uncommitted fix with it. Rule 22's way asks for a clean status first (G6), so its restore from HEAD takes nothing uncommitted, and the two rules hold together | read | the two files |
| G18 | Between the two restores of G2's forms with `:/`, git called in A answers from HEAD and A's own index. `git rev-parse HEAD` prints HEAD. `git ls-files` lists `code.py` and `new.py`, while the disk holds `code.py` and `gone.py`. `git status --porcelain` prints ` M code.py`, ` D new.py` and `?? gone.py`, and `git diff --name-only HEAD` prints `code.py` and `new.py`. With `GIT_INDEX_FILE` exported to the run, A's `git ls-files` lists the commit's `code.py` and `gone.py`, but a `git add` in another repository the run makes writes into the scratch index: that repository keeps no index file of its own, its `git ls-files` lists A's `code.py` and `gone.py` beside its own file, and its `git commit` exits 1 with `invalid object` | executed | `test_tmp_git_during_run.sh`, parts P1 and P2, run once in the fold's scratch directory with Git 2.50.1 |

Owlery's frame for its #523, its review round and its probe of a sandbox that refused the stash's ref write are the issue's account. Nobody in this run opened them, and no *Scope* edge or decision here stands on them.

## Scope

In scope:

1. `skills/agent-contract/SKILL.md`: a new section, rule 22, which states H1 and carries H2's forms in its body. Results: S1, S2, S3, S4.
2. `skills/agent-contract/SKILL.md` rule 15: its first sentence names rule 22 as how the old code runs. Result: S5.
3. `skills/verify/SKILL.md` *2. Able to fail*: the sentence on a new test observed failing against the pre-change code names contract rule 22 as how that code runs. Result: S5.
4. `agents/crafter.md` *Rules*, the paragraph opening **The broad gate is not yours, and its label is.**: the `new?` file the crafter runs at the base runs as rule 22 states. Result: S5.
5. `skills/verify/orchestration.md` *The broad gate*, the paragraph opening **That comparison is reactive.**: a file run at the base by hand runs as contract rule 22 states, in place of the `git worktree add` it prescribes now (`## Removes`). Result: S5.
6. `tests/text/test_the_agent_contract_holds_the_universal_rules.py`: `FACTS` gains rule 22 and H2's spellings, and the docstring's paragraph on what is pinned names rule 22's forms beside those of rules 1 and 21 (G15). Result: S1.
7. A case that reads H2's forms from rule 22's body in the contract in the tree and runs them in a repository of two linked worktrees. Results: S2, S3, S4.
8. A case that reads the four places of items 2 to 5 in the tree. Result: S5.

Out of scope:

- `agents/inspector.md`, `agents/proofer.md` and `agents/framer.md`. Each already runs another commit's code in a clone in its scratch directory (G13), which is rule 22's second way, so each holds as it stands.
- The scratch worktrees that `skills/verify/scripts/gate_compare.py` and `skills/verify/scripts/test_layout.py` add. Each is a script's own worktree, removed by its path in the same process (G11), and no record shows one harmed another worktree. Rule 22 binds a party's run by hand. Moving them to a clone is a code change no issue asks for (`frame/plan.md` *Alternatives considered*).
- A clone's missing dependencies where a party runs a case at the base in a clone, in a repository whose suite needs installed dependencies. Such a party is the inspector or the proofer, which do not build, or any party whose run's code reads git (H1 (b)). The issue's comment raises it of Owlery's clone. Rule 22 states the gap (H1 (c)) and changes no party's way in a clone. Whether a party installs the dependencies in its clone or takes another way is a question of its own for the orchestrator to file.
- Contract rule 7's list of what a probe leaves, which names a worktree and a branch among its examples. It says what a probe removes and names no way to run code, so it holds.
- `skills/implement/fix-pass.md` and `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*. The first cites contract rule 15 for each red, and the second asks for a red against the tree as it stands, which is no other commit (G10).
- Owlery's texts and its frame, which are not in this repository.
- The version, which moves at the release in a pull request of its own (`docs/releasing/branch-and-release.md`).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The contract states the rule | Given the contract in the tree, when an agent reads rule 22, then it reads what H1 states, and each spelling of H2 stands inside rule 22's body | The contract case of *Scope* item 6, which reads `skills/agent-contract/SKILL.md` in the tree; deleting any spelling is caught by the parametrized case G15 names |
| S2 A run in place leaves the worktree as it was and writes nothing shared | Given a repository with linked worktrees A and B, B holding a stash entry, A at a clean status with a committed case at HEAD and code that differs from `<commit>`'s, when H2's forms run in A in order with `<paths>` naming the code and not the case, then during the run A holds `<commit>`'s content at those paths and HEAD's case, and an ignored directory in A stays. After the run, `git -C A status --porcelain` prints nothing. A's `git ls-files --stage` reads as before at every step. B's `git stash list`, `git for-each-ref` and `git worktree list` read as before | The case of *Scope* item 7, run with real git on worktrees it makes in a temporary directory. It is shown red with `GIT_INDEX_FILE=<scratch>/index` taken out of the forms, where A's staged entries change (G3) |
| S3 The whole tree at another commit | Given the repository of S2, when the forms run with `<paths>` as `:/`, then during the run A holds `<commit>`'s tree, a file HEAD added absent and a file HEAD deleted present. After the restore from HEAD, `git -C A status --porcelain` prints nothing, so no file HEAD deleted stays untracked (G4) | The case of *Scope* item 7 |
| S4 A stop halfway | Given the repository of S2, when the run stops after the restore from `<commit>`, then A's `git ls-files --stage` reads HEAD's entries, and the restore from HEAD with the same scratch index, then the status check, brings `git -C A status --porcelain` back to printing nothing | The case of *Scope* item 7 |
| S5 The places that ask for an old-code run point to the rule | Given the tree after the build, when a party reads contract rule 15, `skills/verify/SKILL.md` *2. Able to fail*, the crafter's paragraph on the broad gate's labels or the orchestrator's paragraph on the comparison against the base, then each names contract rule 22, and `skills/verify/orchestration.md` *The broad gate* prescribes no `git worktree add` for a run by hand | The case of *Scope* item 8, which reads the four files in the tree |
| S6 A crafter under the released plugin | Given a crafter spawned under the release that carries this work, in a linked worktree, when it shows a case red against the code of another commit, then it runs that code by a way of rule 22, and no other worktree's stash list, ref or worktree entry changes | A later act: the phase's *Verified by* cell in `frame/plan.md` *Phases* names it |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Contract rule 22, a section `## 22 <title>` of `skills/agent-contract/SKILL.md`, cited as `contract rule 22`, and as `rule 22` inside the contract and `agents/`. It states, for any party that runs the code of a commit other than its worktree's HEAD, four things. (a) The run writes nothing another worktree of the clone reads: no stash entry, no ref and no worktree entry. (b) In the worktree a party works in, while no other party works in it, the party may run the code there by H2's forms in order: the status check prints nothing, and where it prints a line the party commits first, since the round trip loses an uncommitted edit (G6); the scratch index is read from HEAD; the paths are restored from the commit; the run; the paths are restored from HEAD; the status check prints nothing. `<paths>` names the code the run needs at the commit, so a new case's file stays at HEAD, or is `:/` for the whole tree at the commit. The restore from HEAD and the status check run whatever the run between them gave, a red case or a failed command among them. After a stop between the two restores, the same restore from HEAD with the same scratch index, then the status check, put the worktree back (G5). The way keeps the dependencies installed in the worktree, and the scratch index keeps the worktree's own index at HEAD, so a stop stages nothing for the next commit (G3). The git the run calls still reads HEAD and the worktree's own index, so where the run's code calls git, as a listing of the tracked files, a status or a diff does, git answers with HEAD's commit and entries and not with the commit's files (G18). A run whose code reads git takes the way of (c). (c) Any party may instead run the code in a clone in its scratch directory, made with `git clone --no-local`, or from a file that `git show <commit>:<path>` writes there. A clone holds no installed dependency (G8). (d) Never `git stash`, whose one list every worktree shares, so a push that saves nothing leaves the next pop to apply and drop another worktree's entry (G1); never `git worktree add`, whose entry every worktree lists and which holds no installed dependency (G7); never a branch or a tag made for the run, whose one namespace every worktree reads | Every agent, which preloads the contract; the orchestrator, through `skills/verify/orchestration.md` *The broad gate* (*Scope* item 5); the places of *Scope* items 2 to 4, which cite it |
| H2 | The command forms of rule 22, each spelt in rule 22's body exactly as here: `git -C <worktree> status --porcelain`; `GIT_INDEX_FILE=<scratch>/index git -C <worktree> read-tree HEAD`; `GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore --source=<commit> --staged --worktree -- <paths>`; `GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore --source=HEAD --staged --worktree -- <paths>`; and the barred spellings `git stash` and `git worktree add`. `<worktree>` is the worktree's absolute path, `<scratch>` the party's scratch directory of contract rule 17, `<commit>` the commit whose code runs, and `<paths>` as H1 (b) states | `FACTS` in `tests/text/test_the_agent_contract_holds_the_universal_rules.py` (*Scope* item 6); the case of *Scope* item 7, which substitutes the placeholders and runs the four forms; every agent that copies them into a shell |

## Rule changes

- add
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  to: **Contract rule 22 names the ways an agent runs the code of another
    commit, bars `git stash`, `git worktree add` and a branch or a tag
    made for the run, and nothing reads an agent's command for them.** The
    stash list, the refs and the worktree list are one for every worktree
    of a clone. A `git stash push` that saves nothing exits 0, and the pop
    after it applies and drops another worktree's entry: a crafter of a
    repository that runs the chain wrote another work's file into its
    worktree that way (MichaelYcJo/owlery#523). The way in a party's own
    worktree keeps the dependencies installed there, which a clone and an
    added worktree lack, and its scratch index keeps the worktree's own
    index at HEAD, so a stop halfway stages nothing for the next commit.
    The same index leaves the git the run calls answering from HEAD, so a
    run whose code reads git, such as a suite that lists the tracked
    files, takes the clone. Exporting the scratch index to the run is no
    way out, since a test's own repository would then stage into it.
    The forms are pinned because an agent copies them into a shell, and a
    form without the scratch index leaves old code staged or a deleted
    file standing. A hook that refused the barred commands would read a
    shell line for a command's words, which is Claude Code's parser's
    judgment, as the paragraph on contract rule 21 says, and it would
    refuse the same command in a session doing other work.
    check: tests/text/test_the_agent_contract_holds_the_universal_rules.py

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The prescription that a file run at the base by hand runs in a `git worktree add` of the base commit, never under `git stash`, with the stash's reason | `skills/verify/orchestration.md` *The broad gate*, the paragraph opening **That comparison is reactive.** | Contract rule 22 (*Scope* item 1) owns the ways and the stash's reason, and the sentence cites it (*Scope* item 5). The sentence replaced a `git stash` prescription in #1200 for the reason rule 22 keeps, and no record shows a catch of its own. Its way is one rule 22 bars, since an added worktree holds no installed dependency, so a by-hand run there can fail at the base for a reason that is not the file's (G7) |

Framed 2026-12-08 by framer, before the build.
