# Phase 1: 1796268559-the-checks-clone-the-release-that-composed-the-records

## What this phase found

**The frame held.** Each coordinate of `frame/design.md` *Grounding* that the build leaned on opened as stated at `706ea07e9`: the run block's kind in `lib/fields.py`, the writer in `skills/verify/scripts/gate_file.py`, the call in `skills/verify/scripts/broad_gate.py`, the place test in `skills/verify/scripts/gate_copy.py` and the manifest reader of `lib/core.py`. No `chosen` row or handover of phase 1 needed a change: H1 is built as stated (the shape is `lib/fields.py#RELEASE`, the writer puts the line last, the reader takes it at any place in the block), and rows A1, A6 and A8 are built as stated.

**Units the frame did not name, taken by the build.** `gate_copy.release(root, plugin, running)` is the one place that answers whether a run names a release: it returns None where the running copy lies under the gated root (row S2), and a manifest version only where it reads whole as `lib/fields.py#PLUGIN`'s shape (row S3), through that key's own `shape`, so the gate and the reader hold one spelling. `write_gate_file` takes `plugin=None` and compares the last block's `plugin:` line with it in the same test that compares the run (row S4). `pr_body.py#release_note(texts, manifest)` composes the line of row S6 and `RELEASE_DIFFERS` is its sentence. All four are names the frame leaves to the build.

**Choices where the frame is silent.**

- Row S6 says the line comes with the write form and not with `--check`. The build prints it after the body is written and the `wrote:` line is out, and not before, so a refused run, which writes no body, prints none: a line about a body that was not composed would name a release for nothing. It is on stderr, as the row says, with the prefix `agentic pr-body:` every other note of the command carries.
- `release_note` returns nothing where the record is absent, where the reader refuses a line of it, where it holds no run block, or where the manifest names no version. The first two are the section's own refusal in the same run, and a line on top of that would say a second thing about one record. `Test_release_note` pins each.
- The comment above `lib/fields.py`'s run block names `skills/code-review/scripts/checks_release.py`, which phase 2 adds. It states the reader the line is written for, as the header comment of a field does, and the path stands until phase 2 builds it.

**Cases that changed, because the gate now writes the line.** Three cases of `tests/skills/test_broad_gate.py` held that the block the gate wrote ended at its `run:` line: `test_accepts_a_green_tree_and_runs_every_check_in_order`, `test_accepts_a_file_that_fails_in_one_run_of_two` and `test_accepts_a_passing_run_below_a_failed_runs_lines`. Each runs the copy of this tree against a scratch repository, so the copy stands outside the gated root and names its manifest's release, and each now holds the block to `run:` then `plugin: <the manifest's version>`. That is the row S1 case through the gate whole, and the new `test_refuses_to_name_a_release_for_the_trees_own_copy` is row S2 through it, with the running copy set under the gated checkout.

**Seen red.**

- `tests/lib/test_fields.py`: the 13 new cases of `plugin:` failed against the tree before the key, `AttributeError` on `fields.PLUGIN`. The shape and the count are then pinned by `agentic mutate` below, which is the red of the guard each names.
- `tests/skills/test_gate_file.py`: the three new cases failed before `write_gate_file` took `plugin` (`TypeError`, an unexpected keyword).
- `tests/skills/test_gate_copy.py::Test_release`: the four cases failed before `release` existed.
- `tests/skills/test_pr_body.py::Test_main::test_says_a_release_other_than_the_one_the_record_names[another release]` failed against the tree before the print: stderr was empty where the line was owed. The two other parametrizations and `test_says_no_release_under_check` pass against the old code, which prints nothing; their red is the mutation below.

**Mutation, `agentic mutate`, each batch at the commit that held the code, all mutants red after the cases below were added.**

- `lib/fields.py`: the number shape turned to `[0-9]+`, the key's count turned to any number, the third number made optional: three mutants, three red.
- `skills/verify/scripts/gate_copy.py`: the place test replaced by `pass`, the shape test taken out: two mutants, two red, and the first one red through `test_broad_gate.py -k trees_own` as well.
- `skills/verify/scripts/gate_file.py`: the comparison of the last block's `plugin:` line taken out, the pair not appended: two mutants, two red.
- `skills/verify/scripts/broad_gate.py`: `plugin=gate_copy.release(root)` turned to `plugin=None`: one mutant, red in `test_accepts_a_green_tree_and_runs_every_check_in_order`.
- `skills/code-review/scripts/pr_body.py`, four mutants of `release_note` and the print: the equality test taken out, the absent-record guard taken out, the print removed, the refusal guard taken out. A first batch left the absent-record guard and the refusal guard alive, since `main` refuses such a record before it reaches `release_note`; `Test_release_note` then pinned both, and the second batch was red on both.

**The run on the real path, executed.** A scratch repository on `base` and `feat/x`, a records root with a `Broad gate` key whose command is `python3 -c pass`, and a `routing.md` answering `Review` with `straight to the PR` (the chain arm of the gate refuses a `through the review chain` declaration with no round). From this tree: `bin/agentic gate --base base --root <scratch>/repo --record <scratch>/repo/agentory/threads/1799000001-an-item` exited 0 and wrote a `trail/gate.md` that ends with the block `run: 7aac37c against 6cbfac5` and `plugin: 0.49.0`, the version this tree's `.claude-plugin/plugin.json` names. The same command run again appended no block (`grep -c "plugin:"` printed 1), which is row S4's first arm on the real path. This run gates the scratch repository and is not this repository's broad run. A first attempt with `through the review chain` exited 1 on the chain arm and wrote nothing, the refusal the scratch repository's routing earned.

**Not run here.** The suite as a whole, `uvx ruff check .` over the repository and `uvx ruff format --check .` over it are the orchestrator's (contract rule 2). `bin/test tests/e2e -q` was run and passed (7 cases) on this machine, with no change to its files.
