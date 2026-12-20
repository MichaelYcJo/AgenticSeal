# Review round 2: 1797777084-crafter-opens-its-step

```aicd
target: 35b80089b, fixes 7750da3b2..35b80089b
```

In this record, `<root>` is the repository's root, `<scratch>` is this round's scratch directory, and `<clone>` is the `git clone --no-local` of the repository at `35b80089b` inside it, with the worktree's `.venv` copied in. The issue was read with `gh issue view 2057`. This round reviews the fix diff, `7750da3b2..35b80089b`: `40342daa4` and `a162b9ca8` for round-1#1, `14b6e464c` for round-1#2, and `35b80089b`, which adds round 1's record with its closes and two correction rows to `frame/plan.md` *Judgments of the run*.

Carried from round 1 as coordinates, not verdicts: where `probe.py#_where` and the reading of a preload's base directory stand, and where the paragraph and the two rows that `agents/crafter.md` names by their words stand in `skills/implement/SKILL.md` (`:67`, `:71`, `:540`). The fix pass's mutation runs and its re-run of the probe over the issue's session and Owlery's 71 crafters are read as claims. This round did not run them again. It re-ran round 1's two breaks for round-1#1 and wrote round-1#2's probe again from its `## Probes` row.

## Findings

### 1. A preload of a skill under `.claude/skills/`, the project's or the user's, now makes the tree's files under `.claude/` print as the plugin directory's

```aicd
severity: should
kind: handover mismatch
location: `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:236-239`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:167-179`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:38-40`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit.md:116-122`, `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py`
evidence: executed `<clone>/.venv/bin/python -m pytest -q -s -p no:cacheprovider test_tmp_round2_probe.py` in `<scratch>`, case 2; read `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:185-190`
regression: round-1#2
recurs: round-1#2
```

Why it matters: the unit is `probe.py#_read`, where it collects the plugin directories from each preload's base directory (lines 236-239), with the branch `14b6e464c` added to `probe.py#_where` (lines 176-179). H2, as its correction row of 2026-12-21 corrects it, marks a path under a plugin directory that a preload names outside the cache as the plugin directory's, and a path a tree of the transcript holds as the tree's. The fix took every base directory outside the cache as a plugin directory, through `probe.py#_plugin_directory`, a phase 1 helper written for the `Skills loaded from:` line that strips `/skills/<name>` from any base. The defect came from reusing that helper as the test of what a plugin directory is. Claude Code also prints "Base directory for this skill:" for a skill of the project, under `<repo>/.claude/skills/<name>/`, and for a skill of the user, under `~/.claude/skills/<name>/`. For such a base the helper returns the `.claude` directory. That directory is deeper than the tree's root, so the new branch wins.

Case 2 of the round's probe showed it. A crafter whose `cwd` is the tree has a preload from the plugin cache and a preload of the tree's `.claude/skills/deploy`. It reads that skill's `SKILL.md`, the tree's `.claude/settings.json` and the tree's `lib/a.py` before its first edit. The probe printed `` `skills/deploy/SKILL.md` | whole | the plugin directory `` and `` `settings.json` | whole | the plugin directory ``. Before `14b6e464c`, `_where` printed both as the tree's, by their paths from the tree. The third read, `lib/a.py`, still printed as the tree's. The reader of H2, the orchestrator at S5's run or a session that measures a later release, is then told that a file of the tree is a plugin file, under a path that no longer names `.claude/`. The fix pass's claim that its re-run over the issue's session and Owlery's 71 crafters printed byte for byte what phase 1 printed means those transcripts hold no such read. The defect stands for a crafter that invokes a skill of the project or the user and then reads under `.claude/`.

The fix replaces no way `_where` decides. It narrows what enters `plugins`: a base under `.claude/skills/` names no plugin directory. The `Skills loaded from:` line keeps printing each base as it does now. Precondition: Claude Code keeps a project's skills under `.claude/skills/<name>/` and a user's under `~/.claude/skills/<name>/`, and the transcript writes paths with `/` separators, as `_where` already assumes. The statements the fix reaches are those `git grep -n -F "a preload names" -- . ':!agentory/threads/*/trail/rounds/*'` printed at the target: the module docstring at `probe.py:38-40`, the docstring of `_where` at `probe.py:168-171`, the bullet **Which copy.** of the experiment's document, and the `changelog.md` line, which stays true as written. The search is a sample of the wordings. The H2 correction row of `frame/plan.md` *Judgments of the run* is the orchestrator's to correct, and the fix pass owes it a note.

```python
# probe.py, in _read, where a preload's base directory is read (lines 236-239)
                    base = line[len(BASE_DIRECTORY) :].strip()
                    plugin.add(_plugin_directory(base))
                    # A skill of the project or of the user stands under
                    # `.claude/skills/<name>/` and names no plugin directory.
                    if not CACHE.match(base) and "/.claude/skills/" not in base:
                        plugins.add(_plugin_directory(base).rstrip("/"))
```

```markdown
<!-- probe.py:38-40, the module docstring, and the docstring of _where at
     probe.py:168-171, each after the sentence on a plugin directory; and
     the bullet **Which copy.** at the experiment's document :116-122,
     before "Every other path is outside the tree." -->
A preload of a skill under `.claude/skills/`, the project's or the user's,
names no plugin directory.
```

```python
# tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py,
# beside SELF_LOADED

# A crafter whose preloads name the plugin's cache and a skill of its own
# tree under `.claude/skills/`, which is no plugin directory.
PROJECT_SKILL = [
    _user(
        "Base directory for this skill: "
        "/h/.claude/plugins/cache/agenticseal/agentic/0.64.0/skills/core",
        isMeta=True,
    ),
    _user("Base directory for this skill: /w/.claude/skills/deploy", isMeta=True),
    _turn(
        "k1",
        _usage(1, 1, 1),
        _call("y1", "Read", file_path="/w/.claude/skills/deploy/SKILL.md"),
    ),
    _results(("y1", "k" * 4)),
]


# in class Test_main, after test_a_plugin_directory_that_is_the_tree_stays_the_tree
    def test_a_skill_of_the_project_names_no_plugin_directory(self, tmp_path, capsys):
        """round-2#1 of #2057: a preload of a skill under the tree's
        `.claude/skills/` made the tree's files under `.claude/` print as the
        plugin directory's. Such a skill names no plugin directory, so its
        file stays the tree's, by its path from the tree."""
        path = str(tmp_path / "agent-k1.jsonl")
        _write(path, PROJECT_SKILL, "crafter")
        code, out = _main(capsys, [path])
        assert code == 0
        assert (
            "| 4 | 100.0% | 1 | `.claude/skills/deploy/SKILL.md` | whole | the tree |"
            in _rows(out)
        )
```

```aicd
verdict: fixed e739d5acd
answer: Applied the paste-ready condition in `probe.py#_read` after reading it against H2 as its correction rows correct it: a base under `/.claude/skills/` adds no plugin directory, and the `Skills loaded from:` line prints each base as before. The sentence "A preload of a skill under `.claude/skills/`, the project's or the user's, names no plugin directory." now stands in the module docstring, in the docstring of `probe.py#_where`, and in the bullet **Which copy.** of the experiment's document. The new case `test_a_skill_of_the_project_or_the_user_names_no_plugin_directory` widens the paste-ready one with a user's skill and reads before an edit. Those reads are the project's skill (expected `.claude/skills/deploy/SKILL.md` and the tree), the tree's `.claude/settings.json` (expected `.claude/settings.json` and the tree), the user's skill (expected `SKILL.md`, outside the tree) and the tree's `lib/a.py`, and the case asserts no "the plugin directory". Seen red: `bin/agentic red --from 403d7a5d6 --tests "bin/test tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py -q -p no:xdist -k skill_of_the_project_or_the_user" docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py` printed "agentic red: red (exit 1 with the paths as 403d7a5d6 holds them, exit 0 at HEAD 94ce08b10; ...)". The class the `recurs:` line owes was read from the unit's code at HEAD and ran in one `bin/agentic mutate` call of nine breaks, which printed "agentic mutate: 9 mutants, 8 red, 1 SURVIVED, 0 with no verdict (4.6s)". It holds each path into and out of the unit. Into `plugins`, the input is an open set of bases, decided by one rule: a base under the cache or under `.claude/skills/` names no plugin directory, and any other base names the directory above its `skills/<name>`. A `.claude/skills/` base is held by the new case, whose break of the guard goes red. Any other base is held by `test_a_plugin_directory_outside_the_tree_keeps_each_file_apart`. A cache base is held by `test_accepts_a_session_with_a_crafter`. Its guard's removal is the mutant that survived, and that mutant is equivalent: a cache base's plugin root is a directory under `plugins/cache/<marketplace>/<plugin>/<version>`, every path under it matches `CACHE` in `_where`'s first branch, and that branch returns before `plugins` is read, so no input changes what the probe prints. Out of `_where`: a cache path prints as installed, held by `test_accepts_a_session_with_a_crafter`, whose cache-branch break went red. A path under a plugin directory deeper than every root prints as the plugin directory's, held by `test_a_plugin_directory_outside_the_tree_keeps_each_file_apart`. Its breaks went red: the file named by basename, `_where` called without the directories, the depth ignored (red on `lib/q.py`), and the depth test made `>=`, which `test_a_plugin_directory_that_is_the_tree_stays_the_tree` turns red. A path a root holds at the same depth or deeper prints as the tree's, held by those two cases. A path under a root with no plugin directory prints as the tree's, held by `test_accepts_a_session_with_a_crafter`, whose root-branch break went red. Any other path prints by its basename outside the tree, held by the `probe-out.txt` row of the same case and by the user's skill in the new case; the break that prints the whole path went red. On the real path, the probe at `94ce08b10` read the session the issue names and the list of Owlery's 71 crafters. Both exited 0 and printed output byte for byte equal to phase 1's runs. The `git grep -n -F "a preload names"` of the finding, run again at HEAD, prints `changelog.md:4` and `probe.py:18`. Each stays true as written, since a skill under `.claude/skills/` is no plugin directory. It also prints `probe.py:39` and the experiment's document at line 120, each followed by the new sentence. The H2 correction row of `frame/plan.md` *Judgments of the run* does not name the `.claude/skills/` rule, and that row is the orchestrator's.
```

### 2. The S5 row of `gaps.md` and the first `## Removes` row point at "the last correction row", which since `35b80089b` is the row on the probe's marks

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797777084-crafter-opens-its-step/gaps.md:8`, `agentory/threads/1797777084-crafter-opens-its-step/frame/design.md:109`
evidence: executed `git grep -n -o -F "the last correction row" -- agentory/threads/1797777084-crafter-opens-its-step ':!agentory/threads/1797777084-crafter-opens-its-step/trail/rounds'` in `<clone>`; read `agentory/threads/1797777084-crafter-opens-its-step/frame/plan.md:61-71`
```

Why it matters: both records name a correction row by its place in the table, and the table has grown under them. `35b80089b` appended the rows for round-1#1 and round-1#2, so the last row of `frame/plan.md` *Judgments of the run* is now the one that adds the plugin directory's mark to H2.

- The S5 row of `gaps.md` has the orchestrator set S5's reading "beside G16 as the last correction row of `frame/plan.md` *Judgments of the run* states". The row it meant, written at phase 2's close, is the one that corrects G2, G4, G16 and S5. That row has the comparison take the probe's reading on both sides, 283,801 bytes before the first edit and not G16's 283,747 characters. The row went stale at `7750da3b2`, round 1's target, and round 1 did not name it. The orchestrator closes this row on S5's run, the run already under way. Acting on it, it opens a row that says nothing of G16 and is left with G16's figures, which count characters.
- The first row of `## Removes` says where the removed sentence lands: "with the parts the last correction row of `frame/plan.md` *Judgments of the run* adds at steps 1, 2 and 5". The row it meant, written in the same commit `7750da3b2`, corrects H1 and this `## Removes` row. `agentic pr-body` copies `## Removes` into the pull request body. A reader who follows the cell to the last row finds the probe's marks and no part at any step, so the cell's account of where the sentence lands cannot be checked from the row it names.

The command on the `evidence:` line also prints `trail/phases/phase-2.md:9`. That is a phase record, true of its own commit, which no later step acts on, so the fix owes it nothing. The search reads one wording and is a sample: a reference to a row by its place in other words stands beyond it. The fix names each row by the statements it corrects, which no later row changes.

```markdown
<!-- gaps.md:8, the S5 row, the end of its first cell -->
... and set beside G16 as the correction row of `frame/plan.md` *Judgments of
the run* that corrects G2, G4, G16 and S5 states. The run spawns an agent, ...

<!-- frame/design.md:109, the first row of ## Removes, its third cell -->
The parts H1 names at steps 1, 5, 7 and 8, with the parts the correction row
of `frame/plan.md` *Judgments of the run* that corrects H1 and this
`## Removes` row adds at steps 1, 2 and 5. This frame read no record ...
```

```aicd
verdict: fixed 94ce08b10
answer: The finding has two parts. The `frame/design.md:109` part is the orchestrator's. It was rewritten in place in `403d7a5d6`, with its correction row in `frame/plan.md` *Judgments of the run*, the row that corrects the `## Removes` row whose first cell opens "The sentence of step 1 that opens". The `gaps.md:8` part is this pass's, applied as the paste-ready text: the S5 row now sets the reading beside G16 "as the correction row of `frame/plan.md` *Judgments of the run* that corrects G2, G4, G16 and S5 states". The pass made no change to the row's commit `4b2d04f77` or to H4. The same class stood in the docstring of `test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill`, found by `git grep -n 'last correction row' -- . ':!agentory'`. It now names its row by what that row corrects: "the correction row of `frame/plan.md` that corrects H1 and the `## Removes` row whose first cell opens "The sentence of step 1 that opens"". `3682729d6` rewrapped that docstring. Two correction rows correct H1, so the docstring names both statements the row corrects. The evidence command, run again at HEAD as `git grep -n "last correction row" -- . ':!agentory/threads/*/trail/rounds/*'`, prints `frame/plan.md:72`, the orchestrator's correction row, which quotes the old cell, and `trail/phases/phase-2.md:9`, a phase record true of its own commit, which stays as the finding says. The search reads one wording and is a sample: a reference to a row by its place in other words stands beyond it.
location: `agentory/threads/1797777084-crafter-opens-its-step/frame/plan.md`, `tests/text/test_a_moved_rule_leaves_its_definition.py`
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: step 1's sentence at `agents/crafter.md:65-67` now sends the crafter to the whole file where a heading, a lead, a paragraph's opening or a table row it names is not found, and `test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill` at `tests/text/test_a_moved_rule_leaves_its_definition.py:924` holds each of the three parts on both sides. Round 1's two breaks, run again in `<clone>`, now fail that case on its own messages: the reworded opening at `skills/implement/SKILL.md:71` on "no paragraph of *Document layout* opens with the words step 1 names", and the changed first cell at `:67` on "the table of *Document layout* holds no row whose first cell reads `docs/`" (`## Probes`, rows 1 and 2). The fix widens a sentence and adds a case. It replaces no mechanism and fixes no race, its mutation runs report no survivor, and the finding holds no `recurs:` line, so no list `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* names is owed beyond the class round 1 listed, which the `answer:` covers member by member (executed and read).

```aicd
confirms: round-1#2
```
What holds: under H4's layout, each file of a plugin directory outside the tree and the cache prints by its path from that directory. Round 1's probe, written again from its `## Probes` row and run against `<clone>`, printed one row each for `skills/implement/SKILL.md` and `skills/verify/SKILL.md` read in part and `skills/legacy-parity/SKILL.md` read whole, each marked "the plugin directory" (`## Probes`, row 3). The fix adds a branch to `_where` and keeps the three kinds it decided before. Finding 1 above is a regression in the unit this fix added, for a base directory that is no plugin's (executed).

What matched: the fix diff keeps what the issue asks. Its first *Done when* item is met at `agents/crafter.md:53-67`, where the definition names what each step opens and the fall-back now reaches each kind of name the definition gives. The probe of *Asked* item 1 still reads by file, at `probe.py:167-183` (read).

What matched: what worked before still works across the fix diff. A path under the cache, a path under a root of the transcript and any other path are still decided as before, and the diff leaves `test_accepts_a_session_with_a_crafter` as it was. A preload naming the tree itself leaves the tree's files the tree's, which `test_a_plugin_directory_that_is_the_tree_stays_the_tree` holds. Case 2 of the round's probe printed the tree's `lib/a.py` as the tree's (executed and read).

What matched: the tests protect the fix diff's seams. The seam between the definition's named parts and the skill's text fails the new case at each break round 1 ran. The seam between `_read` and `_where` is held by the fix pass's mutants that call `_where` without the directories and drop the cache guard, read as a claim, and settled by reading: the two new cases assert rows marked "the plugin directory", which neither mutant can print. The one path no case holds, a base that is no plugin's, is finding 1 (executed and read).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether S5's run under way, which loads the tree at `4b2d04f77`, from before `40342daa4` widened step 1's sentence, still reads the definition the pull request merges. The spawn prompt leaves this to the orchestrator's row after the run | `agentory/threads/1797777084-crafter-opens-its-step/gaps.md:8`, `frame/design.md` H4 | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at `35b80089b`, labelled `unverified`: contract rule 2 gives the broad run to the orchestrator, and the round ran only the modules on the `evidence:` lines and `## Probes` | the tree at `35b80089b` | the orchestrator's broad run |
| Whether the crafter cases of `evals/behaviour/crafter/` still pass under the cut. A run spawns agents, which a round does not do, and `frame/design.md` G19 says no edit owes one | `evals/behaviour/crafter/` | the orchestrator |
| Whether the owner meant `skills/implement/SKILL.md` itself to be split into files | `frame/questions.md` Q1 | a person, Q1 |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist` in `<clone>`, with the opening at `skills/implement/SKILL.md:71` edited to "A `specs/` directory a project kept before the plugin", then restored | exit 1: `test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill` failed on "no paragraph of *Document layout* opens with the words step 1 names"; 110 passed |
| The same command in `<clone>`, with the first cell of `skills/implement/SKILL.md:67` edited from `docs/` to "the policy root", then restored | exit 1: the same case failed on "the table of *Document layout* holds no row whose first cell reads `docs/`"; 110 passed |
| `<clone>/.venv/bin/python -m pytest -q -s -p no:cacheprovider test_tmp_round2_probe.py` in `<scratch>`, run once. Case 1 is round 1's probe written again: a crafter whose preload names a plugin directory outside its tree and the cache reads a part of that directory's `skills/implement/SKILL.md` and `skills/verify/SKILL.md` and the whole of its `skills/legacy-parity/SKILL.md`. Case 2: a crafter with a preload from the cache and one of its tree's `.claude/skills/deploy` reads that skill's `SKILL.md`, the tree's `.claude/settings.json` and `lib/a.py` | exit 0, both cases printing. Case 1: `` \| 100 \| 82.0% \| 1 \| `skills/implement/SKILL.md` \| in part \| the plugin directory \| ``, `` \| 10 \| 8.2% \| 1 \| `skills/verify/SKILL.md` \| in part \| the plugin directory \| `` and `` \| 7 \| 5.7% \| 1 \| `skills/legacy-parity/SKILL.md` \| whole \| the plugin directory \| ``. Case 2: `` \| 30 \| 50.0% \| 1 \| `skills/deploy/SKILL.md` \| whole \| the plugin directory \| ``, `` \| 20 \| 33.3% \| 1 \| `settings.json` \| whole \| the plugin directory \| `` and `` \| 10 \| 16.7% \| 1 \| `lib/a.py` \| whole \| the tree \| `` |
| `uvx ruff check` and `uvx ruff format --check` over `probe.py`, `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py` in `<clone>` | each exited 0 |
| `git grep -n -o -F "the last correction row" -- agentory/threads/1797777084-crafter-opens-its-step ':!agentory/threads/1797777084-crafter-opens-its-step/trail/rounds'` in `<clone>` | printed `frame/design.md:109`, `gaps.md:8` and `trail/phases/phase-2.md:9` |
