# Phase 1: 1796312028-the-core-cap-holds-at-real-plugin-roots

## What this phase found

- **The case passes at the new length** (executed). `uv run --no-project tests/run_tests.py tests/lib/test_core.py -q` at `ee466fdac` exited 0 (S1).
- **Seen red** (executed, S2). With `ROOT_ROOM` at 200 and 362 characters appended to `skills/core/SKILL.md` in the working tree, `uv run --no-project tests/run_tests.py tests/lib/test_core.py -q -k test_the_trees_core_stays_under_the_harness_cap` exited 1 on `AssertionError: the hook's whole output is 10,012 characters at a plugin root of 200 characters (lib/core.py#ROOT_ROOM), against a cap of 10,000 (lib/core.py#CAP)`. With the same core and `ROOT_ROOM` set back to 100, the same command exited 0, so the old length let that core through. The core and the constant were restored before the commit.
- **The other statements of the length** (executed at `ee466fdac`). `git grep -n -e "ROOT_ROOM" -e "root of 100" -e "100 characters" -- ':!agentory/threads'` printed `CONTRIBUTING.md` line 542, which names the constant and no value, and the constant's own lines in `lib/core.py` and `tests/lib/test_core.py`, so no other text states the old value. The search is a sample: a text that states the length in other words is not reached by it.
