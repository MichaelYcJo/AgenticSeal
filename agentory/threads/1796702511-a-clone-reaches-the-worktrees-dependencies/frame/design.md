# Design: a clone reaches the worktree's dependencies (#1883)

## Grounding

The tree as read at `e542d3640`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **A rule that would need a per-role exception is not universal.** | The proofer, the inspector, the framer and any party whose run reads git each take a clone (G7). So how a clone reaches the worktree's dependencies is every agent's rule, and it stands in contract rule 22 (*Scope* item 1). `agents/proofer.md` only cites it (*Scope* item 2) |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **Contract rule 22 names the ways an agent runs the code of another commit** | Its sentence that a clone lacks the installed dependencies becomes false once a clone copies them (G9). The correction goes to `## Rule changes` |
| `skills/implement/SKILL.md` *Document layout* | This work's subject is the plugin's agent texts and not the policy root. So the policy paragraph reaches `docs/` through `## Rule changes`, and no file under `docs/` is in the diff |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | One fact has one source: the proofer's sentence on building a venv cites contract rule 22 and does not state the copy again. The structures that could replace a per-party clone, a clone shared across rounds, a runner option and a new command, are weighed in `frame/plan.md` *Alternatives considered* |
| `skills/settle/rule-changes.md` *A rule has one shape*, the paragraph opening **A file every spawn preloads carries no check line.** | The contract and `agents/proofer.md` carry no check line. The policy paragraph's own check line already names the case that pins contract rule 22's forms, and the change keeps it |
| `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* | What a party does in its clone under the new rule is first applied by a party spawned under the release that carries this work (G12). So S9 is held by a later act and not by a run of this build |

| # | Fact | Label | Command or file |
|---|---|---|---|
| G1 | A `git clone --no-local` of this worktree holds no `.venv`. Its first `bin/test tests/lib/test_gitcmd.py -q` printed `bin/test: building <clone>/.venv with uv`, exited 0 and took 21 seconds by the shell's clock, of which pytest reported `78 passed in 19.29s`. The second call in the same clone took 3 seconds. The `.venv` built is 13 MB | executed | `test_tmp_clone_deps.sh`, part P1, run once in the framer's scratch directory with uv 0.9.18 and a warm uv cache, Git 2.50.1, macOS |
| G2 | A second clone whose `.venv` is a symbolic link to the first clone's `.venv` ran the same module with no `building` line in 5 seconds, and `sys.prefix` read the link's path. Nothing under the linked `.venv` was newer than a marker made before the run. `git -C <clone> status --porcelain` printed `?? .venv` before and after the run, and printed nothing only once `.venv` was written into the clone's own `.git/info/exclude` | executed | `test_tmp_clone_deps.sh`, part P2 |
| G3 | A third clone given a copy of the first clone's `.venv` by `cp -R <first>/.venv <third>/.venv` ran the same module with no `building` line, printing `78 passed in 2.10s`. The copy took under one second by `date +%s`, and `git -C <third> status --porcelain` printed nothing | executed | `test_tmp_clone_deps.sh`, part P3 |
| G4 | The `.venv` that `bin/test` builds names no path of the clone it was built in: `grep -rIl` for the clone's path under it prints nothing. Its site-packages hold one `.pth` file, `_virtualenv.pth`. In the clone that built it, `git status --porcelain --ignored` lists `!! .venv/` beside `!! .pytest_cache/` and three `__pycache__/` directories | executed | `grep -rIl -F <clone> <clone>/.venv`; `ls <site-packages> \| grep -E '\.pth$'`; `git -C <clone> status --porcelain --ignored`, run after the probe |
| G5 | The source worktree's `git stash list`, `git worktree list` and `git for-each-ref` printed 0, 8 and 154 lines before the probe, and the first two printed the same after it. Its status printed only this work item's uncommitted `frame/` directory | executed | the three commands, before and after `test_tmp_clone_deps.sh`, part P4 |
| G6 | The cause. Contract rule 22's paragraph **In a clone of your own.** says a clone holds no installed dependency, so where the suite needs one, the run fails for a reason that is not the code's. It names no way for the clone to reach the dependencies the worktree holds, so each party installs again in each clone | read | `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes* |
| G7 | The parties that take a clone. The proofer works in the clone its prompt names, or else in `<scratchpad>/<work-item-id>/round-<n>/clone` (`agents/proofer.md` *Order of work* step 2 and *Rules*, **The clone is named for the work item and the round.**). The inspector re-runs a `seen red` in `<scratchpad>/<work-item-id>/at-base/` (`agents/inspector.md` *Rules*, **A `seen red` is re-run against the code before the change.**). The framer's probe that runs the repository's code runs from a `git clone --no-local` (`agents/framer.md` *Rules*, **A question a command answers is answered by running it.**). Any party whose run's code reads git takes the clone (contract rule 22) | read | the files named |
| G8 | `agents/proofer.md` *Rules*, the paragraph opening **Runs are narrow, through the repository's runner.**, has the proofer make a `uv` venv inside the clone where the tests run under `pytest` and the repository ships no runner. Read beside a rule that copies the worktree's dependency directory, that sentence asks for an install where the copy asks for none | read | `agents/proofer.md` |
| G9 | `docs/running/the-agent-set.md` states, in the paragraph on contract rule 22, that the way in a party's own worktree keeps the dependencies installed there, "which a clone and an added worktree lack" | read | `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* |
| G10 | `tests/text/test_the_agent_contract_holds_the_universal_rules.py` pins, in `FACTS`, the spellings of contract rule 22's command forms inside contract rule 22's body, and its docstring's paragraph opening "Three facts are pinned" names what is pinned and why. `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` reads contract rule 22's in-place forms from the first fenced block of contract rule 22's body and the backticked status form, so a fenced block placed before the in-place block would change what that file runs | read | the two files |
| G11 | The places that state a clone, or a party's clone, lacks the dependencies or builds them. `skills/agent-contract/SKILL.md`, the paragraph **In a clone of your own.**, is *Scope* item 1. Its sentence that the worktree keeps the dependencies under the in-place way holds. Its bar on `git worktree add`, "which holds no installed dependency", holds: an added worktree holds none, and the bar stands on the entry every worktree lists. `agents/proofer.md` is *Scope* item 2. `docs/running/the-agent-set.md` is `## Rule changes`. `skills/verify/scripts/test_layout.py` reads the repository's own `.venv` to run pytest, and `skills/verify/scripts/unverified_check.py` lists `.venv` and `venv` among directories it skips: neither speaks of a clone, so both hold. In `tests/`, the line in the contract rule 22 behaviour file asserts the in-place way keeps an ignored directory, the docstring in `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py` tells the history of the proofer's venv sentence in the past tense, and the lines of `tests/skills/test_rules.py`, `tests/skills/test_unverified_check.py`, `tests/behaviour/test_the_release_check_watches_what_ships.py` and `tests/evals/test_noninferiority.py` name a `.venv` fixture or an installed plugin: each holds. `skills/implement/orchestration.md` matches on a word other than a clone's dependencies, and holds | executed | `git grep -n -i -E 'venv\|installed dependenc\|holds no install\|no installed' e542d3640 -- '*.md' '*.py' ':!agentory/threads' ':!CHANGELOG*' ':!tests/run_tests.py' ':!tests/test_run_tests.py' ':!CONTRIBUTING.md'`, each printed line read. The three paths left out are the runner, its cases and the contribution guide's account of the runner, which speak of the `.venv` of the tree they stand in |
| G12 | An agent spawned in this repository receives the installed plugin's copy of each skill and definition, the last release's | read | `CLAUDE.md` *The core* |
| G13 | `tests/run_tests.py` builds `.venv` at the root of the repository it stands in, writes a `.gitignore` holding `*` inside it, and installs a pinned package or `pytest-xdist` into a `.venv` it adopts that lacks it. So a run in a clone whose `.venv` is a link to the worktree's would install such a package into the worktree's `.venv` | read | `tests/run_tests.py`, its module docstring and the steps that add a missing pin |
| G14 | `docs/running/the-agent-set.md` is 21,043 bytes. `agentory/config.json` sets `Document token ceiling` to 25000, which the settle reads for a document of the policy root, and the rule change adds about two sentences to it | executed | `wc -c docs/running/the-agent-set.md`; `agentory/config.json` |

The issue's account of milestone 156, three proofers of #1863 each building a `.venv` in its clone and the next round's proofer pointed at the last one's clone, is the issue's. Nobody in this run opened those transcripts. The alternative of a clone shared across rounds in `frame/plan.md` stands on what such a pointer does, which G7 and contract rule 17 show, and not on the account.

## Scope

In scope:

1. `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes*, the paragraph opening **In a clone of your own.**: it states H1 in place of its sentence that a clone holds no installed dependency (`## Removes`). Results: S1 to S7.
2. `agents/proofer.md` *Rules*, the paragraph opening **Runs are narrow, through the repository's runner.**: the sentence that has the proofer make a `uv` venv inside the clone applies where contract rule 22 copies no dependency directory into the clone, and cites it as `rule 22`, the spelling `agents/` cites the contract by (G8). Result: S8.
3. `tests/text/test_the_agent_contract_holds_the_universal_rules.py`: `FACTS[22]` gains the two command forms H1 (a) and (b) spell, and the docstring's paragraph on what is pinned names them beside contract rule 22's in-place forms (G10). Result: S1.
4. A case that reads `agents/proofer.md` in the tree and holds S8. Result: S8.

Out of scope:

- `agents/inspector.md` and `agents/framer.md`. Each names its clone and says nothing of its dependencies (G7), and each preloads the contract, so contract rule 22 reaches them as it stands.
- `tests/run_tests.py` and `bin/test`. A copied `.venv` is adopted by the runner as it stands (G3), so no code changes. A runner option that names another `.venv` is weighed and rejected in `frame/plan.md` *Alternatives considered*.
- Rule 22's way in the party's own worktree and its bars, which this work does not change (G11).
- `skills/verify/scripts/test_layout.py` and `skills/verify/scripts/unverified_check.py`, which name a `.venv` for purposes of their own (G11).
- `docs/running/the-agent-set.md`, which the settle writes from `## Rule changes`.
- The removal of a clone's copy. The copy stands in the party's scratch directory, which the orchestrator removes once the pull request is open (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2), and no agent removes it (contract rule 17).
- The version, which moves at the release in a pull request of its own (`docs/releasing/branch-and-release.md`).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The contract states the copy | Given the contract in the tree, when an agent reads contract rule 22's paragraph **In a clone of your own.**, then it reads what H1 states, and the two command forms of H1 (a) and (b) stand inside contract rule 22's body | The `FACTS` case of *Scope* item 3, which reads `skills/agent-contract/SKILL.md` in the tree; deleting either spelling is caught by its parametrized case |
| S2 A clone at the worktree's HEAD runs with no install | Given a worktree that holds a `.venv` the repository's runner built, when a party clones it with `git clone --no-local` into its scratch directory and copies `.venv` by H1 (a), then the runner's first call in the clone builds nothing and runs the module, `git -C <clone> status --porcelain` prints nothing, and the worktree's `.venv`, stash list, refs and worktree list read as before (G3, G5) | The phase's run on the real path in `frame/plan.md` *Phases*; the party's own act under the release is S9 |
| S3 The dependencies differ at the commit | Given a commit whose files the dependencies are installed from differ from HEAD's, when the party takes a clone at that commit, then H1 (b)'s diff check exits non-zero, and the party installs in the clone from the commit's files and copies nothing | The `FACTS` case holds the check's spelling, and the round reads the sentence; the party's act is S9 |
| S4 The worktree holds no dependency directory | Given a worktree where git lists no ignored directory holding the run's dependencies, as a worktree whose runner has not yet run, when the party takes a clone, then it installs in the clone as the repository's runner does | The round reads the sentence of H1 (b); the party's act is S9 |
| S5 The directory names the worktree's own code | Given a dependency directory holding a file that names a path of the worktree outside the directory, as an editable install's `.pth` file does, when the party takes a clone, then it installs in the clone, since a copy would run the worktree's code and not the commit's | The round reads the sentence of H1 (b); the party's act is S9 |
| S6 A run after a copy fails for a reason that is not the code's | Given a copy that exited 0, when the run in the clone fails on a module it cannot find or another reason that is not the code's, then the party installs in the clone and runs again, and does not read the failure as the code's result, a red case among them. A copy that exits non-zero, a partial copy left by a stop among them, is answered the same way | The round reads the sentences of H1 (b) and (c); the party's act is S9 |
| S7 Nothing outside the clone changes | Given any of S2 to S6, when the party copies or installs, then nothing is written into the worktree, its dependency directory included, and nothing another worktree reads changes, since the copy only reads the worktree and H1 (d) bars a link (G2, G13) | S2's run reads the worktree's `.venv` and its shared state before and after |
| S8 The proofer's venv sentence defers to the copy | Given `agents/proofer.md` after the build, when a proofer reads **Runs are narrow, through the repository's runner.**, then the sentence that has it make a `uv` venv inside the clone applies only where contract rule 22 copies no dependency directory into the clone, and cites it as `rule 22` | The case of *Scope* item 4, which reads `agents/proofer.md` in the tree |
| S9 A party under the released plugin | Given a proofer or an inspector spawned under the release that carries this work, in a repository whose worktree holds the dependencies its run needs, when it takes a clone and runs a case there, then it copies the dependency directory by H1 (a) where H1 (b) allows, and installs nothing in the clone | A later act: the phase's *Verified by* cell in `frame/plan.md` *Phases* names it |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Contract rule 22's paragraph **In a clone of your own.** states four things for a party that runs code in a clone of its own made from a worktree. (a) Where the worktree holds the dependencies the run needs, installed in directories git ignores there, the party copies each such directory into the clone with `cp -R <worktree>/<directory> <clone>/<directory>` and installs nothing. `<clone>` is the clone's absolute path, and `<directory>` is the directory's path from the worktree's top. `git -C <worktree> status --porcelain --ignored` lists the ignored directories, and which of them hold dependencies is the party's judgment (G4). (b) The party installs in the clone in place of the copy, from the files the commit holds and as the repository's runner does, where any of these holds: the worktree holds no such directory; `git -C <worktree> diff --quiet <commit> HEAD -- <manifests>` exits non-zero, where `<manifests>` is the files the dependencies are installed from, such as a requirements file or a lockfile; a file in the directory names a path of the worktree outside the directory, as an editable install's `.pth` file does, so the run would import the worktree's code and not the commit's; or the copy exits non-zero. (c) A run in the clone that fails after a copy for a reason that is not the code's, such as a module it cannot find, is run again after an install in the clone, and its failure is not read as the code's result. (d) The party copies and never links: a run through a symbolic link writes into the worktree's directory where its runner installs a missing package (G13), a relative link inside the directory resolves to the worktree's files, and the clone's `git status` lists the link (G2) | Every agent, which preloads the contract: the proofer, the inspector and the framer when each takes a clone, and any party whose run's code reads git (G7); `agents/proofer.md` (*Scope* item 2), which cites it; `FACTS` in `tests/text/test_the_agent_contract_holds_the_universal_rules.py` (*Scope* item 3), which reads the forms of (a) and (b) by spelling inside contract rule 22's body |

## Rule changes

- change
  file: docs/running/the-agent-set.md
  section: One contract every agent receives, and one definition each
  from: The way in a party's own worktree keeps the dependencies installed
    there, which a clone and an added worktree lack, and its scratch index
    keeps the worktree's own index at HEAD, so a stop halfway stages
    nothing for the next commit.
  to: The way in a party's own worktree keeps the dependencies installed
    there, which an added worktree lacks, and its scratch index keeps the
    worktree's own index at HEAD, so a stop halfway stages nothing for the
    next commit. A clone reaches the dependencies by a copy of each
    directory the worktree installed them in, and installs its own only
    where the files they are installed from differ at the commit, where
    the worktree holds none, or where the directory names the worktree's
    own code. A clone that installed its own paid a build on every round
    and inspection that took one, and a run through a link to the
    worktree's directory would install into it and resolve the worktree's
    files (#1883).

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence that a clone holds no installed dependency, so where the suite needs one, the run fails for a reason that is not the code's | `skills/agent-contract/SKILL.md` *22 Run another commit's code where no other worktree reads what the run writes*, the paragraph opening **In a clone of your own.** | H1 (a) gives the clone the worktree's dependencies, and H1 (b) and (c) own the cases where it still lacks them. The sentence named the failure and no way past it (G6), which is the cost #1883 asks to remove |

Framed 2026-12-08 by framer, before the build.
