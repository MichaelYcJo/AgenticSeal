# Review round 1: 1797893129-the-parity-set-goes

```aicd
target: ccadbbd97 against d5a1c291f
```

This is the first round, so no fact is carried from an earlier one. `<clone>` below is a `git clone --no-local` of the branch at ccadbbd97 in this round's scratch directory, with its own virtual environment that `bin/test` built there.

Three things were read and are not findings. `skills/verify/SKILL.md:62` still gives "the original has no such branch" as an example of an absence claim. It reads as a claim about the code before a change and sends no reader to the removed set, so it stands. `skills/implement/bootstrap.md:199` opens "Nothing else is asked." directly under step 2, because the blank line the removed step 3 left behind went with it. Markdown now renders that paragraph inside step 2. The meaning holds, and one blank line before it restores the paragraph. `docs/running/the-routing-declaration.md` *The review arm* names one arm with nothing to set it beside, but its lead defines the term, so it stands.

## Findings

### 1. Two removed cases took with them assertions of facts the change keeps, and no case holds either fact now

```aicd
severity: should
kind: unforeseen defect
location: `tests/text/test_the_record_is_written_in_words.py`, `tests/behaviour/test_first_setup_asks_once.py`, `docs/forms/the-round-record.md:76-81`, `skills/implement/bootstrap.md:14-19`
evidence: executed `bin/test tests/text/test_tmp_fix_pass_two_lines.py tests/skills/test_close_blocks.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/skills/test_chain_check.py -q` in `<clone>` with the two closes of `docs/forms/the-round-record.md:76-79` swapped, and `bin/test` over the eleven modules that read `skills/implement/bootstrap.md` with its `agentory/README.md` bullet respelt (rows of `## Probes`)
```

Why it matters: each removed case held a fact that has nothing to do with the parity set, and that fact still stands in the tree. The class was listed by taking every case and helper the diff removes, from `git diff d5a1c291f ccadbbd97 -- tests`, and reading each assertion for a fact other than the set's. Two such assertions came out of that list.

- `tests/text/test_the_record_is_written_in_words.py` lost `test_a_repair_with_no_commit_closes_deferred_where_it_was_made`, a case marked `fix-pass-two-lines` for `docs/forms/the-round-record.md:82`. It held which close each repair takes: a repair made outside the tree closes `deferred <where it was repaired>`, and a correction to a record closes `fixed <commit>` (`docs/forms/the-round-record.md:76-81`). `frame/design.md` `## Removes` names only `PARITY_REVIEW`, `PARITY_WORDS` and `test_the_parity_verdicts_are_four_words` in that file. `trail/phases/phase-2.md` *Edits the frame did not name* claims a list of the edits beyond the frame, and this removal is not in it. With the two closes swapped in the paragraph, the suite's cases that read the form, `tests/skills/test_close_blocks.py` and the marked case of `tests/skills/test_chain_check.py` among them, all passed. The removed case, run as a probe, failed. `tests/text/test_a_moved_rule_leaves_its_definition.py` holds only that each value's words stand somewhere in the form.
- `tests/behaviour/test_chain_hooks_hardening.py#test_parity_declaration_is_bootstrappable_not_hand_written` also asserted that `skills/implement/bootstrap.md` *Orchestrator: Bootstrap* names `agentory/README.md`, the file whose first line is the marker every gate reads. The frame's row *The setup's cases* removes the case whole, and phase 2's record says no case holds the assertion now. With the bullet at `skills/implement/bootstrap.md:14` respelt to drop the path, the eleven modules that read the bootstrap passed.

`skills/verify/SKILL.md` *The narrow command still has to be able to fail*, row *A seam the change touches*, gives this outcome: where a break of a behaviour a removed case held fails no case, the assertion that held it stays. Both fixes below were run as probes at ccadbbd97: each passed at the target and failed on its break.

```python
# tests/text/test_the_record_is_written_in_words.py: the imports become
import glob
import os
import re

import pytest
from conftest import ROOT, read, section


# ...and the case and its helper return, as d5a1c291f holds them, at the end of the module:
def sentences(lines):
    """The sentences of LINES, folded onto one line and cut after each `.`."""
    text = " ".join(" ".join(lines).split())
    return re.split(r"(?<=\.)\s+(?=[A-Z`*])", text)


@pytest.mark.rule("fix-pass-two-lines")
def test_a_repair_with_no_commit_closes_deferred_where_it_was_made():
    rel = "docs/forms/the-round-record.md"
    lines = section(read(rel), "## The round record").split("\n")
    opener = "**The fix pass appends one close block per finding"
    start = next(i for i, line in enumerate(lines) if line.startswith(opener))
    end = next(i for i in range(start, len(lines)) if lines[i].startswith("check: "))
    paragraph = sentences(lines[start:end])

    # The sentence the verdict below is read in, so it cannot pass on a
    # paragraph that names no such repair.
    outside = [s for s in paragraph if "outside the tree" in s]
    assert outside, (
        f"{rel} *The round record*: the fix-pass paragraph names no repair "
        "outside the tree"
    )
    for s in outside:
        # The close block's `verdict:` value `deferred <where it was
        # repaired>`, whose `deferred` word `lib/fields.py` reads.
        assert "`deferred <where it was repaired>`" in s, (
            f"a repair outside the tree closes `deferred <where it was repaired>`: {s}"
        )

    # The sentence the verdict below is read in, as above.
    corrections = [s for s in paragraph if "correction to a record" in s]
    assert corrections, (
        f"{rel} *The round record*: the fix-pass paragraph names no record correction"
    )
    for s in corrections:
        # The close block's `verdict:` value `fixed <commit>`, which
        # `lib/fields.py` reads.
        assert "`fixed <commit>`" in s, (
            f"a repair a commit made closes `fixed <commit>`: {s}"
        )


# tests/behaviour/test_first_setup_asks_once.py, beside the other cases on the bootstrap:
def test_the_bootstrap_writes_the_roots_readme_from_its_template():
    """The bootstrap creates the root's README from the template whose first
    line is the marker the gates read, copied as it stands."""
    boot = flattened(bootstrap())
    # The path of the root's README, which the orchestrator writes there.
    assert "- `agentory/README.md`, which says what the root holds" in boot, boot
    # The template the orchestrator copies it from.
    assert (
        "so the file is copied from `templates/setup/agentory-README.md` as it stands"
        in boot
    ), boot
```

```aicd
verdict: fixed a8bd2fca6
answer: the case of rule `fix-pass-two-lines` returns to `tests/text/test_the_record_is_written_in_words.py`, and the bootstrap's README assertion stands in `tests/behaviour/test_first_setup_asks_once.py#test_the_bootstrap_writes_the_roots_readme_from_its_template`, both as the round's paste-ready text; the design's row names the new home
location: `tests/text/test_the_record_is_written_in_words.py`
```

### 2. A case on the crafter's step 7 is renamed for step 6, while the crafter's steps did not move

```aicd
severity: should
kind: promise not shown
location: `tests/text/test_a_moved_rule_leaves_its_definition.py:734-746`
evidence: read `tests/text/test_a_moved_rule_leaves_its_definition.py:734-746`, `agents/crafter.md:104-109`; executed `git grep -n -E "step 7|step_7" -- . ':!agentory/threads'` at ccadbbd97
```

Why it matters: `frame/design.md` *Scope* binds every item to the owner's rule that the change leaves no two sentences of the tree saying different things. Phase 2 renamed `test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator` to `test_step_6_writes_the_order_citation_into_the_row_it_hands_the_orchestrator`. The case reads `crafter_step(7)`, labels its failure `"step 7"`, and its docstring opens "Step 7 had the crafter write the row". The crafter's *Order of work* lost one sentence in step 2 and kept its ten steps, so `agents/crafter.md:109` is still step 7. The name now says step 6 while the case and the definition say step 7. *Scope* item 14 re-points citations of the proofer's steps alone. The build's renumbering reached a crafter case as well, and this is the one such hit the diff holds.

```python
def test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator():
```

```aicd
verdict: fixed a8bd2fca6
answer: the case keeps its name `test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator`, as the crafter's step it reads
```

## Confirmations

What matched: the change does what #2076 *Asked* 1 asks, as the owner's answer of 2026-12-22 on the issue settles it. `agents/tracer.md`, `skills/legacy-parity/SKILL.md`, `skills/parity-setup/SKILL.md`, `templates/setup/parity.json`, `lib/gate.py` and the parity arm of `skills/code-review/scripts/chain_check.py` are gone (`git diff --stat d5a1c291f ccadbbd97`). The review document stands at `docs/running/the-routing-declaration.md` with no parity arm. Phase 2's content search of `frame/plan.md` *Phases*, run again at ccadbbd97, prints the lines of `frame/keep-2.txt` and no other, and its path search prints nothing. `changelog.md` says what a repository that declared `agentory/parity.json` meets.

What matched: what worked before still works. `chain_check.py#_checked` (`skills/code-review/scripts/chain_check.py:2176-2320`) still reads the diff's paths for the routing arm, still exits 2 where the diff cannot be listed, and calls every arm it called before except the parity arm's. `lib/fields.py` reads a round block as `target:` alone and a verdict block as `target:`, `confirms:` and `Verdict:`, as H3 gives. No module imports a removed name: `git grep -n -w 'ORIGINAL\|ORIGINAL_SPEC\|BASELINE\|PARITY\|parity_file' -- '*.py'` prints only `mutation_check.py`'s own names. Every citation of a proofer step names its new number. The search for "step N" within a sentence of "proofer" printed `agents/proofer.md:43` and `:158` at step 5, and `skills/code-review/file-length.md:3`, the cases of `tests/skills/test_chain_check.py`, `tests/text/test_review_axes.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py` and the docstrings of `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py` at step 6. No citation of an old step 5, 6 or 7 of the proofer stands.

## Nits

| What differs | Location |
|---|---|
| The row *The setup's cases* removes `test_parity_declaration_is_bootstrappable_not_hand_written` whole, and its last cell gives no home to that case's assertion that the bootstrap names `agentory/README.md`, which is no fact of the set (finding 1) | `agentory/threads/1797893129-the-parity-set-goes/frame/design.md` *Removes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the tree the build left, which `gaps.md` labels for the broad run | `agentory/threads/1797893129-the-parity-set-goes/gaps.md` *Not verified* | the orchestrator, at the broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_the_frame_is_cut_by_reader.py tests/skills/test_chain_check.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py tests/text/test_review_axes.py tests/text/test_the_record_is_written_in_words.py tests/skills/test_close_blocks.py -q` in `<clone>`, the two closes of `docs/forms/the-round-record.md:76-79` swapped by an `Edit` and restored after | 475 passed: no case of the modules that read the form failed on the break |
| `bin/test tests/text/test_tmp_fix_pass_two_lines.py -q -p no:xdist` in `<clone>`, the probe holding the case 466caff8e removed | at ccadbbd97, 1 passed |
| `bin/test tests/text/test_tmp_fix_pass_two_lines.py tests/skills/test_close_blocks.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/skills/test_chain_check.py -q` in `<clone>`, the two closes swapped again | 1 failed, 410 passed: the probe alone failed |
| The same four modules with only `deferred <where it was repaired>` replaced by `fixed <commit>` at `docs/forms/the-round-record.md:79` | 2 failed: the probe and `test_a_moved_rule_leaves_its_definition.py::test_the_fix_pass_follows_its_own_file_and_the_form_states_the_close_block`, which holds that the words stand and not which close they name |
| `bin/test` over the eleven modules that name the bootstrap (`git grep -l 'bootstrap' -- tests` and `tests/behaviour/test_chain_hooks_hardening.py`) in `<clone>`, the bullet at `skills/implement/bootstrap.md:14` respelt as "The root's README" and restored after | 333 passed: no case failed on the break |
| `bin/test tests/behaviour/test_tmp_bootstrap_readme.py -q -p no:xdist` in `<clone>`, the probe holding finding 1's second case, at ccadbbd97 and then with the same respelling | 1 passed at the target, 1 failed on the break |
| Phase 2's two searches of `frame/plan.md` *Phases* in `<clone>` at ccadbbd97, the round's two probe files left out of the pathspec | the content search's output equals `frame/keep-2.txt`, and the path search printed nothing |
