# Phase 2: 1798200843-the-settles-dry-run-prints-what-earlier-settles-removed

## What this phase found

One statement of the frame was false, judged against `frame/design.md` H2: the R1 table marks the bullet of `skills/settle/local-mode.md` *In local mode* on the earlier settles as `stands`. It said "the section is not printed", and `--earlier-rows` prints the section's heading there, with no row. The bullet now says which run does not print it. Read by the settling session.

Gaps filled, each judged against *What stays and what moves*:

- Some details of *What the dry run shows* stand in neither column: the order and fields of a line under *The commits that add no work item*, and under *The named directories* the count of documents for each directory and the date beside each commit. They left the skill and the docstring of `settle.py` now states them. Read by the settling session, which meets them in the output itself.
- Step 5 opened "Then read *The judgments* and *The judgments earlier settles removed*, and read each kind of judgment there". The counts hold no kind, so it now reads the counts first and then reads each kind in *The judgments*. Read by the settling session.

Left to the build (further statements of R1 and R2 outside `docs/`): the searches below printed no statement of the old facts that the frame's tables do not list, apart from the one above. One docstring of `tests/skills/test_settle.py` said the dry run prints the rows where its case runs `--earlier-rows`, and it is corrected. Read by the proofer.

S11's case was seen red against the skill as phase 1 left it:

```
bin/agentic red --from bbe6a49c8 --tests "uv run --no-project tests/run_tests.py -q -p no:xdist tests/text/test_settle_reads_before_it_removes.py -k earlier_rows_are_printed" skills/settle/SKILL.md
agentic red: red (exit 1 with the paths as bbe6a49c8 holds them, exit 0 at HEAD 5320f3f94; 0 of 1 paths did not stand at bbe6a49c8, and 0 files of HEAD's were taken out; 0.5s)
```

The phase changed text, docstrings and one case, so it added no unit to mutate and touched no seam.

The phase's runs were the command of its *Verified by* cell, and the `Fast checks` command over the tree. Both exited 0.

The account of the search. The facts searched: the dry run printed the rows of the removed plans, `--all-earlier` printed them, *What the dry run shows* stated the edge cases, and local mode printed no section without a plan in the history.

```
git grep -n -E 'all-earlier|two newest|earlier settles|EARLIER_WINDOW' -- ':!agentory/threads' ':!tests' ':!skills/settle/scripts'
git grep -l -E 'judgment rows|rows earlier|--earlier-rows|judgments earlier' -- ':!agentory/threads'
git grep -n 'What the dry run shows' -- ':!agentory/threads'
git grep -n -E "dry run (prints|lists)|dry run'?s \*The|removed plans?\b|earlier plan" -- ':!agentory/threads' ':!tests' ':!skills/settle/scripts'
```

Left standing:

- `lib/gaps.py`: its sentence is on the open rows the dry run lists.
- `skills/implement/kept-corrections.md`: it says how *The judgments* prints a released plan's row, which did not change.
- `skills/settle/SKILL.md`, the sentences on a named directory's documents and on the checks under `tests/`: neither is on the removed plans.
- `skills/settle/rule-changes.md`: it is on the designs the dry run lists.
