# Review round 1: 1797777084-crafter-opens-its-step

```aicd
target: 7750da3b2 against 55ed64379
```

In this record, `<scratch>` is this round's scratch directory and `<clone>` is the `git clone --no-local` of the repository at `7750da3b2` inside it, with the worktree's `.venv` copied in. This is the first round of the work item, so no fact is carried from an earlier round. The issue was read with `gh issue view 2057`.

## Findings

### 1. The paragraph and the table rows the crafter's definition names by their words are held by no case, and the sentence that sends the crafter to the whole file does not reach them

```aicd
severity: should
kind: promise not shown
location: `agents/crafter.md:62-67`, `agents/crafter.md:95-98`, `agents/crafter.md:42-44`, `tests/text/test_a_moved_rule_leaves_its_definition.py:889`
evidence: executed `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist` in `<clone>`, once with the opening of `skills/implement/SKILL.md:71` reworded and once with the first cell of `skills/implement/SKILL.md:67` changed; `grep -rln 'the project kept before the plugin' tests/` in `<clone>`; `grep -n -E 'opening|first cell|the row ' agents/crafter.md`
```

Why it matters: S1 of `frame/design.md` promises that step 1 names the parts H1 gives it, and its *Verifiable how* cell names `tests/behaviour/test_a_cited_section_stands_in_its_file.py` for each name. The last correction row of `frame/plan.md` *Judgments of the run* adds to H1 a part with no heading and no lead: the paragraph of *Document layout* that opens "A `specs/` the project kept before the plugin". Step 1 names that paragraph by its opening words (`agents/crafter.md:62-64`), and step 5 names the row of the table of *Document layout* whose first cell reads `docs/` (`agents/crafter.md:95-98`). The citation check reads only a backticked path followed by a heading or a lead in italics, so it does not resolve either citation. The new case at `tests/text/test_a_moved_rule_leaves_its_definition.py:889` reads the words in `agents/crafter.md` and never in `skills/implement/SKILL.md`. Phase 2's record says of the paragraph that "the new case holds those words"; the case holds them in the definition only, and nothing holds that the skill still opens a paragraph with them.

Two breaks showed this. With the opening at `skills/implement/SKILL.md:71` reworded to "A `specs/` directory a project kept before the plugin", the three modules ran 110 cases and all passed. With the first cell of `skills/implement/SKILL.md:67` changed from `docs/` to "the policy root", the same 110 cases passed. A search of `tests/` for the paragraph's words lists only the moved-rule module, which reads the definition. The search is a probe over the modules that should catch the break, not a proof that no case anywhere does.

The fall-back does not cover these citations either. `agents/crafter.md:65-67` sends the crafter to the whole file only "where a heading or a lead ... is not found". A paragraph named by its opening and a row named by its first cell are neither, so a crafter whose copy lost the words has no instruction for that step. `changelog.md` already says the wider thing: "Where a name the definition gives is not found in the copy the crafter opens, the crafter reads the file whole."

The class was listed by taking `agents/crafter.md` apart into each citation of `skills/implement/SKILL.md` that is not a path followed by an italic heading or lead. The listing came from the `grep` on the `evidence:` line and from reading *Job* and *Order of work* whole. It has these members:

- the paragraph named by its opening at step 1 (`agents/crafter.md:62-64`);
- the `docs/` row at step 5 (`agents/crafter.md:95-98`);
- the row `user-flow.md` of the table of *3. The SDD file set* in *Job* (`agents/crafter.md:42-44`), whose first cell stands at `skills/implement/SKILL.md:540`.

The bold lead cited at step 2 as "the paragraph opening **A correction row is what the frame states.**" is also cited in italics at step 1, which the citation check resolves, so it is held.

The fix below adds one case and widens the fall-back sentence. The pinned tail "is not found in the copy you open, read that file whole" stays, so the existing case at `tests/text/test_a_moved_rule_leaves_its_definition.py:893` still holds it. Where the fix pass changes `agents/crafter.md`, the `gaps.md` row of S5 and H4 name `4b2d04f77` as the definition S5's run loads. That definition is then no longer the one the pull request merges, and the orchestrator owes a correction row before it takes the run.

```python
# tests/text/test_a_moved_rule_leaves_its_definition.py, after
# test_each_step_of_the_crafter_names_the_part_of_the_implement_skill_it_opens


def first_cells(text):
    """The first cell of each table row of TEXT, stripped."""
    return {
        line.split("|")[1].strip()
        for line in text.split("\n")
        if line.startswith("|") and not line.startswith("|---")
    }


def test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill():
    """#2057, S1 as the last correction row of `frame/plan.md` corrects H1.
    Step 1 names a paragraph of *Document layout* by its opening words, step 5
    the row of its table whose first cell reads `docs/`, and *Job* the row
    `user-flow.md` of the table of *3. The SDD file set*. The citation check
    reads a heading or a lead in italics only, so this case holds that the
    skill still opens a paragraph with those words and still holds each row."""
    text = read(IMPLEMENT)
    layout = section(text, "## Document layout")
    opening = "A `specs/` the project kept before the plugin"
    assert opening in crafter_step(1), "step 1 no longer names the paragraph"
    assert any(
        " ".join(paragraph.split()).startswith(opening)
        for paragraph in layout.split("\n\n")
    ), "no paragraph of *Document layout* opens with the words step 1 names"
    assert "`docs/`" in first_cells(layout), (
        "the table of *Document layout* holds no row whose first cell reads `docs/`"
    )
    assert "`user-flow.md`" in first_cells(section(text, "### 3. The SDD file set")), (
        "the table of *3. The SDD file set* holds no row `user-flow.md`"
    )
```

```markdown
<!-- agents/crafter.md, step 1, the sentence at lines 65-67 -->
   and the fix pass opens its own file at step 9. Where a heading, a lead,
   a paragraph's opening or a table row of `skills/implement/SKILL.md` that
   this file names is not found in the copy you open, read that file whole.
```

```aicd
verdict: fixed 40342daa4
answer: Step 1's sentence in `agents/crafter.md` now reads "Where a heading, a lead, a paragraph's opening or a table row of `skills/implement/SKILL.md` that this file names is not found in the copy you open, read that file whole", keeping the tail the earlier case pins, and step 1's case asserts the new words. The paste-ready case is applied as `test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill` in `tests/text/test_a_moved_rule_leaves_its_definition.py`, after reading it against H1 and the skill. Beyond the paste-ready it also asserts that *Job* names the row `user-flow.md` and that step 5 names the `docs/` row, so each of the three members of the round's class is held on both sides: the definition names it, and the skill holds it. Seen red: `bin/agentic red --from 7750da3b2 --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k each_step_of_the_crafter_names_the_part" agents/crafter.md` printed "agentic red: red (exit 1 with the paths as 7750da3b2 holds them, exit 0 at HEAD 40342daa4; ...)", failing on "the read of the file whole no longer reaches a paragraph's opening or a row". The new case passes against the skill as it stood, so each guard was shown red by a break of the text it reads (contract rule 15). `bin/agentic mutate skills/implement/SKILL.md` with the opening reworded, the `docs/` cell and the `user-flow.md` cell changed printed "agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.7s)". `bin/agentic mutate agents/crafter.md` with *Job*'s row citation and step 1's opening words removed printed "agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.1s)". Each mutant's file fails on its own guard's message. No mutant survived. The evidence line's `grep -n -E 'opening|first cell|the row ' agents/crafter.md` at HEAD prints step 1's opening words (line 63), the widened sentence (line 66), step 2's bold lead (line 70, which step 1's italic citation also holds), and step 5's `docs/` row (lines 96-97). Each of these is now held. Lines 86, 129, 134 and 171 name rows of `frame/plan.md` or of `gaps.md` and no part of the skill. *Job*'s `user-flow.md` row, which the grep misses across its line break, is held by the new case. The fix pass's read found the docstring of step 1's case saying each name is a heading or a lead. `a162b9ca8` rewrites it to name the new case for the parts named by their words. These stand: H1 and S3 of `frame/design.md` say "a heading or a lead" for the sentence HEAD now widens, and the paragraph of `trail/phases/phase-2.md` opening **Gap filled** quotes H1 as phase 2's commit held it, so both are for the orchestrator. The `gaps.md` S5 row and H4 name `4b2d04f77`, whose step 1 sentence is the narrower one; the orchestrator decides whether that changes the run under way.
```

### 2. The probe merges distinct plugin files under one basename where the crafter ran from a plugin directory outside its tree, which is how H4 sets up S5's run

```aicd
severity: should
kind: handover mismatch
location: `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:164-172`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:224-226`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:242`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:33-37`, `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit.md:116-120`, `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py`
evidence: executed `<clone>/.venv/bin/python -m pytest -q -s -p no:cacheprovider test_tmp_plugin_dir_reads.py` in `<scratch>`; read `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:164-172`
```

Why it matters: H2 of `frame/design.md` has the probe print "the bytes its tool results held before the first edit by file, each file marked as read whole or in part and a plugin file as the installed copy or the tree's". H4 sets up S5's run with a different layout. The crafter works in a clone under the orchestrator's scratch directory, and its plugin files come from "this work item's branch at the commit that closes phase 2, loaded as the plugin directory of the session that spawns it". So the crafter reads its plugin files from a directory that is neither the plugin cache nor a root the probe finds in the transcript. `_where` (`probe.py:164-172`) then returns `os.path.basename(path)` with "outside the tree". Every `skills/<name>/SKILL.md` the crafter reads in part therefore lands in one row `SKILL.md | in part`, and every one it reads whole lands in one row `SKILL.md | whole`.

The probe on the `evidence:` line showed it. A part of `skills/implement/SKILL.md` and a part of `skills/verify/SKILL.md` printed as one row, `` `SKILL.md` | in part | outside the tree ``, 110 bytes over 2 results. A whole read of `skills/legacy-parity/SKILL.md` printed as `` `SKILL.md` | whole | outside the tree ``. S5's *Then* asks the orchestrator to read from that output "no whole read of `skills/implement/SKILL.md` before its first edit". It also asks the orchestrator to set the bytes by file beside G16, which names `skills/implement/SKILL.md` and `skills/verify/SKILL.md` apart. Reading this output, the orchestrator cannot tell the two files apart. A whole read of any other skill's `SKILL.md`, such as the fall-back of step 5 reading `skills/verify/SKILL.md` whole, shows as a whole `SKILL.md`.

The probe already reads the plugin's directory from each preload's "Base directory for this skill:" line (`probe.py:224-226`) and prints it, but `_where` does not use it. The replaced lines decide three kinds of path: a path under the cache, which is the installed copy of the version the path names; a path under a root of the transcript, which is the tree's; and every other path, which is outside the tree and named by its basename. The fix keeps the three and checks a fourth before the roots: a path under a plugin directory a preload names, outside the cache, keeps its path from that directory and is marked as that directory's copy. Where the session ran in the plugin directory itself, such a path now reads as the plugin's copy and not as the tree's, which is what H2's mark asks of a plugin file. The fix has no operating-system precondition beyond the one `_where` already assumes: it compares the transcript's path strings as written, with `/` separators.

```python
# probe.py
PLUGIN_DIRECTORY = "the plugin directory"


def _plugin_root(base):
    """The plugin's root, as a path, that a preload's base directory stands in."""
    return re.sub(r"/skills/[^/]+/?$", "", base).rstrip("/")


def _where(path, roots, plugins):
    """`(file, where)` for a path a `Read` named. PLUGINS are the plugin roots
    outside the cache that the transcript's preloads name."""
    cached = CACHE.match(path)
    if cached:
        return cached.group(3), f"installed {cached.group(2)}"
    loaded = [plugin for plugin in plugins if path.startswith(plugin + "/")]
    if loaded:
        return path[len(max(loaded, key=len)) + 1 :], PLUGIN_DIRECTORY
    under = [root for root in roots if path.startswith(root + "/")]
    if under:
        return path[len(max(under, key=len)) + 1 :], TREE
    return os.path.basename(path), OUTSIDE


# in _read, beside `plugin = set()`:
#     plugins = set()
# where a preload's base directory is read:
#     base = line[len(BASE_DIRECTORY) :].strip()
#     plugin.add(_plugin_directory(base))
#     if not CACHE.match(base):
#         plugins.add(_plugin_root(base))
# and at the call:
#     file, where = _where(given["file_path"], roots, sorted(plugins))
```

The docstring at `probe.py:33-37` and the bullet **Which copy.** at `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit.md:116-120` each gain the sentence: "A path under a plugin directory that a preload names outside the cache is that directory's copy, named by its path from the directory." The case belongs in `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py`. Its crafter's preload names a plugin directory outside the cache and outside its `cwd`. It reads two files of that directory named `SKILL.md` under different `skills/<name>/` before an edit, and the case asserts one row for each path, marked `the plugin directory`.

```aicd
verdict: fixed 14b6e464c
answer: `probe.py#_where` gains a parameter for the plugin directories that a preload names outside the cache, which `probe.py#_read` collects from each "Base directory for this skill:" line. It also gains a branch: a path under such a directory is named by its path from the directory and marked "the plugin directory", unless a root of the transcript holds it at the same depth or deeper, in which case it stays the tree's. The fix adds a branch and replaces no way `_where` decides. The three kinds `_where` decided before are kept, each held by rows of `test_accepts_a_session_with_a_crafter`, which passes before and after: a cache path (`installed 0.64.0`), a path under a root (`the tree`), and any other path (`probe-out.txt`, `outside the tree`). The fix departs from the paste-ready in two ways. A preload whose plugin directory is the tree itself leaves the tree's files the tree's, where the paste-ready would mark them as the plugin directory's: H2 marks a plugin file as the installed copy or the tree's, and that layout's files are the tree's. And the fix writes the label and the directory's root into the existing bodies, through `probe.py#_plugin_directory`, and not as the paste-ready's new `_plugin_root` and `PLUGIN_DIRECTORY`, since a new module-level name is a unit the frame does not hold (`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold*). The docstring of `probe.py`, the bullet **Which copy.** of the experiment's document and the probe's line in `changelog.md` gain the mark. Two cases in `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py` hold the change. The first reads a part of two `SKILL.md` files of a plugin directory outside the tree, a third whole, the tree's copy, and a tree that `git -C` names inside the plugin directory; it expects one row for each path. The second holds a preload that names the tree. Seen red: `bin/agentic red --from 7750da3b2 --tests "bin/test tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py -q -p no:xdist -k plugin_directory_outside_the_tree" docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py` printed "agentic red: red (exit 1 with the paths as 7750da3b2 holds them, exit 0 at HEAD 14b6e464c; ...)". `bin/agentic mutate` of `probe.py` with six breaks printed "agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (2.3s)": the depth test made `>=`, the cache guard on a preload removed, the depth ignored, the file named by basename, `_where` called without the directories, and the directory kept unstripped. No mutant survived. On the real path the probe ran again at `14b6e464c`. Over the session the issue names and over the list of Owlery's 71 crafters, phase 1's `<the 71>`, both runs exited 0 and printed output byte for byte equal to phase 1's runs, so the experiment's figures stand. The round's probe `test_tmp_plugin_dir_reads.py`, run once from a copy pointed at HEAD, printed one row each for `skills/implement/SKILL.md`, `skills/verify/SKILL.md` and `skills/legacy-parity/SKILL.md`, each marked "the plugin directory". These stand: H2 of `frame/design.md` names the marks as the installed copy or the tree's, and `trail/phases/phase-1.md` line 19, a phase record true of its own commit, names no third mark. Both are for the orchestrator.
location: `agentory/threads/1797777084-crafter-opens-its-step/changelog.md`
```

## Confirmations

What matched: the change does what the issue asks, read at `agents/crafter.md:53-161`, `skills/implement/SKILL.md:13-17`, `skills/implement/orchestration.md:22-25` and `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit.md`. *Asked* item 1 is the experiment's reading with its probe. Item 2 is the definition naming each part of `skills/implement/SKILL.md` at the step that acts on it, with the late parts at steps 7 and 8. Items 3 and 4 are answered in points 6 and 7 of the experiment. Point 7's ground, the release table that compares preload and document bytes with two tags and that the orchestrator weighs, stands at `docs/releasing/release-checklist.md:199-215`. The issue's *Asked* item 2 also names the frame sections a phase reads; `frame/plan.md` row A3 keeps the frame read whole on the ground of G9, and the issue's first *Done when* item leaves open whether a step needs a part of the frame, so the frame's decision stands as the ground.

What matched: what worked before still works for a crafter, read by walking each part of `skills/implement/SKILL.md` outside step 1's parts against the steps. *The language the records are written in* is restated by contract rule 11. The dated *Grounding* rule of *Document layout* is restated at `skills/implement/SKILL.md:474-478`, inside step 1's range. The parts a fix pass cites stand in step 1's range or in *4.* (`skills/implement/fix-pass.md:15`, `:185`, `:203`, `:251`). The diff of `skills/implement/SKILL.md` changes only the sentence under the title, so no heading or lead moved. The graders of `evals/behaviour/crafter/` grade a build, a commit, a test, a phase record and no leftover probe, each from a part the crafter opens at its step.

What matched: the tests protect the italic citations the diff adds. A renamed lead at `skills/implement/SKILL.md:588` failed `test_every_cited_section_stands_in_its_file` and its archive twin in `<clone>` (`## Probes`, row 1). The citations named by their words are finding 1.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the crafter cases of `evals/behaviour/crafter/` still pass under the cut. A run spawns agents, which a round does not do, and `frame/design.md` G19 says no edit owes one | `evals/behaviour/crafter/` | the orchestrator |
| Whether the owner meant `skills/implement/SKILL.md` itself to be split into files | `frame/questions.md` Q1 | a person, Q1 |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist` in `<clone>`, with the lead at `skills/implement/SKILL.md:588` edited to "A phase's records land on the branch in one commit", then restored | exit 1: `test_every_cited_section_stands_in_its_file` and `test_every_cited_section_stands_in_what_the_archive_holds` failed, naming `agents/crafter.md:153`; 106 passed |
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist` in `<clone>`, with the opening at `skills/implement/SKILL.md:71` edited to "A `specs/` directory a project kept before the plugin", then restored | exit 0: 110 passed, none failed |
| The same command in `<clone>`, with the first cell of `skills/implement/SKILL.md:67` edited from `docs/` to "the policy root", then restored | exit 0: 110 passed, none failed |
| `grep -rln 'the project kept before the plugin' tests/` in `<clone>` | listed `tests/text/test_a_moved_rule_leaves_its_definition.py` alone |
| `<clone>/.venv/bin/python -m pytest -q -s -p no:cacheprovider test_tmp_plugin_dir_reads.py` in `<scratch>`, run once. It builds one crafter transcript whose `cwd` is a tree, whose preload names a plugin directory outside that tree and outside the cache, and whose reads before its first edit are a part of that directory's `skills/implement/SKILL.md`, a part of its `skills/verify/SKILL.md` and the whole of its `skills/legacy-parity/SKILL.md` | the probe printed `` \| 110 \| 90.2% \| 2 \| `SKILL.md` \| in part \| outside the tree \| `` and `` \| 7 \| 5.7% \| 1 \| `SKILL.md` \| whole \| outside the tree \| `` with exit 0 of `probe.main`; the case's own assertion failed on a share figure the probe file guessed wrong, not on the reading |
