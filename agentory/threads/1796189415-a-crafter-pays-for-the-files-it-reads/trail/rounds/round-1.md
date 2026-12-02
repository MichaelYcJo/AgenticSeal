# Review round 1: 1796189415-a-crafter-pays-for-the-files-it-reads

```iadd
target: db92edd47 against release/next
```

The round reviewed the branch against its merge base with the release branch, `01b688029`, in a `git clone --no-local` under the round's scratch directory, at `db92edd47`. The range holds no merge. The work item's `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and the five phase records were read whole at the target. This is the first round, so no earlier round's coordinate or verdict was carried. Carried from the phase records as claims and not re-run: the move check's lines of phases 2 and 3, their mutation tables, the seen-red claims of each phase, and phase 3's two preflight runs of rows A5 and A7. The move itself was re-established by two probes that take both files apart by their syntax trees, which reach the parts the builders did not read whole: the printed bodies of phase 2's five modules, the moved test hunks, and phase 3's whole-file hunks and the lines it removed from `broad_gate.py`.

## Findings

### 1. The `context` line prints `inf` as the first call's context, and `--json` writes `Infinity`

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/session_cost.py:1387-1396`, `skills/verify/scripts/session_cost.py:2189-2198`, `tests/skills/test_session_cost.py:2528-2566`
evidence: executed `bin/test tests/skills/test_tmp_probes.py -q -s -p no:xdist -p no:cacheprovider` (probe `test_tmp_an_overflowing_first_call_prints_inf_as_its_context`); read `skills/verify/scripts/session_cost.py:784-822`, `skills/verify/scripts/session_cost.py:1387-1446`, `skills/verify/scripts/session_cost.py:2189-2214`
```

Why it matters: the third *Done when* line of #1751 asks that a reader cannot take a number of the line for something it is not, and the module states its own rule for this case. `token_thirds` charges 0 for a mean it cannot compute, "never carried out as an infinity, which a reader would take for a measurement" (`skills/verify/scripts/session_cost.py:1411-1413`). `count` lets each finite field through, and two finite counts can sum past the float range, which `token_thirds`' docstring names (`skills/verify/scripts/session_cost.py:1401-1403`). `context_ends`, added by phase 1 and fed the sum of three fields by phase 5, hands that sum to the report and to `--json` with no finiteness test and no `round`. The probe fed the transcript of the existing case `test_a_charged_third_is_not_a_baseline_the_context_line_multiplies` (a first call of `TOP_FLOAT` input and `TOP_FLOAT` cache read) to `agentic cost`. The plain report printed `context            first call inf, last call 10 (input + cache write + cache read tokens)`. `--json` printed `"first_call_context": Infinity`, which a strict JSON reader refuses. That existing case asserts only that no mean and no growth sentence print, so it stays green over the `inf`. A float count that is finite prints with a decimal too, such as `21,280.0`, where the means are rounded.

The fix charges a non-finite end 0 and rounds a finite one, as `token_thirds` does for a mean, and the line prints where both ends are above 0. A non-finite end always falls in the third whose mean is charged 0, so the mean line is already silent then and no mean line stands without the line above it. The same qualifier reaches three other statements that the line prints for every transcript with a counted call: the comment over the line (`skills/verify/scripts/session_cost.py:2189-2192`), the last sentence of the third bullet of `changelog.md` *Changed*, and the third bullet of `frame/plan.md` *Operational impact*. The search `git grep -n -F 'every transcript with a counted call'` printed the last two, and the comment holds the same fact in the words "The two calls print for every transcript with a counted call". The search is a sample of the fact's statements, by contract rule 12. The int-conversion census of `tests/skills/test_session_cost.py` reads each conversion for a finiteness test on the same operand in the enclosing conditional, which the conditional expression below holds; the fix pass runs that case.

```python
def context_ends(turns):
    """The context of the first and of the last counted call, in file order.

    A counted call is one `token_thirds` counts: a turn whose context is
    positive, for the reason that function's filter gives. The count is the
    one `token_thirds` averages, so the two calls and the three means are
    numbers of one kind. Two counts `count` accepted as finite can sum to one
    that is not, and an end that is not finite is charged 0, as
    `token_thirds` charges a mean it cannot compute, never carried out as an
    infinity. A transcript with no counted call gives `[0, 0]`, and the
    report prints no line where either end is 0."""
    inputs = [t[1] for t in turns if t[1] > 0]
    if not inputs:
        return [0, 0]
    return [round(end) if math.isfinite(end) else 0 for end in (inputs[0], inputs[-1])]
```

```python
    # Each number of the line stands beside a label that says what it is: the
    # first and the last counted call's context, and a mean over a third of the
    # calls. The two calls print for every transcript with a counted call whose
    # two ends are finite, where the old line printed only past the threshold
    # below.
    if data["first_call_context"] > 0 and data["last_call_context"] > 0:
```

In `test_a_charged_third_is_not_a_baseline_the_context_line_multiplies`, inside the loop after the two existing asserts on `proc.stdout` and after `growth` is read:

```python
            assert "inf" not in proc.stdout, f"{name}: {proc.stdout}"
            assert "first call" not in proc.stdout, f"{name}: {proc.stdout}"
            data = json.loads(machine.stdout)
            end = "first_call_context" if odd_index == 0 else "last_call_context"
            assert data[end] == 0, f"{name}: {data[end]}"
```

```iadd
verdict: fixed eb90eea56
location: `skills/verify/scripts/session_cost.py`, `tests/skills/test_session_cost.py`, `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/frame/design.md`, `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/frame/plan.md`, `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/changelog.md`
answer: built *Scope* item 1's end, H3 and rows A2 and A3 as the fold `b126532e2` states them, whose frame part is the fold's. `context_ends` charges an end that is not finite 0, rounds a finite one, and the line prints where both ends are above 0, at `eb90eea56`. The fix is the paste-ready one with one addition read from the unit: `math.isfinite` raises `OverflowError` on an integer no float holds, which `count` accepts and `HUGE_INT` is, so the conversion sits in a `try` that catches `OverflowError` and `ValueError` and charges 0, and the existing `input-huge-int` shape of the finiteness case holds that path. The comment over the line and the last sentence of the third bullet of `changelog.md` state the qualifier (the two statements the framer named as the pass's), and `frame/plan.md` *Operational impact* states it from the fold. The search `git grep -n -F 'every transcript with a counted call'` prints no line now. Seen red: `test_a_charged_third_is_not_a_baseline_the_context_line_multiplies` with the four asserts added failed against `session_cost.py` at `db92edd47` on its first new assert (executed); `test_a_finite_end_that_is_a_float_prints_as_a_whole_number` is new, and passes before the change only through a code path no float count reaches in the old tests, so its red is the mutant that takes `round` out. `agentic mutate` over `session_cost.py`, 4 pairs: `round` taken out, `except` narrowed to `ValueError`, the first-call conjunct taken out of the line's guard were red; one SURVIVED, `math.isfinite(end)` replaced by `True`. It is equivalent: the only non-finite value a count above zero takes is an infinity, `round` raises `OverflowError` on it and the `except` charges 0, so a caller and a reader observe the same line and the same JSON; the `isfinite` stays because the unit's census reads it and the module states the guard in the words `token_thirds` uses. The census case of `tests/skills/test_session_cost.py` passes.
```

### 2. A branch that changes only a gate part prints no `gate` row, though the tree's parts ran

```iadd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/gate_copy.py:98-137`, `tests/skills/test_gate_copy.py:65`
evidence: executed `bin/test tests/skills/test_tmp_probes.py -q -s -p no:xdist -p no:cacheprovider -k part` (probe `test_tmp_a_branch_that_changed_only_a_part_prints_no_gate_row`); read `skills/verify/scripts/gate_copy.py:98-137`, `docs/running/the-broad-gate.md:88-106`, `skills/verify/scripts/broad_gate.py:530-537`
```

Why it matters: `docs/running/the-broad-gate.md:101-106` says the panel's `gate` row reads `tree <version>` "wherever the copy that ran is not byte for byte the copy invoked", and prints nowhere else "because over a tree whose gate the branch did not change it says nothing a reader acts on". Before the split the gate was one file, so a branch that changed any of its code changed the file `gate_copy` compares. After the split the copy that ran is the root and nine parts, and `gate_copy` still compares the root alone (`skills/verify/scripts/gate_copy.py:130-136`), as H6 fixed it reading `RUNNING` where it read `__file__`. The probe made an installed copy and a tree copy whose `broad_gate.py` agree byte for byte and whose `gate_report.py` differ. `gate_copy` answered `None`, so the panel says nothing. With the root changed as well it answered `tree 0.47.1`. Most of the gate's code now stands in the parts, so a later branch that changes a gate function, such as the phase the row this work added to `agentory/follow-up.md` waits for, runs the tree's parts and prints no row once the installed plugin carries the split. The docstring's named bound covers "a sibling arm (`chain_check.py`, say)", and nothing names the gate's own parts. *Scope*'s Out list excludes a change to what the gate prints, and this is one. No case of `tests/skills/test_gate_copy.py` compares two copies whose parts differ, so the move check and the mutation table could not see it.

The replaced comparison handles four inputs, and the fix keeps each: no `installed` path prints the row; a running copy outside the gated root gives no row; equal bytes give no row; and an installed copy that cannot be read counts as different, so the row prints. The fix widens the equal-bytes arm to the root and each `gate_*.py` beside it, read from the two copies' directories, and a part present in one copy and not the other counts as different. Precondition at the OS boundary: `os.listdir` and `open` on the two script directories, where an error of either reads as different, as the old `except OSError` did. `git grep -n -F 'compares one file'` printed the docstring line alone, and the policy sentence holds as it stands once the code compares the whole copy.

```python
def gate_files(script):
    """The base names of the gate's own files in the directory of `script`:
    the root and each `gate_*.py` part, sorted. The copy that runs is these
    files, so a branch that changed a part changed the copy. Raises
    `OSError` where the directory cannot be listed."""
    root = os.path.basename(script)
    return sorted(
        name
        for name in os.listdir(os.path.dirname(script))
        if name == root or (name.startswith("gate_") and name.endswith(".py"))
    )
```

In `gate_copy`, the bound's first sentence and the comparison:

```python
    **Two bounds, named rather than claimed.** It compares the gate's own
    files, the root and each `gate_*.py` part beside it (`gate_files`), so a
    tree that changed a sibling arm (`chain_check.py`, say) and none of them
    prints no row although the arms it runs are the tree's; and an installed
    copy that cannot be read counts as different, so the row prints.
```

```python
    if installed:
        try:
            names = gate_files(running)
            if names == gate_files(installed) and all(
                _same_bytes(
                    os.path.join(os.path.dirname(running), name),
                    os.path.join(os.path.dirname(installed), name),
                )
                for name in names
            ):
                return None
        except OSError:
            pass
    return copy_origin(root, plugin, running)
```

```python
def _same_bytes(mine, theirs):
    """Whether the two files hold the same bytes. Raises `OSError` where
    either cannot be read, which `gate_copy` reads as different."""
    with open(mine, "rb") as a, open(theirs, "rb") as b:
        return a.read() == b.read()
```

A case for `Test_gate_copy` in `tests/skills/test_gate_copy.py`, over two copies under `tmp_path` whose roots agree and whose `gate_report.py` differ, asserts the row is `copy_origin`'s, and a second asserts no row where every gate file agrees.

```iadd
verdict: fixed eb90eea56
location: `skills/verify/scripts/gate_copy.py`, `tests/skills/test_gate_copy.py`, `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/frame/design.md`, `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/frame/plan.md`, `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/changelog.md`
answer: built *Scope* item 8, D16, H6 and row A10 of the fold `b126532e2`, whose frame part is the fold's. `gate_files` lists the root and each `gate_*.py` part of one copy, `_same_bytes` compares two files, and `gate_copy` compares the two copies over the list, at `eb90eea56`. The replaced comparison handled four kinds of input and the fix keeps each: no `installed` path prints the row, held by `Test_gate_copy::test_accepts_a_tree_copy_whose_bytes_differ_from_the_invoked` (passes before the change); a running copy outside the gated root gives no row, held by `test_refuses_a_copy_outside_the_root_or_one_equal_to_the_invoked`; equal bytes give no row, held by the same case and by `test_refuses_two_copies_whose_every_gate_file_agrees`; an installed copy that cannot be read counts as different, held by `test_accepts_an_installed_copy_that_cannot_be_read_as_different`, whose red was shown by `agentic mutate` with `except OSError` changed to `except KeyError`. The kept items' cases were green before the change; the one new difference, a part that differs or stands in one copy alone, is `test_accepts_a_tree_whose_roots_agree_and_one_part_differs`, seen red with `gate_copy.py` stashed to `db92edd47` (1 failed, 13 passed, executed). `agentic mutate` over `gate_copy.py`, 4 pairs, `-x`: the `except` narrowed, the part filter widened to every `.py`, the equality of the two lists taken out, the root's own name taken out of the filter, 4 red, 0 SURVIVED. D16 leaves the decision to the docstring: it names the bound, so the docstring says the sibling arms and the recorder's directory are not compared, and that a file named `gate_<x>.py` that is no part of the gate counts as one. The search `git grep -n -F 'compares one file'` printed no line after the fix. The real path of rows A5 and A7 was run again over the changed path: the installed plugin's `agentic gate --preflight --base release/next` and the tree's `bin/agentic gate --preflight --base release/next` both named the copy that ran as `tree` on stderr, printed one stdout after the kept-output paths were taken out, and no output said a module could not be read (executed, outputs under the pass's scratch directory); both exit 1, as the cell of phase 3 says the chain arm does before the rounds. The suite is `unverified`, the orchestrator's (`gaps.md` *Not verified*).
```

### 3. Three test docstrings still name the old home of moved units and their cases

```iadd
severity: should
kind: promise not shown
location: `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py:13-18`, `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py:30`, `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py:3-6`, `tests/github/test_release_mark.py:504-507`
evidence: executed `git grep -n 'broad_gate' -- ':!agentory/threads' ':!skills/verify/scripts/gate_*' ':!tests/skills/test_broad_gate.py' ':!tests/skills/test_gate_*'`, `git grep -n -F 'reader and counter' -- tests .github skills docs`, and a scan of each tracked file for a line naming `broad_gate` within one line of a name the nine parts bind; read the three files at those lines
```

Why it matters: *Scope* item 5 has each place that cites a moved unit re-pointed in the commit that moves it, and contract rule 19 has a change remove every sentence that stood on the old fact. Phase 2's record says `git grep -w` over the names of H2's groups printed no other place, and phase 3's that a search for `broad_gate(\.py)?[#.](<the moved names>)` printed none. Both are searches for a spelling, and three docstrings state the old home in prose:

- `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py:15-18` says the resolver, the line it prints and the panel row the ref is printed on are `tests/skills/test_broad_gate.py`'s. Their cases stand in `tests/skills/test_gate_base.py` (`Test_resolve_base`, `Test_moved_line`) and `tests/skills/test_gate_report.py` (`Test_panel`). Phase 2 edited the line above them in the same paragraph. The `No TARGET` comment at line 30 names `broad_gate.py` alone, where the file's cases now read `gate_base.py`'s docstring and constants too.
- `tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py:3-6` says the gate's cases are `tests/skills/test_broad_gate.py`. They now stand in ten files.
- `tests/github/test_release_mark.py:505` says the counts are the ones "the broad gate's own reader and counter give". Phase 3 found `release_mark.py` reads the reader alone and corrected that fact in `.github/scripts/release_mark.py:32` and its `recorder` docstring, and left this statement of it.

A crafter that edits one of these files opens the file a docstring names and does not find the cases there. The scan is a sample by contract rule 12: it reaches a sentence that names `broad_gate`, and not one that names the old home in other words.

```python
# tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py, lines 13-18 of the module docstring
"""...
What stays here are the cases that read a shipped document: the workflow's
spellings held against the gate's, the documents and the base module's docstring
that say which base the gate asks about, and this file's own reader of the
workflow driven over the shapes a base is spelled in. The resolver and the
line it prints are `tests/skills/test_gate_base.py`'s, the panel row the ref
is printed on is `tests/skills/test_gate_report.py`'s, and the consumers the
root hands the commit to are `tests/skills/test_broad_gate.py`'s.
"""
```

```python
# the same file, line 30
# No TARGET: its cases hold the base the broad gate reads across broad_gate.py, gate_base.py, .github/workflows/hygiene.yml and the policy document that states it.
```

```python
# tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py, lines 3-6
"""...
Issue #30. The stamp's own cases, `skills/verify/scripts/stamp.py` one
class per function, are `tests/skills/test_stamp.py`, and the gate's, the
root `skills/verify/scripts/broad_gate.py` and each `gate_*.py` part beside
it, are the test file of each module under `tests/skills/`, since #942 and
#1751.
"""
```

```python
# tests/github/test_release_mark.py, the docstring of Test_suite_counts::test_accepts_the_record_and_reads_it_through_the_gates_reader
        """S9 and S12 of 1791384158. `(passed, skipped)` are the counts the
        broad gate's own reader (`gate_record.py#read_record`) gives over the
        sessions carrying the key, summed; xfails and xpasses are counted and
        neither passed nor skipped, as on pytest's line."""
```

```iadd
verdict: fixed eb90eea56
answer: the three docstrings and the `No TARGET` comment of line 30 name the files that hold the cases now, as the paste-ready fix has them, with one change: the first docstring keeps its sentence that the consumers the root hands the commit to are `tests/skills/test_broad_gate.py`'s, which `Test_main` holds. The fourth statement, in `tests/github/test_release_mark.py`, names `gate_record.py#read_record` for the reader and no counter. The search `git grep -n -F 'reader and counter' -- tests .github skills docs` prints nothing now. The search `git grep -n 'broad_gate' -- ':!agentory/threads' ':!skills/verify/scripts/gate_*' ':!tests/skills/test_broad_gate.py' ':!tests/skills/test_gate_*'` still prints each place that names the root: the `check:` lines of `docs/` that cite `tests/skills/test_broad_gate.py` for the root's own cases, `chain_check.py#broad_gate`, the loaders and paths of `agentic.py`, `settle.py`, the censuses and the tests that load the root by path, and prose of tests that says the root prints a word or refuses a form, which the root still does by handing the run to the parts. The pass read the prose lines among them (`tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py` lines 77, 218, 219, 275 and 472) and each names the gate command, not a moved unit's home. That list is a sample by contract rule 12, a search for a spelling, and a sentence that names the old home in other words is the part it did not reach.
```

### 4. *Operational impact* does not answer what the contribution guide asks of a change to a gate

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/frame/plan.md:82-90`
evidence: executed `git grep -n -i 'prompt budget\|failure direction' -- agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads`, which printed nothing; read `CONTRIBUTING.md` *What a change to a gate must carry*, `.github/PULL_REQUEST_TEMPLATE.md`, `templates/records/sdd-plan.md` *Operational impact*
```

Why it matters: this work changes the code of `agentic gate`, which decides whether the orchestrator's run goes ahead, and the pull request template sends a change to a gate to `CONTRIBUTING.md` *What a change to a gate must carry*. That section asks the body for a stated failure direction, a prompt budget, the platforms not tested and what the gate reads. For a work item it places them in `frame/plan.md` *Operational impact*, which `agentic pr-body` copies into the body. It also says the prompt budget and what a change removes are answered in the body or not answered. The section says the gate prints, refuses and writes what it did, which implies the direction, and states no prompt budget, no platform and nothing of what the gate reads. The person who merges reads the body for these answers, and finds the prompt budget unanswered. `## Removes` answers what the change removes, and `gaps.md` names the Windows cases, so the fix states the rest and cites `gaps.md` for the platform. Where finding 2 is fixed, the `gate` row prints in a state where it printed nothing, and the direction bullet says so.

```markdown
- What `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to `agentic gate`. Failure direction: the move makes the gate block no more and allow no more, since each exit, each refusal and each line it writes to `trail/gate.md` is the one it gave before for the same tree. Prompt budget: none; the work puts no question to a person. Platforms not tested: the `cmd.exe` half of two moved cases of `tests/skills/test_gate_check.py`, which only a Windows shell runs, is the `windows-latest` job's (`gaps.md` *Not verified*). What the gate reads: the forms it read before, the `Broad gate` key, the recorder's record and `trail/gate.md`, read by the same units in their new modules.
```

```iadd
verdict: fixed b126532e2
location: `agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads/frame/plan.md`
answer: answered by the framer's fold `b126532e2`, which wrote the four answers of `CONTRIBUTING.md` *What a change to a gate must carry* into *Operational impact*, with the row of `gate` that prints in one more state (row A10). The fix pass builds that state at `eb90eea56` and made no edit to `frame/plan.md` for this finding. The search of its `evidence:` line, `git grep -n -i 'prompt budget\|failure direction' -- agentory/threads/1796189415-a-crafter-pays-for-the-files-it-reads`, prints the bullets of `frame/plan.md` *Operational impact* now, where it printed nothing.
```

## Confirmations

What matched: each of the 131 names `skills/verify/scripts/broad_gate.py` binds at module scope at `01b688029` is bound at the target in the module H2 places it in, and the root keeps the names H2 gives it (executed, the probe `test_tmp_move.py`, with a second listing of each module's bindings against H2's row). 121 of the units are equal to the base's after the module qualification the move added is taken out and whitespace is folded. The other ten differ in these ways only: `RUNNING` where the root read `__file__`, in `shipped_gate`, `copy_origin`, `gate_copy`, `running_line` and `redirect_line` (H6, D13); the two citations of rule 3 in `recording_env` and `compare_at_base` re-pointed to *What the gate reads when a test fails*; `gate_file._left_out` and `gate_file.LEFT_OUT` read by `grew_lines` (D14); and the line breaks `ruff format` made of longer qualified names in `once_rows` and `gate`. No unit changed a condition, a value or a call.

What matched: each of the 198 cases and helpers of `tests/skills/test_broad_gate.py` at `01b688029` stands at the target under the same class and name in the test file of its unit's module, or in the root's file, and 187 are equal to the base's after the qualification is taken out (executed, the probe `test_tmp_cases.py`). The other eleven differ only by a qualified name, a rewrap, the `noqa: F811` on `a_recorded_run`, `a_counted_record` built through `a_record`, `missing_row_text` loading `gate_key.py`, and the loop over `PARTS` in `Test_main::test_refuses_a_copy_without_the_git_helper_in_a_sentence`. No old case was cut, as phases 2 and 3 claimed. The cases added beyond the moved ones are the thirteen of phase 2, the six of phase 3 and A6's case, each in the file of the module it watches, which `CONTRIBUTING.md` *The test layout* asks for a mutant the new file lets survive and the old files kill.

What matched: each sentence of the old module docstring stands in the docstring of the module whose subject it states, or in the root's shorter account, and the one sentence in neither, "No line pytest printed decides a word, and no file is appended to any run", stands as the comment at `skills/verify/scripts/gate_record.py:32-33` (executed, a sentence-by-sentence comparison of the old docstring with the ten new ones). Each comment sentence of the old file stands in a module, apart from one, below.

What matched: the 37 sentences of rule 3's old *Why* cell each stand, whitespace folded, in `templates/setup/config.md` *What the gate reads when a test fails* at line 398, the heading H4 gives, and the row keeps the rule and a two-sentence cell that cites the section (executed, a comparison of the cell at `01b688029` with the section at the target).

What matched: the lead of `skills/implement/SKILL.md:290-291` is H5's word for word, its example holds two `--replace` pairs and `-x`, `agents/crafter.md` step 6 cites `*Mutation-test every unit that adds behaviour*`, and `skills/verify/agentic-mutate.md:11-15` asks a call for one break or the batch (read). The labels of the `context` line and its words for the three parts are H3's, and `load` sums `CONTEXT_FIELDS` (read, `skills/verify/scripts/session_cost.py:1049-1054` and `skills/verify/scripts/session_cost.py:2193-2214`). `.github/scripts/release_mark.py` loads `gate_record.py` for `read_record` (A9, read).

What matched: the narrow run over the root's and the nine parts' test files, `tests/skills/test_session_cost.py`, `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` and `tests/github/test_release_mark.py` passed, 626 passed and 1 skipped (executed).

One comment did not move: the head of the old file said `lib/config.py` is loaded through `lib/sibling.py` because "it is the one reader of `agentory/config.json`, and a second reader would answer a different question about the same file". `CONFIG_READER` now stands bare at `skills/verify/scripts/gate_key.py:31`. Only a later editor of the module reads the comment, so no finding is opened on it. `HERE` is bound twice, at `skills/verify/scripts/broad_gate.py:109` and `skills/verify/scripts/gate_pieces.py:17`, and both resolve to the same directory, as phase 3's record states.

Of the orchestrator's doubt on the trailers: the commits of phases 3 and 4, `e34b6bb2` to `37e54ad8`, carry no `IADD-Routing:` trailer, and neither do the framer's commits `10ca2280`, `745462fa`, `a911e938`, `a075b24c`, `153ca181`, `ffc55db1` and `ca952907` (executed, `git log --format='%h %s%n%(trailers:only)' 01b688029..HEAD`). `skills/commit-pr-convention/SKILL.md` asks the trailer of every session's commit where the root is shared. The one check that reads it, `skills/code-review/scripts/chain_check.py#routing_trailers`, judges only a trailer that is present, and `docs/checks/the-routing-check.md` *At the pull request* states that a commit that dropped it is not judged. So no check refuses these commits. What the gap costs is the routing check's reading of them, and whether to rewrite the commits or to tell the spawns again is the orchestrator's. A commit message is no file a finding can be located in.

Of the doubt on the `context` line: past finding 1, each of its four numbers stands beside a label true of it, and the means are of the same count as the two calls. Where the line prints `last call`, the number is the last message that carries a tool call, the count G14's figures took.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the repository-wide lint and the typecheck at the target (contract rule 2); the round ran the narrow set above alone | the tree at `db92edd47` | the orchestrator, by its broad run after the rounds |
| The `cmd.exe` half of `Test_run::test_refuses_the_row_only_under_cmd_exe_and_runs_it_on_the_real_platform` and `Test_run::test_a_switch_against_a_program_runs_on_the_real_platform` | `tests/skills/test_gate_check.py` | the `windows-latest` job of `.github/workflows/test.yml`, read by the orchestrator at `agentic pr-wait` |
| The mutation tables of phases 2 and 3, carried and not re-run; the probes above show the move with no changed condition, so no mutant of a moved unit is owed a new verdict | `trail/phases/phase-2.md`, `trail/phases/phase-3.md` | the inspector, where it weighs the move's record |
| The heads of `gate_base.py`, `gate_check.py`, `gate_record.py`, `gate_compare.py`, `gate_file.py` and `gate_report.py` above their first unit: read through the binding probe and the comment comparison, not line by line | `skills/verify/scripts/` | the orchestrator, should the inspector ask for a line-by-line read |
| The D8 reading of phase 4's transcript, 58,667 and 232,818, which this round did not open | `frame/plan.md` *Judgments of the run* | the orchestrator, who took it |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_move.py 01b688029 HEAD`, run from the clone | 131 old units; 121 equal after qualification; 10 differ as *Confirmations* states; none unbound at HEAD; `HERE` bound in the root and in `gate_pieces.py` |
| `python3 test_tmp_cases.py 01b688029`, run from the clone | 198 old cases and helpers; 187 equal; 11 differ as *Confirmations* states; none missing at HEAD |
| `bin/test tests/skills/test_tmp_probes.py -q -s -p no:xdist -p no:cacheprovider` | the overflow probe passed and printed `first call inf, last call 10 (input + cache write + cache read tokens)` and `"first_call_context": Infinity`, which a strict JSON reader refused; the gate-row probe failed in its own setup (a `str` path joined with `/`) before it measured anything |
| `bin/test tests/skills/test_tmp_probes.py -q -s -p no:xdist -p no:cacheprovider -k part`, after the setup was corrected | `gate_copy` answered `None` for two copies whose roots agree and whose `gate_report.py` differ, and `tree 0.47.1` with the roots differing too |
| `bin/test` over the ten gate test files, `tests/skills/test_session_cost.py`, `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` and `tests/github/test_release_mark.py`, `-q` | 626 passed, 1 skipped |
