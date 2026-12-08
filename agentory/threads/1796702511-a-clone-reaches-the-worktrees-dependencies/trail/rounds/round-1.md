# Review round 1: 1796702511-a-clone-reaches-the-worktrees-dependencies

```iadd
target: ddd6fd72c against origin/release/next
```

The range is the branch's commits after `23ece0501`: the routing, the frame at `975bf6f5f`, the orchestrator's reading at `f58bb37e2`, and phase 1 from `2797a0592` to `ddd6fd72c`. This is the first round, so no earlier record carries a coordinate or a verdict. The facts carried from the frame without a run of this round are G1, G2, G3, G5 and G14 of `frame/design.md` (the framer's timings and its probe of the source worktree's shared state); G4 was re-run and does not hold (finding 1). The round worked in a `git clone --no-local` of the worktree at `ddd6fd72c`, in the round's scratch directory, with the worktree's `.venv` copied in by H1 (a) as the spawn prompt allowed.

The crafter's hand-back, read as claims:

- Claimed: no gap of the frame was filled. Found: the diff holds *Scope* items 1 to 4 and nothing outside them; `agents/inspector.md`, `agents/framer.md`, `tests/run_tests.py` and `docs/` are untouched (`git diff --stat 23ece0501..ddd6fd72c`).
- Claimed: H1's prose became list items with inline forms and no new fenced block. Found: `skills/agent-contract/SKILL.md:301-323` is a list with the forms inline, and the first fenced block of rule 22's body is still the in-place block, which `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` reads and passes on (executed). How two of the inline forms are wrapped is finding 2.
- Claimed: the case of *Scope* item 4 stands in `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`. Found: `test_proofer_makes_its_own_venv_only_where_the_contract_copies_none` at line 296, beside `test_proofer_cites_the_handoff_for_the_narrow_form`, which pins another fact of the same paragraph, so the new case adds a fact its group did not cover.
- Claimed: the red run restored the old text from a scratch copy, not by rule 22's in-place forms. Found: `trail/phases/phase-1.md:13` says so. That is neither of rule 22's two ways, but it wrote nothing another worktree reads, and no diff holds it. The round re-established the red by reading instead: at `23ece0501` the contract holds neither `cp -R <worktree>` nor `diff --quiet <commit>`, and `agents/proofer.md` does not hold `rule 22 copies no dependency` (each count 0, `git show 23ece0501:<path>` through `command grep -c -F`), so the three new spellings fail against the old text.
- Claimed: `2797a0592` left a line past the wrap limit, fixed by `526f6dbc2` and `b8e1bea85`. Found: `tests/behaviour/test_docs_line_wrap.py` passes at `ddd6fd72c` (executed).
- Claimed in `trail/phases/phase-1.md:21`: no `.pth` file under the worktree's `.venv` names the worktree's path, by `grep -rl -F <worktree> <worktree>/.venv --include='*.pth'`. Found: the conclusion holds by `command grep -l -F <worktree> <worktree>/.venv/lib/python3.13/site-packages/*.pth`, which counts 0, but the command the record names reads no file under `.venv` in a Claude Code shell (finding 1 gives why), so it would have printed nothing either way.

## Findings

### 1. A copied virtual environment runs the worktree's environment through its scripts, and an install through them writes into the worktree's `.venv`

```iadd
severity: must
kind: promise not shown
location: `skills/agent-contract/SKILL.md:301-319`, `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/design.md:72`
evidence: executed `sh <scratch>/test_tmp_venv_copy.sh` (the probe below); executed `command grep -rIl -F <worktree> <worktree>/.venv`; executed `grep -rl -F <worktree> <worktree>/.venv | wc -l` and `find <worktree>/.venv -type f -exec grep -l -F <worktree> {} + | wc -l` in this round's shell; read `skills/agent-contract/SKILL.md:308-323`, `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/design.md:21`, `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/design.md:64`, `tests/run_tests.py:168`, `tests/run_tests.py:284`, `tests/run_tests.py:446`
```

Why it matters: S7 (`frame/design.md:64`) promises that when the party copies or installs, nothing is written into the worktree, its dependency directory included. Contract rule 22 sends the party to an install in place of the copy only where "a file in the directory names a path of the worktree outside the directory" (`skills/agent-contract/SKILL.md:313-314`). A Python virtual environment names its own absolute path inside the directory: the first line of each console script and the `activate` scripts. So no condition fires, the party copies, and the copy's scripts run the worktree's environment.

The probe shows it twice. A `python3 -m venv` environment copied with `cp -R` gives a `bin/pip` whose first line names the source's `bin/python3.15`; the copy's `pip --version` reports pip "from" the source's `site-packages`; sourcing the copy's `activate` sets `VIRTUAL_ENV` to the source directory. Only the copy's `bin/python`, called by its path, has `sys.prefix` in the copy. This repository's own `.venv`, copied into the round's clone, behaves the same: the copy's `bin/pytest` opens with `#!<worktree>/.venv/bin/python`, and its `activate` sets `VIRTUAL_ENV` to `<worktree>/.venv`. `command grep -rIl -F <worktree> <worktree>/.venv` lists ten text files, every one under `bin/`.

The consequence is the harm the rule's last bullet bars a link for. Where a repository's runner sources `.venv/bin/activate`, calls `.venv/bin/pytest`, or installs with `.venv/bin/pip install -r <manifest>`, a run in the clone runs in the worktree's environment, and the install that the second and third bullets order "in the clone" writes into the worktree's `.venv`. This repository escapes it only because `tests/run_tests.py` calls the copy's interpreter by its path (`venv_python`, line 168) and installs with `uv pip install --python <that interpreter>` (lines 284 and 446). So the S2 and S7 run of phase 1 passed here, and the rule as shipped does not keep S7 in a repository whose runner differs.

Claimed in G4 (`frame/design.md:21`): "The `.venv` that `bin/test` builds names no path of the clone it was built in: `grep -rIl` for the clone's path under it prints nothing." Found: the claim stands on a blind command. In a Claude Code shell, `grep` is a shell function that calls ugrep with `--ignore-files`, and `bin/test` writes a `.gitignore` holding `*` into `.venv` (G13). A recursive grep through that function therefore reads no file under `.venv`: in this round's shell, `grep -rl -F <worktree> <worktree>/.venv | wc -l` printed 0, while `find <worktree>/.venv -type f -exec grep -l -F <worktree> {} + | wc -l` printed 160 (the `.pyc` files among them). The `.pth` check in `trail/phases/phase-1.md:21` has the same blindness. A party that checks the third condition of the rule's second bullet with `grep -r` over the directory meets it too, so the rule's one guard on what the directory names is unread where the directory ignores itself.

The fix changes H1, the handover the round holds the build to, so it goes through a fold of the frame first (`skills/implement/fold-and-reframe.md`); a fix pass that rewrites the contract alone leaves a handover mismatch. The block below states the choice for the framer.

```text
The choice H1 has to make: what the party does with a dependency directory
that names its own absolute path in the worktree, as every Python virtual
environment does in its console scripts and activate scripts.

(i) Treat it as the third condition does a path outside the directory and
install in the clone. This keeps S7 in every repository and removes the copy
for every Python repository, this one included, which undoes the work.

(ii) Keep the copy and bound how the copy is used: the run reaches the copy
only through its interpreter called by path or through the repository's
runner, never through a script or an activate file of the copy, and an
install into the copy names the copy's interpreter (as `uv pip install
--python <clone>/<directory>/bin/python` or `<clone>/<directory>/bin/python
-m pip install` do). Where the runner sources activate or calls a script of
the directory, the party installs in the clone. This is Python's layout and
not a rule for every directory, so the text has to say which directories it
names.

(iii) Rewrite the worktree's path in the copy's text files. Not reached by
any probe of this round.

Whichever is taken, the check of what the directory names needs a form that
reads ignored files, such as
`find <clone>/<directory> -type f -exec grep -l -F <worktree> {} +`, since a
recursive grep through a Claude Code shell reads none of a directory that
ignores itself. S7, G4, `## Rule changes`' `to` text and the changelog
fragment's account follow the choice.
```

### 2. Two command forms of rule 22 are wrapped across a line break inside their backticks

```iadd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:305-306`, `skills/agent-contract/SKILL.md:310-311`
evidence: executed a listing of the inline code spans that cross a line break, outside fenced blocks, over `git show 23ece0501:skills/agent-contract/SKILL.md` and `git show ddd6fd72c:skills/agent-contract/SKILL.md` (none at the base, two at the target); read `tests/text/test_the_agent_contract_holds_the_universal_rules.py:28-35`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py:90-105`
```

Why it matters: the docstring of `tests/text/test_the_agent_contract_holds_the_universal_rules.py` gives the reason rule 22's forms are pinned: "a reader depends on their characters", and an agent copies them into a shell. At the base, no inline code span of the contract outside a fenced block crossed a line break. At the target, two do, and one of them is the pinned diff form:

- lines 305-306 hold `` `git -C <worktree> status --porcelain `` then `` --ignored` ``;
- lines 310-311 hold `` `git -C <worktree> diff --quiet <commit> `` then `` HEAD -- <manifests>` ``.

A copy of line 310 as it stands runs `git -C <worktree> diff --quiet <commit>`, which compares the commit with the worktree's files over every path. It exits non-zero wherever any file differs, as at an inspector's base, so the party installs where the manifests are equal, which is the cost the work removes. The next line, `HEAD -- <manifests>`, then runs as a command of its own. The `FACTS` case passes because it matches across the line break, so it does not hold the characters on one line. The placement of the forms was left to the build (`frame/plan.md:29`), and this is judged as the code's quality.

Finding 1's fix rewrites the same two bullets; whichever text it lands on keeps each form whole on one line. Against the text at the target:

```markdown
- Where the worktree holds the dependencies the run needs in directories git
  ignores there, copy each such directory into the clone with
  `cp -R <worktree>/<directory> <clone>/<directory>`, and install nothing.
  `<clone>` is the clone's absolute path and `<directory>` the directory's
  path from the worktree's top.
  `git -C <worktree> status --porcelain --ignored` lists the ignored
  directories, and which of them hold dependencies is your judgment.
- Install in the clone in place of the copy, from the files the commit holds
  and as the repository's runner does, where any of these holds: the
  worktree holds no such directory;
  `git -C <worktree> diff --quiet <commit> HEAD -- <manifests>` exits
  non-zero, `<manifests>` being the files the dependencies are installed
  from, such as a requirements file or a lockfile; a file in the directory
  names a path of the worktree outside the directory, as an editable
  install's `.pth` file does, so the run would import the worktree's code
  and not the commit's; or the copy exits non-zero.
```

### 3. The rule change's `to` text says a clone installs "only where" three conditions hold, and the contract installs in two more cases

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/design.md:83-93`
evidence: read `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/design.md:86-90`, `skills/agent-contract/SKILL.md:308-319`; executed `git grep -n -F 'installs its own only' ddd6fd72c -- agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies docs skills agents` (one line, `frame/design.md:87`)
```

Why it matters: the settle writes the `to` text into `docs/running/the-agent-set.md`, a policy document that outranks the contract's text. The `to` says a clone "installs its own only where the files they are installed from differ at the commit, where the worktree holds none, or where the directory names the worktree's own code". Contract rule 22 also installs where the copy exits non-zero (`skills/agent-contract/SKILL.md:315-316`), and after a copy where a run fails for a reason that is not the code's (lines 317-319). After the settle the policy's "only" contradicts the contract, and a framer reading the policy first would read those two fallbacks as outside policy. The search for the phrase is a sample under contract rules 12 and 19; `changelog.md:3` states all five cases and needs no change. Finding 1's fix may change this text again.

```markdown
  to: The way in a party's own worktree keeps the dependencies installed
    there, which an added worktree lacks, and its scratch index keeps the
    worktree's own index at HEAD, so a stop halfway stages nothing for the
    next commit. A clone reaches the dependencies by a copy of each
    directory the worktree installed them in, and installs its own where
    the files they are installed from differ at the commit, where the
    worktree holds none, where the directory names the worktree's own code,
    or where the copy, or a run after it, fails for a reason that is not
    the code's. A clone that installed its own paid a build on every round
    and inspection that took one, and a run through a link to the
    worktree's directory would install into it and resolve the worktree's
    files (#1883).
```

### 4. The changelog fragment sets one module's 21 seconds against another module's run

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/changelog.md:3`
evidence: executed `git grep -n -F 'about a second' ddd6fd72c -- agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies` (one line, `changelog.md:3`); read `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/design.md:18-20`, `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/frame/plan.md:18`, `agentory/threads/1796702511-a-clone-reaches-the-worktrees-dependencies/trail/phases/phase-1.md:22`
```

Why it matters: the fragment is copied into the release notes. It says "21 seconds for one module's first run in this repository against about a second with the copy", which reads as one module measured twice. The 21 seconds is G1, `tests/lib/test_gitcmd.py` in a fresh clone. The same module with the copy is G3, `78 passed in 2.10s`, and `frame/plan.md:18` states it as "2 to 3 seconds with the copy". "About a second" is phase 1's run of another module, `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, at 0.86 seconds (`trail/phases/phase-1.md:22`). The release notes would publish a ratio nobody measured.

```markdown
- **A party that runs code in a clone of its own reaches the worktree's dependencies by a copy and installs nothing (#1883).** Contract rule 22 said a clone holds no installed dependency, so a proofer's round and an inspector's `seen red` re-run each built an environment in a clone of its own: one module's first run in a fresh clone of this repository took 21 seconds, and the same module took 2 to 3 seconds in a clone given a copy. <the rest of the entry as it stands>
```

The last sentence of the block stands for the rest of the entry, which keeps its text.

## Confirmations

What matched: H1 (a), (b), (c) and (d) of `frame/design.md:72` against `skills/agent-contract/SKILL.md:297-323`, word for word in substance: the copy form, the four conditions of the install, the rerun after an install, and the link never made with its three reasons. Read.

What matched: the `chosen` rows of `frame/plan.md` *Alternatives considered*. The copy by `cp -R` is the rule's text; the forms of H1 (a) and (b) stand in `FACTS[22]` (`tests/text/test_the_agent_contract_holds_the_universal_rules.py:101-102`); the clone of each party's own is kept, as no text that names one changed. Read.

What matched: *Scope* items 1 to 4 and `## Removes`. The sentence that a clone holds no installed dependency is gone from rule 22's body, and nothing else in `agents/`, `skills/`, `docs/running/` or `templates/` states that a party installs in its clone, other than `agents/proofer.md:206-208` and `docs/running/the-agent-set.md:108`, which `## Rule changes` reaches. Executed: `git grep -n -i -E 'venv|dependenc(y|ies)|install' HEAD -- agents/ skills/ docs/running/ templates/ ':!skills/agent-contract/SKILL.md'` filtered for clone, at-base and scratch; a sample under contract rules 12 and 19, since a sentence split over two lines escapes it.

What matched: S1 and S8. Executed in the clone: `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_every_agent_reads_the_contract.py tests/text/test_a_parallel_agent_names_its_scratch_after_the_work_item.py -q -p no:xdist`, `202 passed, 1 warning`. The warning names `skills/code-review/SKILL.md:397`, outside the range. The runner printed `bin/test: <scratch>/clone/.venv/bin/python` and no `building` line, so in this repository the copy did what S2 says. That the new cases can fail: read, as the crafter's account above.

What matched: the `## Rule changes` `from` text is `docs/running/the-agent-set.md:107-110` as it stands. Read.

What matched: `gaps.md` `## Not verified`. The row of S3 to S6 and S9 names the later act and its party as the *Verified by* cell of `frame/plan.md` *Phases* names them, so the open row is no finding. No row of an earlier `gaps.md` left, as the file is new in this range. Read.

What matched: `frame/plan.md` *Operational impact* names the one platform the copy ran on, as `CONTRIBUTING.md` *What a change to a gate must carry* asks under platform honesty; the change touches no gate under `lib/` or `.github/workflows/`, so the rest of that section asks nothing of it. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at `ddd6fd72c`; the suite is `unverified` here, and only the narrow modules above ran | the whole tree | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| S3 to S6 and S9, a party under the released plugin taking the copy or the install | `gaps.md` `## Not verified` | the first proofer or inspector of a run on the release that carries this work, as `gaps.md` names |
| The copy on Linux and Windows | `gaps.md` `## Not verified` | the orchestrator, as `gaps.md` names |

Nothing of this round is closed: the findings above are open, so the next step is a fix pass and a verifying round, and the orchestrator's runs on the real path, its broad run and the inspector's spawn come after the last round.

## Probes

| Command | Result |
|---|---|
| `sh <scratch>/test_tmp_venv_copy.sh`, run once; it made a `python3 -m venv` environment under `<scratch>/probe/wt`, copied it with `cp -R` to `<scratch>/probe/cl`, and read the round clone's copy of the worktree's `.venv` | The copy's `bin/pip` first line names `<scratch>/probe/wt/.venv/bin/python3.15`; the copy's `pip --version` printed pip "from `<scratch>/probe/wt/.venv/lib/python3.15/site-packages/pip`"; the copy's `bin/python` printed `sys.prefix` in the copy; the copy's `activate` set `VIRTUAL_ENV` to `<scratch>/probe/wt/.venv`. In the round clone, the copied `bin/pytest` opens `#!<worktree>/.venv/bin/python` and the copied `activate` sets `VIRTUAL_ENV` to `<worktree>/.venv`; `command grep -rIl -F <worktree> <worktree>/.venv` listed ten files, none outside `bin/` and `__pycache__`; no `.pth` names the worktree. One line of the probe, which tried to print the `sys.prefix` a copied script runs, failed on its own `xargs` form and settled nothing |
